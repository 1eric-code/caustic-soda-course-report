# -*- coding: utf-8 -*-
"""烧碱工艺课程汇报 PPT v2：科大蓝模板原版chrome + 照片版式(背景意义) + 第七页双文献图版式(技术页)。
结构：封面(T1原文字替换) / 目录(T2) / 11内容页(模板chrome手绘) / Q&A(T13)。
"""
import os
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

WS = r"C:\Users\18397\AppData\Roaming\tokenworks-desktop-harness\imported-workspaces\27b734eb498dc6a6"
TPL = os.path.join(WS, "template_src.pptx")
FIGS = os.path.join(WS, "figs")
OUT = os.path.join(WS, "烧碱生产工艺的严谨与绿色化转型-课程汇报v3.pptx")

BLUE = "034EA1"; DARKBLUE = "002060"; MIDBLUE = "256DB7"; TINT = "DBEBF7"; TINT2 = "A1D3FE"
RED = "C00000"; DARK = "262626"; GRAY = "7F7F7F"; WHITE = "FFFFFF"; PALEBLUE = "DCE9F7"
F_HEAD = "微软雅黑"; F_BODY = "微软雅黑"; F_CIT = "Times New Roman"

prs = Presentation(TPL)
BLANK = prs.slide_masters[0].slide_layouts[2]
for _shp in list(BLANK.shapes):
    if _shp.name.startswith("组合"):
        _shp._element.getparent().remove(_shp._element)

# ---------- 工具 ----------
def set_font(run, size, bold=False, color=DARK, name=F_BODY):
    f = run.font
    f.size = Pt(size); f.bold = bold; f.name = name
    rPr = run._r.get_or_add_rPr()
    ea = rPr.find(qn("a:ea"))
    if ea is None:
        ea = rPr.makeelement(qn("a:ea"), {})
        rPr.append(ea)
    ea.set("typeface", name)
    if color:
        f.color.rgb = RGBColor.from_string(color)

def tb(slide, x, y, w, h, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, wrap=True):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = wrap
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.06)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    return box, tf

def para(tf, first=False, align=PP_ALIGN.LEFT, space_after=2, line=None):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    p.alignment = align
    p.space_after = Pt(space_after)
    if line:
        p.line_spacing = line
    return p

def rich(p, segs, size=14, bold=False, color=DARK):
    for seg in segs:
        if isinstance(seg, str):
            seg = (seg, {})
        txt, opt = seg
        r = p.add_run(); r.text = txt
        set_font(r, opt.get("size", size), opt.get("bold", bold), opt.get("color", color), opt.get("name", F_BODY))
        if opt.get("italic"):
            r.font.italic = True
    return p

def rect(slide, x, y, w, h, fill=BLUE, line_color=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12):
    sp = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        try:
            sp.adjustments[0] = radius
        except Exception:
            pass
    sp.fill.solid(); sp.fill.fore_color.rgb = RGBColor.from_string(fill)
    if line_color:
        sp.line.color.rgb = RGBColor.from_string(line_color); sp.line.width = Pt(1)
    else:
        sp.line.fill.background()
    sp.shadow.inherit = False
    return sp

def shape_text(sp, segs, size=14, bold=False, color=DARK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line=None, font=F_BODY):
    tf = sp.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.08)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]; p.alignment = align; p.space_after = Pt(0)
    if line:
        p.line_spacing = line
    rich(p, segs, size=size, bold=bold, color=color)
    for r in p.runs:
        r.font.name = font
        rPr = r._r.get_or_add_rPr()
        ea = rPr.find(qn("a:ea"))
        if ea is None:
            ea = rPr.makeelement(qn("a:ea"), {})
            rPr.append(ea)
        ea.set("typeface", font)
    return sp

def set_shape_text(sh, new_text, size=None, color=None, bold=None, font=None):
    """保留首个run格式，替换整段文字。"""
    tf = sh.text_frame
    for p in list(tf.paragraphs[1:]):
        p._p.getparent().remove(p._p)
    p0 = tf.paragraphs[0]
    if p0.runs:
        p0.runs[0].text = new_text
        for extra in p0.runs[1:]:
            extra._r.getparent().remove(extra._r)
        r0 = p0.runs[0]
        if size: r0.font.size = Pt(size)
        if color: r0.font.color.rgb = RGBColor.from_string(color)
        if bold is not None: r0.font.bold = bold
        if font:
            r0.font.name = font
            rPr = r0._r.get_or_add_rPr()
            ea = rPr.find(qn("a:ea"))
            if ea is None:
                ea = rPr.makeelement(qn("a:ea"), {})
                rPr.append(ea)
            ea.set("typeface", font)
    return sh

def chrome(slide, active, title, page):
    """模板chrome：校徽字标 + 底部四导航胶囊 + 左上标题条 + 页码。"""
    slide.shapes.add_picture(os.path.join(FIGS, "logo_ustc.png"), Inches(9.17), Inches(0.19), width=Inches(3.88))
    NAV = ["01  背景与意义", "02  工艺与严谨", "03  绿色路径", "04  展望与结论"]
    for i, t in enumerate(NAV):
        x = -0.07 + i * 3.35
        w = 3.38 if i == 0 else 3.31
        fill = DARKBLUE if i == active else MIDBLUE
        col = WHITE if i == active else PALEBLUE
        sp = rect(slide, x, 6.79, w, 0.71, fill=fill, radius=0.10)
        shape_text(sp, [(t, {})], size=13, bold=(i == active), color=col, font=F_HEAD)
    tw = 0.34 * len(title) + 0.7
    tbx = rect(slide, 0.40, 0.26, min(tw, 9.5), 0.71, fill=BLUE, radius=0.14)
    shape_text(tbx, [(title, {})], size=20, bold=True, color=WHITE, align=PP_ALIGN.LEFT, font=F_HEAD)
    pn, ptf = tb(slide, 12.72, 6.44, 0.55, 0.3)
    rich(para(ptf, first=True, align=PP_ALIGN.RIGHT), [(f"{page:02d}", {})], size=10, color=GRAY)

