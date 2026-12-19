#!/usr/bin/env python3
"""Validate a TICKETS .md (Epic -> Story -> Subtask) and export it as CSV + XLSX.

Usage:
    python3 build_tickets.py <TICKETS.md> [--prd <PRD.md>] [--merge-ac] [--csv-tree] [--check-only]

Ticket headings must follow:  ## EPIC · EP-01 · Title / ### STORY · ST-01 · Title /
#### SUBTASK · ST-01-BE · Title   (see references/ticket-template.md).
XLSX "Tickets" sheet is in tree order: Epic, then each Story followed by its Sub-tasks.
CSV is in hierarchy order (all Epics, all Stories, all Sub-tasks) for safe Jira import;
--csv-tree writes the CSV in tree order too. Issue IDs are numbered in tree order in both.
Exit code: 0 = ok (warnings allowed), 2 = validation errors, 1 = usage/IO error.
"""
import csv
import pathlib
import re
import sys
from collections import Counter, OrderedDict

TICKET_RE = re.compile(r"^(#{2,4})\s+(EPIC|STORY|SUBTASK)\s+[·|]\s+(\S+)\s+[·|]\s+(.+?)\s*$", re.I)
FIELD_RE = re.compile(r"^\s*[-*]\s+\*\*([^*:]+):\*\*\s*(.*)$")
BLOCK_RE = re.compile(
    r"^\s*\*\*(User Story|Acceptance Criteria|Description|Checklist|Notes):\*\*\s*(.*)$", re.I
)
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})(\w*)\s*$")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
AC_LINE_RE = re.compile(r"^\s*[-*]?\s*(AC\d+\.?)?\s*", re.I)
GWT_RE = re.compile(r"\bgiven\b.*\bwhen\b.*\bthen\b", re.I | re.S)
PR_RE = re.compile(r"\bPR-\d{2,4}\b")

LEVEL = {"EPIC": 2, "STORY": 3, "SUBTASK": 4}
TYPE_LABEL = {"EPIC": "Epic", "STORY": "Story", "SUBTASK": "Sub-task"}
ROLES = {
    "pm": "PM", "product manager": "PM", "design": "Design", "designer": "Design",
    "backend": "Backend", "be": "Backend", "frontend web": "Frontend Web", "fe web": "Frontend Web",
    "frontend app": "Frontend App", "fe app": "Frontend App", "qa": "QA",
}
PREFIX_ROLE = {"[pm]": "PM", "[design]": "Design", "[be]": "Backend", "[fe web]": "Frontend Web",
               "[fe app]": "Frontend App", "[qa]": "QA", "[cms]": None}
ACTIVITY_PREFIXES = ("[pm]", "[design]", "[qa]")
STATUSES = {"to do", "in progress", "done", "blocked"}
PRIORITIES = {"highest", "high", "medium", "low", "lowest"}
MAX_SUMMARY = 255


class Ticket:
    def __init__(self, kind, tid, title, line):
        self.kind, self.id, self.title, self.line = kind.upper(), tid, title, line
        self.fields, self.blocks, self.parent, self.children = OrderedDict(), OrderedDict(), None, []

    def f(self, name, default=""):
        for k, v in self.fields.items():
            if k.lower() == name.lower():
                return v.strip()
        return default

    def block(self, name):
        return self.blocks.get(name.lower(), "").strip()

    @property
    def is_activity(self):
        return self.kind == "STORY" and self.title.lower().startswith(ACTIVITY_PREFIXES)

    @property
    def role(self):
        raw = self.f("Role")
        return ROLES.get(raw.lower(), raw)


