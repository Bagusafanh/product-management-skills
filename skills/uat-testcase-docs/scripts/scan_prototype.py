#!/usr/bin/env python3
"""Scan prototype source code for test-relevant facts and negative-scenario hints.

Usage:
    python3 scan_prototype.py <prototype-folder> > _uat-scan.md

Reports (with file:line):
  1. Flows & scenarios from project.config.json (prototype-starter standard)
  2. Form fields and their validation attributes  -> VAL
  3. Buttons / actions (label, disabled)          -> DUP / AUTH
  4. User-facing messages (error, empty, limit, ...) mapped to negative categories
  5. State branches (error / empty / loading / limit / ...)
  6. Device APIs (camera, location, notification) -> PERM
The output is a candidate list for the flow analysis, not the final test cases.
Read-only: never modifies the prototype.
"""
import html
import json
import os
import re
import sys
from collections import OrderedDict, defaultdict

EXTS = {".html", ".htm", ".js", ".mjs", ".jsx", ".ts", ".tsx", ".vue", ".svelte"}
SKIP_DIRS = {"node_modules", "dist", "build", ".git", ".next", ".svelte-kit", "coverage", "tooling", "tests",
             "__pycache__", "vendor"}
MAX_FILE = 1_500_000

TAG_RE = re.compile(r"<(input|textarea|select)\b([^>]*)>", re.I | re.S)
BTN_RE = re.compile(r"<button\b([^>]*)>(.*?)</button>", re.I | re.S)
ATTR_RE = re.compile(r'([:@\w-]+)\s*=\s*(?:"([^"]*)"|\'([^\']*)\'|\{([^}]*)\})|\s([:@\w-]+)(?=[\s/>]|$)')
STR_RE = re.compile(r"""(?:'([^'\n]{3,160})'|"([^"\n]{3,160})"|`([^`\n]{3,160})`|>([^<>{}\n]{3,160})<)""")
STATE_RE = re.compile(
    r"""(?:state|status|scenario|mode|view|step|screen)\s*(?:===?|!==?)\s*['"]([\w-]+)['"]|case\s+['"]([\w-]+)['"]\s*:""",
    re.I)
DEVICE_RE = re.compile(r"getUserMedia|navigator\.geolocation|Notification\.requestPermission|"
                       r"accept=\"image|capture=|navigator\.contacts|PublicKeyCredential", re.I)

MSG_CATS = [
    ("BR", r"habis|kuota|limit|batas|maksimal|maksimum|minimal|minimum|kedaluwarsa|expired|belum memenuhi|tidak memenuhi|syarat|eligible"),
    ("PAY", r"poin|saldo|bayar|pembayaran|voucher|refund|cashback|total|ongkir|rp\s?\d"),
    ("AUTH", r"login|masuk dulu|sesi|session|akses|tidak berhak|izin akses|otorisasi|unauthori"),
    ("STATE", r"status|dibatalkan|ditolak|tidak tersedia|nonaktif|sudah (?:diambil|dipakai|digunakan|diklaim)|berubah"),
    ("NET", r"gagal|error|coba lagi|koneksi|jaringan|offline|timeout|terjadi kesalahan|tidak dapat memuat|try again|failed"),
    ("DATA", r"kosong|belum ada|tidak ditemukan|no data|empty|tidak ada (?:data|hasil|riwayat)"),
    ("VAL", r"\bwajib\b|harus diisi|tidak valid|\bformat\b|\binvalid\b|\brequired\b|\bkarakter\b|\bsalah\b"),
    ("DUP", r"sudah pernah|duplikat|sedang diproses|processing|tunggu"),
]
NEG_SCEN = (r"error|fail|gagal|limit|quota|kuota|expired|kedaluwarsa|insufficient|tidak cukup|denied|ditolak|blocked|"
            r"timeout|offline|invalid|changed|diubah|revoked|session|sesi|logout|out.of.stock|habis|cancel|batal|reject")
STATE_WORDS = re.compile(r"error|fail|empty|loading|limit|expired|insufficient|blocked|denied|timeout|offline|"
                         r"disabled|cancel|reject|pending|success|returning|new|recovery|changed|revoked|session|"
                         r"quota|habis|stock", re.I)


