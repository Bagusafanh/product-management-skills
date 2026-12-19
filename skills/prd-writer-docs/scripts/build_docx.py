#!/usr/bin/env python3
"""Convert a PRD/URS Markdown file into a .docx next to it.

Usage: python3 build_docx.py path/to/DOC.md

- python-docx builds the document (bordered, shaded tables; headings,
  paragraphs, bullets, numbered lists, bold, block quotes).
- ```mermaid blocks are rendered to PNG with mermaid-cli (`mmdc`) and embedded.
  PNGs are saved in <md folder>/_working/diagrams/. If mmdc is missing or fails,
  the diagram source is written as monospace text with a note.
- Falls back to pandoc when python-docx is not installed (no diagram rendering).
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

USABLE_WIDTH_IN = 6.3
MAX_IMG_W_IN = 6.0
MAX_IMG_H_IN = 7.0


def with_pandoc(src, out):
    subprocess.run(["pandoc", src, "-f", "markdown", "-o", out], check=True)


# Word-native checkbox glyphs (Wingdings): empty, checked, crossed
WINGDINGS_BOX = {"\u2610": "F0A8", "\u2611": "F0FE", "\u2612": "F0FD"}


def add_checkbox(par, ch, bold=False):
    from docx.oxml.ns import qn
    run = par.add_run()
    run.bold = bold
    sym = run._element.makeelement(qn("w:sym"), {qn("w:font"): "Wingdings", qn("w:char"): WINGDINGS_BOX[ch]})
    run._element.append(sym)
    return run



def add_runs(par, text):
    for i, part in enumerate(re.split(r"\*\*(.+?)\*\*", text)):
        if not part:
            continue
        part = re.sub(r"`([^`]*)`", r"\1", part)
        part = re.sub(r"\*([^*]+)\*", r"\1", part)
        # checkbox symbols get a symbol font + text-presentation selector (no emoji rendering)
        for piece in re.split(r"([\u2610\u2611\u2612])", part):
            if not piece:
                continue
            if piece in WINGDINGS_BOX:
                add_checkbox(par, piece, bold=i % 2 == 1)
                continue
            run = par.add_run(piece)
            run.bold = i % 2 == 1


def render_mermaid(code, png_path):
    """Return (ok, message)."""
    mmdc = shutil.which("mmdc")
    if not mmdc:
        return False, "mermaid-cli (mmdc) tidak ditemukan. Install: npm install -g @mermaid-js/mermaid-cli"
    with tempfile.TemporaryDirectory() as tmp:
        mmd = os.path.join(tmp, "d.mmd")
        cfg = os.path.join(tmp, "p.json")
        with open(mmd, "w", encoding="utf-8") as f:
            f.write(code)
        with open(cfg, "w") as f:
            json.dump({"args": ["--no-sandbox"]}, f)
        r = subprocess.run(
            [mmdc, "-p", cfg, "-i", mmd, "-o", png_path, "-b", "white", "-w", "1000", "-s", "2"],
            capture_output=True, text=True,
        )
        if r.returncode != 0 or not os.path.exists(png_path):
            return False, "Render Mermaid gagal: " + (r.stderr or r.stdout).strip()[-300:]
    return True, ""


def image_size_in(png_path):
    """Return (width_in, warning). Warn when the diagram is too tall to stay readable."""
    try:
        from PIL import Image
        with Image.open(png_path) as im:
            w, h = im.size
    except Exception:
        return MAX_IMG_W_IN, None
    width = MAX_IMG_W_IN
    if h * width / w > MAX_IMG_H_IN:
        width = MAX_IMG_H_IN * w / h
    warn = None
    # mmdc renders at scale 2, so CSS px = w / 2; Mermaid text is ~16 CSS px.
    text_scale = (width * 96) / (w / 2)
    if text_scale < 0.55:
        warn = (f"{os.path.basename(png_path)}: teks diagram akan sangat kecil di Word "
                f"(skala {text_scale:.2f}) — pecah diagram menjadi beberapa bagian.")
    return width, warn


def add_code(doc, lines):
    from docx.shared import Pt
    for ln in lines:
        p = doc.add_paragraph()
        run = p.add_run(ln if ln else " ")
        run.font.name = "Consolas"
        run.font.size = Pt(9)
        p.paragraph_format.space_after = Pt(0)


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO_PATH = os.path.join(SCRIPT_DIR, "..", "assets", "logo.png")


def parse_frontmatter(block):
    meta = {}
    for ln in block.splitlines():
        m = re.match(r'^\s*([A-Za-z_][\w-]*)\s*:\s*"?(.*?)"?\s*$', ln)
        if m:
            meta[m.group(1)] = m.group(2)
    return meta


def _cell_text(cell, text, bold=False, size=None, italic=False, align=None):
    from docx.shared import Pt
    p = cell.paragraphs[0]
    run = p.add_run(text)
    run.bold, run.italic = bold, italic
    if size:
        run.font.size = Pt(size)
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_after = Pt(0)
    return p


def add_form_header(doc, meta):
    """Optional form header, used when the PRD frontmatter has form_no (logo | CATATAN / Judul | No Dokumen, Tanggal Efektif, Tanggal Review)."""
    from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
    from docx.shared import Inches, Pt

    section = doc.sections[0]
    section.header_distance = Inches(0.3)
    section.top_margin = Inches(1.55)
    header = section.header
    header.is_linked_to_previous = False
    widths = [Inches(1.35), Inches(3.45), Inches(1.5)]
    table = header.add_table(rows=3, cols=3, width=sum(widths, Inches(0)))
    table.style = "Table Grid"
    table.autofit = False
    for r in range(3):
        for c in range(3):
            table.cell(r, c).width = widths[c]
    for c, gc in enumerate(table._tbl.tblGrid.findall(qn("w:gridCol"))):
        gc.set(qn("w:w"), str(int(widths[c] / 635)))  # EMU -> twips

    logo = table.cell(0, 0).merge(table.cell(2, 0))
    logo.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    lp = logo.paragraphs[0]
    lp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if os.path.exists(LOGO_PATH):
        lp.add_run().add_picture(LOGO_PATH, width=Inches(1.05))
    else:
        lp.add_run(" ")

    _cell_text(table.cell(0, 1), "CATATAN", bold=True, size=11, align=WD_ALIGN_PARAGRAPH.CENTER)
    judul = table.cell(1, 1).merge(table.cell(2, 1))
    _cell_text(judul, "Judul:", italic=True, size=8)
    tp = judul.add_paragraph()
    tp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tr = tp.add_run(meta.get("form_title", ""))
    tr.bold = True
    tr.font.size = Pt(13)

    for r, (label, key) in enumerate([("No Dokumen:", "form_no"), ("Tanggal Efektif:", "form_effective"),
                                      ("Tanggal Review:", "form_review")]):
        cell = table.cell(r, 2)
        _cell_text(cell, label, size=8)
        vp = cell.add_paragraph()
        vr = vp.add_run(meta.get(key, ""))
        vr.font.size = Pt(8)
        vp.paragraph_format.space_after = Pt(0)
    header.paragraphs[0].text = ""


def add_signature(doc, rows):
    """Signature block: header row (equal adjacent labels merged), tall signature row, names, roles."""
    from docx.enum.table import WD_ROW_HEIGHT_RULE
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.shared import Inches, Pt

    ncol = max(len(r) for r in rows)
    rows = [r + [""] * (ncol - len(r)) for r in rows]
    table = doc.add_table(rows=len(rows), cols=ncol)
    table.style = "Table Grid"
    for r, row in enumerate(rows):
        for c in range(ncol):
            cell = table.cell(r, c)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = p.add_run(row[c].strip())
            run.bold = r == 0
            run.font.size = Pt(10)
    # merge equal adjacent header labels
    c = 0
    while c < ncol:
        end = c
        while end + 1 < ncol and rows[0][end + 1].strip() == rows[0][c].strip() and rows[0][c].strip():
            end += 1
        if end > c:
            merged = table.cell(0, c).merge(table.cell(0, end))
            for p in merged.paragraphs[1:]:
                p._element.getparent().remove(p._element)
        c = end + 1
    if len(rows) > 1:
        table.rows[1].height = Inches(1.0)
        table.rows[1].height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
    doc.add_paragraph()


def add_table(doc, rows, header=True):
    from docx.shared import Inches
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn

    ncol = max(len(r) for r in rows)
    table = doc.add_table(rows=len(rows), cols=ncol)
    table.style = "Table Grid"
    for r, row in enumerate(rows):
        for c in range(ncol):
            cell = table.cell(r, c)
            cell.text = ""
            add_runs(cell.paragraphs[0], row[c] if c < len(row) else "")
            if r == 0 and header:
                for run in cell.paragraphs[0].runs:
                    run.bold = True
    # min width fits the longest word; remaining space shared by average text length
    mins, avgs = [], []
    for c in range(ncol):
        cells = [r[c] if c < len(r) else "" for r in rows]
        lw = max((len(w) for x in cells for w in x.split()), default=4)
        mins.append(min(1.6, lw * 0.085 + 0.2))
        avgs.append(max(1.0, sum(len(x) for x in cells) / len(cells)))
    spare = max(0.0, USABLE_WIDTH_IN - sum(mins))
    widths = [mins[c] + spare * avgs[c] / sum(avgs) for c in range(ncol)]
    table.autofit = False
    for c in range(ncol):
        for r in range(len(rows)):
            table.cell(r, c).width = Inches(widths[c])
    for c, gc in enumerate(table._tbl.tblGrid.findall(qn("w:gridCol"))):
        gc.set(qn("w:w"), str(int(1440 * widths[c])))
    for c in range(ncol if header else 0):
        tcPr = table.cell(0, c)._tc.get_or_add_tcPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:fill"), "D9E2F3")
        tcPr.append(shd)
    doc.add_paragraph()


def with_python_docx(src, out):
    from docx import Document
    from docx.shared import Pt, Inches

    doc = Document()
    doc.styles["Normal"].font.name = "Calibri"
    doc.styles["Normal"].font.size = Pt(11)

    with open(src, encoding="utf-8") as f:
        text = f.read()

    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if m:
        meta = parse_frontmatter(m.group(1))
        if meta.get("form_no"):
            add_form_header(doc, meta)
        elif meta.get("title"):
            doc.add_heading(meta["title"], level=0)
        text = text[m.end():]
    pending = None  # table marker from <!-- docx:... -->

    diagram_dir = os.path.join(os.path.dirname(os.path.abspath(src)), "_working", "diagrams")
    stem = os.path.splitext(os.path.basename(src))[0]
    n_diag = 0
    warnings = []

    lines = text.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            i += 1
            continue
        if line.strip().startswith("<!--"):
            mk = re.match(r"^<!--\s*docx:([\w-]+)\s*-->", line.strip())
            if mk:
                pending = mk.group(1)
            while i < len(lines) and "-->" not in lines[i]:
                i += 1
            i += 1
            continue
        fence = re.match(r"^(`{3,})\s*(\w*)", line)
        if fence:
            ticks, lang = fence.group(1), fence.group(2).lower()
            body = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith(ticks):
                body.append(lines[i].rstrip("\n"))
                i += 1
            i += 1  # closing fence
            if lang == "mermaid":
                n_diag += 1
                os.makedirs(diagram_dir, exist_ok=True)
                png = os.path.join(diagram_dir, f"{stem}-diagram-{n_diag}.png")
                ok, msg = render_mermaid("\n".join(body), png)
                if ok:
                    width, warn = image_size_in(png)
                    if warn:
                        warnings.append(warn)
                    doc.add_picture(png, width=Inches(width))
                    doc.add_paragraph()
                else:
                    warnings.append(f"Diagram {n_diag}: {msg}")
                    p = doc.add_paragraph()
                    r = p.add_run(f"[Diagram {n_diag} belum dirender: {msg}]")
                    r.italic = True
                    add_code(doc, body)
            else:
                add_code(doc, body)
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not (any(cells) and all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c)):
                    rows.append(cells)
                i += 1
            if rows:
                if pending == "signature":
                    add_signature(doc, rows)
                else:
                    add_table(doc, rows, header=(pending != "no-header"))
            pending = None
            continue
        h = re.match(r"^(#{1,6})\s+(.*)", line)
        if h:
            doc.add_heading(h.group(2), level=min(len(h.group(1)), 4))
        elif re.match(r"^\s*[-*]\s+", line):
            add_runs(doc.add_paragraph(style="List Bullet"), re.sub(r"^\s*[-*]\s+", "", line))
        elif re.match(r"^\s*\d+\.\s+", line):
            # keep the number as written so every list starts where the document says
            num = re.match(r"^\s*(\d+\.)\s+", line).group(1)
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.3)
            p.paragraph_format.first_line_indent = Inches(-0.3)
            add_runs(p, num + "\t" + re.sub(r"^\s*\d+\.\s+", "", line))
            p.paragraph_format.tab_stops.add_tab_stop(Inches(0.3))
        elif line.startswith(">"):
            p = doc.add_paragraph()
            add_runs(p, line.lstrip("> ").strip())
            for run in p.runs:
                run.italic = True
        else:
            p = doc.add_paragraph()
            add_runs(p, line.strip())
            # a bold label line ("**Objective Summary:**") stays on the page of its content
            if re.fullmatch(r"\*\*[^*]+\*\*:?", line.strip()):
                p.paragraph_format.keep_with_next = True
        i += 1
    doc.save(out)
    return n_diag, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    args = ap.parse_args()
    out = os.path.splitext(args.src)[0] + ".docx"
    try:
        n_diag, warnings = with_python_docx(args.src, out)
    except ImportError:
        if shutil.which("pandoc"):
            with_pandoc(args.src, out)
            print(out)
            print("WARNING: python-docx tidak ada; dibuat dengan pandoc, diagram tidak dirender.")
            return
        sys.exit("python-docx dan pandoc tidak tersedia. Jalankan: pip install python-docx")
    print(out)
    if n_diag:
        failed = sum(1 for w in warnings if w.startswith("Diagram "))
        print(f"Diagram: {n_diag - failed}/{n_diag} dirender")
    for w in warnings:
        print("WARNING:", w)


if __name__ == "__main__":
    main()