def parse(text):
    tickets, stack, current, block = [], {}, None, None
    in_code = False
    pr_table_rows = []
    section = None
    for n, line in enumerate(text.splitlines(), 1):
        s = line.rstrip("\n")
        m_fence = FENCE_RE.match(s)
        if m_fence:
            ticks = m_fence.group(1)
            if len(ticks) >= 4:  # outer ````markdown wrapper used only in the template
                continue
            in_code = not in_code
            if current and block:
                current.blocks[block] = current.blocks.get(block, "") + s + "\n"
            continue
        if in_code:
            if current and block:
                current.blocks[block] = current.blocks.get(block, "") + s + "\n"
            continue
        m_t = TICKET_RE.match(s)
        if m_t:
            hashes, kind, tid, title = m_t.groups()
            t = Ticket(kind, tid.strip(), title.strip(), n)
            t.heading_level = len(hashes)
            lvl = LEVEL[t.kind]
            parent_lvl = lvl - 1
            if parent_lvl in stack:
                t.parent = stack[parent_lvl]
                t.parent.children.append(t)
            stack[lvl] = t
            for deeper in [k for k in stack if k > lvl]:
                del stack[deeper]
            tickets.append(t)
            current, block, section = t, None, None
            continue
        m_h = HEADING_RE.match(s)
        if m_h:
            current, block = None, None
            if len(m_h.group(1)) <= 2:
                stack.clear()
            section = m_h.group(2).strip().lower()
            continue
        if current is None:
            if section and "coverage" in section and s.strip().startswith("|"):
                pr_table_rows.append([c.strip() for c in s.strip().strip("|").split("|")])
            continue
        m_b = BLOCK_RE.match(s)
        if m_b:
            block = m_b.group(1).lower()
            current.blocks[block] = (m_b.group(2) + "\n") if m_b.group(2) else ""
            continue
        m_f = FIELD_RE.match(s)
        if m_f and block is None:
            current.fields[m_f.group(1).strip()] = m_f.group(2)
            continue
        if block is None and s.strip():
            block = "description"
            current.blocks.setdefault(block, "")
        if block:
            current.blocks[block] = current.blocks.get(block, "") + s + "\n"
    return tickets, pr_table_rows


def deferred_from_table(rows):
    deferred = set()
    for r in rows:
        if r and PR_RE.match(r[0]) and any("deferred" in c.lower() for c in r):
            deferred.add(r[0])
    return deferred


def parse_prd(path):
    prs = OrderedDict()
    for line in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if cells and re.fullmatch(r"PR-\d{2,4}", cells[0]) and cells[0] not in prs:
            prio = next((c for c in cells if c.lower() in ("must", "should", "could", "won't", "wont")), "")
            name = cells[1] if len(cells) > 1 else ""
            prs[cells[0]] = (name, prio)
    return prs


class Report:
    def __init__(self):
        self.errors, self.warnings = [], []

    def err(self, m):
        self.errors.append(m)

    def warn(self, m):
        self.warnings.append(m)


