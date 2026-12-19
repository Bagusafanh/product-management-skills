#!/usr/bin/env python3
"""OPTIONAL helper for jira-ticket-publisher. The MCP publishing workflow never depends on it.

Reads a ticket-breakdown-docs output (.md, .csv, or .xlsx sheet "Tickets"), normalizes it,
validates the source (codes S01-S11 from references/validation-rules.md) and, optionally,
computes the plan hash used to scope an approval.

Usage:
  python3 normalize_tickets.py <TICKETS.md|.csv|.xlsx> [--project-id ID] [--out normalized.json]
  python3 normalize_tickets.py <source> --plan --site URL --project-key KEY --mapping mapping.json
        [--refs EP-01,ST-01,...] [--existing EP-01=ABC-1,ST-01=ABC-2] [--conflict ST-03] [--blocked ST-04]
        [--ops transition:ST-01-PM1=Done,link:ST-04>ST-03]

--existing / --conflict / --blocked come from the MCP duplicate search (Phase 06); the script never
talks to Jira. Exit code: 0 ok, 2 source ERRORs, 1 usage error.
"""
import csv
import hashlib
import json
import pathlib
import re
import sys
from collections import Counter, OrderedDict

TICKET_RE = re.compile(r"^(#{2,4})\s+(EPIC|STORY|SUBTASK)\s+[·|]\s+(\S+)\s+[·|]\s+(.+?)\s*$", re.I)
FIELD_RE = re.compile(r"^\s*[-*]\s+\*\*([^*:]+):\*\*\s*(.*)$")
BLOCK_RE = re.compile(r"^\s*\*\*(User Story|Acceptance Criteria|Description|Checklist|Notes):\*\*\s*(.*)$", re.I)
TYPE_MAP = {"epic": "Epic", "story": "Story", "subtask": "Sub-task", "sub-task": "Sub-task"}
LEVEL = {"Epic": 1, "Story": 0, "Sub-task": -1}
TBD_RE = re.compile(r"\[(TBD|cek PM|cek label UI)[^\]]*\]", re.I)
FIELDS = ["role", "priority", "status", "labels", "platform", "links", "depends_on"]


def source_key(project_id, ref):
    return re.sub(r"[^a-z0-9-]+", "-", f"jtp-{project_id}-{ref}".lower()).strip("-")


def blank(ref, typ, summary, parent=None):
    t = OrderedDict(ref=ref, type=typ, parent_ref=parent, summary=summary, user_story="",
                    acceptance_criteria="", description="", checklist="", notes="")
    for f in FIELDS:
        t[f] = ""
    return t


# ------------------------------------------------------------------ readers
def read_md(text):
    meta, tickets, stack = {}, [], {}
    current, block, in_code = None, None, False
    for line in text.splitlines():
        s = line.rstrip()
        if re.match(r"^\s*(`{3,}|~{3,})", s):
            in_code = not in_code
            if current is not None and block:
                current[block] += s + "\n"
            continue
        if in_code:
            if current is not None and block:
                current[block] += s + "\n"
            continue
        m = TICKET_RE.match(s)
        if m:
            level = len(m.group(1))
            typ = TYPE_MAP[m.group(2).lower()]
            parent = stack.get(level - 1)
            t = blank(m.group(3).strip(), typ, m.group(4).strip(), parent["ref"] if parent else None)
            t["_heading_level"] = level
            tickets.append(t)
            stack[level] = t
            for k in [k for k in stack if k > level]:
                del stack[k]
            current, block = t, None
            continue
        h = re.match(r"^(#{1,6})\s+", s)
        if h:
            current, block = None, None
            if len(h.group(1)) <= 2:
                stack.clear()
            continue
        if current is None:
            cells = [c.strip() for c in s.strip().strip("|").split("|")] if s.strip().startswith("|") else []
            if len(cells) >= 2 and cells[0] in ("Document ID", "Project ID", "Version", "Status"):
                meta[cells[0].lower().replace(" ", "_")] = cells[1]
            continue
        mb = BLOCK_RE.match(s)
        if mb:
            block = mb.group(1).lower().replace(" ", "_")
            current[block] = (mb.group(2) + "\n") if mb.group(2) else ""
            continue
        mf = FIELD_RE.match(s)
        if mf and block is None:
            key = mf.group(1).strip().lower().replace(" ", "_")
            if key in FIELDS:
                current[key] = mf.group(2).strip()
            continue
        if block is None and s.strip():
            block = "description"
        if block:
            current[block] += s + "\n"
    for t in tickets:
        for k in ("user_story", "acceptance_criteria", "description", "checklist", "notes"):
            t[k] = t[k].strip()
    return meta, tickets