def lead(slide, segs, y=1.12, h=0.62, size=14):
    box, tf = tb(slide, 0.42, y, 12.5, h)
    rich(para(tf, first=True, line=1.15), segs, size=size)
    return box

def banner(slide, segs, y=5.95, h=0.66, size=14.5):
    sp = rect(slide, 0.40, y, 12.53, h, fill=BLUE, radius=0.06)
    shape_text(sp, segs, size=size, bold=True, color=WHITE, line=1.1, font=F_HEAD)
    return sp

def fig_panel(slide, img, x, y, w, h, caption, citation, cap_size=11, cit_size=8.5):
    box, tf = tb(slide, x, y, w, 0.30)
    rich(para(tf, first=True, align=PP_ALIGN.CENTER), [(caption, {})], size=cap_size, bold=True, color=DARK)
    aw, ah = w, h - 0.58
    path = img if os.path.isabs(img) else os.path.join(FIGS, img)
    with Image.open(path) as im:
        iw, ih = im.size
    scale = min(aw / iw, ah / ih)
    dw, dh = iw * scale, ih * scale
    slide.shapes.add_picture(path, Inches(x + (w - dw) / 2), Inches(y + 0.32 + (ah - dh) / 2), width=Inches(dw))
    cb, ctf = tb(slide, x, y + h - 0.26, w, 0.26)
    rich(para(ctf, first=True, align=PP_ALIGN.CENTER), [(citation, {"italic": True, "name": F_CIT})], size=cit_size, color="595959")

def new_slide():
    return prs.slides.add_slide(BLANK)


def dash_panel(slide, x, y, w, h, color="9DC3E6"):
    sp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    try:
        sp.adjustments[0] = 0.06
    except Exception:
        pass
    sp.fill.background()
    sp.line.color.rgb = RGBColor.from_string(color)
    sp.line.width = Pt(1.2)
    ln = sp.line._get_or_add_ln()
    d = ln.makeelement(qn("a:prstDash"), {"val": "dash"})
    ln.append(d)
    sp.shadow.inherit = False
    return sp


def pill(slide, x, y, w, h, text, fill=BLUE, color=WHITE, size=13):
    sp = rect(slide, x, y, w, h, fill=fill, radius=0.5)
    shape_text(sp, [(text, {})], size=size, bold=True, color=color, font=F_HEAD)
    return sp

def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text

# （模板T3-T12的删除移到内容页添加之后，避免包内part重名冲突）

# ---------- 封面 T1：文字替换 ----------
cover = prs.slides[0]
for sh in cover.shapes:
    if sh.has_text_frame:
        t = sh.text_frame.text
        if "中国科大演示文稿模板" in t:
            set_shape_text(sh, "烧碱生产工艺的严谨与绿色化转型", size=34, bold=True, color=WHITE, font=F_HEAD)
        elif "This is the title" in t:
            set_shape_text(sh, "化学工艺学课程汇报：从离子膜电解到“双碳”路径", size=15, bold=True, color=WHITE)
        elif "谢" in t or "Thanks" in t:
            pass
# 封面表格保持模板空白（姓名/学号/专业/时间由用户在PowerPoint中手填），不写入占位符以免破坏表格版式

# ---------- 目录 T2：四项替换 ----------
toc = prs.slides[1]
items = ["背景与意义：战略地位与时代约束", "工艺原理与工程严谨性", "绿色化转型的五条路径", "展望与结论"]
for sh in toc.shapes:
    if sh.has_text_frame and sh.text_frame.text.strip().startswith("XXXX"):
        pass
idx_map = {1: 0, 2: 1, 3: 2, 4: 3}
boxes = [sh for sh in toc.shapes if sh.has_text_frame and sh.text_frame.text.strip() in ("XXXXXXXX", "XXXXXXXX")]
for i, sh in enumerate(boxes[:4]):
    set_shape_text(sh, items[i], size=16, bold=True, color=DARKBLUE, font=F_HEAD)

# ---------- PIL 自制示意图（横条面板用） ----------
from PIL import Image, ImageDraw, ImageFont

def _fp(size, bold=False):
    p = "C:/Windows/Fonts/msyhbd.ttc" if bold else "C:/Windows/Fonts/msyh.ttc"
    if not os.path.exists(p):
        p = "C:/Windows/Fonts/msyh.ttc"
    return ImageFont.truetype(p, size)

def _strip(path, cards, head=None):
    W, H = 1300, 240
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    n = len(cards)
    cw = (W - 40 * (n + 1)) / n
    for i, (big, small, col) in enumerate(cards):
        x0 = 40 + i * (cw + 40)
        d.rounded_rectangle([x0, 30, x0 + cw, H - 30], radius=18, fill="#" + col)
        fb = _fp(52, True); fs = _fp(26)
        bw = d.textlength(big, font=fb)
        d.text((x0 + (cw - bw) / 2, 62), big, font=fb, fill="white")
        sw = d.textlength(small, font=fs)
        d.text((x0 + (cw - sw) / 2, 140), small, font=fs, fill="#DCE9F7")
    im.save(path)

def make_dashboard_png():
    p = os.path.join(FIGS, "strip_dashboard.png")
    _strip(p, [("5166万吨/年", "烧碱总产能(2025)", BLUE),
               ("3950万吨", "表观消费(−1.61%)", MIDBLUE),
               ("411万吨", "出口(+33.4%)", "0A64B0"),
               ("−224元", "Q4双吨利润", DARKBLUE)])
    return p