def iter_files(root):
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in SKIP_DIRS and not d.startswith(".")]
        for fn in sorted(fns):
            p = os.path.join(dp, fn)
            if os.path.splitext(fn)[1].lower() in EXTS and os.path.getsize(p) <= MAX_FILE:
                yield p


def line_of(text, idx):
    return text.count("\n", 0, idx) + 1


def attrs_of(s):
    out = OrderedDict()
    for m in ATTR_RE.finditer(s):
        if m.group(5):
            out[m.group(5).lower()] = True
        else:
            out[m.group(1).lower()] = next(g for g in (m.group(2), m.group(3), m.group(4), "") if g is not None)
    return out


def clean_text(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"\$\{[^}]*\}|\{[^}]*\}", "…", s)
    return html.unescape(re.sub(r"\s+", " ", s)).strip()


def looks_like_copy(s):
    if re.search(r"[;{}=()]|=>|\bfunction\b|\.(js|css|png|svg)\b|^https?:|^[#.]?[\w-]+$", s):
        return False
    return bool(re.search(r"[A-Za-z]{3,}\s+[A-Za-z]{2,}", s))


def scan_config(root, out):
    found = False
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in {"node_modules", ".git", "dist"}]
        if "project.config.json" in fns:
            p = os.path.join(dp, "project.config.json")
            try:
                cfg = json.load(open(p, encoding="utf-8"))
            except (OSError, ValueError) as e:
                out.append(f"- {os.path.relpath(p, root)}: gagal dibaca ({e})")
                continue
            found = True
            out.append(f"Sumber: `{os.path.relpath(p, root)}`\n")
            out.append("| Flow | Skenario | Deskripsi | Kandidat |")
            out.append("|---|---|---|---|")
            for fl in cfg.get("flows", []):
                for sc in fl.get("scenarios", []):
                    sid = sc.get("id", "")
                    hint = "Negative (N)" if re.search(NEG_SCEN, sid + " " + sc.get("name", ""), re.I) \
                        else "Positive (A) / DATA" if re.search(r"empty|returning|loading", sid, re.I) else "Positive (P1/A)"
                    out.append(f"| {fl.get('id')} · {fl.get('name', '')} | {sid} · {sc.get('name', '')} | "
                               f"{sc.get('description', '')} | {hint} |")
    if not found:
        out.append("Tidak ada `project.config.json`. Turunkan flow dari PRD §7 dan HANDBACK.")


