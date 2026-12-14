# -*- coding: utf-8 -*-
"""Rebuild the nanozyme literature-report deck: same visual identity, new layout system."""
import copy, os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from PIL import Image

W, H = 13.333, 7.5
FONT = "微软雅黑"

NAVY   = RGBColor(0x0E, 0x2A, 0x54)
BLUE   = RGBColor(0x1B, 0x4F, 0x9C)
MID    = RGBColor(0x2E, 0x6B, 0xC0)
SKY    = RGBColor(0xEA, 0xF1, 0xFB)
SKY2   = RGBColor(0xD7, 0xE4, 0xF7)
GRAY   = RGBColor(0xF3, 0xF5, 0xF9)
GRAY2  = RGBColor(0xE6, 0xEA, 0xF1)
TXT    = RGBColor(0x22, 0x2A, 0x36)
MUTED  = RGBColor(0x5C, 0x67, 0x78)
WHITE  = RGBColor(0xFF, 0xFF, 0xFF)
AMBER  = RGBColor(0xC8, 0x7A, 0x12)
RED    = RGBColor(0xA6, 0x2B, 0x2B)

FIGDIR = "work/figs/"

# ---------------------------------------------------------------- primitives

def _scale(s):
    """Presentation legibility: body copy lands at 12-14.6 pt, titles unchanged."""
    if s < 10.4:
        return min(s * 1.55, 14.6)
    if s < 12.6:
        return s * 1.30
    if s < 16.5:
        return s * 1.08
    return s


def set_run(run, size=12, bold=False, color=TXT, italic=False, font=FONT):
    f = run.font
    f.size = Pt(_scale(size))
    f.bold = bold
    f.italic = italic
    f.color.rgb = color
    f.name = font
    rPr = run._r.get_or_add_rPr()
    latin = rPr.find(qn('a:latin'))
    ea = rPr.find(qn('a:ea'))
    if ea is None:
        ea = rPr.makeelement(qn('a:ea'), {})
        if latin is not None:
            latin.addnext(ea)
        else:
            rPr.append(ea)
    ea.set('typeface', font)


def add_text(slide, x, y, w, h, paras, anchor=MSO_ANCHOR.TOP,
             margins=(0.02, 0.02, 0.02, 0.02), wrap=True):
    """paras: list of dict(runs=[(text,size,bold,color)], space_before, space_after,
    line, align)"""
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = wrap
    tf.vertical_anchor = anchor
    tf.margin_left, tf.margin_top, tf.margin_right, tf.margin_bottom = [Inches(m) for m in margins]
    first = True
    for para in paras:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = para.get("align", PP_ALIGN.LEFT)
        p.space_before = Pt(para.get("space_before", 0))
        p.space_after = Pt(para.get("space_after", 4))
        p.line_spacing = para.get("line", 1.12)
        for text, size, bold, color in para["runs"]:
            r = p.add_run()
            r.text = text
            set_run(r, size, bold, color)
    return box


def P(text, size=12, bold=False, color=TXT, **kw):
    d = {"runs": [(text, size, bold, color)]}
    d.update(kw)
    return d


def PR(runs, **kw):
    d = {"runs": runs}
    d.update(kw)
    return d


def rect(slide, x, y, w, h, fill=SKY, line=None, radius=0.06, lw=0.75, shadow=False):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h))
    if radius:
        try:
            shape.adjustments[0] = radius
        except Exception:
            pass
    if fill is None:
        shape.fill.background()
    else:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill
    if line is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line
        shape.line.width = Pt(lw)
    if not shadow:
        shape.shadow.inherit = False
    shape.text_frame.text = ""
    return shape


def hline(slide, x, y, w, color=GRAY2, lw=1.0):
    sh = slide.shapes.add_connector(1, Inches(x), Inches(y), Inches(x + w), Inches(y))
    sh.line.color.rgb = color
    sh.line.width = Pt(lw)
    return sh


def pill(slide, x, y, w, h, text, fill=NAVY, color=WHITE, size=10.5, bold=True):
    sh = rect(slide, x, y, w, h, fill=fill, line=None, radius=0.5)
    tf = sh.text_frame
    tf.margin_left = tf.margin_right = Inches(0.04)
    tf.margin_top = tf.margin_bottom = Inches(0.0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    set_run(r, size, bold, color)
    return sh


def add_figure(slide, name, x, y, w, h, caption=None, cap_size=8.5, border=GRAY2,
               cap_color=MUTED, pad=0.03):
    path = name if os.path.isabs(name) else FIGDIR + name
    iw, ih = Image.open(path).size
    cap_h = 0.26 if caption else 0.0
    avail_h = h - cap_h
    scale = min((w - 2 * pad) / iw, (avail_h - 2 * pad) / ih)
    dw, dh = iw * scale, ih * scale
    px = x + (w - dw) / 2
    py = y + (avail_h - dh) / 2
    pic = slide.shapes.add_picture(path, Inches(px), Inches(py), Inches(dw), Inches(dh))
    if border is not None:
        pic.line.color.rgb = border
        pic.line.width = Pt(0.5)
    if caption:
        add_text(slide, x, y + avail_h + 0.01, w, cap_h,
                 [P(caption, cap_size, False, cap_color, align=PP_ALIGN.CENTER,
                    line=0.95)], anchor=MSO_ANCHOR.TOP, margins=(0.02, 0, 0.02, 0))
    return pic

# ---------------------------------------------------------------- page chrome

def content_slide(prs, layout_idx=1):
    s = prs.slides.add_slide(prs.slide_layouts[layout_idx])
    bg = s.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    # thin navy rule at the very top
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.055))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()
    return s