def make_generational_png():
    p = os.path.join(FIGS, "strip_generational.png")
    W, H = 1300, 240
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    steps = [("汞法", "已淘汰", GRAY), ("隔膜法", "基本退出", MIDBLUE), ("离子膜法", "主流>99%", BLUE), ("ODC/无膜", "下一代", DARKBLUE)]
    n = len(steps); cw = (W - 30 * (n + 1) - 60 * (n - 1)) / n
    x = 30
    for i, (t1, t2, col) in enumerate(steps):
        d.rounded_rectangle([x, 40, x + cw, H - 40], radius=16, fill="#" + col)
        fb = _fp(46, True); fs = _fp(26)
        bw = d.textlength(t1, font=fb); d.text((x + (cw - bw) / 2, 66), t1, font=fb, fill="white")
        sw = d.textlength(t2, font=fs); d.text((x + (cw - sw) / 2, 136), t2, font=fs, fill="#DCE9F7")
        x += cw
        if i < n - 1:
            ax = x + 8
            d.polygon([(ax, 95), (ax + 44, 120), (ax, 145)], fill="#" + BLUE)
            x += 60
    im.save(path=p) if False else im.save(p)
    return p

def make_gb_png():
    p = os.path.join(FIGS, "strip_gb.png")
    _strip(p, [("1级 ≤308", "领先限额", DARKBLUE),
               ("2级 ≤315", "新建项目须达", BLUE),
               ("3级 ≤350", "现有装置须达", MIDBLUE)])
    return p

# ---------- 照片版式页（背景与意义） ----------
def photo_page(active, title, page, lead_segs, left_head, left_bullets, right_head, right_bullets,
               left_panel, right_panel, banner_segs, note):
    s = new_slide()
    chrome(s, active, title, page)
    lead(s, lead_segs)
    c1 = rect(s, 0.40, 1.82, 5.95, 0.60, fill=BLUE, shape=MSO_SHAPE.CHEVRON)
    shape_text(c1, [(left_head, {})], size=15, bold=True, color=WHITE, font=F_HEAD)
    c2 = rect(s, 6.98, 1.82, 5.95, 0.60, fill=TINT, shape=MSO_SHAPE.CHEVRON)
    shape_text(c2, [(right_head, {})], size=15, bold=True, color=DARKBLUE, font=F_HEAD)
    lb, ltf = tb(s, 0.50, 2.46, 5.85, 1.34)
    for i, segs in enumerate(left_bullets):
        rich(para(ltf, first=(i == 0), space_after=4, line=1.1), [("· ", {"color": RED, "bold": True})] + segs, size=12)
    rb, rtf = tb(s, 6.98, 2.46, 5.95, 1.34)
    for i, segs in enumerate(right_bullets):
        rich(para(rtf, first=(i == 0), space_after=4, line=1.1), [("· ", {"color": RED, "bold": True})] + segs, size=12)
    dash_panel(s, 0.38, 3.86, 6.13, 2.02)
    dash_panel(s, 6.82, 3.86, 6.13, 2.02)
    fig_panel(s, left_panel[0], 0.46, 3.92, 5.97, 1.92, left_panel[1], left_panel[2])
    fig_panel(s, right_panel[0], 6.90, 3.92, 5.97, 1.92, right_panel[1], right_panel[2])
    banner(s, banner_segs)
    notes(s, note)
    return s

# ================= P3 背景与意义 I =================
make_dashboard_png()
photo_page(
    0, "研究背景与意义", 3,
    [("氯碱工业以", {}), ("盐和电", {"bold": True, "color": RED}),
     ("为原料，烧碱是国民经济的基础化工原料；2025年我国产能5166万吨/年、表观消费3950万吨。", {})],
    "战略地位与机遇",
    [[("下游覆盖", {}), ("氧化铝28%、化工14%、锂电6%", {"bold": True}), ("等，需求“传统＋新兴”双轮化", {})],
     [("出口411万吨（+33.4%）", {"bold": True}), ("，海外产能退出带来成本优势窗口", {})],
     [("每吨碱副产氢0.025 t", {}), ("——潜在的低碳氢源", {"bold": True})]],
    "困境与约束",
    [[("行业年耗电约", {}), ("1046亿kWh", {"bold": True, "color": RED}), ("，碳排以电力间接为主", {})],
     [("2025年Q4", {}), ("双吨利润−224元", {"bold": True, "color": RED}), ("，亏损出清开启", {})],
     [("双控落地、碳市场2027年前后纳入化工", {"bold": True}), ("——碳成本进入成本曲线", {})]],
    ("li2021_transTJU_p2_x8_969x1157.png", "离子膜电解槽工作原理（阴/阳极与膜）",
     "Li et al., Trans. Tianjin Univ. 2021, 27(3): 202–216, Fig. 1（CC-BY 4.0）"),
    ("strip_dashboard.png", "2025年行业关键数据", "数据来源：百川盈孚，转引自开源证券2026-03研报[46]"),
    [("基础地位＋双碳约束：烧碱行业站在", {}), ("代际切换与绿色转型", {"bold": True}), ("的关口。", {})],
    "【40秒】氯碱工业以盐和电为原料，烧碱是基础化工原料。2025年产能5166万吨、消费3950万吨，出口增长三成多；下游氧化铝、锂电双轮驱动。但另一面：一年耗电1046亿度，四季度双吨利润转负，双控和碳市场正在逼近——基础地位加上双碳约束，行业站在代际切换的关口。")