def main(argv):
    if len(argv) < 2 or not os.path.isdir(argv[1]):
        print(__doc__)
        return 1
    root = argv[1]
    fields, buttons, msgs, states, device = [], [], defaultdict(list), defaultdict(set), []
    seen_msg = set()
    for p in iter_files(root):
        rel = os.path.relpath(p, root)
        try:
            text = open(p, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        for m in TAG_RE.finditer(text):
            a = attrs_of(m.group(2))
            if a.get("type") in ("hidden", "submit", "button"):
                continue
            name = a.get("name") or a.get("id") or a.get("v-model") or a.get("aria-label") or a.get("placeholder") or "?"
            rules = [k if v is True else f"{k}={v}" for k, v in a.items()
                     if k in ("required", "maxlength", "minlength", "min", "max", "pattern", "accept", "step", "inputmode")]
            fields.append((rel, line_of(text, m.start()), m.group(1).lower(), a.get("type", ""), name,
                           a.get("placeholder", ""), ", ".join(rules)))
        for m in BTN_RE.finditer(text):
            a = attrs_of(m.group(1))
            label = clean_text(m.group(2))[:60] or a.get("aria-label", "?")
            buttons.append((rel, line_of(text, m.start()), label, a.get("type", ""),
                            "disabled" if "disabled" in a or ":disabled" in a else ""))
        for m in STR_RE.finditer(text):
            s = clean_text(next(g for g in m.groups() if g))
            if len(s) < 6 or not looks_like_copy(s) or s.lower() in seen_msg:
                continue
            for cat, rx in MSG_CATS:
                if re.search(rx, s, re.I):
                    msgs[cat].append((rel, line_of(text, m.start()), s))
                    seen_msg.add(s.lower())
                    break
        for m in STATE_RE.finditer(text):
            v = m.group(1) or m.group(2)
            if v and STATE_WORDS.search(v):
                states[v].add(f"{rel}:{line_of(text, m.start())}")
        for m in DEVICE_RE.finditer(text):
            device.append((rel, line_of(text, m.start()), m.group(0)))

    out = ["# Scan Prototype — kandidat skenario", "",
           f"Folder: `{root}` · Hasil ini kandidat untuk Flow Analysis, bukan test case final.", "",
           "## 1. Flow & skenario prototype", ""]
    scan_config(root, out)
    out += ["", "## 2. Field & validasi → VAL", ""]
    if fields:
        out += ["| File:baris | Tag | Type | Name/ID | Placeholder | Aturan | Negative yang disarankan |",
                "|---|---|---|---|---|---|---|"]
        for rel, ln, tag, typ, name, ph, rules in fields:
            sug = []
            if "required" in rules:
                sug.append("kosongkan")
            if "maxlength" in rules or "minlength" in rules:
                sug.append("panjang di luar batas")
            if typ in ("email", "tel", "number", "date") or "pattern" in rules:
                sug.append("format salah")
            if typ == "number" or "min=" in rules or "max=" in rules:
                sug.append("nilai di luar rentang")
            if typ == "file" or "accept" in rules:
                sug.append("tipe/ukuran file salah")
            if typ in ("", "text", "search") or tag == "textarea":
                sug.append("karakter khusus/emoji/spasi")
            out.append(f"| {rel}:{ln} | {tag} | {typ} | {name} | {ph} | {rules or '—'} | {', '.join(sug) or '—'} |")
        out.append("")
        out.append("*Field tanpa `required`/batas di prototype belum tentu bebas validasi; cek PRD dan tandai Gap Perilaku bila tidak disebut.*")
    else:
        out.append("Tidak ada field input ditemukan.")
    out += ["", "## 3. Tombol / aksi → DUP (aksi yang mengubah data), AUTH (aksi yang butuh login)", ""]
    if buttons:
        out += ["| File:baris | Label | Type | Kondisi |", "|---|---|---|---|"]
        for rel, ln, label, typ, dis in buttons:
            out.append(f"| {rel}:{ln} | {label} | {typ or '—'} | {dis or '—'} |")
    else:
        out.append("Tidak ada `<button>` ditemukan (cek elemen `onClick`/`role=button` secara manual).")
    out += ["", "## 4. Pesan untuk user per kategori Negative", ""]
    if msgs:
        for cat, _ in MSG_CATS:
            if msgs.get(cat):
                out.append(f"**{cat}**")
                for rel, ln, s in msgs[cat][:40]:
                    out.append(f"- {rel}:{ln} — \"{s}\"")
                out.append("")
    else:
        out.append("Tidak ada pesan error/empty/limit yang terdeteksi → kemungkinan state gagal belum dibangun; catat di Gap Perilaku.")
    out += ["", "## 5. State bercabang", ""]
    if states:
        out += ["| State | Lokasi |", "|---|---|"]
        for v in sorted(states):
            out.append(f"| {v} | {', '.join(sorted(states[v])[:6])} |")
    else:
        out.append("Tidak ada percabangan state yang terdeteksi.")
    out += ["", "## 6. API perangkat → PERM", ""]
    out += [f"- {rel}:{ln} — `{api}`" for rel, ln, api in device] or ["Tidak ada (kategori PERM kemungkinan *Tidak*)."]
    out += ["", "## 7. Checklist kategori yang kemungkinan berlaku", ""]
    hints = {
        "VAL": bool(fields), "BR": bool(msgs.get("BR")), "STATE": bool(msgs.get("STATE")) or any(
            re.search(r"cancel|reject|pending|expired", s, re.I) for s in states),
        "AUTH": bool(msgs.get("AUTH")), "DUP": any(t == "submit" for _, _, _, t, _ in buttons) or bool(buttons),
        "NET": bool(msgs.get("NET")) or any(re.search(r"error|fail|timeout|offline", s, re.I) for s in states),
        "NAV": True, "DATA": bool(msgs.get("DATA")) or any(re.search(r"empty", s, re.I) for s in states),
        "PAY": bool(msgs.get("PAY")), "PERM": bool(device), "EXT": False,
    }
    for k, v in hints.items():
        out.append(f"- {k}: {'indikasi ada di prototype' if v else 'tidak terdeteksi di prototype — tentukan dari PRD'}")
    out.append("\n*EXT ditentukan dari PRD §7.2/§14 (vendor/sistem lain); NAV hampir selalu berlaku untuk flow multi-langkah.*")
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