def validate(tickets, prd_prs, deferred):
    rep = Report()
    ids = Counter(t.id for t in tickets)
    for tid, c in ids.items():
        if c > 1:
            rep.err(f"ID '{tid}' dipakai {c} kali")
    known = set(ids)
    epics = [t for t in tickets if t.kind == "EPIC"]
    if not epics:
        rep.err("Tidak ada EPIC")
    elif len(epics) > 1:
        rep.warn(f"{len(epics)} EPIC ditemukan; skill ini mengasumsikan 1 Epic per PRD")

    for t in tickets:
        where = f"{t.id} (baris {t.line})"
        if t.heading_level != LEVEL[t.kind]:
            rep.err(f"{where}: {t.kind} harus memakai heading {'#' * LEVEL[t.kind]}")
        if t.kind == "STORY" and (t.parent is None or t.parent.kind != "EPIC"):
            rep.err(f"{where}: Story tidak berada di bawah EPIC")
        if t.kind == "SUBTASK":
            if t.parent is None or t.parent.kind != "STORY":
                rep.err(f"{where}: Subtask tidak berada di bawah STORY")
            elif not t.id.startswith(t.parent.id + "-"):
                rep.warn(f"{where}: ID subtask sebaiknya diawali '{t.parent.id}-'")
        if len(t.title) > MAX_SUMMARY:
            rep.err(f"{where}: judul {len(t.title)} karakter (maks {MAX_SUMMARY})")
        elif len(t.title) > 100:
            rep.warn(f"{where}: judul > 100 karakter; pertimbangkan dipersingkat")
        st = t.f("Status")
        if st and st.lower() not in STATUSES:
            rep.warn(f"{where}: Status '{st}' tidak standar (To Do / In Progress / Done / Blocked)")
        pr = t.f("Priority")
        if pr and pr.lower() not in PRIORITIES:
            rep.warn(f"{where}: Priority '{pr}' tidak standar (High / Medium / Low)")
        for dep in re.findall(r"\b(?:ST|EP)-[\w-]+", t.f("Depends on")):
            if dep not in known:
                rep.warn(f"{where}: Depends on '{dep}' tidak ditemukan")
        if re.search(r"story\s*point|\bSP\s*[:=]\s*\d|estimasi\s*[:=]", " ".join(t.fields.values()) + t.block("description"), re.I):
            rep.warn(f"{where}: berisi estimasi/story point; diisi saat grooming, bukan di dokumen ini")

        if t.kind == "SUBTASK":
            role = t.role
            if not role:
                rep.err(f"{where}: Subtask tanpa Role")
            elif role not in ROLES.values():
                rep.warn(f"{where}: Role '{role}' tidak dikenal")
            low = t.title.lower()
            for pre, r in PREFIX_ROLE.items():
                if low.startswith(pre) and r and role and role != r:
                    rep.warn(f"{where}: judul '{pre}' tetapi Role '{role}'")

        if t.kind == "STORY" and not t.is_activity:
            us = t.block("user story")
            if not us:
                rep.err(f"{where}: story fitur tanpa **User Story:**")
            elif not (re.search(r"\bas an?\b", us, re.I) and re.search(r"\bi want\b", us, re.I)
                      and re.search(r"\bso that\b", us, re.I)):
                rep.err(f"{where}: User Story harus memuat 'As a', 'I want', 'so that'")
            ac = t.block("acceptance criteria")
            ac_lines = [l for l in ac.splitlines() if l.strip()]
            if not ac_lines:
                rep.err(f"{where}: story fitur tanpa Acceptance Criteria")
            else:
                bad = [l.strip()[:50] for l in ac_lines if not GWT_RE.search(l)]
                if len(bad) == len(ac_lines):
                    rep.err(f"{where}: tidak ada AC berformat Given-When-Then")
                for b in bad:
                    rep.warn(f"{where}: AC bukan Given-When-Then: '{b}'")
                if re.search(r"\d\*", ac):
                    rep.warn(f"{where}: AC memuat nilai bertanda * (dummy); rujuk BR-ID")
            roles = {c.role for c in t.children}
            if not t.children:
                rep.err(f"{where}: story fitur tanpa subtask")
            elif "QA" not in roles:
                rep.err(f"{where}: story fitur tanpa subtask QA")
            plat = t.f("Platform").lower()
            if plat:
                if "web" in plat and "Frontend Web" not in roles and "cms" not in plat:
                    rep.warn(f"{where}: Platform Web tetapi tidak ada subtask FE Web")
                if "app" in plat and "Frontend App" not in roles:
                    rep.warn(f"{where}: Platform App tetapi tidak ada subtask FE App")
                if "Frontend Web" in roles and "web" not in plat and "cms" not in plat:
                    rep.warn(f"{where}: ada subtask FE Web tetapi Platform tidak memuat Web")
                if "Frontend App" in roles and "app" not in plat:
                    rep.warn(f"{where}: ada subtask FE App tetapi Platform tidak memuat App")
            if "Backend" not in roles and not re.search(r"tanpa\s+(subtask\s+)?be|no\s+backend|tidak\s+butuh\s+be",
                                                        t.block("notes") + t.block("description"), re.I):
                rep.warn(f"{where}: tidak ada subtask BE; tulis alasannya di Notes bila memang tidak perlu")
            if not PR_RE.search(t.f("Links")):
                rep.warn(f"{where}: story fitur tanpa PR di Links")

    # coverage
    covered = {}
    for t in tickets:
        for p in PR_RE.findall(t.f("Links")):
            covered.setdefault(p, []).append(t.id)
    coverage = []
    if prd_prs:
        for p, (name, prio) in prd_prs.items():
            stories = sorted({tid.split("-")[0] + "-" + tid.split("-")[1] if tid.count("-") >= 2 else tid
                              for tid in covered.get(p, [])})
            if p in covered:
                status = "Covered"
            elif p in deferred:
                status = "Deferred"
            else:
                status = "Belum masuk tiket"
                if prio.lower() in ("must", "should"):
                    rep.err(f"Coverage: {p} ({prio}) belum masuk story mana pun dan tidak ditandai Deferred")
                else:
                    rep.warn(f"Coverage: {p} ({prio or 'priority ?'}) belum masuk story mana pun")
            coverage.append([p, name, prio, ", ".join(stories), status])
        for p in covered:
            if p not in prd_prs:
                rep.warn(f"Coverage: {p} dirujuk di tiket tetapi tidak ada di PRD")
    return rep, coverage