# ================= P4 背景与意义 II 三代工艺 =================
make_generational_png(); make_gb_png()
photo_page(
    0, "三代工艺，一膜定碱", 4,
    [("一百年里，电解方程式被“改写”三次：汞法、隔膜法退出历史，", {}),
     ("离子膜法成为绝对主流", {"bold": True, "color": RED}), ("。", {})],
    "传统工艺的困境",
    [[("汞法：", {"bold": True}), ("汞阴极高纯碱但汞污染；《水俣公约》2032年禁原生汞开采", {})],
     [("隔膜法：", {"bold": True}), ("石棉隔膜危害、碱浓度低需大量蒸发、电耗高", {})],
     [("现状：", {"bold": True}), ("两者基本退出；GB 21257-2024已不再设隔膜法限额", {})]],
    "离子膜法的优势",
    [[("全氟磺酸/羧酸复合阳膜", {"bold": True}), ("，只让Na⁺(水合)通过、阻挡Cl⁻/OH⁻", {})],
     [("直接产出32%高纯碱，", {}), ("能耗最低、污染小", {"bold": True}), ("，占比超99%", {})],
     [("新版能耗限额国标", {}), ("仅适用离子膜法", {"bold": True, "color": RED}), ("——代际切换完成", {})]],
    ("strip_generational.png", "氯碱工艺代际演进", "整理自Crook 2016、Lakshmanan 2014综述[37][38]"),
    ("strip_gb.png", "GB 21257-2024 液碱能耗限额（kgce/t）", "GB 21257-2024[41]（限额数值以标准原文为准）"),
    [("新版能耗限额国标", {}), ("只认离子膜法", {"bold": True}), ("——绿色化转型从这里起步。", {})],
    "【35秒】这个方程式一百年被改写三次：汞法汞污染退出，隔膜法石棉危害退出，离子膜法用一张全氟阳离子膜直接产出32%高纯碱、能耗最低，占九成九以上。2024年发布的新版能耗限额国标只认离子膜法——代际切换完成，绿色化转型从这里起步。")

# ================= P5 全流程与三个严谨点 =================
s = new_slide()
chrome(s, 1, "全流程与三个严谨点", 5)
lead(s, [("从盐水到固碱，三段串联；", {}), ("严谨写在参数里", {"bold": True, "color": RED}),
         ("——每一步都有不可妥协的窗口与联锁。", {})])
steps = [("① 盐水两次精制", "纯碱/烧碱沉淀Mg²⁺、Ca²⁺→助沉过滤→螯合树脂深度精制"),
         ("② 离子膜电解", "出槽32%烧碱液＋Cl₂＋H₂；淡盐水脱氯后循环"),
         ("③ 蒸发浓缩", "32%→50%→99%固碱/片碱；多效＋MVR＋余热回收"),
         ("④ 包装储存", "片碱/固碱/液碱分规格；氯氢各自加工或外供")]
for i, (t1, t2) in enumerate(steps):
    y = 1.78 + i * 1.02
    sp = rect(s, 0.42, y, 5.75, 0.80, fill=(TINT if i % 2 == 0 else "F4F9FD"), radius=0.10)
    shape_text(sp, [(t1 + "　", {"bold": True, "color": BLUE}), (t2, {"size": 10.5})], size=12, align=PP_ALIGN.LEFT, line=1.05)
    if i < 3:
        ar = s.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(3.1), Inches(y + 0.79), Inches(0.35), Inches(0.22))
        ar.fill.solid(); ar.fill.fore_color.rgb = RGBColor.from_string(MIDBLUE); ar.line.fill.background(); ar.shadow.inherit = False
cards = [("严谨① 精制窗口", "Ca²⁺/Mg²⁺降至μg/L级（螯合树脂）——否则离子膜结垢中毒、寿命骤减"),
         ("严谨② 电压窗口", "理论分解电压≈2.19 V，实际槽电压≈3.0–3.2 V——每降0.1 V都是真金白银的节能"),
         ("严谨③ 安全联锁", "Cl₂/H₂在线分析＋联锁保护——H₂爆炸极限宽达约4%–75%，安全是底线")]
for i, (t1, t2) in enumerate(cards):
    y = 1.78 + i * 1.40
    sp = rect(s, 6.95, y, 5.95, 1.24, fill="F4F9FD", radius=0.10)
    shape_text(sp, [(t1 + "：", {"bold": True, "color": RED}), (t2, {})], size=12, align=PP_ALIGN.LEFT, line=1.12)
banner(s, [("严谨 ＝ 尊重规律", {"bold": True}), ("（热力学与化学计量）＋ 尊重参数", {"bold": True}), ("（窗口与联锁）＋ 尊重标准", {"bold": True}), ("（GB 21257-2024与行业规范）。", {})])
notes(s, "【55秒】全流程三步：盐水要精制两次，钙镁必须降到微克级，否则离子膜中毒；膜电解产出32%碱液、氯气和氢气；再蒸发浓缩到99%固碱。严谨写在参数里：槽电压约3.0到3.2伏，每降0.1伏都是真金白银；氢和氯要在线分析、联锁保护，氢的爆炸极限宽达4%到75%——安全是底线。")

# ================= P6 现状与约束 =================
s = new_slide()
chrome(s, 1, "现状与约束：高耗能、低利润、紧约束", 6)
lead(s, [("2025年行业耗电", {}), ("1046亿kWh", {"bold": True, "color": RED}),
         ("，Q4“双吨利润”却转负为", {}), ("−224元", {"bold": True, "color": RED}),
         ("；双控落地、碳市场扩围在即。", {})])
metrics = [("5166万吨/年", "烧碱总产能（2025年底）"), ("3950万吨", "表观消费量（−1.61%）"),
           ("411万吨", "出口量（＋33.4%）"), ("1046亿kWh", "行业总耗电（2025）")]
