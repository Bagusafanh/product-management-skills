#!/usr/bin/env python3
"""Build the UAT form (.xlsx) from a UAT .md, or recap a filled UAT .xlsx.

Usage:
    python3 build_uat_xlsx.py <UAT.md> [--prd <PRD.md>] [--check-only] [--out <file.xlsx>]
    python3 build_uat_xlsx.py --recap <UAT-filled.xlsx>

Build mode: validates the test cases, then writes Summary (formulas), one test-case sheet per
"## Sheet · <name> · <CODE>", and a Traceability sheet.
Exit code: 0 ok (warnings allowed), 2 validation errors, 1 usage/IO error.
"""
import datetime as dt
import math
import os
import pathlib
import re
import sys
from collections import OrderedDict, Counter, defaultdict

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.join(SCRIPT_DIR, "..", "assets", "logo.png")
# Optional: your organisation's own UAT form (header, logo, widths, column titles) with data removed.
TEMPLATE = os.path.join(SCRIPT_DIR, "..", "assets", "uat-form-template.xlsx")
TEMPLATE_TC = "TC_TEMPLATE"
PRIORITY_FILL = {"High": "F7B4AE", "Medium": "FFE699", "Low": "D9EAD3"}

TC_COLS = ["No", "Feature", "Scenario", "Scenario", "Priority", "Test Steps", "Test Data", "Expected Result",
           "Actual Result", "Actual Documentation", "Tested Date", "Status", "Tester", "Note", "Note IT"]
TC_WIDTHS = [17, 16.4, 33.3, 13.3, 10, 51.9, 39.6, 43.9, 24.6, 34.9, 14, 14, 18, 26, 30]
TYPES = ("Positive", "Negative")
PRIORITIES = ("High", "Medium", "Low")
STATUSES = ("Okay", "Not Okay")
AUDIENCES = ("QA+UAT", "QA", "UAT")
CATEGORIES = OrderedDict([
    ("VAL", "Validasi input"), ("BR", "Business rule & batas"), ("STATE", "Status & perubahan data"),
    ("AUTH", "Sesi & hak akses"), ("DUP", "Duplikasi & double submit"), ("NET", "Jaringan & error sistem"),
    ("NAV", "Interupsi & navigasi"), ("DATA", "Data kosong & ekstrem"), ("PAY", "Uang, poin & voucher"),
    ("PERM", "Izin perangkat"), ("EXT", "Integrasi pihak ketiga")])
RECOVERY_RE = re.compile(r"\btidak\b|\btetap\b|\bbelum\b|kembali|\bbatal|\bulang|coba lagi|pesan|ditolak|gagal", re.I)
TC_LIST_RE = re.compile(r"TC-[A-Z0-9]{2,6}-\d{3,4}")
ID_RE = re.compile(r"^TC-([A-Z0-9]{2,6})-(\d{3,4})$")
MONTHS = {"januari": 1, "februari": 2, "maret": 3, "april": 4, "mei": 5, "juni": 6, "juli": 7,
          "agustus": 8, "september": 9, "oktober": 10, "november": 11, "desember": 12,
          "jan": 1, "feb": 2, "mar": 3, "apr": 4, "jun": 6, "jul": 7, "agu": 8, "agt": 8, "aug": 8,
          "sep": 9, "okt": 10, "oct": 10, "nov": 11, "des": 12, "dec": 12, "may": 5}
CRED_RE = re.compile(
    r"(password|passwd|kata sandi|otp|pin)\s*[:=]\s*\S+|[\w.+-]+@[\w-]+\.[\w.]+|\b\d{10,}\b", re.I)


# ------------------------------------------------------------------ parsing
class TC:
    def __init__(self, tid, scenario, sheet, feature, line):
        self.id, self.scenario, self.sheet, self.feature, self.line = tid, scenario, sheet, feature, line
        self.fields, self.blocks = OrderedDict(), OrderedDict()

    def f(self, k):
        for key, v in self.fields.items():
            if key.lower() == k.lower():
                return v.strip()
        return ""

    def block_lines(self, name):
        raw = self.blocks.get(name, "")
        out = []
        for ln in raw.splitlines():
            s = ln.strip()
            if not s:
                continue
            s = re.sub(r"^[-*]\s+", "", s)
            out.append(s)
        return out


def table_cells(s):
    cells = [c.strip() for c in s.strip().strip("|").split("|")]
    if not cells or all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
        return None
    return cells