def description_of(t, merge_ac):
    parts = []
    if t.block("user story"):
        parts.append(t.block("user story"))
    if t.block("description"):
        parts.append(t.block("description"))
    if merge_ac and t.block("acceptance criteria"):
        parts.append("Acceptance Criteria:\n" + t.block("acceptance criteria"))
    if t.block("checklist"):
        parts.append("Checklist:\n" + t.block("checklist"))
    if t.block("notes"):
        parts.append("Notes:\n" + t.block("notes"))
    return "\n\n".join(parts)


HEADER = ["Issue ID", "Parent", "Ticket Ref", "Parent Ref", "Issue Type", "Summary", "Description",
          "Acceptance Criteria", "Role", "Priority", "Labels", "Status", "Platform", "Links", "Depends On"]


def tree_order(tickets):
    """Epic, then each Story directly followed by its Sub-tasks (document order)."""
    out = []

    def walk(t):
        out.append(t)
        for c in t.children:
            walk(c)

    for t in tickets:
        if t.parent is None:
            walk(t)
    seen = {id(t) for t in out}
    out += [t for t in tickets if id(t) not in seen]  # orphans (already reported as errors)
    return out


def rows_of(tickets, merge_ac, order="tree"):
    """order='tree': Story -> its Sub-tasks -> next Story (readable).
    order='hierarchy': all Epics, then all Stories, then all Sub-tasks (safest for Jira CSV import).
    Issue IDs are numbered in tree order in both cases, so they match across files."""
    tree = tree_order(tickets)
    num = {t.id: i for i, t in enumerate(tree, 1)}
    if order == "hierarchy":
        ordered = [t for k in ("EPIC", "STORY", "SUBTASK") for t in tree if t.kind == k]
    else:
        ordered = tree
    rows = []
    for t in ordered:
        parent = t.parent
        prio = t.f("Priority") or (parent.f("Priority") if parent is not None else "")
        rows.append([
            num[t.id], num.get(parent.id, "") if parent is not None else "", t.id,
            parent.id if parent is not None else "", TYPE_LABEL[t.kind], t.title,
            description_of(t, merge_ac), "" if merge_ac else t.block("acceptance criteria"),
            t.role, prio, t.f("Labels"), t.f("Status") or "To Do", t.f("Platform"),
            t.f("Links"), t.f("Depends on"),
        ])
    return rows


def summary_rows(tickets):
    out = [["Epic", sum(t.kind == "EPIC" for t in tickets)],
           ["Story", sum(t.kind == "STORY" for t in tickets)],
           ["  Story aktivitas", sum(t.kind == "STORY" and t.is_activity for t in tickets)],
           ["  Story fitur", sum(t.kind == "STORY" and not t.is_activity for t in tickets)],
           ["Subtask", sum(t.kind == "SUBTASK" for t in tickets)]]
    roles = Counter(t.role or "(tanpa role)" for t in tickets if t.kind == "SUBTASK")
    for r in ["PM", "Design", "Backend", "Frontend Web", "Frontend App", "QA"]:
        out.append([f"  Subtask {r}", roles.pop(r, 0)])
    for r, c in roles.items():
        out.append([f"  Subtask {r}", c])
    out.append(["Status Done", sum((t.f("Status") or "").lower() == "done" for t in tickets)])
    return out