def header(slide, tag, title, subtitle=None, tag_color=NAVY, title_size=26):
    pill(slide, 0.62, 0.24, max(1.3, 0.24 + 0.185 * len(tag)), 0.30, tag,
         fill=tag_color, color=WHITE, size=9.5)
    add_text(slide, 0.60, 0.56, 12.1, 0.62,
             [P(title, title_size, True, NAVY, line=1.0, space_after=0)],
             anchor=MSO_ANCHOR.MIDDLE, margins=(0.02, 0, 0.02, 0))
    if subtitle:
        add_text(slide, 0.62, 1.19, 12.05, 0.3,
                 [P(subtitle, 12, False, MUTED, line=1.0, space_after=0)],
                 margins=(0.02, 0, 0.02, 0))


def conclusion(slide, text, y=6.12, label="结论"):
    """Bottom band: coloured label pill + one-sentence takeaway."""
    w = 12.09
    rect(slide, 0.62, y, w, 0.62, fill=NAVY, line=None, radius=0.12)
    pill(slide, 0.74, y + 0.11, 0.86, 0.40, label,
         fill=AMBER if label == "结论" else MID, color=WHITE, size=11.5)
    if text.startswith(label + "："):
        text = text[len(label) + 1:]
    add_text(slide, 1.78, y + 0.02, w - 1.34, 0.58,
             [P(text, 12.8, True, WHITE, line=1.06, space_after=0)],
             anchor=MSO_ANCHOR.MIDDLE, margins=(0.02, 0, 0.06, 0))


def aside(slide, text, y=6.16, accent=AMBER, size=12.4, color=NAVY,
          x=0.62, w=12.09, label=None):
    """Lightweight closing: vertical accent + one sentence, no band."""
    rect(slide, x, y, 0.085, 0.54, fill=accent, line=None, radius=0)
    if label:
        add_text(slide, x + 0.26, y - 0.02, 1.4, 0.30,
                 [P(label, 9.4, True, accent, line=1.0, space_after=0)])
        add_text(slide, x + 0.26, y + 0.24, w - 0.4, 0.40,
                 [P(text, size, True, color, line=1.05, space_after=0)])
    else:
        add_text(slide, x + 0.26, y - 0.04, w - 0.4, 0.60,
                 [P(text, size, True, color, line=1.08, space_after=0)],
                 anchor=MSO_ANCHOR.MIDDLE)


def quoteline(slide, text, y=6.20, x=0.62, w=9.4, size=11.4, color=MUTED):
    """Thin rule + small sentence: a quieter closing than the band."""
    hline(slide, x, y - 0.14, w, color=GRAY2, lw=0.75)
    add_text(slide, x, y, w, 0.44,
             [P(text, size, False, color, line=1.05, space_after=0)], anchor=MSO_ANCHOR.TOP)


def source(slide, text, y=6.83):
    add_text(slide, 4.10, y, 7.55, 0.4,
             [P(text, 8, False, MUTED, line=1.0, space_after=0)],
             anchor=MSO_ANCHOR.TOP, margins=(0, 0, 0, 0))


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def card_title(slide, x, y, w, num=None, title="", color=BLUE, num_color=None, size=14.5,
               title_color=NAVY):
    runs = []
    if num:
        runs.append((num + "  ", size + 1, True, num_color or color))
    runs.append((title, size, True, title_color))
    add_text(slide, x, y, w, 0.34, [PR(runs, line=1.0, space_after=0)],
             anchor=MSO_ANCHOR.MIDDLE, margins=(0.04, 0, 0.02, 0))


def bullets(slide, x, y, w, h, items, size=11.5, color=TXT, gap=5, line=1.15,
            bullet="▪", bullet_color=BLUE, anchor=MSO_ANCHOR.TOP):
    paras = []
    for it in items:
        if isinstance(it, tuple):
            head, body = it
            paras.append(PR([(bullet + " ", size, True, bullet_color),
                             (head, size, True, NAVY),
                             (body, size, False, color)],
                            space_after=gap, line=line))
        else:
            paras.append(PR([(bullet + " ", size, True, bullet_color), (it, size, False, color)],
                            space_after=gap, line=line))
    return add_text(slide, x, y, w, h, paras, anchor=anchor, margins=(0.04, 0.02, 0.04, 0.02))