def rows_to_tickets(rows):
    by_num = {}
    tickets = []
    for r in rows:
        g = lambda k: str(r.get(k) or "").strip()
        typ = TYPE_MAP.get(g("Issue Type").lower().replace(" ", ""), g("Issue Type"))
        t = blank(g("Ticket Ref"), typ, g("Summary"), g("Parent Ref") or None)
        t["description"] = g("Description")
        t["acceptance_criteria"] = g("Acceptance Criteria")
        for col, key in [("Role", "role"), ("Priority", "priority"), ("Status", "status"), ("Labels", "labels"),
                         ("Platform", "platform"), ("Links", "links"), ("Depends On", "depends_on")]:
            t[key] = g(col)
        t["_num"], t["_parent_num"] = g("Issue ID"), g("Parent")
        by_num[t["_num"]] = t["ref"]
        tickets.append(t)
    for t in tickets:
        if not t["parent_ref"] and t["_parent_num"]:
            t["parent_ref"] = by_num.get(t["_parent_num"])
    return tickets


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return rows_to_tickets(list(csv.DictReader(f)))


def read_xlsx(path):
    from openpyxl import load_workbook
    wb = load_workbook(path, read_only=True, data_only=True)
    ws = wb["Tickets"] if "Tickets" in wb.sheetnames else wb.worksheets[0]
    it = ws.iter_rows(values_only=True)
    header = [str(h or "").strip() for h in next(it)]
    rows = [dict(zip(header, r)) for r in it if any(v not in (None, "") for v in r)]
    return rows_to_tickets(rows)


# ------------------------------------------------------------------ validation
def validate(tickets, meta):
    findings = []
    add = lambda code, level, ref, msg: findings.append(OrderedDict(code=code, level=level, ref=ref, message=msg))
    refs = Counter(t["ref"] for t in tickets)
    by_ref = {t["ref"]: t for t in tickets}
    for r, c in refs.items():
        if c > 1:
            add("S03", "ERROR", r, f"Ticket Ref dipakai {c} kali")
    epics = [t for t in tickets if t["type"] == "Epic"]
    if not epics:
        add("S06", "ERROR", None, "Tidak ada Epic (sebutkan Epic existing bila memakai parent yang sudah ada)")
    elif len(epics) > 1:
        add("S06", "WARNING", None, f"{len(epics)} Epic ditemukan; konfirmasi bahwa semuanya dipublish")
    for t in tickets:
        r = t["ref"] or "?"
        if not t["ref"] or not t["summary"] or t["type"] not in LEVEL:
            add("S02", "ERROR", r, "Ticket Ref, Issue Type (Epic/Story/Sub-task), dan Summary wajib")
            continue
        if len(t["summary"]) > 255:
            add("S10", "ERROR", r, f"Summary {len(t['summary'])} karakter (maks 255)")
        if t["type"] != "Epic":
            p = by_ref.get(t["parent_ref"]) if t["parent_ref"] else None
            if not t["parent_ref"]:
                add("S04", "ERROR", r, "Tidak punya parent")
            elif p is None:
                add("S04", "ERROR", r, f"Parent '{t['parent_ref']}' tidak ada di dokumen (atau sebutkan issue existing)")
            elif LEVEL[p["type"]] != LEVEL[t["type"]] + 1:
                add("S05", "ERROR", r, f"{t['type']} tidak boleh berada di bawah {p['type']}")
            elif t["type"] == "Sub-task" and not t["ref"].startswith(p["ref"] + "-"):
                add("S12", "ERROR", r, f"ID subtask tidak diawali ID parent '{p['ref']}' "
                                       "(kemungkinan heading Story hilang atau parent salah)")
        text = " ".join([t["summary"], t["user_story"], t["acceptance_criteria"], t["description"]])
        tbd = sorted(set(m.group(0) for m in TBD_RE.finditer(text)))
        if tbd:
            add("S09", "WARNING", r, "Masih ada " + ", ".join(tbd))
        for dep in re.findall(r"\b(?:EP|ST)-[\w-]+", t["depends_on"]):
            if dep not in by_ref:
                add("S11", "WARNING", r, f"Depends on '{dep}' tidak ada di dokumen")
        for k in ("assignee", "story_points", "sprint", "estimate"):
            if t.get(k):
                add("J14", "WARNING", r, f"{k} ada di sumber; tidak dikirim tanpa approval")
    status = (meta.get("status") or "").lower()
    if status and status not in ("approved", "disetujui"):
        add("S08", "WARNING", None, f"Status dokumen '{meta.get('status')}' (bukan Approved); minta konfirmasi user")
    elif not status:
        add("S08", "WARNING", None, "Status approval dokumen tidak tercantum; minta konfirmasi user")
    return findings


