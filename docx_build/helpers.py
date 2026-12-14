"""Shared styling helpers for the CTHM7101 review document (python-docx)."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ---- palette ----
C_H1 = RGBColor(0x1F, 0x3B, 0x63)   # deep navy
C_H2 = RGBColor(0x2E, 0x5E, 0x8C)   # medium blue
C_H3 = RGBColor(0x3A, 0x6E, 0x8F)   # steel blue
C_EN = RGBColor(0x1F, 0x4E, 0x79)   # english summary label
C_Q  = RGBColor(0x8A, 0x2B, 0x2B)   # question red-brown
FILL_EN = "EEF3F9"    # light blue box
FILL_FORMULA = "FFF6E0"  # light amber
FILL_TIP = "EAF4EA"     # light green
FILL_WARN = "FDEEE3"    # light orange
FILL_TH = "D9E2F0"      # table header

EA_BODY = u"宋体"
EA_HEAD = u"微软雅黑"
LATIN_BODY = "Calibri"
LATIN_HEAD = "Calibri"


def _set_ea(rpr_owner, ea_name):
    """Set w:eastAsia font on an element that owns/creates rPr."""
    rpr = rpr_owner.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.insert(0, rf)
    rf.set(qn("w:eastAsia"), ea_name)


def _shade(p_or_cell, fill):
    pr = p_or_cell._p if hasattr(p_or_cell, "_p") and hasattr(p_or_cell._p, "get_or_add_pPr") else None
    if pr is None:
        tcpr = p_or_cell._tc.get_or_add_tcPr()
    else:
        tcpr = pr.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcpr.append(shd)


def add_runs_with_bold(p, text, base_font=LATIN_BODY, ea=EA_BODY, size=None,
                       color=None, italic=False):
    """Parse **bold** segments into runs."""
    parts = text.split("**")
    for i, seg in enumerate(parts):
        if not seg:
            continue
        r = p.add_run(seg)
        r.font.name = base_font
        _set_ea(r._element, ea)
        r.bold = (i % 2 == 1)
        r.italic = italic
        if size:
            r.font.size = size
        if color is not None:
            r.font.color.rgb = color
    return p


def setup_styles(doc):
    normal = doc.styles["Normal"]
    normal.font.name = LATIN_BODY
    normal.font.size = Pt(10.5)
    _set_ea(normal.element, EA_BODY)
    pf = normal.paragraph_format
    pf.line_spacing = 1.28
    pf.space_after = Pt(4)

    heads = {"Heading 1": (16, C_H1), "Heading 2": (13.5, C_H2),
             "Heading 3": (11.5, C_H3), "Heading 4": (10.5, C_H3)}
    for name, (size, color) in heads.items():
        st = doc.styles[name]
        st.font.name = LATIN_HEAD
        st.font.size = Pt(size)
        st.font.bold = True
        st.font.color.rgb = color
        _set_ea(st.element, EA_HEAD)
        st.paragraph_format.space_before = Pt(10 if name != "Heading 1" else 14)
        st.paragraph_format.space_after = Pt(5)
        st.paragraph_format.keep_with_next = True

    title = doc.styles["Title"]
    title.font.name = LATIN_HEAD
    title.font.size = Pt(26)
    title.font.color.rgb = C_H1
    title.font.bold = True
    _set_ea(title.element, EA_HEAD)


def setup_page(doc):
    for sec in doc.sections:
        sec.page_width = Cm(21.0)
        sec.page_height = Cm(29.7)
        sec.top_margin = Cm(2.2)
        sec.bottom_margin = Cm(2.0)
        sec.left_margin = Cm(2.3)
        sec.right_margin = Cm(2.3)


def add_page_number_footer(doc):
    footer = doc.sections[0].footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p.add_run("第 ")
    fld1 = OxmlElement("w:fldChar"); fld1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = " PAGE "
    fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "end")
    r_mid = p.add_run(); r_mid._element.append(fld1); r_mid._element.append(instr); r_mid._element.append(fld2)
    r2 = p.add_run(" 页")
    for r in (r1, r_mid, r2):
        r.font.size = Pt(9)
        r.font.color.rgb = RGBColor(0x80, 0x80, 0x80)
        _set_ea(r._element, EA_BODY)


def add_toc(doc):
    p = doc.add_paragraph()
    r = p.add_run()
    fld_b = OxmlElement("w:fldChar"); fld_b.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve")
    instr.text = ' TOC \\o "1-3" \\h \\z \\u '
    fld_s = OxmlElement("w:fldChar"); fld_s.set(qn("w:fldCharType"), "separate")
    t = OxmlElement("w:t"); t.text = u"【目录占位：在 Word 中全选后按 F9，或右键此处选择“更新域”，即可生成目录】"
    fld_e = OxmlElement("w:fldChar"); fld_e.set(qn("w:fldCharType"), "end")
    for el in (fld_b, instr, fld_s, t, fld_e):
        r._element.append(el)
    r.font.size = Pt(9)
    r.font.color.rgb = RGBColor(0x99, 0x99, 0x99)


def render_block(doc, block):
    kind = block[0]
    if kind == "h1":
        doc.add_heading(block[1], level=1)
    elif kind == "h2":
        doc.add_heading(block[1], level=2)
    elif kind == "h3":
        doc.add_heading(block[1], level=3)
    elif kind == "h4":
        doc.add_heading(block[1], level=4)
    elif kind == "p":
        p = doc.add_paragraph()
        add_runs_with_bold(p, block[1])
    elif kind == "en":
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.3)
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(6)
        lab = p.add_run(u"▍English Summary  ")
        lab.bold = True
        lab.font.size = Pt(9.5)
        lab.font.color.rgb = C_EN
        lab.font.name = LATIN_BODY
        _set_ea(lab._element, EA_HEAD)
        r = p.add_run(block[1])
        r.italic = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
        r.font.name = LATIN_BODY
        _set_ea(r._element, EA_BODY)
        _shade(p, FILL_EN)
    elif kind == "b":
        for item in block[1]:
            p = doc.add_paragraph(style="List Bullet")
            add_runs_with_bold(p, item, size=Pt(10.5))
            p.paragraph_format.space_after = Pt(2)
    elif kind == "n":
        for i, item in enumerate(block[1], 1):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.5)
            p.paragraph_format.space_after = Pt(2)
            add_runs_with_bold(p, u"%d. %s" % (i, item), size=Pt(10.5))
    elif kind == "f":
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run(block[1])
        r.font.size = Pt(10.5)
        r.font.name = LATIN_BODY
        _set_ea(r._element, EA_BODY)
        _shade(p, FILL_FORMULA)
    elif kind == "tip":
        _box(doc, block[1], FILL_TIP, u"【提示】")
    elif kind == "warn":
        _box(doc, block[1], FILL_WARN, u"【注意】")
    elif kind == "q":
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.keep_with_next = True
        lab = p.add_run(u"【问】")
        lab.bold = True
        lab.font.color.rgb = C_Q
        lab.font.name = LATIN_BODY
        _set_ea(lab._element, EA_HEAD)
        add_runs_with_bold(p, block[1], size=Pt(10.5))
    elif kind == "a":
        p = doc.add_paragraph()
        lab = p.add_run(u"【答】")
        lab.bold = True
        lab.font.color.rgb = RGBColor(0x2B, 0x5E, 0x2B)
        lab.font.name = LATIN_BODY
        _set_ea(lab._element, EA_HEAD)
        add_runs_with_bold(p, block[1], size=Pt(10.5))
    elif kind == "pts":
        _box(doc, block[1], FILL_TIP, u"【评分要点】")
    elif kind == "t":
        caption, rows = block[1], block[2]
        if caption:
            cp = doc.add_paragraph()
            cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = cp.add_run(caption)
            r.bold = True
            r.font.size = Pt(9.5)
            r.font.color.rgb = C_H2
            r.font.name = LATIN_BODY
            _set_ea(r._element, EA_HEAD)
        tbl = doc.add_table(rows=len(rows), cols=len(rows[0]))
        tbl.style = doc.styles["Table Grid"]
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        for ri, row in enumerate(rows):
            for ci, cell in enumerate(row):
                c = tbl.cell(ri, ci)
                c.text = ""
                p = c.paragraphs[0]
                p.paragraph_format.space_after = Pt(1)
                add_runs_with_bold(p, str(cell), size=Pt(9.5))
                if ri == 0:
                    _shade(c, FILL_TH)
                    for r in p.runs:
                        r.bold = True
        doc.add_paragraph().paragraph_format.space_after = Pt(2)
    elif kind == "pb":
        doc.add_page_break()
    else:
        raise ValueError("unknown block: %r" % (kind,))


def _box(doc, text, fill, label):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.25)
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(6)
    lab = p.add_run(label + " ")
    lab.bold = True
    lab.font.size = Pt(9.5)
    lab.font.name = LATIN_BODY
    _set_ea(lab._element, EA_HEAD)
    add_runs_with_bold(p, text, size=Pt(9.5))
    _shade(p, fill)
    return p


def render_blocks(doc, blocks):
    for b in blocks:
        render_block(doc, b)