for i, (num, lab) in enumerate(metrics):
    x = 0.42 + (i % 2) * 3.10; y = 1.85 + (i // 2) * 1.75
    sp = rect(s, x, y, 2.95, 1.55, fill=(TINT if i % 2 == 0 else "F4F9FD"), radius=0.10)
    tfm = sp.text_frame; tfm.word_wrap = True; tfm.vertical_anchor = MSO_ANCHOR.MIDDLE
    pm = tfm.paragraphs[0]; pm.alignment = PP_ALIGN.CENTER; pm.space_after = Pt(0)
    rich(pm, [(num, {"bold": True, "color": BLUE, "size": 22})])
    pm2 = tfm.add_paragraph(); pm2.alignment = PP_ALIGN.CENTER; pm2.space_before = Pt(5)
    rich(pm2, [(lab, {"size": 11, "color": GRAY})])
bars = [("氧化铝", 28), ("化工", 14), ("印染化纤", 12), ("水处理", 9), ("造纸", 8), ("锂电", 6), ("医药", 5), ("其他", 18)]
bb, btf = tb(s, 6.95, 1.72, 6.0, 0.32)
rich(para(btf, first=True), [("2025年烧碱下游需求结构（%）", {})], size=12.5, bold=True)
for i, (lab, val) in enumerate(bars):
    y = 2.02 + i * 0.36
    lb, ltf = tb(s, 6.95, y, 1.15, 0.34)
    rich(para(ltf, first=True, align=PP_ALIGN.RIGHT), [(lab, {})], size=10.5)
    bw = 3.55 * val / 28.0
    rect(s, 8.20, y + 0.045, bw, 0.26, fill=(BLUE if lab == "氧化铝" else (MIDBLUE if val >= 12 else TINT2)), shape=MSO_SHAPE.RECTANGLE)
    vb, vtf = tb(s, 8.20 + bw + 0.08, y, 0.8, 0.34)
    rich(para(vtf, first=True), [(str(val), {"bold": True, "size": 10.5})])
cit, ctf = tb(s, 6.95, 4.92, 6.0, 0.26)
rich(para(ctf, first=True), [("数据来源：百川盈孚，转引自开源证券2026-03研报[46]", {})], size=9, color=GRAY)
pol = [("2026 碳排双控全面实施", 0.42), ("2027 化工纳入全国碳市场", 4.62), ("2032 水俣公约禁原生汞开采", 8.82)]
for txt, px in pol:
    pill(s, px, 5.24, 4.06, 0.52, txt, fill=TINT, color=DARKBLUE, size=11)
banner(s, [("高耗能＋低利润＋紧约束：", {}), ("绿色化转型不是选择题，是生存题", {"bold": True}),
           ("——2026年起碳排双控全面实施，化工行业计划2027年前后纳入全国碳市场。", {})])
notes(s, "【40秒】这个行业一年耗电1046亿度；2025年四季度双吨利润负224元，烧碱赚的钱填不上PVC的亏。碳排双控2026年起全面实施，化工2027年前后纳入碳市场——碳成本直接进入成本曲线。高耗能、低利润、紧约束：绿色化转型不是选择题，是生存题。")

# ================= P7 五条绿色路径 =================
s = new_slide()
chrome(s, 2, "五条绿色路径：行业的共识议程", 7)
lead(s, [("2026烧碱行业技术年会（宁波，550余名代表、96篇论文）的议题恰好覆盖这五条路径——", {}),
         ("不是理论推演，是行业真实议程", {"bold": True, "color": RED}), ("。", {})])
paths = [("① 电解环节节能", "零极距／DSA涂层／高电流密度＋前沿ODC", "产业化＋攻关"),
         ("② 热集成与蒸发节能", "多效＋MVR／余热回收／夹点分析", "产业化推广"),
         ("③ 废盐资源化", "精制升级／净化回用／杂盐分质利用", "示范应用"),
         ("④ 绿电与副产氢", "需求响应／燃料电池氢／LCA低碳", "示范＋研发"),
         ("⑤ 数字化智能制造", "数字孪生／AI寻优／在线监测预警", "产业化推广")]
for i, (t1, t2, t3) in enumerate(paths):
    x = 0.42 + i * 2.52
    sp = rect(s, x, 1.95, 2.36, 2.55, fill="F4F9FD", radius=0.10)
    tf = sp.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = tf.margin_right = Inches(0.10); tf.margin_top = Inches(0.14)
    p1 = tf.paragraphs[0]; p1.alignment = PP_ALIGN.CENTER
    rich(p1, [(t1, {})], size=13.5, bold=True, color=BLUE)
    p2 = tf.add_paragraph(); p2.alignment = PP_ALIGN.CENTER; p2.space_before = Pt(6); p2.line_spacing = 1.15
    rich(p2, [(t2, {})], size=10.5)
    tagfill = BLUE if t3 == "产业化推广" else (MIDBLUE if t3 in ("产业化＋攻关", "示范＋研发") else TINT2)
    tag = rect(s, x + 0.48, 3.95, 1.40, 0.40, fill=tagfill, radius=0.5)
    shape_text(tag, [(t3, {})], size=9.5, bold=True, color=(DARKBLUE if t3 == "示范应用" else WHITE))
banner(s, [("五条路径分别改写同一个方程式的", {}), ("阴极（ODC）、废物项（废盐）、能源项（绿电）、控制项（数字化）与效率项（节能）", {"bold": True}),
           ("——绿色化是系统工程，不是单点技术。", {})])
notes(s, "【25秒】怎么转？行业共识是五条路径：电解更节能、换热更充分、废盐变宝、电力更绿、工厂更聪明。今年6月行业技术年会的议题恰好就是这五条——不是理论推演，是行业真实议程。")

# ================= P8 ODC（第七页版式） =================
s = new_slide()
chrome(s, 2, "前沿：ODC氧去极化阴极改写阴极", 8)
lead(s, [("阴极由析氢改为氧还原 O₂＋2H₂O＋4e⁻→4OH⁻：理论分解电压", {}),
         ("2.19 V → 0.96 V", {"bold": True, "color": RED}),
         ("，槽电压可降约1 V，节电约25%–30%。", {})])
fig_panel(s, "li2021_transTJU_p5_x118_1774x1008.png", 0.42, 1.78, 6.1, 3.95,
          "析氢阴极(a) vs 氧去极化阴极(b)：理论电压对比",
          "Li et al., Trans. Tianjin Univ. 2021, 27(3): 202–216, Fig. 3（reprinted from ref [38]）", cap_size=12)
fig_panel(s, "gebhard2019_materials_p10_x433_1352x739.png", 6.85, 1.78, 6.05, 3.95,
          "原位中子成像：ODC泛液（flooding）过程",
          "Gebhard et al., Materials 2019, 12(8): 1275, Fig. 7（CC-BY 4.0）", cap_size=12)
banner(s, [("节电25%–30%", {"bold": True}), ("（Moussallem等2008综述口径；最新超低铂阴极比能耗2.83 kWh/kg NaOH，2026）；取舍：", {}),
           ("不产氢、泛液与寿命是瓶颈", {"bold": True}), ("（右图：原位成像看到的泛液）。", {})])
notes(s, "【75秒】最具颠覆性的是改写阴极反应本身——氧去极化阴极ODC：传统阴极用水析氢，ODC改为通氧做氧还原，理论分解电压从约2.2伏降到约1伏，实际槽电压降约1伏，节电25%到30%——被引三百多次的权威综述口径。但取舍要讲清楚：ODC不产氢，和氢经济互斥；气体扩散电极会泛碱、干涸，寿命仍是瓶颈（右图原位中子成像看到的就是泛液过程）。旭化成、迪诺拉仍在推进，国内高校在单原子催化、超低铂阴极上很活跃——大规模产业化在等材料突破。")

# ================= P9 蒸发＋废盐（双虚线面板版式） =================
s = new_slide()
chrome(s, 2, "蒸发热集成与废盐资源化", 9)
lead(s, [("把32%碱蒸到99%固碱，", {}), ("脱掉的水比产品还多", {"bold": True, "color": RED}),
         ("；废盐正从填埋堆存走向", {}), ("回用", {"bold": True, "color": RED}), ("。", {})])
pill(s, 0.72, 1.62, 2.9, 0.44, "蒸发：热集成与节能", size=12)
dash_panel(s, 0.42, 1.78, 12.5, 1.94)
ev_rows = [("条件", "多效蒸发＋热力蒸汽再压缩（TVR），蒸汽驱动；50%→99%固碱走集中碱液炉"),
           ("产物", "片碱/固碱/液碱分规格；余热回收（氯气干燥余热、碱液显热）"),
           ("优/劣势", "MVR以电代汽×绿电耦合减碳显著；需做电价-汽价权衡")]
for i, (t1, t2) in enumerate(ev_rows):
    yy = 2.14 + i * 0.52
    eb, etf = tb(s, 0.72, yy, 6.1, 0.50)
    rich(para(etf, first=True, line=1.1), [("▸ " + t1 + "：", {"bold": True, "color": BLUE, "size": 11.5}), (t2, {"size": 11})])
for i, t1 in enumerate(["32%碱液", "50%碱液", "99%固碱"]):
    bx = 7.10 + i * 1.95
    sp = rect(s, bx, 2.35, 1.55, 0.66, fill=(TINT if i < 2 else BLUE), radius=0.12)
    shape_text(sp, [(t1, {})], size=12, bold=True, color=(DARKBLUE if i < 2 else WHITE))
    if i < 2:
        ar = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(bx + 1.57), Inches(2.55), Inches(0.36), Inches(0.26))
        ar.fill.solid(); ar.fill.fore_color.rgb = RGBColor.from_string(MIDBLUE); ar.line.fill.background(); ar.shadow.inherit = False
