# -*- coding: utf-8 -*-
"""Build 17-21 deck v8: COF pages in strict 铁基框架 two-figure layout."""
import os
from PIL import Image
from pptx import Presentation
from pptx.util import Cm, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

WORK = os.path.dirname(os.path.abspath(__file__))
FIGS = os.path.join(WORK, 'deliverables', 'figs')
DECKF = os.path.join(WORK, 'deliverables', 'deck_figs')
LOGO = os.path.join(DECKF, 's03_pic1_800x360.png')
SRC = os.path.join(WORK, 'base20.pptx')
DST = os.path.join(WORK, '17-结尾.pptx')

BLUE = RGBColor(0x15, 0x4C, 0x97)
DBLUE = RGBColor(0x10, 0x3A, 0x78)
LIGHT = RGBColor(0xE8, 0xF0, 0xFA)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
YELLOW = RGBColor(0xFF, 0xD4, 0x00)
ORANGE = RGBColor(0xFF, 0x9C, 0x33)
RED = RGBColor(0xC0, 0x00, 0x00)
BLACK = RGBColor(0x00, 0x00, 0x00)

prs = Presentation(SRC)
sldIdLst = prs.slides._sldIdLst
for sldId in list(sldIdLst)[:16]:
    prs.part.drop_rel(sldId.rId)
    sldIdLst.remove(sldId)
S = list(prs.slides)  # 0=17 1=18 2=summary 3=thanks


def rm(slide, names):
    for sh in list(slide.shapes):
        if sh.name in names:
            sh._element.getparent().remove(sh._element)


SOFT = RGBColor(0xE1, 0xEF, 0xFB)


def soft_box(slide, l, t, w, h):
    """铁基框架(1) text-box style: rect geometry, E1EFFB fill, 15pt same-color line, round cap/join => soft R corners."""
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Cm(l), Cm(t), Cm(w), Cm(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = SOFT
    sh.line.color.rgb = SOFT
    sh.line.width = Pt(15)
    from pptx.oxml.ns import qn
    ln = sh._element.spPr.find(qn('a:ln'))
    if ln is not None:
        ln.set('cap', 'rnd')
        ln.set('join', 'round')
    sh.shadow.inherit = False
    return sh


def rrect(slide, l, t, w, h, fill, line=None, thick=False):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Cm(l), Cm(t), Cm(w), Cm(h))
    sh.adjustments[0] = 0.18
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line
        sh.line.width = Pt(2.25 if thick else 1)
        if thick:
            from pptx.oxml.ns import qn
            ln = sh._element.spPr.find(qn('a:ln'))
            if ln is not None:
                ln.set('cap', 'rnd')
                ln.set('join', 'round')
    sh.shadow.inherit = False
    return sh


def put_text(sh, runs, size, align=PP_ALIGN.CENTER, bold=True, font='Arial', color=WHITE, italic=False):
    if isinstance(runs, str):
        runs = [(runs, color)]
    tf = sh.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Cm(0.2)
    tf.margin_right = Cm(0.2)
    tf.margin_top = Cm(0.05)
    tf.margin_bottom = Cm(0.05)
    p = tf.paragraphs[0]
    p.alignment = align
    for item in runs:
        t, c = item if isinstance(item, tuple) else (item, WHITE)
        r = p.add_run()
        r.text = t
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.name = font
        r.font.color.rgb = c
    return sh


def indent2(sh, pt):
    p = sh.text_frame.paragraphs[0]
    pPr = p._p.get_or_add_pPr()
    pPr.set('indent', str(int(pt * 2 * 12700)))


def textbox(slide, l, t, w, h, runs, size, align=PP_ALIGN.LEFT, bold=False, font='Arial', color=BLACK, italic=False):
    sh = slide.shapes.add_textbox(Cm(l), Cm(t), Cm(w), Cm(h))
    put_text(sh, runs, size, align, bold, font, color, italic)
    return sh


def ensure_logo(s):
    has = any(sh.shape_type == 13 and sh.top is not None and sh.left is not None
              and sh.top < 360000 * 1.2 and sh.left > 360000 * 20 for sh in s.shapes)
    if not has:
        s.shapes.add_picture(LOGO, Cm(23.3), Cm(0.48), width=Cm(9.85), height=Cm(1.89))


def decor(slide, title_text, page_num):
    ensure_logo(slide)
    tb = rrect(slide, 0.37, 0.40, 22.23, 1.80, BLUE)
    put_text(tb, title_text, 27, align=PP_ALIGN.LEFT)
    tb.text_frame.margin_left = Cm(0.8)
    nav = ['01  背景与原理', '02  石墨、锡与硅', '03  氧化物与硫化物', '04  框架材料与展望']
    for i, lab in enumerate(nav):
        active = (i == 3)
        sh = rrect(slide, 0.03 + i * 8.46, 17.25, 8.41, 1.80, BLUE if active else LIGHT)
        put_text(sh, lab, 18.75, bold=True, color=WHITE if active else DBLUE)


def pic_fit(slide, fname, l, t, box):
    path = os.path.join(FIGS, fname)
    with Image.open(path) as im:
        pw, ph = im.size
    bw = pw / 300.0 * 2.54
    bh = ph / 300.0 * 2.54
    r = min(box[0] / bw, box[1] / bh)
    w_cm, h_cm = bw * r, bh * r
    return slide.shapes.add_picture(path, Cm(l + (box[0] - w_cm) / 2), Cm(t + (box[1] - h_cm) / 2),
                                    Cm(w_cm), Cm(h_cm))