def parse_md(text):
    meta, info, sheets, flows, gaps = {}, OrderedDict(), [], [], []
    flow, flow_part = None, None
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if m:
        for ln in m.group(1).splitlines():
            mm = re.match(r'^\s*([\w-]+)\s*:\s*"?(.*?)"?\s*$', ln)
            if mm:
                meta[mm.group(1)] = mm.group(2)
        text = text[m.end():]
    section, sheet, feature, tc, block = None, None, None, None, None
    in_code = False
    for n, line in enumerate(text.splitlines(), 1):
        s = line.rstrip()
        if re.match(r"^\s*(`{3,}|~{3,})", s):
            if len(re.match(r"^\s*(`+|~+)", s).group(1)) >= 4:
                continue
            in_code = not in_code
            continue
        if in_code:
            continue
        h = re.match(r"^(#{1,6})\s+(.*)$", s)
        if h:
            level, title = len(h.group(1)), h.group(2).strip()
            block = None
            if level == 2:
                tc, feature, flow, flow_part = None, None, None, None
                ms = re.match(r"^Sheet\s*[·|]\s*(.+?)\s*[·|]\s*([A-Za-z0-9]+)\s*$", title, re.I)
                if ms:
                    sheet = {"name": ms.group(1).strip(), "code": ms.group(2).strip().upper(), "features": []}
                    sheets.append(sheet)
                    section = "sheet"
                else:
                    sheet, section = None, title.lower()
            elif level == 3 and section and section.startswith("flow analysis"):
                mfl = re.match(r"^(FLOW-\d+)\s*[·|]\s*(.+)$", title, re.I)
                flow = {"id": (mfl.group(1).upper() if mfl else title), "name": mfl.group(2).strip() if mfl else "",
                        "fields": {}, "steps": [], "paths": [], "matrix": [], "line": n}
                flows.append(flow)
                flow_part = None
            elif level == 3 and sheet is not None:
                tc = None
                mf = re.match(r"^Feature\s*[·|]\s*(.+)$", title, re.I)
                feature = {"name": (mf.group(1) if mf else title).strip(), "tcs": []}
                sheet["features"].append(feature)
            elif level == 4 and sheet is not None:
                mt = re.match(r"^(\S+)\s*[·|]\s*(.+)$", title)
                if feature is None:
                    feature = {"name": "(tanpa feature)", "tcs": []}
                    sheet["features"].append(feature)
                tc = TC(mt.group(1) if mt else title, mt.group(2).strip() if mt else "", sheet, feature, n)
                feature["tcs"].append(tc)
            continue
        if flow is not None and section and section.startswith("flow analysis"):
            ml = re.match(r"^\s*\*\*(Langkah|Jalur|Negative Matrix):\*\*", s, re.I)
            if ml:
                flow_part = ml.group(1).lower()
                continue
            mfld = re.match(r"^\s*[-*]\s+\*\*([^*:]+):\*\*\s*(.*)$", s)
            if mfld and flow_part is None:
                flow["fields"][mfld.group(1).strip().lower()] = mfld.group(2).strip()
                continue
            if flow_part == "langkah" and re.match(r"^\s*\d+\.\s+", s):
                flow["steps"].append(re.sub(r"^\s*\d+\.\s+", "", s).strip())
            elif s.strip().startswith("|") and flow_part in ("jalur", "negative matrix"):
                cells = table_cells(s)
                if cells and cells[0].lower() not in ("path", "kategori"):
                    flow["paths" if flow_part == "jalur" else "matrix"].append(cells + [""] * (4 - len(cells)))
            continue
        if section and section.startswith("gap perilaku") and s.strip().startswith("|"):
            cells = table_cells(s)
            if cells and cells[0] not in ("#",) and not cells[0].lower().startswith("no"):
                gaps.append(cells + [""] * (5 - len(cells)))
            continue
        if section and "informasi" in section and s.strip().startswith("|"):
            cells = [c.strip() for c in s.strip().strip("|").split("|")]
            if len(cells) >= 2 and not re.fullmatch(r":?-{2,}:?", cells[0]) and cells[0].lower() != "field":
                info[cells[0]] = cells[1]
            continue
        if tc is None:
            continue
        mb = re.match(r"^\s*\*\*(Test Steps|Test Data|Expected Result):\*\*\s*(.*)$", s, re.I)
        if mb:
            block = {"test steps": "steps", "test data": "data", "expected result": "expected"}[mb.group(1).lower()]
            tc.blocks[block] = (mb.group(2) + "\n") if mb.group(2) else ""
            continue
        mfld = re.match(r"^\s*[-*]\s+\*\*([^*:]+):\*\*\s*(.*)$", s)
        if mfld and block is None:
            tc.fields[mfld.group(1).strip()] = mfld.group(2)
            continue
        if block:
            tc.blocks[block] = tc.blocks.get(block, "") + s + "\n"
    return meta, info, sheets, flows, gaps


def all_tcs(sheets):
    return [t for sh in sheets for fe in sh["features"] for t in fe["tcs"]]


# ------------------------------------------------------------------ PRD coverage
def parse_prd(path):
    text = pathlib.Path(path).read_text(encoding="utf-8")
    prs, ac_prs, edge = OrderedDict(), set(), []
    section = ""
    for line in text.splitlines():
        h = re.match(r"^#{1,6}\s+(.*)$", line.strip())
        if h:
            section = h.group(1).lower()
            continue
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if not cells or re.fullmatch(r":?-{2,}:?", cells[0]):
            continue
        if re.fullmatch(r"PR-\d{2,4}", cells[0]):
            if "kriteria penerimaan" in section or "acceptance" in section:
                ac_prs.add(cells[0])
            elif cells[0] not in prs:
                prio = next((c for c in cells if c.lower() in ("must", "should", "could", "won't")), "")
                prs[cells[0]] = (cells[1] if len(cells) > 1 else "", prio)
        elif "edge case" in section and re.fullmatch(r"\d+", cells[0]):
            edge.append((cells[0], cells[1] if len(cells) > 1 else ""))
    return prs, ac_prs, edge


