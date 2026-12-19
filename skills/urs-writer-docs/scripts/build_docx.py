#!/usr/bin/env python3
"""Convert a URS Markdown file into a .docx next to it.

Usage: python3 build_docx.py path/to/URS.md [--reference path/to/reference.docx]

Uses python-docx (bordered, shaded tables; simple Markdown parser for headings,
paragraphs, bullets, tables, bold). Falls back to pandoc if python-docx is missing.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys


def with_pandoc(src, out, reference):
    cmd = ["pandoc", src, "-f", "markdown", "-o", out]
    if reference and os.path.exists(reference):
        cmd += ["--reference-doc", reference]
    subprocess.run(cmd, check=True)


def add_runs(par, text):
    # **bold** support; strip remaining inline markdown
    for i, part in enumerate(re.split(r"\*\*(.+?)\*\*", text)):
        if not part:
            continue
        part = re.sub(r"`([^`]*)`", r"\1", part)
        part = re.sub(r"\*([^*]+)\*", r"\1", part)
        run = par.add_run(part)
        run.bold = i % 2 == 1


def with_python_docx(src, out):
    from docx import Document
    from docx.shared import Pt

    doc = Document()
    doc.styles["Normal"].font.name = "Calibri"
    doc.styles["Normal"].font.size = Pt(11)

    with open(src, encoding="utf-8") as f:
        text = f.read()

    # YAML front matter title
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if m:
        t = re.search(r'title:\s*"?(.*?)"?\s*$', m.group(1), re.M)
        if t:
            doc.add_heading(t.group(1), level=0)
        text = text[m.end():]

    lines = text.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                    rows.append(cells)
                i += 1
            if rows:
                ncol = max(len(r) for r in rows)
                table = doc.add_table(rows=len(rows), cols=ncol)
                table.style = "Table Grid"
                for r, row in enumerate(rows):
                    for c in range(ncol):
                        cell = table.cell(r, c)
                        cell.text = ""
                        add_runs(cell.paragraphs[0], row[c] if c < len(row) else "")
                        if r == 0:
                            for run in cell.paragraphs[0].runs:
                                run.bold = True
                # column widths proportional to content length (6.3in usable)
                from docx.shared import Inches
                from docx.oxml import OxmlElement
                from docx.oxml.ns import qn
                # min width fits the longest word; remaining space shared by average text length
                mins, avgs = [], []
                for c in range(ncol):
                    cells = [r[c] if c < len(r) else "" for r in rows]
                    lw = max((len(w) for x in cells for w in x.split()), default=4)
                    mins.append(min(1.6, lw * 0.085 + 0.2))
                    avgs.append(max(1.0, sum(len(x) for x in cells) / len(cells)))
                spare = max(0.0, 6.3 - sum(mins))
                widths = [mins[c] + spare * avgs[c] / sum(avgs) for c in range(ncol)]
                table.autofit = False
                for c in range(ncol):
                    for r in range(len(rows)):
                        table.cell(r, c).width = Inches(widths[c])
                grid = table._tbl.tblGrid.findall(qn("w:gridCol"))
                for c, gc in enumerate(grid):
                    gc.set(qn("w:w"), str(int(1440 * widths[c])))
                for c in range(ncol):  # header shading
                    tcPr = table.cell(0, c)._tc.get_or_add_tcPr()
                    shd = OxmlElement("w:shd")
                    shd.set(qn("w:val"), "clear"); shd.set(qn("w:fill"), "D9E2F3")
                    tcPr.append(shd)
                doc.add_paragraph()
            continue
        h = re.match(r"^(#{1,6})\s+(.*)", line)
        if h:
            doc.add_heading(h.group(2), level=min(len(h.group(1)), 4))
        elif re.match(r"^\s*[-*]\s+", line):
            add_runs(doc.add_paragraph(style="List Bullet"), re.sub(r"^\s*[-*]\s+", "", line))
        elif re.match(r"^\s*\d+\.\s+", line):
            add_runs(doc.add_paragraph(style="List Number"), re.sub(r"^\s*\d+\.\s+", "", line))
        elif line.startswith(">"):
            p = doc.add_paragraph()
            add_runs(p, line.lstrip("> ").strip())
            for run in p.runs:
                run.italic = True
        else:
            add_runs(doc.add_paragraph(), line.strip())
        i += 1
    doc.save(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--reference", default=None)
    args = ap.parse_args()
    out = os.path.splitext(args.src)[0] + ".docx"
    # python-docx first: bordered, shaded tables; pandoc as fallback
    try:
        with_python_docx(args.src, out)
    except ImportError:
        if shutil.which("pandoc"):
            with_pandoc(args.src, out, args.reference)
        else:
            sys.exit("python-docx dan pandoc tidak tersedia. Jalankan: pip install python-docx")
    print(out)


if __name__ == "__main__":
    main()
