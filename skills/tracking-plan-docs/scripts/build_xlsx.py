#!/usr/bin/env python3
"""Validate a TRACKING-PLAN .md against GA4 naming rules and build an .xlsx from it.

Usage:
    python3 build_xlsx.py <TRACKING-PLAN.md> [--check-only] [--out <file.xlsx>]

Every markdown table becomes one sheet (named after its section). Code blocks in
section "8. Spec dataLayer" become the "dataLayer" sheet.
Exit code: 0 = ok (warnings allowed), 2 = validation errors, 1 = usage/IO error.
If openpyxl is missing, CSV files are written to a folder next to the .md instead.
"""
import csv
import pathlib
import re
import sys

# ---------------------------------------------------------------- GA4 rules
NAME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_]*$")
SNAKE_RE = re.compile(r"^[a-z][a-z0-9]*(_[a-z0-9]+)*$")
MAX_NAME = 40
MAX_USER_PROP_NAME = 24
MAX_PARAMS_PER_EVENT = 25
MAX_EVENT_DIMENSIONS = 50
MAX_USER_PROPERTIES = 25
RESERVED_EVENTS = {
    "ad_impression", "app_remove", "app_store_refund", "app_store_subscription_cancel",
    "app_store_subscription_renew", "click", "error", "file_download", "first_open",
    "first_visit", "form_start", "form_submit", "in_app_purchase", "page_view", "scroll",
    "session_start", "user_engagement", "view_complete", "video_progress", "video_start",
    "view_search_results", "screen_view", "app_exception", "app_update", "os_update",
    "notification_dismiss", "notification_foreground", "notification_open",
    "notification_receive", "dynamic_link_app_open", "dynamic_link_first_open",
}
RESERVED_PARAMS = {
    "cid", "customer_id", "customerid", "dclid", "gclid", "session_id", "sessionid",
    "sid", "srsltid", "uid", "user_id", "userid", "firebase_conversion",
}
RESERVED_PREFIXES = ("_", "firebase_", "ga_", "google_", "gtag.")
RESERVED_EVENT_PREFIXES = ("_", "firebase_", "ga_", "google_", "gtag.")
STANDARD_PARAMS = {
    "page_location", "page_title", "page_referrer", "page_path", "screen_name",
    "screen_class", "items", "currency", "value", "transaction_id", "method",
    "content_type", "content_id", "item_id", "search_term", "promotion_id",
    "promotion_name", "item_list_id", "item_list_name", "virtual_currency_name",
    "item_name", "coupon", "shipping", "tax", "payment_type", "shipping_tier",
    "creative_name", "creative_slot", "group_id", "achievement_id", "level",
    "level_name", "score", "success", "character", "engagement_time_msec",
}
PII_TOKENS = {
    "email", "e_mail", "phone", "phone_number", "mobile_number", "msisdn", "name",
    "full_name", "first_name", "last_name", "address", "street", "postal_code",
    "zip", "nik", "ktp", "passport", "ssn", "dob", "birth_date", "birthdate",
    "password", "credit_card", "card_number", "ip_address",
}
PLACEHOLDER_RE = re.compile(r"^(\[.*\]|<.*>|—|-|tidak ada\.?|n/?a)$", re.I)

# ---------------------------------------------------------------- md parsing
HEAD_RE = re.compile(r"^(#{1,6})\s+(.*)$")


def clean(cell):
    cell = cell.strip()
    cell = re.sub(r"`([^`]*)`", r"\1", cell)
    cell = re.sub(r"\*\*([^*]+)\*\*", r"\1", cell)
    return cell.replace("<br>", "\n").replace("<br/>", "\n").strip()


def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    cells, buf, esc = [], "", False
    for ch in line:
        if ch == "\\" and not esc:
            esc = True
            continue
        if ch == "|" and not esc:
            cells.append(buf)
            buf = ""
        else:
            buf += ("\\" if esc and ch != "|" else "") + ch
        esc = False
    cells.append(buf)
    return [clean(c) for c in cells]