def two_col(slide, lead_runs, sub_l, sub_r, fig_l, fig_r, cap_l, cap_r, concl_runs, page_num=None):
    """铁基框架 layout: centered blue lead; two columns (blue subhead, big figure, italic citation); light filled conclusion box."""
    lead_box = soft_box(slide, 0.8, 2.5, 32.3, 0.9)
    put_text(lead_box, lead_runs, 20, align=PP_ALIGN.CENTER, color=BLUE)
    cols = [(0.8, sub_l, fig_l, cap_l), (17.2, sub_r, fig_r, cap_r)]
    for x, sub, fig, cap in cols:
        sub_box = soft_box(slide, x, 4.05, 15.6, 0.8)
        put_text(sub_box, sub, 18, align=PP_ALIGN.CENTER, color=DBLUE)
        pic_fit(slide, fig, x, 5.15, (15.6, 7.8))
        parts = cap
        textbox(slide, x, 13.05, 15.6, 0.7, parts, 14, align=PP_ALIGN.CENTER, bold=False,
                font='Times New Roman', italic=True)
    box = soft_box(slide, 0.8, 13.95, 30.2, 1.8)
    put_text(box, concl_runs, 18, align=PP_ALIGN.LEFT, bold=True, color=BLACK)
    box.text_frame.margin_left = Cm(0.6)
    if page_num:
        textbox(slide, 31.4, 14.45, 1.6, 0.8, str(page_num), 13.5, align=PP_ALIGN.RIGHT, color=BLACK)


CIT = [('Z. Lei et al. Nat. Commun. 2018, 9, 576. ', None), ('Figs.', None)]


def cit(figtxt):
    return [('Z. Lei et al. Nat. Commun. 2018, ', BLACK), ('9', BLACK),
            (', 576. ', BLACK), (figtxt, BLACK)]


# ---------------- page 17 ----------------
s = S[0]
rm(s, ['TextBox 18', 'TextBox 19', 'TextBox 20', 'TextBox 22', 'TextBox 23', 'TextBox 25', 'TextBox 26',
       '10.1038/s41467-018-02889-7 图1', '10.1038/s41467-018-02889-7 图2e、f'])
two_col(s,
        [('醛基与氨基单体 ', BLUE), ('室温缩合', RED), ('，在碳管表面原位生长少层共价有机框架，构建导电–储锂复合负极。', BLUE)],
        '醛–胺缩合与 COF@CNTs 架构', '复合形貌与 ~5 nm 包覆层',
        'p17_lei_fig1ab_合成与架构.png', 'p27_lei_fig2ef_复合形貌.png',
        cit('Figs. 1a,b.'), cit('Fig. 2e,f.'),
        [('少层 COF 沿碳管 ', BLACK), ('π–π 自组装', RED), ('，导电通道与储锂框架合一。', BLACK)],
        17)

# ---------------- page 18 ----------------
s = S[1]
rm(s, ['TextBox 18', 'TextBox 19', 'TextBox 20', 'TextBox 22', 'TextBox 23', 'TextBox 25', 'TextBox 26',
       '10.1038/s41467-018-02889-7 图4', '10.1038/s41467-018-02889-7 图3a'])
two_col(s,
        [('原位 ', BLUE), ('Raman/XPS', RED), (' 证实亚胺键与芳香环在嵌脱锂中可逆演化，明确共价有机框架的储锂位点。', BLUE)],
        '原位 Raman：C=N 与 C=C 可逆演化', 'XPS C 1s：循环前后界面变化',
        'p27_lei_fig4a_原位Raman.png', 'p18_lei_fig5ab_XPS.png',
        cit('Fig. 4a.'), cit('Fig. 5a,b.'),
        [('骨架稳定、位点可逆', RED), ('：循环后形貌保持，C=N 与 C=C 同步恢复。', BLACK)],
        18)

# ---------------- new page 19 ----------------
ne = prs.slides.add_slide(S[0].slide_layout)
for sh in list(ne.shapes):
    sh._element.getparent().remove(sh._element)
decor(ne, '电化学验证可逆储锂与容量贡献', '19')
two_col(ne,
        [('100 mA/g ', RED), ('下循环与容量拆分证实 COF 贡献主要容量，但低首效需单独核算锂损失。', BLUE)],
        '循环：复合物 1021 vs COF 125 mAh/g', '容量拆分：COF 贡献 1536 mAh/g',
        'p27_lei_fig3a_循环.png', 'p27_lei_fig3b_容量贡献.png',
        cit('Fig. 3a.'), cit('Fig. 3b.'),
        [('500 圈 ', BLACK), ('1021 mAh/g', RED), ('，但首效仅 ', BLACK), ('41.3%', RED),
         ('，不可逆锂损失需单独核算。', BLACK)],
        19)
el = sldIdLst[-1]
sldIdLst.remove(el)
sldIdLst.insert(2, el)

# ---------------- drop summary & thanks: output only the 3 COF pages ----------------
for sldId in list(sldIdLst)[3:]:
    prs.part.drop_rel(sldId.rId)
    sldIdLst.remove(sldId)

prs.save(DST)
print('saved', DST, 'slides:', len(list(prs.slides)))