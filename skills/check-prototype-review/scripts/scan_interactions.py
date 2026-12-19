#!/usr/bin/env python3
"""List candidate interactive elements in a prototype codebase (heuristic).

Usage: python3 scan_interactions.py <prototype-folder> [--json]

Scans .html/.htm/.js/.jsx/.ts/.tsx/.vue/.svelte files (skips node_modules, dist,
build, .git) and prints a Markdown table of candidates: file:line, kind, label
snippet, and spec attributes (data-scr / data-pr / data-br / data-elm / data-df /
data-spec / id). Output is a starting point; confirm every row by reading code.
"""
import json
import os
import re
import sys

EXTS = {".html", ".htm", ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte"}
SKIP_DIRS = {"node_modules", "dist", "build", ".git", ".next", ".svelte-kit", "coverage", "out"}

PATTERNS = [
    ("button", re.compile(r"<button\b", re.I)),
    ("role=button", re.compile(r"role\s*=\s*[\"']button[\"']", re.I)),
    ("link", re.compile(r"<a\b[^>]*\bhref\s*=", re.I)),
    ("input", re.compile(r"<(input|select|textarea)\b", re.I)),
    ("form", re.compile(r"<form\b|onSubmit\s*=|@submit|on:submit", re.I)),
    ("click-handler", re.compile(r"onClick\s*=|@click\b|on:click\b|addEventListener\(\s*[\"']click", re.I)),
    ("change-handler", re.compile(r"onChange\s*=|@change\b|on:change\b|addEventListener\(\s*[\"']change", re.I)),
    ("navigate", re.compile(r"\b(navigate|router\.push|showScreen|goTo|setScreen)\s*\(", re.I)),
    ("gesture", re.compile(r"\b(touchstart|pointerdown|onSwipe|swipe|longpress)\b", re.I)),
]
SPEC_ATTR = re.compile(r"\b(data-(?:scr|pr|br|elm|df|spec|screen)|id)\s*=\s*[\"']([^\"']+)[\"']", re.I)
TEXT_AFTER_TAG = re.compile(r">\s*([^<>{}\n]{1,80})<")
ARIA = re.compile(r"(aria-label|title|placeholder|value)\s*=\s*[\"']([^\"']{1,80})[\"']", re.I)


def label_of(line, next_line):
    for src in (line, line + " " + next_line):
        m = ARIA.search(src)
        if m:
            return m.group(2).strip()
        m = TEXT_AFTER_TAG.search(src)
        if m and m.group(1).strip():
            return m.group(1).strip()
    # JSX/Vue style: text on the next line
    t = next_line.strip()
    if t and not t.startswith(("<", "{", "}", ")", "//", "/*")) and len(t) <= 80:
        return re.sub(r"<[^>]*>", "", t).strip()
    return ""


def scan(root):
    rows = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in sorted(filenames):
            if os.path.splitext(fn)[1].lower() not in EXTS:
                continue
            path = os.path.join(dirpath, fn)
            try:
                with open(path, encoding="utf-8", errors="ignore") as f:
                    lines = f.read().split("\n")
            except OSError:
                continue
            for i, line in enumerate(lines):
                kinds = [k for k, p in PATTERNS if p.search(line)]
                if not kinds:
                    continue
                nxt = lines[i + 1] if i + 1 < len(lines) else ""
                attrs = ", ".join(f"{a}={v}" for a, v in SPEC_ATTR.findall(line))
                rows.append({
                    "file": os.path.relpath(path, root),
                    "line": i + 1,
                    "kind": "/".join(kinds),
                    "label": label_of(line, nxt).replace("|", "\\|"),
                    "attrs": attrs.replace("|", "\\|"),
                })
    return rows


def main():
    if len(sys.argv) < 2 or not os.path.isdir(sys.argv[1]):
        sys.exit("Usage: python3 scan_interactions.py <prototype-folder> [--json]")
    rows = scan(sys.argv[1])
    if "--json" in sys.argv:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return
    print(f"# Candidate interactions ({len(rows)})\n")
    print("> Hasil heuristik. Konfirmasi setiap baris dengan membaca kode.\n")
    print("| # | File:Line | Kind | Label | Spec attrs |")
    print("|---|---|---|---|---|")
    for n, r in enumerate(rows, 1):
        print(f"| {n} | {r['file']}:{r['line']} | {r['kind']} | {r['label']} | {r['attrs']} |")


if __name__ == "__main__":
    main()