sb, stf = tb(s, 7.10, 3.14, 5.6, 0.42)
rich(para(stf, first=True), [("多效＋TVR → 集中碱液炉 → MVR以电代汽（耦合绿电）", {"size": 10.5, "color": GRAY})])
pill(s, 0.72, 3.80, 2.9, 0.44, "废盐：从堆存到回用", size=12)
dash_panel(s, 0.42, 3.92, 12.5, 1.90)
salt_cols = [("现状", ["填埋/堆存为主，环境风险高", "危盐属性，处置成本上升"]),
             ("资源化路径", ["有机物净化回用／杂盐分质利用", "光催化-电催化净化回用于电解", "（Zhou等，2023）"]),
             ("推动力", ["生态环境部固管中心专题（2026年会）", "巨化、镇洋等装置级实践"])]
for i, (head, lines) in enumerate(salt_cols):
    cx = 0.72 + i * 4.13
    hb, htf = tb(s, cx, 4.30, 3.9, 0.36)
    rich(para(htf, first=True), [(head, {"bold": True, "color": DARKBLUE, "size": 12.5})])
    cb2, ctf2 = tb(s, cx, 4.66, 3.9, 1.16)
    for j, ln in enumerate(lines):
        rich(para(ctf2, first=(j == 0), space_after=4, line=1.1), [("· ", {"color": RED, "bold": True}), (ln, {"size": 11})], size=11)