def parse(md_text):
    """Return (tables, code_blocks). tables: list of (section, sub, header, rows)."""
    lines = md_text.splitlines()
    # Template wraps the document in ````markdown fences only inside the reference file;
    # real tracking plans are plain. Unwrap a single outer 4-backtick fence if present.
    tables, codes = [], []
    section, sub, last_heading = "Info", None, None
    in_code, fence, code_buf, code_lang = False, "", [], ""
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if in_code:
            if stripped.startswith(fence) and stripped.strip("`~") == "":
                codes.append((section, last_heading, code_lang, "\n".join(code_buf)))
                in_code, code_buf = False, []
            else:
                code_buf.append(line)
            i += 1
            continue
        m_f = re.match(r"^(`{3,}|~{3,})(\w*)", stripped)
        if m_f:
            if len(m_f.group(1)) >= 4 and m_f.group(2) == "markdown":
                i += 1  # skip outer wrapper line
                continue
            if len(m_f.group(1)) >= 4 and stripped.strip("`") == "":
                i += 1
                continue
            in_code, fence, code_lang = True, m_f.group(1), m_f.group(2)
            i += 1
            continue
        m_h = HEAD_RE.match(stripped)
        if m_h:
            level, title = len(m_h.group(1)), m_h.group(2).strip()
            if level == 2:
                section, sub = title, None
            elif level >= 3:
                sub = title
            last_heading = title
            i += 1
            continue
        if stripped.startswith("|") and i + 1 < len(lines) and re.match(
            r"^\s*\|?\s*:?-{2,}", lines[i + 1]
        ):
            header = split_row(stripped)
            rows = []
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            tables.append((section, sub, header, rows))
            continue
        i += 1
    return tables, codes


def sec_num(section):
    m = re.match(r"^(\d+)\.", section or "")
    return int(m.group(1)) if m else None


def find_table(tables, num, required_col):
    for sec, sub, header, rows in tables:
        if sec_num(sec) == num and required_col in header:
            return header, rows
    return None, []


# ---------------------------------------------------------------- validation
class Report:
    def __init__(self):
        self.errors, self.warnings = [], []

    def err(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)


def is_placeholder(v):
    return not v or PLACEHOLDER_RE.match(v.strip()) is not None


def check_name(rep, kind, name, where, max_len=MAX_NAME):
    if not NAME_RE.match(name):
        rep.err(f"{where}: {kind} '{name}' harus diawali huruf dan hanya berisi huruf, angka, underscore")
        return False
    if len(name) > max_len:
        rep.err(f"{where}: {kind} '{name}' {len(name)} karakter (maks {max_len})")
    if not SNAKE_RE.match(name):
        rep.warn(f"{where}: {kind} '{name}' bukan snake_case huruf kecil")
    return True