# ------------------------------------------------------------------ validation
def validate(sheets, prd=None, flows=None):
    errors, warnings = [], []
    flows = flows or []
    if not sheets:
        errors.append("Tidak ada '## Sheet · <nama> · <KODE>'")
    names = Counter(sh["name"].lower() for sh in sheets)
    for nm, c in names.items():
        if c > 1:
            errors.append(f"Nama sheet '{nm}' dipakai {c} kali")
    for sh in sheets:
        if len(sh["name"]) > 31 or re.search(r"[\[\]:*?/\\]", sh["name"]):
            errors.append(f"Nama sheet '{sh['name']}' > 31 karakter atau memuat []:*?/\\")
        if sh["name"].lower() in ("summary", "traceability", "flow coverage", "gap perilaku"):
            errors.append(f"Nama sheet '{sh['name']}' dipakai oleh sheet bawaan")
    ids = Counter(t.id for t in all_tcs(sheets))
    for tid, c in ids.items():
        if c > 1:
            errors.append(f"ID '{tid}' dipakai {c} kali")
    for sh in sheets:
        nums = []
        for fe in sh["features"]:
            types = set()
            if not fe["tcs"]:
                warnings.append(f"[{sh['name']}] Feature '{fe['name']}' tanpa test case")
            for t in fe["tcs"]:
                w = f"[{sh['name']}] {t.id} (baris {t.line})"
                m = ID_RE.match(t.id)
                if not m:
                    errors.append(f"{w}: format ID harus TC-<KODE>-<NNN>")
                else:
                    if m.group(1) != sh["code"]:
                        errors.append(f"{w}: kode '{m.group(1)}' tidak sama dengan kode sheet '{sh['code']}'")
                    nums.append(int(m.group(2)))
                if not t.scenario:
                    errors.append(f"{w}: Scenario kosong")
                ty = t.f("Type")
                if ty not in TYPES:
                    errors.append(f"{w}: Type '{ty}' harus Positive atau Negative")
                types.add(ty)
                pr = t.f("Priority")
                if pr not in PRIORITIES:
                    errors.append(f"{w}: Priority '{pr}' harus High, Medium, atau Low")
                steps, exp, data = t.block_lines("steps"), t.block_lines("expected"), t.block_lines("data")
                if not steps:
                    errors.append(f"{w}: Test Steps kosong")
                elif len(steps) < 2:
                    warnings.append(f"{w}: Test Steps hanya 1 langkah")
                elif len(steps) > 10:
                    warnings.append(f"{w}: Test Steps {len(steps)} langkah; pertimbangkan dipecah")
                if not exp:
                    errors.append(f"{w}: Expected Result kosong")
                if not data:
                    warnings.append(f"{w}: Test Data kosong")
                for ln in data + steps:
                    if CRED_RE.search(ln):
                        errors.append(f"{w}: indikasi kredensial/data pribadi asli: '{ln[:60]}'")
                if not t.f("Ref"):
                    warnings.append(f"{w}: Ref kosong (Traceability tidak terisi)")
                cat = t.f("Category").upper()
                if ty == "Negative":
                    if cat not in CATEGORIES:
                        errors.append(f"{w}: TC Negative wajib punya Category ({', '.join(CATEGORIES)})")
                    if exp and not any(RECOVERY_RE.search(x) for x in exp):
                        warnings.append(f"{w}: Expected Result Negative belum menyebut apa yang tidak terjadi / cara pulih")
                elif cat and cat not in CATEGORIES:
                    errors.append(f"{w}: Category '{cat}' tidak dikenal")
                aud = t.f("Audience") or "QA+UAT"
                if aud not in AUDIENCES:
                    errors.append(f"{w}: Audience '{aud}' harus QA+UAT, QA, atau UAT")
            if "Negative" not in types and fe["tcs"] and "tracking" not in fe["name"].lower():
                warnings.append(f"[{sh['name']}] Feature '{fe['name']}' tidak punya skenario Negative")
        nums_sorted = sorted(nums)
        if nums_sorted and nums_sorted != list(range(nums_sorted[0], nums_sorted[0] + len(nums_sorted))):
            warnings.append(f"[{sh['name']}] nomor TC tidak berurutan / ada lompatan")
        if nums != nums_sorted:
            warnings.append(f"[{sh['name']}] urutan nomor TC tidak naik sesuai urutan dokumen")

    # ---- flow analysis
    tc_by_id = {t.id: t for t in all_tcs(sheets)}
    sheet_names = {sh["name"].lower() for sh in sheets}
    in_flow = set()
    flow_stats = []
    if not flows:
        errors.append("Flow Analysis kosong: setiap flow wajib dianalisis (jalur + Negative Matrix 11 kategori)")
    fids = Counter(f["id"] for f in flows)
    for fid, c in fids.items():
        if c > 1:
            errors.append(f"{fid} didefinisikan {c} kali")
    for fl in flows:
        w = f"{fl['id']} (baris {fl['line']})"
        if fl["fields"].get("sheet") and fl["fields"]["sheet"].lower() not in sheet_names:
            warnings.append(f"{w}: Sheet '{fl['fields']['sheet']}' tidak ada")
        if not fl["steps"]:
            warnings.append(f"{w}: Langkah flow belum ditulis")
        p1 = False
        npaths = 0
        for path, desc, ptype, tcs in (r[:4] for r in fl["paths"]):
            ids = TC_LIST_RE.findall(tcs)
            if not ids:
                errors.append(f"{w}: jalur {path} '{desc[:40]}' belum punya TC")
            for i in ids:
                in_flow.add(i)
                if i not in tc_by_id:
                    errors.append(f"{w}: jalur {path} merujuk {i} yang tidak ada")
                elif tc_by_id[i].f("Type") != ptype:
                    warnings.append(f"{w}: jalur {path} bertipe {ptype}, tetapi {i} bertipe {tc_by_id[i].f('Type')}")
            if path.upper() == "P1" and ptype == "Positive" and ids:
                p1 = True
            if path.upper().startswith("N"):
                npaths += 1
                if ptype != "Negative":
                    errors.append(f"{w}: jalur {path} harus bertipe Negative")
        if not p1:
            errors.append(f"{w}: wajib punya jalur P1 (happy path, Positive) dengan TC")
        if npaths == 0:
            warnings.append(f"{w}: belum ada jalur gagal end-to-end (N1..) dengan pemulihan")
        seen = {}
        for row in fl["matrix"]:
            code = re.match(r"^\s*([A-Za-z]+)", row[0])
            code = code.group(1).upper() if code else ""
            if code not in CATEGORIES:
                errors.append(f"{w}: kategori '{row[0]}' tidak dikenal")
                continue
            seen[code] = row
            berlaku = row[1].strip().lower()
            ids = TC_LIST_RE.findall(row[2])
            if berlaku.startswith("ya"):
                if not ids:
                    errors.append(f"{w}: {code} berlaku tetapi belum ada TC")
                for i in ids:
                    in_flow.add(i)
                    if i not in tc_by_id:
                        errors.append(f"{w}: {code} merujuk {i} yang tidak ada")
                    elif tc_by_id[i].f("Type") == "Positive" and code != "DATA":
                        warnings.append(f"{w}: {code} merujuk {i} yang bertipe Positive")
            elif berlaku.startswith("tidak"):
                if len(row[3].strip()) < 5:
                    errors.append(f"{w}: {code} = Tidak wajib diberi alasan")
            else:
                errors.append(f"{w}: {code} kolom Berlaku harus Ya atau Tidak")
        missing = [c for c in CATEGORIES if c not in seen]
        if missing:
            errors.append(f"{w}: Negative Matrix belum meninjau kategori {', '.join(missing)}")
        ya = sum(1 for r in seen.values() if r[1].strip().lower().startswith("ya"))
        flow_stats.append((fl["id"], fl["name"], len(fl["paths"]), npaths, ya, len(seen) - ya))
    for t in all_tcs(sheets):
        fl_ref = re.match(r"^\s*(FLOW-\d+)", t.f("Flow"), re.I)
        if fl_ref:
            in_flow.add(t.id)
            if fl_ref.group(1).upper() not in fids:
                warnings.append(f"{t.id}: Flow '{fl_ref.group(1)}' tidak ada di Flow Analysis")
        if t.f("Type") == "Negative" and t.id not in in_flow:
            warnings.append(f"{t.id}: TC Negative tidak terhubung ke flow mana pun (isi Flow atau cantumkan di Negative Matrix)")

    coverage = []
    if prd:
        prs, ac_prs, edge = prd
        refs = " ".join(t.f("Ref") for t in all_tcs(sheets))
        for p, (name, prio) in prs.items():
            tcs = [t.id for t in all_tcs(sheets) if re.search(rf"\b{p}\b", t.f("Ref"))]
            status = "Covered" if tcs else "Belum ada TC"
            if not tcs:
                (errors if prio.lower() in ("must", "should") else warnings).append(
                    f"Coverage: {p} ({prio or '?'}) {name} belum punya test case")
            coverage.append(["PR", p, name, prio, ", ".join(tcs), status])
        for p in sorted(ac_prs):
            ok = re.search(rf"AC\s*{p}\b", refs)
            if not ok:
                warnings.append(f"Coverage: Acceptance Criteria {p} belum dirujuk TC mana pun (Ref 'AC {p}')")
            coverage.append(["AC", f"AC {p}", "", "", "", "Covered" if ok else "Belum ada TC"])
        for num, desc in edge:
            tcs = [t.id for t in all_tcs(sheets) if re.search(rf"\bEC-{num}\b", t.f("Ref"))]
            if not tcs:
                warnings.append(f"Coverage: Edge Case #{num} '{desc[:40]}' belum punya TC Negative (Ref 'EC-{num}')")
            coverage.append(["Edge Case", f"EC-{num}", desc, "", ", ".join(tcs), "Covered" if tcs else "Belum ada TC"])
    return errors, warnings, coverage, flow_stats