banner(s, [("蒸发环节", {"bold": True}), ("以电代汽、耦合绿电", {"bold": True}),
           ("减碳显著；废盐资源化＝", {}), ("减污＋降本", {"bold": True}), ("是一件事。", {})])
notes(s, "【40秒】第二个战场是蒸发：把32%的碱蒸到99%固碱，脱掉的水比产品还多。多效蒸发加机械蒸汽再压缩，以电代汽，耦合绿电时减碳显著。第三个是废盐：从填埋堆存，到光催化、电催化净化后回用于电解——生态环境部已设专题，巨化、镇洋这些企业已在实践，减污和降本是一件事。")

# ================= P10 绿电氢＋数字化（三栏版式） =================
s = new_slide()
chrome(s, 2, "更绿的电，更聪明的工厂", 10)
lead(s, [("电解负荷有调节弹性（需求响应）；每吨碱副产", {}), ("0.025 t 氢", {"bold": True, "color": RED}),
         ("；从遗传算法到数字孪生，参数开始", {}), ("长眼睛", {"bold": True, "color": RED}), ("。", {})])
cols = [("绿电需求响应", 0.42, ["绿电便宜/碳低时多开、贵时降负荷", "既降电费又减碳", "电解负荷＝柔性负荷，可参与电网调节"]),
        ("副产氢高值化", 4.62, ["每吨碱副产氢0.025 t", "提纯后：燃料电池氢/氢冶金/化工原料", "生命周期评价显示碳足迹较低"]),
        ("数字化智能制造", 8.82, ["2008 遗传算法＋神经网络", "2009 SVM预测槽电压与电流效率", "2026 数字孪生/膜寿命预测/在线监测"])]
cits = ["Roh et al., Appl. Energy 2019; Lerch et al., 2024",
        "Lee et al., Appl. Energy 2018",
        "Chem. Eng. J. 2008 / 2009; 行业年会 2026"]
for k, (head, cx, lines) in enumerate(cols):
    pill(s, cx + 0.85, 1.72, 2.36, 0.44, head, size=12)
    dash_panel(s, cx, 2.00, 4.06, 3.80)
    cb2, ctf2 = tb(s, cx + 0.20, 2.24, 3.66, 2.9)
    for j, ln in enumerate(lines):
        rich(para(ctf2, first=(j == 0), space_after=16, line=1.25), [("· ", {"color": RED, "bold": True}), (ln, {"size": 12})], size=12)
    ib, itf = tb(s, cx + 0.20, 5.30, 3.66, 0.4)
    rich(para(itf, first=True, align=PP_ALIGN.CENTER), [(cits[k], {"italic": True, "name": F_CIT})], size=9.5, color="595959")
banner(s, [("绿电让烧碱更", {}), ("绿", {"bold": True}), ("，数字化让参数", {}), ("长眼睛", {"bold": True}),
           ("——两者都直接贡献于节能与减碳，且已有装置级实践。", {})])
notes(s, "【40秒】第四条，让电更绿：电解负荷有调节弹性，可以做需求响应——研究显示既降电费又减碳；每吨碱副产的0.025吨氢，提纯后是燃料电池氢，生命周期评价显示碳足迹很低。第五条，让工厂更聪明：从2008年遗传算法优化电流效率，到今天数字孪生电解槽、离子膜寿命预测——工艺参数开始'长眼睛'。")

# ================= P11 跨界展望 =================
s = new_slide()
chrome(s, 3, "跨界展望：氯碱的边界正在被改写", 11)
lead(s, [("无膜工艺、氯铁法、低碳锂精炼——", {}), ("顶刊已经给出跨界连线", {"bold": True, "color": RED}), ("。", {})])
fig_panel(s, "hou2018_natcommun_p3_x169_1276x539.png", 0.42, 1.78, 6.1, 3.95,
          "两步法无膜氯碱电解（Step 1 产NaOH/H₂，Step 2 产氯解耦）",
          "Hou et al., Nat. Commun. 2018, 9: 438, Fig. 1（CC-BY 4.0）", cap_size=12)
cross = [("氯碱 → 绿色钢铁", "氯铁法：电解氯气直接炼铁（Noble等，Joule 2024）"),
         ("氯碱 → 低碳锂精炼", "电池级氢氧化锂新路径（Subramanian & de Groot，Appl. Energy 2026）"),
         ("氯碱 → 卤水提锂", "热-switchable溶剂直接提锂（Dach等，Joule 2026）")]
for i, (t1, t2) in enumerate(cross):
    y = 1.80 + i * 1.22
    sp = rect(s, 6.85, y, 6.05, 1.02, fill="F4F9FD", radius=0.10)
    shape_text(sp, [(t1 + "：", {"bold": True, "color": BLUE}), (t2, {})], size=12, align=PP_ALIGN.LEFT, line=1.15)
banner(s, [("“十五五”是碳达峰决胜期——", {}), ("绿色能力就是下一个十年的成本竞争力", {"bold": True}),
           ("；碳市场纳入化工后，低能耗企业卖配额、高能耗企业买配额。", {})])
notes(s, "【25秒】再看远处，氯碱的边界正在被改写：Joule刊出的氯铁法，把氯碱和绿色钢铁接在一起；氯碱法低碳锂精炼的新路径已经出现；无膜工艺、原子级厚度的离子传导膜也在从顶刊走向中试。'十五五'是碳达峰决胜期——绿色能力，就是下一个十年的成本竞争力。")