def write_csv(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(HEADER)
        w.writerows(rows)


def write_xlsx(path, rows, coverage, summary):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter

    wb = Workbook()
    head_font, head_fill = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="2F3B52")
    type_fill = {"Epic": PatternFill("solid", fgColor="E8E1F5"), "Story": PatternFill("solid", fgColor="E3EEF9")}
    wrap = Alignment(wrap_text=True, vertical="top")
    widths = {"Summary": 45, "Description": 70, "Acceptance Criteria": 60, "Links": 28, "Labels": 24}

    def sheet(ws, header, data, color_by_type=False):
        ws.append(header)
        for r in data:
            ws.append(r)
        for c in ws[1]:
            c.font, c.fill, c.alignment = head_font, head_fill, wrap
        for row in ws.iter_rows(min_row=2):
            fill = type_fill.get(row[4].value) if color_by_type else None
            for c in row:
                c.alignment = wrap
                if fill:
                    c.fill = fill
            if color_by_type:
                kind = row[4].value
                level = {"Epic": 0, "Story": 1, "Sub-task": 2}.get(kind, 0)
                row[5].alignment = Alignment(wrap_text=True, vertical="top", indent=level * 2)
                if kind in ("Epic", "Story"):
                    row[5].font = Font(bold=True)
        for k, h in enumerate(header, 1):
            ws.column_dimensions[get_column_letter(k)].width = widths.get(h, max(12, len(h) + 4))
        ws.freeze_panes = "A2"
        if data:
            ws.auto_filter.ref = ws.dimensions

    ws = wb.active
    ws.title = "Tickets"
    sheet(ws, HEADER, rows, color_by_type=True)
    sheet(wb.create_sheet("Coverage"), ["PR-ID", "Fitur", "Priority", "Story", "Status"],
          coverage or [["(jalankan dengan --prd untuk coverage)", "", "", "", ""]])
    sheet(wb.create_sheet("Summary"), ["Item", "Jumlah"], summary)
    wb.save(path)


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 1
    src = pathlib.Path(argv[1])
    if not src.is_file():
        print(f"File tidak ditemukan: {src}")
        return 1
    prd = None
    if "--prd" in argv:
        prd = pathlib.Path(argv[argv.index("--prd") + 1])
        if not prd.is_file():
            print(f"PRD tidak ditemukan: {prd}")
            return 1
    merge_ac, check_only = "--merge-ac" in argv, "--check-only" in argv

    tickets, pr_rows = parse(src.read_text(encoding="utf-8"))
    prd_prs = parse_prd(prd) if prd else {}
    rep, coverage = validate(tickets, prd_prs, deferred_from_table(pr_rows))
    for e in rep.errors:
        print(f"ERROR   {e}")
    for w in rep.warnings:
        print(f"WARNING {w}")
    summ = summary_rows(tickets)
    print("Ringkasan: " + " · ".join(f"{k.strip()} {v}" for k, v in summ if v))
    if prd_prs:
        c = Counter(r[4] for r in coverage)
        print(f"PR Coverage: {c.get('Covered', 0)}/{len(coverage)} covered, "
              f"{c.get('Deferred', 0)} deferred, {c.get('Belum masuk tiket', 0)} belum masuk tiket")
    print(f"Validasi: {len(rep.errors)} error, {len(rep.warnings)} warning")

    if not check_only and tickets:
        csv_order = "tree" if "--csv-tree" in argv else "hierarchy"
        rows = rows_of(tickets, merge_ac, "tree")
        csv_rows = rows_of(tickets, merge_ac, csv_order)
        csv_path, xlsx_path = src.with_suffix(".csv"), src.with_suffix(".xlsx")
        write_csv(csv_path, csv_rows)
        print(f"CSV:  {csv_path}")
        try:
            write_xlsx(xlsx_path, rows, coverage, summ)
            print(f"XLSX: {xlsx_path}")
        except ImportError:
            print("openpyxl tidak tersedia; hanya CSV yang dibuat (pip install openpyxl untuk .xlsx)")
    return 2 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