def validate(tables):
    rep = Report()

    # --- Event Catalog
    ev_header, ev_rows = find_table(tables, 3, "Event")
    params_used = {}
    if ev_header is None:
        rep.err("Section 3 (Event Catalog) dengan kolom 'Event' tidak ditemukan")
    else:
        ci = {h: k for k, h in enumerate(ev_header)}
        seen = {}
        for r in ev_rows:
            r = r + [""] * (len(ev_header) - len(r))
            eid = r[ci.get("Event ID", 0)] or "?"
            name = r[ci["Event"]]
            kind = r[ci["Jenis"]].lower() if "Jenis" in ci else ""
            where = f"§3 {eid}"
            if is_placeholder(name):
                rep.warn(f"{where}: nama event masih placeholder")
                continue
            if check_name(rep, "event", name, where):
                if name in RESERVED_EVENTS and "auto" not in kind:
                    rep.err(f"{where}: '{name}' adalah nama event yang dicadangkan GA4; "
                            "tandai Jenis = Auto bila dikirim otomatis, atau pakai nama lain")
                if name.startswith(RESERVED_EVENT_PREFIXES):
                    rep.err(f"{where}: '{name}' memakai prefix terlarang")
                if len(name) > 32:
                    rep.warn(f"{where}: '{name}' > 32 karakter; pertimbangkan nama lebih pendek")
            if name in seen and "auto" not in kind:
                rep.warn(f"{where}: event '{name}' juga dipakai di {seen[name]}; "
                         "pastikan bukan duplikat (gabungkan dengan parameter)")
            seen.setdefault(name, eid)
            plist = []
            if "Parameter" in ci:
                raw = r[ci["Parameter"]]
                if not is_placeholder(raw):
                    plist = [p.strip() for p in re.split(r"[,\n;]", raw) if p.strip() and p.strip() != "—"]
            if len(plist) > MAX_PARAMS_PER_EVENT:
                rep.err(f"{where}: {len(plist)} parameter (maks {MAX_PARAMS_PER_EVENT})")
            for p in plist:
                params_used.setdefault(p, []).append(eid)

    # --- Parameter Dictionary
    pd_header, pd_rows = find_table(tables, 4, "Parameter")
    dict_params = set()
    registered_event_dims = 0
    if pd_header is None:
        rep.err("Section 4 (Parameter Dictionary) dengan kolom 'Parameter' tidak ditemukan")
    else:
        ci = {h: k for k, h in enumerate(pd_header)}
        for r in pd_rows:
            r = r + [""] * (len(pd_header) - len(r))
            name = r[ci["Parameter"]]
            where = "§4"
            if is_placeholder(name):
                continue
            dict_params.add(name)
            check_name(rep, "parameter", name, f"{where} '{name}'")
            if name in RESERVED_PARAMS:
                rep.err(f"{where}: parameter '{name}' dicadangkan GA4")
            if name.startswith(RESERVED_PREFIXES):
                rep.err(f"{where}: parameter '{name}' memakai prefix terlarang ({', '.join(RESERVED_PREFIXES)})")
            if name.lower() in PII_TOKENS or any(
                tok in name.lower().split("_") for tok in ("email", "phone", "nik", "ktp", "passport", "password")
            ):
                rep.err(f"{where}: parameter '{name}' berisiko PII; jangan dikirim ke GA4")
            reg = r[ci["Register"]].lower() if "Register" in ci else ""
            scope = r[ci["Scope"]].lower() if "Scope" in ci else "event"
            if reg.startswith("ya") and "item" not in scope:
                registered_event_dims += 1
        if registered_event_dims > MAX_EVENT_DIMENSIONS:
            rep.warn(f"§4: {registered_event_dims} parameter ditandai Register (kuota property standar "
                     f"{MAX_EVENT_DIMENSIONS} event-scoped dimension)")

    for p, evs in params_used.items():
        if p not in dict_params and p not in STANDARD_PARAMS:
            rep.warn(f"§3: parameter '{p}' (dipakai {', '.join(evs)}) belum ada di Parameter Dictionary")

    # --- User Properties
    up_header, up_rows = find_table(tables, 5, "User property")
    if up_header is not None:
        ci = {h: k for k, h in enumerate(up_header)}
        count = 0
        for r in up_rows:
            r = r + [""] * (len(up_header) - len(r))
            name = r[ci["User property"]]
            if is_placeholder(name):
                continue
            count += 1
            check_name(rep, "user property", name, "§5", MAX_USER_PROP_NAME)
            if name.startswith(("_", "firebase_", "ga_", "google_")):
                rep.err(f"§5: user property '{name}' memakai prefix terlarang")
            if name in RESERVED_PARAMS or name.lower() in PII_TOKENS:
                rep.err(f"§5: user property '{name}' dicadangkan atau berisiko PII")
        if count > MAX_USER_PROPERTIES:
            rep.err(f"§5: {count} user property (maks {MAX_USER_PROPERTIES})")
    return rep


# ---------------------------------------------------------------- output
def sheet_title(section, sub, used):
    base = sub or section or "Sheet"
    base = re.sub(r"^\d+(\.\d+)?\.?\s*", "", base)
    base = re.sub(r"[\[\]\*\?/\\:]", "", base).strip() or "Sheet"
    base = base[:31]
    title, n = base, 2
    while title in used:
        suffix = f" ({n})"
        title = base[: 31 - len(suffix)] + suffix
        n += 1
    used.add(title)
    return title