# ================= P12 结论 =================
s = new_slide()
chrome(s, 3, "结论：三句话", 12)
lead(s, [("三句话收束全篇——回到那一个方程式。", {})], h=0.45)
eq = rect(s, 2.4, 1.70, 8.5, 0.85, fill=TINT, radius=0.12)
shape_text(eq, [("2NaCl + 2H₂O ", {}), ("→(电解)→", {"color": RED, "bold": True}), (" 2NaOH + Cl₂↑ + H₂↑", {})], size=20, bold=True)
labels = [("阴极项", "ODC改写"), ("废物项", "废盐资源化"), ("能源项", "绿电替代"), ("控制项", "数字化")]
for i, (t1, t2) in enumerate(labels):
    x = 0.85 + i * 3.05
    sp = rect(s, x, 2.85, 2.75, 0.85, fill="F4F9FD", radius=0.12)
    shape_text(sp, [(t1 + " → ", {"bold": True, "color": BLUE}), (t2, {})], size=13)
cb, ctf = tb(s, 0.62, 4.00, 12.1, 1.45)
for i, seg in enumerate([
    [("① 严谨是化工的底色", {"bold": True, "color": BLUE}), ("——化学计量、参数窗口、安全联锁、标准边界，不可妥协。", {})],
    [("② 绿色是系统工程", {"bold": True, "color": BLUE}), ("——ODC、废盐、绿电、数字化分别改写方程式的阴极、废物项、能源项与控制项。", {})],
    [("③ 百年氯碱的下一程", {"bold": True, "color": BLUE}), ("，是电化学与新能源、数字技术的深度融合。", {})]]):
    rich(para(ctf, first=(i == 0), space_after=6, line=1.2), seg, size=14)
banner(s, [("靠对规律的敬畏、对路径的重写，", {}), ("这瓶“国民碱”还会继续反应下去", {"bold": True}), ("。", {})], y=5.62, h=0.80)
notes(s, "【35秒】三句话收尾。第一，严谨是化工的底色：化学计量、参数窗口、安全联锁、标准边界，不可妥协。第二，绿色是系统工程——ODC改写阴极，废盐改写废物项，绿电改写能源项，数字化改写控制项。第三，百年氯碱的下一程，是电化学和新能源、数字技术的融合。靠对规律的敬畏、对路径的重写，这瓶'国民碱'还会继续反应下去。")

# ================= P13 参考文献 =================
s = new_slide()
chrome(s, 3, "参考文献（精选；完整56条见汇报文档）", 13, )
refs_l = ["[41] GB 21257-2024 烧碱、聚氯乙烯树脂和甲烷氯化物单位产品能源消耗限额[S]. 2024.",
          "[46] 开源证券化工团队. 氯碱行业深度报告[R/OL]. 2026-03-20.",
          "[48] 中国氯碱工业协会. 2026烧碱行业技术年会[EB/OL]. 2026-06-29.",
          "LI K, et al. Revisiting chlor-alkali electrolyzers[J]. Trans. Tianjin Univ. 2021, 27(3): 202-216.",
          "HO M, et al. A clean and membrane-free chlor-alkali process[J]. Nat. Commun. 2018, 9: 438.",
          "XIAO M, et al. Self-adaptive amorphous CoOxCly electrocatalyst[J]. Nat. Commun. 2023, 14."]
refs_r = ["GEBHARD M, et al. In-operando cell for X-ray and neutron imaging of ODC[J]. Materials 2019, 12(8): 1275.",
          "MOUSALLEM I, et al. Chlor-alkali electrolysis with oxygen depolarized cathodes[J]. J. Appl. Electrochem. 2008, 38: 1177.",
          "NOPUO P S A, et al. Ultralow-Pt carbon cloth cathodes[J]. Chem & Bio Eng. 2026.",
          "SUBRAMANIAN S, DE GROOT M T. Chlor-alkali electrolysis for battery grade LiOH[J]. Appl. Energy 2026, 426: 128755.",
          "NOBLE B B, et al. Electrochemical chlor-iron process[J]. Joule 2024, 8(3): 714-727.",
          "ZHOU H, et al. Photoelectrocatalytic treatment of industrial waste salt[J]. J. Appl. Electrochem. 2023, 53: 963."]
for col, refs in ((0.42, refs_l), (6.75, refs_r)):
    bx, tf = tb(s, col, 1.80, 6.15, 3.7)
    for i, rtxt in enumerate(refs):
        rich(para(tf, first=(i == 0), space_after=8, line=1.12), [(rtxt, {})], size=9.5)
banner(s, [("图注中标注CC-BY的文献为开放获取，图按其许可复用并注明出处；", {}),
           ("闭刊文献只引数据与观点，不截取原图", {"bold": True}), ("。", {})], y=5.62, h=0.80)
notes(s, "参考文献页不念；被问文献时指此页并说明完整清单在汇报文档第五部分（56条，DOI经Crossref核验）。")

# ================= Q&A：模板结尾页文字替换＋移到最后 =================
qa = prs.slides[12]
for sh in qa.shapes:
    if sh.has_text_frame:
        t = sh.text_frame.text
        if "谢" in t and "观" in t:
            set_shape_text(sh, "欢迎提问・批评指正", size=40, bold=True, color=WHITE, font=F_HEAD)
        elif t.strip() == "Thanks":
            set_shape_text(sh, "严谨是底色，绿色是方向", size=16, bold=True, color=WHITE)
# 删除模板内容页 T3-T12（放在内容页添加之后，避免part重名）
sldIdLst = prs.slides._sldIdLst
for idx in sorted([2, 3, 4, 5, 6, 7, 8, 9, 10, 11], reverse=True):
    sid0 = sldIdLst[idx]
    prs.part.drop_rel(sid0.get(qn("r:id")))
    sldIdLst.remove(sid0)
sid = sldIdLst[2]
sldIdLst.remove(sid)
sldIdLst.append(sid)

prs.save(OUT)
print("SAVED:", OUT)
print("slides:", len(prs.slides._sldIdLst))