# ------------------------------------------------------------------ xlsx helpers
def parse_date(v):
    if not v or v.startswith("["):
        return None
    m = re.match(r"^(\d{1,2})[\s-]+([A-Za-z]+)[\s-]+(\d{2,4})$", v.strip())
    if m and m.group(2).lower() in MONTHS:
        y = int(m.group(3))
        y = y + 2000 if y < 100 else y
        try:
            return dt.datetime(y, MONTHS[m.group(2).lower()], int(m.group(1)))
        except ValueError:
            return None
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})$", v.strip())
    if m:
        return dt.datetime(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    return None


def styles():
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    thin, med = Side(style="thin"), Side(style="medium")
    return {
        "thin": Border(left=thin, right=thin, top=thin, bottom=thin),
        "med": Border(left=med, right=med, top=med, bottom=med),
        "Font": Font, "Fill": PatternFill, "Align": Alignment,
    }


def box(ws, rng, border):
    for row in ws[rng]:
        for c in row:
            c.border = border


def add_logo(ws, box_w_px, box_h_px, col=0):
    if not os.path.exists(LOGO):
        return
    from openpyxl.drawing.image import Image
    from openpyxl.drawing.spreadsheet_drawing import AnchorMarker, OneCellAnchor
    from openpyxl.drawing.xdr import XDRPositiveSize2D
    from openpyxl.utils.units import pixels_to_EMU
    img = Image(LOGO)
    ratio = img.width / img.height
    h = box_h_px - 14
    w = h * ratio
    if w > box_w_px - 12:
        w = box_w_px - 12
        h = w / ratio
    x, y = (box_w_px - w) / 2, (box_h_px - h) / 2
    img.anchor = OneCellAnchor(
        _from=AnchorMarker(col=col, colOff=pixels_to_EMU(int(x)), row=0, rowOff=pixels_to_EMU(int(y))),
        ext=XDRPositiveSize2D(pixels_to_EMU(int(w)), pixels_to_EMU(int(h))))
    ws.add_image(img)


HEADER_ROW_HEIGHTS = {1: 22.5, 2: 18, 3: 15.75, 4: 18, 5: 16.5, 6: 17.25}


def form_header(ws, meta, logo_cols, body_cols, info_col):
    """logo_cols e.g. 'A:A', body_cols e.g. 'B:F', info_col e.g. 'G'."""
    S = styles()
    Font, Align = S["Font"], S["Align"]
    l0, l1 = logo_cols.split(":")
    b0, b1 = body_cols.split(":")
    ws.merge_cells(f"{l0}1:{l1}6")
    box(ws, f"{l0}1:{l1}6", S["med"])
    ws.merge_cells(f"{b0}1:{b1}2")
    c = ws[f"{b0}1"]
    c.value = "CATATAN"
    c.font = Font(name="Calibri", size=12, bold=True)
    c.alignment = Align(horizontal="center", vertical="center")
    box(ws, f"{b0}1:{b1}2", S["med"])
    ws.merge_cells(f"{b0}3:{b1}3")
    c = ws[f"{b0}3"]
    c.value = "Judul:"
    c.font = Font(name="Calibri", size=10, italic=True)
    c.alignment = Align(vertical="center")
    ws.merge_cells(f"{b0}4:{b1}6")
    c = ws[f"{b0}4"]
    c.value = meta.get("form_title", "FORM USER ACCEPTANCE TESTING (UAT)")
    c.font = Font(name="Calibri", size=16, bold=True)
    c.alignment = Align(horizontal="center", vertical="center", wrap_text=True)
    box(ws, f"{b0}3:{b1}6", S["med"])
    for r0, label, key in [(1, "No Dokumen:", "form_no"), (3, "Tanggal Efektif :", "form_effective"),
                           (5, "Tanggal Review :", "form_review")]:
        ws.merge_cells(f"{info_col}{r0}:{info_col}{r0 + 1}")
        c = ws[f"{info_col}{r0}"]
        c.value = f"{label}\n{meta.get(key, '')}"
        c.font = Font(name="Calibri", size=10)
        c.alignment = Align(wrap_text=True, vertical="center")
        box(ws, f"{info_col}{r0}:{info_col}{r0 + 1}", S["med"])
    for r, h in HEADER_ROW_HEIGHTS.items():
        ws.row_dimensions[r].height = h


def col_px(ws, letters):
    from openpyxl.utils import column_index_from_string, get_column_letter
    a, b = letters.split(":")
    total = 0
    for i in range(column_index_from_string(a), column_index_from_string(b) + 1):
        w = ws.column_dimensions[get_column_letter(i)].width or 8.43
        total += int(w * 7 + 5)
    return total


HEADER_PX = int(sum(HEADER_ROW_HEIGHTS.values()) * 96 / 72)


def est_lines(text, width):
    per = max(8, int(width * 1.05))
    return sum(max(1, math.ceil(len(seg) / per)) for seg in str(text).split("\n"))


def build_xlsx(meta, info, sheets, coverage, out, flows=None, gaps=None):
    flows, gaps = flows or [], gaps or []
    from openpyxl import Workbook
    from openpyxl.formatting.rule import CellIsRule
    from openpyxl.utils import get_column_letter
    from openpyxl.worksheet.datavalidation import DataValidation
    S = styles()
    Font, Fill, Align = S["Font"], S["Fill"], S["Align"]
    use_tpl = os.path.exists(TEMPLATE)
    if use_tpl:
        from openpyxl import load_workbook
        wb = load_workbook(TEMPLATE)
        ws = wb["Summary"]
    else:
        wb = Workbook()
        ws = wb.active
        ws.title = "Summary"
        for col, w in zip("ABCDEFG", [37.6, 18.9, 11.7, 11, 11, 10.9, 18.3]):
            ws.column_dimensions[col].width = w
        form_header(ws, meta, "A:A", "B:F", "G")
        add_logo(ws, col_px(ws, "A:A"), HEADER_PX)
    label_font, val_font = Font(name="Arial", size=10, bold=True), Font(name="Arial", size=10)
    rows_info = [(9, "Date:", info.get("Date", "")), (10, "Place:", info.get("Place", "")),
                 (11, "Record:", info.get("Record", "")), (12, "", ""),
                 (15, "Feature", info.get("Feature", "")), (16, "Scope Feature", info.get("Scope Feature", "")),
                 (17, "Last Test Date", info.get("Last Test Date", ""))]
    for r, label, val in rows_info:
        if use_tpl:  # template already holds labels, merges and borders: only fill the value
            d = parse_date(val) if label in ("Date:", "Last Test Date") else None
            if r != 12:
                ws.cell(r, 2).value = d if d else (val or None)
                if d:
                    ws.cell(r, 2).number_format = "dd-mmm-yy"
            continue
        ws.cell(r, 1, label).font = label_font
        ws.merge_cells(f"B{r}:G{r}")
        d = parse_date(val) if label in ("Date:", "Last Test Date") else None
        c = ws.cell(r, 2, d if d else (val or None))
        c.font = Font(name="Arial", size=10, bold=r >= 15)
        c.alignment = Align(horizontal="left", vertical="center", wrap_text=True)
        if d:
            c.number_format = "dd-mmm-yy"
        box(ws, f"A{r}:G{r}", S["thin"])
        ws.cell(r, 1).alignment = Align(horizontal="left", vertical="center")
    if use_tpl:
        for rr in range(18, 120):
            ws.row_dimensions[rr].height = None
    hdr = ["Aplikasi", "Total Test Case", "Positive", "Negative", "Okay", "Not Okay", "Overall Progress"]
    hfill = Fill("solid", fgColor="A4C2F4")
    for i, h in enumerate(hdr, 1):
        c = ws.cell(20, i, h)
        c.font = Font(name="Aptos Display", size=11, bold=True)
        c.fill = hfill
        c.alignment = Align(horizontal="center", vertical="center", wrap_text=True)
        c.border = S["thin"]
    r = 21
    for sh in sheets:
        q = "'" + sh["name"].replace("'", "''") + "'"
        vals = [sh["name"], f"=COUNTA({q}!A10:A2000)", f'=COUNTIF({q}!D10:D2000,"Positive")',
                f'=COUNTIF({q}!D10:D2000,"Negative")', f'=COUNTIF({q}!L10:L2000,"Okay")',
                f'=COUNTIF({q}!L10:L2000,"Not Okay")', f"=IF(B{r}=0,0,E{r}/B{r})"]
        for i, v in enumerate(vals, 1):
            c = ws.cell(r, i, v)
            c.font = Font(name="Aptos Display", size=11)
            c.alignment = Align(horizontal="center", vertical="center")
            c.border = S["thin"]
        ws.cell(r, 7).number_format = "0%"
        r += 1
    tot = r
    ws.cell(tot, 1, "Total").font = Font(name="Aptos Display", size=11, bold=True)
    for i, col in enumerate("BCDEF", 2):
        ws.cell(tot, i, f"=SUM({col}21:{col}{tot - 1})")
    ws.cell(tot, 7, f"=IF(B{tot}=0,0,E{tot}/B{tot})").number_format = "0%"
    for i in range(1, 8):
        c = ws.cell(tot, i)
        c.font = Font(name="Aptos Display", size=11, bold=True)
        c.alignment = Align(horizontal="center", vertical="center")
        c.border = S["thin"]
    sig = tot + 3
    ws.cell(sig, 1, "Tested & Approved by").font = Font(name="Arial", size=14, bold=True)
    sh_hdr = sig + 1
    for col, h in [("A", "Name"), ("B", "Role"), ("C", "Sign Off"), ("G", "Date")]:
        ws[f"{col}{sh_hdr}"] = h
    ws.merge_cells(f"C{sh_hdr}:F{sh_hdr}")
    for c in ws[f"A{sh_hdr}:G{sh_hdr}"][0]:
        c.font = Font(name="Arial", size=11, bold=True)
        c.alignment = Align(horizontal="center", vertical="center")
        c.border = S["thin"]
    for k in range(1, 13):
        rr = sh_hdr + k
        ws.merge_cells(f"C{rr}:F{rr}")
        box(ws, f"A{rr}:G{rr}", S["thin"])
        ws.row_dimensions[rr].height = 34
    ws.page_setup.orientation = "portrait"
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True

    # ---------------- test case sheets
    hfill_tc = Fill("solid", fgColor="A9D08E")
    pos_fill, neg_fill = Fill("solid", fgColor="C6EFCE"), Fill("solid", fgColor="FFC7CE")
    trace = []
    tc_sheets = []
    base = wb[TEMPLATE_TC] if use_tpl else None
    widths = TC_WIDTHS
    if use_tpl:
        widths = [(base.column_dimensions[get_column_letter(i)].width or 10) for i in range(1, 16)]
    pristine = []
    if use_tpl:
        # copy the empty template first, so no sheet inherits another sheet's rows
        import copy
        from openpyxl.drawing.image import Image
        for idx in range(len(sheets)):
            if idx == 0:
                pristine.append(base)
                continue
            cp = wb.copy_worksheet(base)
            if base._images and os.path.exists(LOGO):  # copy_worksheet does not copy pictures
                img = Image(LOGO)
                img.anchor = copy.deepcopy(base._images[0].anchor)
                img.width, img.height = base._images[0].width, base._images[0].height
                cp.add_image(img)
            pristine.append(cp)
    for idx, sh in enumerate(sheets):
        if use_tpl:
            ws = pristine[idx]
            ws.title = sh["name"]
        else:
            ws = wb.create_sheet(sh["name"])
            for i, w in enumerate(TC_WIDTHS, 1):
                ws.column_dimensions[get_column_letter(i)].width = w
            form_header(ws, meta, "A:B", "C:G", "H")
            add_logo(ws, col_px(ws, "A:B"), HEADER_PX)
            for i, h in enumerate(TC_COLS, 1):
                c = ws.cell(9, i, h)
                c.font = Font(name="Calibri", size=14, bold=True)
                c.fill = hfill_tc
                c.alignment = Align(horizontal="center", vertical="center", wrap_text=True)
                c.border = S["thin"]
            ws.row_dimensions[9].height = 27.75
        tc_sheets.append(ws)
        r = 10
        body = Font(name="Calibri", size=12)
        for fe in sh["features"]:
            start = r
            for t in fe["tcs"]:
                steps, data, exp = t.block_lines("steps"), t.block_lines("data"), t.block_lines("expected")
                vals = [t.id, fe["name"] if r == start else None, t.scenario, t.f("Type"), t.f("Priority"),
                        "\n".join(steps), "\n".join(data), "\n".join(exp), None, None, None, None, None, None,
                        t.f("Note IT") or None]
                for i, v in enumerate(vals, 1):
                    c = ws.cell(r, i, v)
                    c.font = body
                    c.border = S["thin"]
                    if i == 4:  # Scenario type: centred, as in common UAT forms
                        c.font = Font(name="Arial", size=10)
                        c.alignment = Align(horizontal="center", vertical="center", wrap_text=True)
                    elif i == 5:  # Priority: small, coloured
                        c.font = Font(name="Arial", size=9)
                        c.alignment = Align(horizontal="center", vertical="top", wrap_text=True)
                        if v in PRIORITY_FILL:
                            c.fill = Fill("solid", fgColor=PRIORITY_FILL[v])
                    elif i in (2, 7, 9, 10, 12, 13, 14):  # Feature, Test Data, result columns
                        c.alignment = Align(horizontal="center", vertical="center", wrap_text=True)
                    elif i == 11:
                        c.alignment = Align(horizontal="center", vertical="top")
                    else:
                        c.alignment = Align(vertical="top", wrap_text=True)
                ws.cell(r, 11).number_format = "dd-mmm-yy"
                lines = max(est_lines(v, widths[i]) for i, v in enumerate(vals) if v)
                ws.row_dimensions[r].height = min(409, max(30, lines * 16 + 6))
                trace.append([t.id, sh["name"], fe["name"], t.scenario, t.f("Type"), t.f("Priority"),
                              t.f("Category").upper(), t.f("Flow"), t.f("Audience") or "QA+UAT", t.f("Ref")])
                r += 1
            if r - start > 1:
                ws.merge_cells(f"B{start}:B{r - 1}")
            if r > start:
                ws.cell(start, 2).alignment = Align(horizontal="center", vertical="center", wrap_text=True)
        last = max(r - 1, 10)
        dv_specs = [("D", TYPES), ("E", PRIORITIES), ("L", STATUSES)]
        for col, opts in dv_specs:
            dv = DataValidation(type="list", formula1='"' + ",".join(opts) + '"', allow_blank=True)
            dv.add(f"{col}10:{col}{last + 200}")
            ws.add_data_validation(dv)
        green = dict(fill=pos_fill, font=Font(color="006100"))
        red = dict(fill=neg_fill, font=Font(color="9C0006"))
        ws.conditional_formatting.add(f"D10:D{last + 200}", CellIsRule(operator="equal", formula=['"Positive"'], **green))
        ws.conditional_formatting.add(f"D10:D{last + 200}", CellIsRule(operator="equal", formula=['"Negative"'], **red))
        ws.conditional_formatting.add(f"L10:L{last + 200}", CellIsRule(operator="equal", formula=['"Okay"'], **green))
        ws.conditional_formatting.add(f"L10:L{last + 200}", CellIsRule(operator="equal", formula=['"Not Okay"'], **red))
        ws.freeze_panes = "C10"
        ws.page_setup.orientation = "landscape"
        ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.print_title_rows = "9:9"

    if use_tpl:
        summary = wb["Summary"]
        wb._sheets = [summary] + tc_sheets + [s for s in wb._sheets if s is not summary and s not in tc_sheets]
        wb.active = 0

    # ---------------- traceability
    ws = wb.create_sheet("Traceability")
    th = ["TC ID", "Sheet", "Feature", "Scenario", "Type", "Priority", "Category", "Flow", "Audience",
          "Ref (PR / AC / BR / EC / SCR / ELM / EV / Story)"]
    tw = [14, 16, 22, 50, 11, 10, 10, 16, 10, 50]
    for i, (h, w) in enumerate(zip(th, tw), 1):
        c = ws.cell(1, i, h)
        c.font = Font(name="Calibri", size=11, bold=True)
        c.fill = hfill_tc
        c.border = S["thin"]
        c.alignment = Align(horizontal="center", vertical="center", wrap_text=True)
        ws.column_dimensions[get_column_letter(i)].width = w
    for k, row in enumerate(trace, 2):
        for i, v in enumerate(row, 1):
            c = ws.cell(k, i, v)
            c.font = Font(name="Calibri", size=11)
            c.border = S["thin"]
            c.alignment = Align(vertical="top", wrap_text=True)
    if coverage:
        start = len(trace) + 4
        ws.cell(start - 1, 1, "Coverage terhadap PRD").font = Font(name="Calibri", size=12, bold=True)
        for i, h in enumerate(["Jenis", "ID", "Deskripsi", "Priority", "Test Case", "Status", "", "", "", ""][:6], 1):
            c = ws.cell(start, i, h)
            c.font = Font(name="Calibri", size=11, bold=True)
            c.fill = hfill_tc
            c.border = S["thin"]
        for k, row in enumerate(coverage, start + 1):
            for i, v in enumerate(row, 1):
                c = ws.cell(k, i, v)
                c.font = Font(name="Calibri", size=11)
                c.border = S["thin"]
                c.alignment = Align(vertical="top", wrap_text=True)
    ws.freeze_panes = "A2"

    # ---------------- flow coverage
    if flows:
        ws = wb.create_sheet("Flow Coverage")
        for i, w in enumerate([16, 26, 46, 16, 30, 44], 1):
            ws.column_dimensions[get_column_letter(i)].width = w
        yes_fill, no_fill = Fill("solid", fgColor="C6EFCE"), Fill("solid", fgColor="EDEDED")
        flow_fill = Fill("solid", fgColor="DDEBF7")
        r = 1
        for fl in flows:
            ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
            c = ws.cell(r, 1, f"{fl['id']} · {fl['name']}   (Sheet: {fl['fields'].get('sheet', '-')})")
            c.font = Font(name="Calibri", size=13, bold=True)
            c.fill = flow_fill
            r += 1
            if fl["steps"]:
                ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
                c = ws.cell(r, 1, "Langkah: " + "  →  ".join(fl["steps"]))
                c.font = Font(name="Calibri", size=10, italic=True)
                c.alignment = Align(wrap_text=True, vertical="top")
                ws.row_dimensions[r].height = max(18, 15 * math.ceil(len(c.value) / 150))
                r += 1
            for i, h in enumerate(["Bagian", "Item", "Deskripsi / Alasan", "Type / Berlaku", "Test Case", ""], 1):
                if h:
                    c = ws.cell(r, i, h)
                    c.font = Font(name="Calibri", size=11, bold=True)
                    c.fill = hfill_tc
                    c.border = S["thin"]
            r += 1
            for path, desc, ptype, tcs in (p[:4] for p in fl["paths"]):
                for i, v in enumerate(["Jalur", path, desc, ptype, tcs], 1):
                    c = ws.cell(r, i, v)
                    c.border = S["thin"]
                    c.alignment = Align(wrap_text=True, vertical="top")
                    c.font = Font(name="Calibri", size=11)
                ws.cell(r, 4).fill = pos_fill if ptype == "Positive" else neg_fill
                r += 1
            for row in fl["matrix"]:
                code = re.match(r"^\s*([A-Za-z]+)", row[0])
                code = code.group(1).upper() if code else row[0]
                label = f"{code} · {CATEGORIES.get(code, '')}"
                ya = row[1].strip().lower().startswith("ya")
                for i, v in enumerate(["Negative Matrix", label, row[3], "Ya" if ya else "Tidak", row[2]], 1):
                    c = ws.cell(r, i, v)
                    c.border = S["thin"]
                    c.alignment = Align(wrap_text=True, vertical="top")
                    c.font = Font(name="Calibri", size=11)
                ws.cell(r, 4).fill = yes_fill if ya else no_fill
                r += 1
            r += 1
        ws.freeze_panes = "A2"

    # ---------------- gap perilaku
    if gaps:
        ws = wb.create_sheet("Gap Perilaku")
        heads = ["#", "Flow / TC", "Pertanyaan", "Usulan perilaku", "PIC", "Keputusan PM"]
        for i, (h, w) in enumerate(zip(heads, [5, 22, 55, 45, 12, 35]), 1):
            c = ws.cell(1, i, h)
            c.font = Font(name="Calibri", size=11, bold=True)
            c.fill = hfill_tc
            c.border = S["thin"]
            ws.column_dimensions[get_column_letter(i)].width = w
        for k, row in enumerate(gaps, 2):
            for i, v in enumerate(row[:5] + [""], 1):
                c = ws.cell(k, i, v or None)
                c.font = Font(name="Calibri", size=11)
                c.border = S["thin"]
                c.alignment = Align(wrap_text=True, vertical="top")
        ws.freeze_panes = "A2"
    wb.save(out)


# ------------------------------------------------------------------ recap
def recap(path):
    from openpyxl import load_workbook
    wb = load_workbook(path, data_only=True)
    grand = Counter()
    for ws in wb.worksheets:
        if ws.title.lower() in ("summary", "traceability", "flow coverage", "gap perilaku"):
            continue
        hdr_row = None
        for r in range(1, 20):
            if str(ws.cell(r, 1).value or "").strip().lower() == "no":
                hdr_row = r
                break
        if not hdr_row:
            continue
        cnt, not_ok, untested = Counter(), [], []
        feature = ""
        for r in range(hdr_row + 1, ws.max_row + 1):
            tid = ws.cell(r, 1).value
            if not tid:
                continue
            feature = ws.cell(r, 2).value or feature
            status = str(ws.cell(r, 12).value or "").strip()
            cnt["total"] += 1
            cnt[str(ws.cell(r, 4).value or "").strip()] += 1
            if status.lower() == "okay":
                cnt["Okay"] += 1
            elif status.lower() == "not okay":
                cnt["Not Okay"] += 1
                not_ok.append((tid, feature, ws.cell(r, 3).value, ws.cell(r, 9).value, ws.cell(r, 14).value,
                               ws.cell(r, 15).value))
            else:
                untested.append((tid, feature, ws.cell(r, 3).value))
        grand.update(cnt)
        tot = cnt["total"] or 1
        print(f"\n=== {ws.title}: {cnt['total']} TC · Positive {cnt['Positive']} · Negative {cnt['Negative']}")
        print(f"    Okay {cnt['Okay']} · Not Okay {cnt['Not Okay']} · Belum dites {len(untested)} "
              f"· Progress lolos {cnt['Okay'] / tot:.0%}")
        if not_ok:
            print("    NOT OKAY:")
            for tid, fe, sc, act, note, note_it in not_ok:
                print(f"    - {tid} [{fe}] {sc}")
                if act:
                    print(f"        Actual : {str(act).replace(chr(10), ' / ')}")
                if note:
                    print(f"        Note   : {str(note).replace(chr(10), ' / ')}")
                if note_it:
                    print(f"        Note IT: {str(note_it).replace(chr(10), ' / ')}")
        if untested:
            print("    BELUM DITES: " + ", ".join(t for t, _, _ in untested))
    tot = grand["total"] or 1
    print(f"\nTOTAL: {grand['total']} TC · Okay {grand['Okay']} · Not Okay {grand['Not Okay']} · "
          f"Belum dites {grand['total'] - grand['Okay'] - grand['Not Okay']} · Progress lolos {grand['Okay'] / tot:.0%}")
    return 0


# ------------------------------------------------------------------ main
def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 1
    if argv[1] == "--recap":
        if len(argv) < 3 or not pathlib.Path(argv[2]).is_file():
            print("File .xlsx untuk --recap tidak ditemukan")
            return 1
        return recap(argv[2])
    src = pathlib.Path(argv[1])
    if not src.is_file():
        print(f"File tidak ditemukan: {src}")
        return 1
    prd = None
    if "--prd" in argv:
        p = pathlib.Path(argv[argv.index("--prd") + 1])
        if not p.is_file():
            print(f"PRD tidak ditemukan: {p}")
            return 1
        prd = parse_prd(p)
    out = pathlib.Path(argv[argv.index("--out") + 1]) if "--out" in argv else src.with_suffix(".xlsx")

    meta, info, sheets, flows, gaps = parse_md(src.read_text(encoding="utf-8"))
    errors, warnings, coverage, flow_stats = validate(sheets, prd, flows)
    for e in errors:
        print(f"ERROR   {e}")
    for w in warnings:
        print(f"WARNING {w}")
    tcs = all_tcs(sheets)
    ty, pr = Counter(t.f("Type") for t in tcs), Counter(t.f("Priority") for t in tcs)
    for sh in sheets:
        n = sum(len(fe["tcs"]) for fe in sh["features"])
        print(f"Sheet '{sh['name']}' ({sh['code']}): {len(sh['features'])} feature, {n} TC")
    print(f"Total {len(tcs)} TC · Positive {ty['Positive']} · Negative {ty['Negative']} · "
          f"High {pr['High']} · Medium {pr['Medium']} · Low {pr['Low']}")
    cats = Counter(t.f("Category").upper() for t in tcs if t.f("Type") == "Negative")
    if cats:
        print("Negative per kategori: " + " · ".join(f"{k} {cats[k]}" for k in CATEGORIES if cats.get(k)))
    for fid, name, npath, nneg, ya, tidak in flow_stats:
        print(f"{fid} {name}: {npath} jalur ({nneg} jalur gagal) · Negative Matrix: {ya} kategori berlaku, {tidak} tidak")
    if gaps:
        print(f"Gap Perilaku untuk PM: {len(gaps)}")
    open_q = sum(1 for t in tcs for ln in t.block_lines('expected') + t.block_lines('steps')
                 if "[cek" in ln.lower())
    if open_q:
        print(f"Item [cek PM]/[cek label UI] di Test Steps/Expected: {open_q}")
    if prd:
        c = Counter(row[5] for row in coverage)
        print(f"Coverage PRD: {c.get('Covered', 0)}/{len(coverage)} item ter-cover")
    print(f"Validasi: {len(errors)} error, {len(warnings)} warning")
    if "--check-only" not in argv and sheets:
        build_xlsx(meta, info, sheets, coverage, out, flows, gaps)
        print(f"XLSX: {out}")
    return 2 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
