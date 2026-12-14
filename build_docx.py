# -*- coding: utf-8 -*-
"""将课程汇报Markdown渲染为规范DOCX。用法：python build_docx.py [源.md] [输出.docx]"""
import os
import re
import sys
from docx import Document
from docx.shared import Pt, Mm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = sys.argv[1] if len(sys.argv) > 1 else "烧碱工艺课程汇报方案与PPT大纲.md"
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(SRC)[0] + ".docx"
BODY_EA, HEAD_EA = "宋体", "黑体"
ASCII_F, HEAD_ASCII = "Times New Roman", "Arial"
DARK = RGBColor(0x1F, 0x38, 0x64)
GRAY = RGBColor(0x59, 0x59, 0x59)


def _set_ea(obj_el, ea):
    rpr = obj_el.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.append(rf)
    rf.set(qn("w:eastAsia"), ea)


def style_font(st, ascii_f, ea, size, bold=False, color=None):
    st.font.name = ascii_f
    st.font.size = Pt(size)
    st.font.bold = bold
    if color is not None:
        st.font.color.rgb = color
    _set_ea(st.element, ea)


def run_font(run, ea=BODY_EA):
    run.font.name = ASCII_F
    _set_ea(run._element, ea)


def add_rich(p, text, ea=BODY_EA, size=None, bold=False, italic=False, color=None):
    text = text.replace("`", "")
    for part in re.split(r"(\*\*.+?\*\*)", text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            r = p.add_run(part[2:-2])
            r.font.bold = True
        else:
            r = p.add_run(part)
            r.font.bold = bold or None
        if size:
            r.font.size = Pt(size)
        if italic:
            r.font.italic = True
        if color is not None:
            r.font.color.rgb = color
        run_font(r, ea)
    return p


def is_row(line):
    return line.strip().startswith("|")


def split_row(line):
    s = line.strip().strip("|")
    return [c.strip() for c in s.split("|")]


def is_sep(cells):
    return bool(cells) and all(re.fullmatch(r":?-+:?", c) for c in cells if c != "") and any("-" in c for c in cells)


def shade(cell, fill):
    tcpr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), fill)
    tcpr.append(shd)


def add_table(doc, rows):
    header = rows[0]
    body = [r for r in rows[1:] if not is_sep(r)]
    t = doc.add_table(rows=len(body) + 1, cols=len(header))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for j, cell in enumerate(header):
        p = t.cell(0, j).paragraphs[0]
        add_rich(p, cell, size=10.5, bold=True)
        shade(t.cell(0, j), "EAF2EA")
    for i, row in enumerate(body, start=1):
        for j in range(len(header)):
            txt = row[j] if j < len(row) else ""
            add_rich(t.cell(i, j).paragraphs[0], txt, size=10.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def add_page_number(sec):
    p = sec.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run()
    b = OxmlElement("w:fldChar"); b.set(qn("w:fldCharType"), "begin")
    i = OxmlElement("w:instrText"); i.set(qn("xml:space"), "preserve"); i.text = "PAGE"
    e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), "end")
    r._r.append(b); r._r.append(i); r._r.append(e)
    r.font.size = Pt(9)
    run_font(r)


def main():
    with open(SRC, encoding="utf-8") as f:
        lines = f.read().splitlines()

    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    sec.top_margin = sec.bottom_margin = Mm(25.4)
    sec.left_margin = sec.right_margin = Mm(26)
    add_page_number(sec)

    style_font(doc.styles["Normal"], ASCII_F, BODY_EA, 12)
    doc.styles["Normal"].paragraph_format.line_spacing = 1.3
    doc.styles["Normal"].paragraph_format.space_after = Pt(4)
    style_font(doc.styles["Heading 1"], HEAD_ASCII, HEAD_EA, 16, bold=True, color=DARK)
    style_font(doc.styles["Heading 2"], HEAD_ASCII, HEAD_EA, 14, bold=True, color=DARK)
    style_font(doc.styles["Heading 3"], HEAD_ASCII, HEAD_EA, 12.5, bold=True)
    style_font(doc.styles["Heading 4"], HEAD_ASCII, HEAD_EA, 12, bold=True)
    for hs in ("Heading 1", "Heading 2", "Heading 3", "Heading 4"):
        doc.styles[hs].paragraph_format.space_before = Pt(10)
        doc.styles[hs].paragraph_format.space_after = Pt(6)
    doc.styles["Heading 1"].paragraph_format.page_break_before = True

    h1_seen = False
    sub_done = False
    i, n = 0, len(lines)
    while i < n:
        line = lines[i]
        s = line.strip()
        if not s or s == "---":
            i += 1
            continue
        if is_row(s):
            rows = []
            while i < n and is_row(lines[i].strip()):
                rows.append(split_row(lines[i]))
                i += 1
            add_table(doc, rows)
            continue
        if s.startswith("#### "):
            add_rich(doc.add_heading(level=4), s[5:], ea=HEAD_EA)
        elif s.startswith("### "):
            add_rich(doc.add_heading(level=3), s[4:], ea=HEAD_EA)
        elif s.startswith("## "):
            if not h1_seen or not sub_done:
                p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                add_rich(p, s[3:], ea=HEAD_EA, size=14, bold=True, color=GRAY)
                p.paragraph_format.space_after = Pt(14)
                h1_seen = True
                sub_done = True
            else:
                add_rich(doc.add_heading(level=2), s[3:], ea=HEAD_EA)
        elif s.startswith("# "):
            if not h1_seen:
                p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                add_rich(p, s[2:], ea=HEAD_EA, size=22, bold=True)
                p.paragraph_format.space_after = Pt(6)
                h1_seen = True
            else:
                add_rich(doc.add_heading(level=1), s[2:], ea=HEAD_EA)
        elif s.startswith("> "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Mm(8)
            add_rich(p, s[2:], size=11, italic=True, color=GRAY)
        elif s.startswith("- "):
            add_rich(doc.add_paragraph(style="List Bullet"), s[2:])
        else:
            add_rich(doc.add_paragraph(), s)
        i += 1

    cp = doc.core_properties
    cp.title = "烧碱生产工艺的严谨与绿色化转型——课程汇报方案与PPT制作大纲"
    cp.author = "化学工艺学课程汇报"
    cp.subject = "氯碱行业绿色化转型"
    cp.comments = "2026-12-14编制；行业数据与文献均标注来源，引用前请二次核对。"
    doc.save(OUT)
    print("SAVED:", OUT)
    print("paragraphs:", len(doc.paragraphs), "tables:", len(doc.tables))


if __name__ == "__main__":
    main()