def canonical(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def sha(obj):
    return hashlib.sha256((obj if isinstance(obj, str) else canonical(obj)).encode("utf-8")).hexdigest()


def arg(argv, name, default=None):
    return argv[argv.index(name) + 1] if name in argv and argv.index(name) + 1 < len(argv) else default


def pairs(s):
    return dict(p.split("=", 1) for p in s.split(",") if "=" in p) if s else {}


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 1
    src = pathlib.Path(argv[1])
    if not src.is_file():
        print(f"ERROR   S01 sumber tidak ditemukan: {src}")
        return 2
    ext = src.suffix.lower()
    meta = {}
    try:
        if ext == ".md":
            meta, tickets = read_md(src.read_text(encoding="utf-8"))
        elif ext == ".csv":
            tickets = read_csv(src)
        elif ext in (".xlsx", ".xlsm"):
            tickets = read_xlsx(src)
        else:
            print(f"ERROR   S01 format {ext} tidak didukung (.md, .csv, .xlsx)")
            return 2
    except Exception as e:  # unreadable source is a validation error, not a crash
        print(f"ERROR   S01 sumber tidak terbaca: {e}")
        return 2
    m = re.search(r"_v(\d+(?:\.\d+)*)", src.name)
    version = meta.get("version") or (f"v{m.group(1)}" if m else "")
    project_id = arg(argv, "--project-id") or meta.get("project_id") or re.split(r"-TICKETS", src.stem)[0]
    for t in tickets:
        t.pop("_heading_level", None)
        t.pop("_num", None)
        t.pop("_parent_num", None)
        t["source_key"] = source_key(project_id, t["ref"])
    findings = validate(tickets, meta)
    # order-independent: the same tickets in tree order (.xlsx) and hierarchy order (.csv) give the same checksum
    content = sha(sorted(({k: v for k, v in t.items()} for t in tickets), key=lambda x: x["ref"]))
    counts = Counter(t["type"] for t in tickets)
    result = OrderedDict(
        source=OrderedDict(file=src.name, format=ext.lstrip("."), version=version,
                           status=meta.get("status", ""), project_id=project_id, content_sha256=content),
        counts=OrderedDict(epic=counts["Epic"], story=counts["Story"], subtask=counts["Sub-task"], total=len(tickets)),
        findings=findings, tickets=tickets)

    if "--plan" in argv:
        site, key, mpath = arg(argv, "--site"), arg(argv, "--project-key"), arg(argv, "--mapping")
        if not (site and key and mpath and pathlib.Path(mpath).is_file()):
            print("--plan butuh --site, --project-key, dan --mapping <file.json>")
            return 1
        mapping = json.loads(pathlib.Path(mpath).read_text(encoding="utf-8"))
        scope = set(arg(argv, "--refs", "").split(",")) - {""} or {t["ref"] for t in tickets}
        existing, conflict = pairs(arg(argv, "--existing", "")), set(arg(argv, "--conflict", "").split(",")) - {""}
        blocked = set(arg(argv, "--blocked", "").split(",")) - {""}
        err_refs = {f["ref"] for f in findings if f["level"] == "ERROR"}
        planned = []
        for t in tickets:
            if t["ref"] not in scope:
                act = "SKIP"
            elif t["ref"] in err_refs:
                act = "BLOCKED"
            elif t["ref"] in existing:
                act = "EXISTS"
            elif t["ref"] in conflict:
                act = "CONFLICT"
            elif t["ref"] in blocked:
                act = "BLOCKED"
            else:
                act = "CREATE"
            planned.append(OrderedDict(ref=t["ref"], action=act, jira_key=existing.get(t["ref"])))
        # a child cannot be created when its parent is neither created nor existing
        state = {p["ref"]: p["action"] for p in planned}
        by_ref = {t["ref"]: t for t in tickets}
        for p in planned:
            par = by_ref[p["ref"]]["parent_ref"]
            if p["action"] == "CREATE" and par and state.get(par) not in ("CREATE", "EXISTS"):
                p["action"] = "BLOCKED"
                p["reason"] = f"parent {par} tidak dibuat/ada"
                state[p["ref"]] = "BLOCKED"
        ops = sorted(o for o in arg(argv, "--ops", "").split(",") if o)
        plan = OrderedDict(content_sha256=content, source_version=version, site=site.rstrip("/"), project_key=key,
                           mapping_sha256=sha(mapping), tickets=[[p["ref"], p["action"], p["jira_key"]] for p in planned],
                           operations=ops)
        result["plan"] = OrderedDict(plan_hash=sha(plan)[:16], mapping_sha256=plan["mapping_sha256"],
                                     summary=dict(Counter(p["action"] for p in planned)), tickets=planned,
                                     operations=ops)

    out = arg(argv, "--out")
    text = json.dumps(result, ensure_ascii=False, indent=2)
    if out:
        pathlib.Path(out).write_text(text + "\n", encoding="utf-8")
    for f in findings:
        print(f"{f['level']:<8}{f['code']} {f['ref'] or '-'}: {f['message']}")
    c = result["counts"]
    print(f"Sumber: {src.name} {version} · Project ID {project_id} · Epic {c['epic']} · Story {c['story']} · "
          f"Subtask {c['subtask']} · checksum {content[:12]}")
    if "plan" in result:
        print(f"Plan hash: {result['plan']['plan_hash']} · rencana {result['plan']['summary']}")
    if out:
        print(f"JSON: {out}")
    elif "--quiet" not in argv:
        pass
    return 2 if any(f["level"] == "ERROR" for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