def datalayer_rows(codes):
    rows = []
    for section, heading, lang, code in codes:
        if sec_num(section) != 8:
            continue
        m = re.search(r'event\s*:\s*["\']([^"\']+)["\']', code)
        ev_id = ""
        if heading:
            m_id = re.match(r"^(EV-\d+)", heading)
            ev_id = m_id.group(1) if m_id else heading
        rows.append([ev_id, m.group(1) if m else "", code])
    return rows


def write_xlsx(tables, codes, out):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter

    wb = Workbook()
    wb.remove(wb.active)
    used = set()
    head_font = Font(bold=True, color="FFFFFF")
    head_fill = PatternFill("solid", fgColor="2F3B52")
    wrap = Alignment(wrap_text=True, vertical="top")

    def add(title, header, rows):
        ws = wb.create_sheet(title)
        ws.append(header)
        for r in rows:
            ws.append(r + [""] * (len(header) - len(r)))
        for c in ws[1]:
            c.font, c.fill, c.alignment = head_font, head_fill, wrap
        for row in ws.iter_rows(min_row=2):
            for c in row:
                c.alignment = wrap
                if isinstance(c.value, str) and re.fullmatch(r"-?\d+(\.\d+)?", c.value) and len(c.value) < 15:
                    c.value = float(c.value) if "." in c.value else int(c.value)
        for k, _ in enumerate(header, start=1):
            col = get_column_letter(k)
            longest = max(
                (max((len(x) for x in str(c.value or "").split("\n")), default=0) for c in ws[col]),
                default=10,
            )
            ws.column_dimensions[col].width = min(max(10, longest + 2), 60)
        ws.freeze_panes = "A2"
        if rows:
            ws.auto_filter.ref = ws.dimensions

    dl_rows = datalayer_rows(codes)
    for section, sub, header, rows in tables:
        add(sheet_title(section, sub, used), header, rows)
        if sec_num(section) == 7 and dl_rows:
            add(sheet_title("dataLayer", None, used), ["Event ID", "Event", "dataLayer.push"], dl_rows)
            dl_rows = None
    if dl_rows:
        add(sheet_title("dataLayer", None, used), ["Event ID", "Event", "dataLayer.push"], dl_rows)
    wb.save(out)


def write_csv(tables, codes, folder):
    folder.mkdir(parents=True, exist_ok=True)
    used = set()
    for section, sub, header, rows in tables:
        with open(folder / f"{sheet_title(section, sub, used)}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(header)
            w.writerows(rows)
    dl = datalayer_rows(codes)
    if dl:
        with open(folder / "dataLayer.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["Event ID", "Event", "dataLayer.push"])
            w.writerows(dl)


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 1
    src = pathlib.Path(argv[1])
    if not src.is_file():
        print(f"File tidak ditemukan: {src}")
        return 1
    check_only = "--check-only" in argv
    out = src.with_suffix(".xlsx")
    if "--out" in argv:
        out = pathlib.Path(argv[argv.index("--out") + 1])

    tables, codes = parse(src.read_text(encoding="utf-8"))
    rep = validate(tables)
    for e in rep.errors:
        print(f"ERROR   {e}")
    for w in rep.warnings:
        print(f"WARNING {w}")
    print(f"Validasi: {len(rep.errors)} error, {len(rep.warnings)} warning, {len(tables)} tabel")

    if not check_only:
        try:
            write_xlsx(tables, codes, out)
            print(f"XLSX: {out}")
        except ImportError:
            folder = src.with_suffix("")
            folder = folder.parent / (folder.name + "_csv")
            write_csv(tables, codes, folder)
            print(f"openpyxl tidak tersedia; CSV ditulis ke {folder}/ (pip install openpyxl untuk .xlsx)")
    return 2 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
