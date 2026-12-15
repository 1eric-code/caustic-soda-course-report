# -*- coding: utf-8 -*-
"""烧碱工艺课程汇报 PPT 生成器：科大蓝模板 + 汇总版四段式版式。
版式规范（用户指定）：顶端标题条 → 引导文字（问题/痛点）→ 双图面板（图+小字引用）→ 结论条 → 页码。
"""
import copy, os
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

WS = r"C:\Users\18397\AppData\Roaming\tokenworks-desktop-harness\imported-workspaces\27b734eb498dc6a6"
TPL = r"C:\Users\18397\Downloads\1-科大蓝（蓝白相间）.pptx"
FIGS = os.path.join(WS, "figs")
OUT = os.path.join(WS, "烧碱生产工艺的严谨与绿色化转型-课程汇报.pptx")

BLUE = "034EA1"; LIGHT = "E1EFFB"; RED = "C00000"; DARK = "262626"; GRAY = "7F7F7F"
WHITE = "FFFFFF"; MIDBLUE = "2E75B6"; PALE = "F4F9FD"

prs = Presentation(TPL)
# ---- 删除模板自带13页（含防盗水印形状）----
sldIdLst = prs.slides._sldIdLst
for sldId in list(sldIdLst):
    rId = sldId.get(qn("r:id"))
    prs.part.drop_rel(rId)
    sldIdLst.remove(sldId)
BLANK = prs.slide_masters[0].slide_layouts[2]  # 空白版式
# 移除空白版式左上角模板装饰方块（避免在封面/Q&A页露出）
for _shp in list(BLANK.shapes):
    if _shp.name.startswith("组合"):
        _shp._element.getparent().remove(_shp._element)


def set_font(run, size, bold=False, color=DARK, name="微软雅黑"):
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
    tf.margin_top = tf.margin_bottom = Inches(0.03)
    return box, tf


def para(tf, first=False, align=PP_ALIGN.LEFT, space_after=2, line=None):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    p.alignment = align
    p.space_after = Pt(space_after)
    if line:
        p.line_spacing = line
    return p


def rich(p, segs, size=14, bold=False, color=DARK):
    """segs: list of (text, {bold,color,size}) 或 str"""
    for seg in segs:
        if isinstance(seg, str):
            seg = (seg, {})
        txt, opt = seg
        r = p.add_run(); r.text = txt
        set_font(r, opt.get("size", size), opt.get("bold", bold), opt.get("color", color))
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


def shape_text(sp, segs, size=14, bold=False, color=DARK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line=None):
    tf = sp.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.08)
    tf.margin_top = tf.margin_bottom = Inches(0.03)
    p = tf.paragraphs[0]; p.alignment = align; p.space_after = Pt(0)
    if line:
        p.line_spacing = line
    rich(p, segs, size=size, bold=bold, color=color)
    return sp


def title_bar(slide, text, size=20):
    sp = rect(slide, 0.15, 0.16, 7.6, 0.71, fill=BLUE, radius=0.18)
    shape_text(sp, [(text, {})], size=size, bold=True, color=WHITE, align=PP_ALIGN.LEFT)
    slide.shapes.add_picture(os.path.join(FIGS, "logo_ustc.png"), Inches(9.17), Inches(0.19), width=Inches(3.88))


NAV = ["01  背景与严谨", "02  现状与约束", "03  绿色路径", "04  案例与展望"]


def nav_pills(slide, active):
    for i, t in enumerate(NAV):
        x = 0.01 + i * 3.33
        fill = BLUE if i == active else LIGHT
        col = WHITE if i == active else BLUE
        sp = rect(slide, x, 6.79, 3.31, 0.71, fill=fill, radius=0.35)
        shape_text(sp, [(t, {})], size=13, bold=(i == active), color=col)


def lead(slide, segs, y=1.0, h=0.62, size=14):
    box, tf = tb(slide, 0.42, y, 12.5, h)
    p = para(tf, first=True, line=1.15)
    rich(p, segs, size=size)
    return box


def concl(slide, segs, y=5.62, h=0.88, size=14):
    sp = rect(slide, 0.42, y, 12.05, h, fill=LIGHT, radius=0.10)
    shape_text(sp, segs, size=size, color=DARK, align=PP_ALIGN.LEFT, line=1.15)
    return sp


def fig_panel(slide, img, x, y, w, h, caption, citation, cap_size=12, cit_size=9):
    """图面板：标题(粗) → 图等比缩放居中 → 引用小字"""
    box, tf = tb(slide, x, y, w, 0.32)
    p = para(tf, first=True, align=PP_ALIGN.CENTER)
    rich(p, [(caption, {})], size=cap_size, bold=True, color=DARK)
    # 图片等比放入 (x, y+0.34, w, h-0.34-0.30)
    aw, ah = w, h - 0.64
    path = img if os.path.isabs(img) else os.path.join(FIGS, img)
    with Image.open(path) as im:
        iw, ih = im.size
    scale = min(aw / iw, ah / ih)
    dw, dh = iw * scale, ih * scale
    px = x + (w - dw) / 2
    py = y + 0.34 + (ah - dh) / 2
    slide.shapes.add_picture(path, Inches(px), Inches(py), width=Inches(dw))
    cbox, ctf = tb(slide, x, y + h - 0.30, w, 0.28)
    p = para(c_tf := ctf, first=True, align=PP_ALIGN.CENTER)
    rich(p, [(citation, {})], size=cit_size, color=GRAY)


def pagenum(slide, n):
    box, tf = tb(slide, 12.44, 6.40, 0.7, 0.31)
    p = para(tf, first=True, align=PP_ALIGN.RIGHT)
    rich(p, [(f"{n:02d}", {})], size=11, color=GRAY)


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def new_slide():
    return prs.slides.add_slide(BLANK)


# ================= S1 封面 =================
s = new_slide()
band = rect(s, 0, 1.55, 13.33, 2.9, fill=BLUE, shape=MSO_SHAPE.RECTANGLE)
shape_text(band, [("烧碱生产工艺的严谨与绿色化转型", {})], size=38, bold=True, color=WHITE, line=1.2)
sub, sutf = tb(s, 1.2, 3.55, 10.93, 0.5)
p = para(sutf, first=True, align=PP_ALIGN.CENTER)
rich(p, [("—— 化学工艺学课程汇报：从离子膜电解到“双碳”路径 ——", {})], size=16, color="DCE9F7")
info, infotf = tb(s, 1.2, 4.75, 10.93, 0.5)
p = para(infotf, first=True, align=PP_ALIGN.CENTER)
rich(p, [("汇报人：＿＿＿　指导教师：＿＿＿　2026年12月", {})], size=14, color=GRAY)
s.shapes.add_picture(os.path.join(FIGS, "logo_ustc.png"), Inches(9.17), Inches(0.19), width=Inches(3.88))
notes(s, "【10秒】大家好，我汇报的题目是《烧碱生产工艺的严谨与绿色化转型》。电解食盐水是我们中学就学过的反应，但把它做成五千万吨级的产业、并在双碳时代继续活下去，背后是一整套严谨的工程体系和一场正在发生的绿色转型。")

# ================= S2 方程式锚点 =================
s = new_slide()
title_bar(s, "一个方程式定义氯碱")
nav_pills(s, 0); pagenum(s, 2)
lead(s, [("电解饱和食盐水得到", {}), ("烧碱、氯气和氢气", {"bold": True, "color": RED}),
         ("——氯碱工业一切技术的起点。注意联产比：", {}),
         ("每产1吨烧碱联产0.886吨氯气、0.025吨氢气", {"bold": True}),
         ("，与化学计量分毫不差。", {})])
fig_panel(s, "li2021_transTJU_p2_x8_969x1157.png", 0.42, 1.72, 5.6, 3.8,
          "离子膜电解槽工作原理（阴/阳极与膜）",
          "Li et al., Trans. Tianjin Univ. 2021, 27(3): 202–216, Fig. 1（CC-BY 4.0）")
eq = rect(s, 6.5, 1.85, 6.4, 1.05, fill=LIGHT, radius=0.10)
shape_text(eq, [("2NaCl + 2H₂O ", {}), ("→(电解)→", {"color": RED, "bold": True}), (" 2NaOH + Cl₂↑ + H₂↑", {})], size=19, bold=True, color=DARK)
ratio = rect(s, 6.5, 3.10, 6.4, 1.30, fill=PALE, line_color="BDD7EE", radius=0.10)
shape_text(ratio, [("1 t NaOH  ↔  0.886 t Cl₂ ＋ 0.025 t H₂", {})], size=15, bold=True, color=DARK)
rbox, rtf = tb(s, 6.6, 3.90, 6.2, 0.45)
rp = para(rtf, first=True, align=PP_ALIGN.CENTER)
rich(rp, [("理论质量比 NaCl∶NaOH∶Cl₂∶H₂ ＝ 1.461∶1∶0.886∶0.025", {})], size=11, color=GRAY)
cb = rect(s, 6.5, 4.60, 6.4, 0.92, fill=LIGHT, radius=0.10)
shape_text(cb, [("联产耦合 → ", {}), ("氯碱平衡", {"bold": True, "color": RED}), ("：碱多氯必多，氯卖不掉就得压碱负荷（“以碱定氯”）", {})], size=13, align=PP_ALIGN.LEFT, line=1.15)
concl(s, [("氯碱工业天生是“绑定”的产业——", {}), ("氯碱平衡", {"bold": True, "color": RED}),
          ("是工艺调度与绿色转型的第一约束；后面所有技术，都在这一个方程式的框架里展开。", {})])
notes(s, "【55秒】电解饱和食盐水，得到烧碱、氯气和氢气。请注意这个比例：每吨烧碱联产0.886吨氯气、0.025吨氢气，和化学计量分毫不差。这决定了氯碱工业天生是'绑定'的产业：碱多氯必多，氯卖不掉就得压碱负荷，这就是氯碱平衡。左图是离子膜电解槽的工作原理示意（文献Fig.1）：阴极产氢、阳极产氯、钠离子穿膜成碱。")

# ================= S3 三代工艺 =================
s = new_slide()
title_bar(s, "三代工艺，一膜定碱")
nav_pills(s, 0); pagenum(s, 3)
lead(s, [("一百年里，电解方程式被“改写”了三次：", {}),
         ("汞法、隔膜法退出历史，离子膜法成为绝对主流", {"bold": True, "color": RED}), ("。", {})])
rows = [
    ["工艺", "关键分隔部件", "碱液与能耗", "环境问题与现状"],
    ["汞法", "汞阴极", "高纯碱、能耗高", "汞污染 → 已淘汰"],
    ["隔膜法", "石棉隔膜", "碱浓度低需大量蒸发、电耗高", "石棉危害 → 基本退出"],
    ["离子膜法", "全氟磺酸/羧酸复合阳膜", "32%高纯碱、能耗最低", "污染小 → 主流（占比＞99%）"],
]
tbl = s.shapes.add_table(4, 4, Inches(0.42), Inches(1.75), Inches(12.05), Inches(2.6)).table
tbl.columns[0].width = Inches(1.5); tbl.columns[1].width = Inches(2.9)
tbl.columns[2].width = Inches(3.75); tbl.columns[3].width = Inches(3.9)
for ri, row in enumerate(rows):
    for ci, val in enumerate(row):
        cell = tbl.cell(ri, ci)
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor.from_string(BLUE if ri == 0 else (PALE if ri % 2 else WHITE))
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.margin_left = cell.margin_right = Inches(0.08)
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER if ri == 0 else PP_ALIGN.LEFT
        r = p.add_run(); r.text = val
        set_font(r, 12.5, bold=(ri == 0), color=(WHITE if ri == 0 else DARK))
gb = rect(s, 0.42, 4.55, 12.05, 0.62, fill=PALE, line_color="BDD7EE", radius=0.10)
shape_text(gb, [("GB 21257-2024《烧碱、聚氯乙烯树脂和甲烷氯化物单位产品能源消耗限额》（2025-05-01实施）：适用范围仅离子膜电解法烧碱", {})], size=12, color=DARK)
concl(s, [("新版能耗限额国标", {}), ("只认离子膜法", {"bold": True, "color": RED}),
          ("——行业完成代际切换；《水俣公约》2032年禁原生汞开采，进一步锁死汞法退路。绿色化转型从这里起步。", {})])
notes(s, "【40秒】这个方程式一百年里被改写了三次：汞法汞污染，退出历史；隔膜法石棉危害、电耗高，基本退出；离子膜法用一张全氟阳离子膜，只让钠离子通过，直接产出32%的高纯碱，能耗最低，如今占我国产量九成九以上。2024年发布的新版能耗限额国标GB 21257-2024，适用范围里只写了离子膜法。")

# ================= S4 全流程与三个严谨点 =================
s = new_slide()
title_bar(s, "全流程与三个严谨点")
nav_pills(s, 0); pagenum(s, 4)
lead(s, [("从盐水到固碱，三段串联；", {}), ("严谨写在参数里", {"bold": True, "color": RED}),
         ("——每一步都有不可妥协的窗口与联锁。", {})])
steps = [
    ("① 盐水两次精制", "纯碱/烧碱沉淀Mg²⁺、Ca²⁺ → 助沉过滤 → 螯合树脂深度精制"),
    ("② 离子膜电解", "出槽32%烧碱液 ＋ Cl₂ ＋ H₂；淡盐水脱氯后循环"),
    ("③ 蒸发浓缩", "32% → 50% → 99%固碱/片碱；多效＋MVR＋余热回收"),
    ("④ 包装储存", "片碱/固碱/液碱分规格；氯氢各自加工或外供"),
]
for i, (t1, t2) in enumerate(steps):
    y = 1.78 + i * 0.92
    sp = rect(s, 0.42, y, 5.75, 0.72, fill=(LIGHT if i % 2 == 0 else PALE), line_color="BDD7EE", radius=0.12)
    shape_text(sp, [(t1 + "　", {"bold": True, "color": BLUE}), (t2, {"size": 10.5, "color": DARK})],
               size=12, align=PP_ALIGN.LEFT, line=1.05)
    if i < 3:
        ar = s.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(3.1), Inches(y + 0.70), Inches(0.35), Inches(0.24))
        ar.fill.solid(); ar.fill.fore_color.rgb = RGBColor.from_string(MIDBLUE); ar.line.fill.background(); ar.shadow.inherit = False
sd, sdf = tb(s, 6.30, 1.85, 0.5, 3.6)
for txt in ["副线：", "淡盐水", "脱氯", "回用", "废盐", "余热"]:
    p = para(sdf, first=(txt == "副线："), align=PP_ALIGN.CENTER, space_after=6)
    rich(p, [(txt, {})], size=9.5, color=GRAY)
cards = [
    ("严谨① 精制窗口", "Ca²⁺/Mg²⁺ 降至 μg/L 级（螯合树脂）——否则离子膜结垢中毒、寿命骤减"),
    ("严谨② 电压窗口", "理论分解电压≈2.19 V，实际槽电压≈3.0–3.2 V——每降0.1 V都是真金白银的节能"),
    ("严谨③ 安全联锁", "Cl₂/H₂ 在线分析＋联锁保护——H₂爆炸极限宽达约4%–75%，安全是底线"),
]
for i, (t1, t2) in enumerate(cards):
    y = 1.78 + i * 1.28
    sp = rect(s, 6.95, y, 5.95, 1.10, fill=PALE, line_color="BDD7EE", radius=0.10)
    shape_text(sp, [(t1 + "：", {"bold": True, "color": RED}), (t2, {})], size=12, align=PP_ALIGN.LEFT, line=1.12)
concl(s, [("严谨 ＝ 尊重规律", {"bold": True, "color": BLUE}), ("（热力学与化学计量）＋ 尊重参数", {"bold": True, "color": BLUE}),
          ("（窗口与联锁）＋ 尊重标准", {"bold": True, "color": BLUE}), ("（GB 21257-2024与行业规范）。", {})])
notes(s, "【55秒】全流程三步：盐水要精制两次，钙镁必须降到微克级，否则离子膜中毒、寿命骤减；膜电解产出32%碱液、氯气和氢气；再蒸发浓缩到99%固碱。这套工艺的严谨写在参数里：槽电压约3.0到3.2伏，每降低0.1伏都是真金白银的节能；氢和氯要在线分析、联锁保护，因为氢的爆炸极限宽达4%到75%——安全是氯碱工艺不可妥协的底线。")

# ================= S5 现状与约束 =================
s = new_slide()
title_bar(s, "现状与约束：高耗能、低利润、紧约束")
nav_pills(s, 1); pagenum(s, 5)
lead(s, [("2025年行业耗电", {}), ("1046亿kWh", {"bold": True, "color": RED}),
         ("，Q4“双吨利润”", {"bold": True}), ("却转负为", {}), ("−224元", {"bold": True, "color": RED}),
         ("；双控落地、碳市场扩围在即。", {})])
metrics = [
    ("5166万吨/年", "烧碱总产能（2025年底）"),
    ("3950万吨", "表观消费量（−1.61%）"),
    ("411万吨", "出口量（＋33.4%）"),
    ("1046亿kWh", "行业总耗电（2025）"),
]
for i, (num, lab) in enumerate(metrics):
    x = 0.42 + (i % 2) * 3.10; y = 1.85 + (i // 2) * 1.75
    sp = rect(s, x, y, 2.95, 1.55, fill=LIGHT if i % 2 == 0 else PALE, line_color="BDD7EE", radius=0.10)
    tfm = sp.text_frame; tfm.word_wrap = True; tfm.vertical_anchor = MSO_ANCHOR.MIDDLE
    tfm.margin_left = tfm.margin_right = Inches(0.08)
    pm = tfm.paragraphs[0]; pm.alignment = PP_ALIGN.CENTER; pm.space_after = Pt(0)
    rich(pm, [(num, {"bold": True, "color": BLUE, "size": 22})])
    pm2 = tfm.add_paragraph(); pm2.alignment = PP_ALIGN.CENTER; pm2.space_before = Pt(5)
    rich(pm2, [(lab, {"size": 11, "color": GRAY})])
bars = [("氧化铝", 28), ("化工", 14), ("印染化纤", 12), ("水处理", 9), ("造纸", 8), ("锂电", 6), ("医药", 5), ("其他", 18)]
bp, btf = tb(s, 6.95, 1.72, 6.0, 0.32)
rich(para(btf, first=True), [("2025年烧碱下游需求结构（%）", {})], size=12.5, bold=True)
maxw = 3.55
for i, (lab, val) in enumerate(bars):
    y = 2.08 + i * 0.40
    lb, ltf = tb(s, 6.95, y, 1.15, 0.34)
    rich(para(ltf, first=True, align=PP_ALIGN.RIGHT), [(lab, {})], size=10.5)
    bw = maxw * val / 28.0
    rect(s, 8.20, y + 0.045, bw, 0.26, fill=(BLUE if lab in ("氧化铝",) else (MIDBLUE if val >= 12 else "9DC3E6")), shape=MSO_SHAPE.RECTANGLE)
    vb, vtf = tb(s, 8.20 + bw + 0.08, y, 0.8, 0.34)
    rich(para(vtf, first=True), [(str(val), {"bold": True, "color": DARK, "size": 10.5})], size=10.5)
cit, ctf = tb(s, 6.95, 5.26, 6.0, 0.26)
rich(para(ctf, first=True), [("数据来源：百川盈孚，转引自开源证券2026-03研报[46]", {})], size=9, color=GRAY)
concl(s, [("高耗能＋低利润＋紧约束：", {}), ("绿色化转型不是选择题，是生存题", {"bold": True, "color": RED}),
          ("——2026年起碳排双控全面实施，化工行业计划2027年前后纳入全国碳市场。", {})])
notes(s, "【40秒】这个行业什么体量？一年耗电1046亿度。什么处境？2025年四季度行业'双吨利润'负224元，烧碱赚的钱填不上PVC的亏。什么趋势？碳排双控2026年起全面实施，化工行业2027年前后要纳入全国碳市场——碳成本将直接进入成本曲线。高耗能、低利润、紧约束，绿色化转型不是选择题，是生存题。")

# ================= S6 五条绿色路径 =================
s = new_slide()
title_bar(s, "五条绿色路径：行业的共识议程")
nav_pills(s, 2); pagenum(s, 6)
lead(s, [("2026烧碱行业技术年会（宁波，550余名代表、96篇论文）的议题恰好覆盖这五条路径——", {}),
         ("不是理论推演，是行业真实议程", {"bold": True, "color": RED}), ("。", {})])
paths = [
    ("① 电解环节节能", "零极距／DSA涂层／高电流密度＋前沿ODC", "产业化＋攻关"),
    ("② 热集成与蒸发节能", "多效＋MVR／余热回收／夹点分析", "产业化推广"),
    ("③ 废盐资源化", "精制升级／净化回用／杂盐分质利用", "示范应用"),
    ("④ 绿电与副产氢", "需求响应／燃料电池氢／LCA低碳", "示范＋研发"),
    ("⑤ 数字化智能制造", "数字孪生／AI寻优／在线监测预警", "产业化推广"),
]
for i, (t1, t2, t3) in enumerate(paths):
    x = 0.42 + i * 2.52
    sp = rect(s, x, 1.95, 2.36, 2.55, fill=PALE, line_color="BDD7EE", radius=0.10)
    tf = sp.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = tf.margin_right = Inches(0.10); tf.margin_top = Inches(0.14)
    p1 = tf.paragraphs[0]; p1.alignment = PP_ALIGN.CENTER
    rich(p1, [(t1, {})], size=13.5, bold=True, color=BLUE)
    p2 = tf.add_paragraph(); p2.alignment = PP_ALIGN.CENTER; p2.space_before = Pt(6); p2.line_spacing = 1.15
    rich(p2, [(t2, {})], size=10.5, color=DARK)
    tag = rect(s, x + 0.48, 3.95, 1.40, 0.40, fill=(BLUE if "产业化推广" == t3 else (MIDBLUE if t3 in ("产业化＋攻关", "示范＋研发") else "9DC3E6")), radius=0.5)
    shape_text(tag, [(t3, {})], size=9.5, bold=True, color=WHITE)
concl(s, [("五条路径分别改写同一个方程式的", {}), ("阴极（ODC）、废物项（废盐）、能源项（绿电）、控制项（数字化）与效率项（节能）", {"bold": True, "color": RED}),
          ("——绿色化是系统工程，不是单点技术。", {})])
notes(s, "【25秒】怎么转？行业共识是五条路径：电解更节能、换热更充分、废盐变宝、电力更绿、工厂更聪明。今年6月行业技术年会的议题恰好就是这五条——不是理论推演，是行业真实议程。每条路径标注了成熟度：哪些已产业化、哪些在示范、哪些还在攻关。")

# ================= S7 ODC =================
s = new_slide()
title_bar(s, "前沿：ODC氧去极化阴极改写阴极")
nav_pills(s, 2); pagenum(s, 7)
lead(s, [("阴极由析氢改为氧还原 O₂＋2H₂O＋4e⁻→4OH⁻：理论分解电压", {}),
         ("2.19 V → 0.96 V", {"bold": True, "color": RED}),
         ("，槽电压可降约1 V，节电约25%–30%。", {})])
fig_panel(s, "li2021_transTJU_p5_x118_1774x1008.png", 0.42, 1.72, 6.1, 3.8,
          "析氢阴极(a) vs 氧去极化阴极(b)：理论电压对比",
          "Li et al., Trans. Tianjin Univ. 2021, 27(3): 202–216, Fig. 3（reprinted from ref [38]）")
fig_panel(s, "gebhard2019_materials_p10_x433_1352x739.png", 6.85, 1.72, 6.05, 3.8,
          "原位中子成像：ODC泛液（flooding）过程",
          "Gebhard et al., Materials 2019, 12(8): 1275, Fig. 7（CC-BY 4.0）")
concl(s, [("节电25%–30%", {"bold": True, "color": RED}),
          ("（Moussallem等2008综述口径；最新超低铂阴极比能耗2.83 kWh/kg NaOH，2026）；取舍：", {}),
          ("不产氢、泛液与寿命是瓶颈", {"bold": True}), ("（右图：原位成像看到的泛液）。", {})])
notes(s, "【75秒】先看成熟节能：零极距、尺寸稳定阳极、高电流密度，组合拳已经产业化。但最具颠覆性的，是改写阴极反应本身——氧去极化阴极ODC。传统阴极用水析氢；ODC改为通入氧气做氧还原，理论分解电压从约2.2伏降到约1伏，实际槽电压能降约1伏，节电25%到30%——这是被引三百多次的权威综述给出的口径。但取舍要讲清楚：ODC不产氢，和氢经济路线互斥；气体扩散电极会泛碱、干涸，寿命仍是瓶颈。旭化成、迪诺拉这些国际巨头仍在推进，国内高校在单原子催化、超低铂阴极上很活跃——大规模产业化，在等材料的突破。")

# ================= S8 蒸发＋废盐 =================
s = new_slide()
title_bar(s, "蒸发热集成与废盐资源化")
nav_pills(s, 2); pagenum(s, 8)
lead(s, [("把32%碱蒸到99%固碱，", {}), ("脱掉的水比产品还多", {"bold": True, "color": RED}),
         ("；废盐正从填埋堆存走向“回用”。", {})])
evap = [
    ("32% → 50%", "多效蒸发＋热力蒸汽再压缩（TVR），蒸汽驱动"),
    ("50% → 99%固碱", "集中碱液炉终浓缩；片碱/固碱成型"),
    ("节能开关", "MVR以电代汽×绿电耦合减碳显著；需做电价-汽价权衡"),
]
for i, (t1, t2) in enumerate(evap):
    y = 1.80 + i * 1.15
    sp = rect(s, 0.42, y, 5.9, 0.95, fill=(LIGHT if i == 2 else PALE), line_color="BDD7EE", radius=0.10)
    shape_text(sp, [(t1 + "：", {"bold": True, "color": BLUE}), (t2, {})], size=12, align=PP_ALIGN.LEFT, line=1.12)
salt = [
    ("现状", "填埋/堆存为主，环境风险高（危盐属性）"),
    ("资源化路径", "有机物净化回用／杂盐分质利用／光催化-电催化净化回用于电解"),
    ("推动力", "生态环境部固管中心专题（2026年会）；巨化、镇洋等已在实践"),
]
for i, (t1, t2) in enumerate(salt):
    y = 1.80 + i * 1.15
    sp = rect(s, 6.75, y, 6.15, 0.95, fill=(LIGHT if i == 1 else PALE), line_color="BDD7EE", radius=0.10)
    shape_text(sp, [(t1 + "：", {"bold": True, "color": BLUE}), (t2, {})], size=12, align=PP_ALIGN.LEFT, line=1.12)
concl(s, [("蒸发环节", {"bold": True}), ("以电代汽、耦合绿电", {"bold": True, "color": RED}),
          ("减碳显著；废盐资源化＝", {}), ("减污＋降本", {"bold": True, "color": RED}), ("是一件事（Zhou等，2023，J. Appl. Electrochem.）。", {})])
notes(s, "【40秒】第二个战场是蒸发：把32%的碱蒸到99%固碱，脱掉的水比产品还多。多效蒸发加机械蒸汽再压缩，以电代汽，耦合绿电时减碳显著。第三个是废盐：从填埋堆存，到光催化、电催化净化后回用于电解——生态环境部已设专题，巨化、镇洋这些企业已在实践，减污和降本是一件事。")

# ================= S9 绿电氢＋数字化 =================
s = new_slide()
title_bar(s, "更绿的电，更聪明的工厂")
nav_pills(s, 2); pagenum(s, 9)
lead(s, [("电解负荷有调节弹性（需求响应）；每吨碱副产", {}), ("0.025 t 氢", {"bold": True, "color": RED}),
         ("；从遗传算法到数字孪生，参数开始“长眼睛”。", {})])
gp = [
    ("需求响应", "绿电便宜/碳低时多开、贵时降负荷——既降电费又减碳（Roh等2019；Lerch等2024，Appl. Energy）"),
    ("副产氢高值化", "提纯后作燃料电池氢/氢冶金/化工原料；生命周期评价显示碳足迹较低（Lee等2018）"),
]
for i, (t1, t2) in enumerate(gp):
    y = 1.80 + i * 1.60
    sp = rect(s, 0.42, y, 5.9, 1.40, fill=PALE, line_color="BDD7EE", radius=0.10)
    shape_text(sp, [(t1 + "：", {"bold": True, "color": BLUE}), (t2, {})], size=12, align=PP_ALIGN.LEFT, line=1.18)
tl = [("2008", "遗传算法＋神经网络优化零极距槽电流效率（Chem. Eng. J.）"),
      ("2009", "支持向量机预测槽电压与电流效率（Chem. Eng. J.）"),
      ("2026", "数字孪生电解槽／离子膜寿命预测／在线监测（行业年会）")]
rect(s, 7.05, 1.95, 0.06, 3.10, fill=MIDBLUE, shape=MSO_SHAPE.RECTANGLE)
for i, (yr, txt) in enumerate(tl):
    y = 1.85 + i * 1.10
    dot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(6.93), Inches(y + 0.10), Inches(0.30), Inches(0.30))
    dot.fill.solid(); dot.fill.fore_color.rgb = RGBColor.from_string(BLUE); dot.line.color.rgb = RGBColor.from_string(WHITE); dot.line.width = Pt(1.5); dot.shadow.inherit = False
    yb, ytf = tb(s, 6.30, y + 0.08, 0.62, 0.34)
    rich(para(ytf, first=True, align=PP_ALIGN.RIGHT), [(yr, {"bold": True, "color": BLUE, "size": 12})], size=12)
    xb, xtf = tb(s, 7.45, y, 5.45, 1.0)
    rich(para(xtf, first=True, line=1.12), [(txt, {})], size=11.5)
concl(s, [("绿电让烧碱更", {}), ("绿", {"bold": True, "color": BLUE}), ("，数字化让参数", {}), ("长眼睛", {"bold": True, "color": BLUE}),
          ("——两者都直接贡献于节能与减碳，且已有装置级实践。", {})])
notes(s, "【40秒】第四条，让电更绿：电解负荷有调节弹性，可以做需求响应——研究显示既降电费又减碳；每吨碱副产的0.025吨氢，提纯后是燃料电池氢，生命周期评价显示碳足迹很低。第五条，让工厂更聪明：从2008年用遗传算法优化电流效率，到今天数字孪生电解槽、离子膜寿命预测——工艺参数开始'长眼睛'。")

# ================= S10 跨界展望 =================
s = new_slide()
title_bar(s, "跨界展望：氯碱的边界正在被改写")
nav_pills(s, 3); pagenum(s, 10)
lead(s, [("无膜工艺、氯铁法、低碳锂精炼——", {}), ("顶刊已经给出跨界连线", {"bold": True, "color": RED}), ("。", {})])
fig_panel(s, "hou2018_natcommun_p3_x169_1276x539.png", 0.42, 1.72, 6.1, 3.8,
          "两步法无膜氯碱电解（Step 1 产NaOH/H₂，Step 2 产氯解耦）",
          "Hou et al., Nat. Commun. 2018, 9: 438, Fig. 1（CC-BY 4.0）")
cross = [
    ("氯碱 → 绿色钢铁", "氯铁法：电解氯气直接炼铁（Noble等，Joule 2024）"),
    ("氯碱 → 低碳锂精炼", "电池级氢氧化锂新路径（Subramanian & de Groot，Appl. Energy 2026）"),
    ("氯碱 → 卤水提锂", "热-switchable溶剂直接提锂（Dach等，Joule 2026）"),
]
for i, (t1, t2) in enumerate(cross):
    y = 1.80 + i * 1.22
    sp = rect(s, 6.85, y, 6.05, 1.02, fill=PALE, line_color="BDD7EE", radius=0.10)
    shape_text(sp, [(t1 + "：", {"bold": True, "color": BLUE}), (t2, {})], size=12, align=PP_ALIGN.LEFT, line=1.15)
concl(s, [("“十五五”是碳达峰决胜期——", {}), ("绿色能力就是下一个十年的成本竞争力", {"bold": True, "color": RED}),
          ("；碳市场纳入化工后，低能耗企业卖配额、高能耗企业买配额。", {})])
notes(s, "【25秒】再看远处，氯碱的边界正在被改写：Joule刊出的氯铁法，把氯碱和绿色钢铁接在一起；氯碱法低碳锂精炼的新路径已经出现；无膜工艺、原子级厚度的离子传导膜也在从顶刊走向中试。'十五五'是碳达峰决胜期——绿色能力，就是下一个十年的成本竞争力。")

# ================= S11 结论 =================
s = new_slide()
title_bar(s, "结论：三句话")
nav_pills(s, 3); pagenum(s, 11)
lead(s, [("三句话收束全篇——回到那一个方程式。", {})], h=0.45)
eq = rect(s, 2.4, 1.70, 8.5, 0.85, fill=LIGHT, radius=0.12)
shape_text(eq, [("2NaCl + 2H₂O ", {}), ("→(电解)→", {"color": RED, "bold": True}), (" 2NaOH + Cl₂↑ + H₂↑", {})], size=20, bold=True)
labels = [("阴极项", "ODC改写"), ("废物项", "废盐资源化"), ("能源项", "绿电替代"), ("控制项", "数字化")]
for i, (t1, t2) in enumerate(labels):
    x = 0.85 + i * 3.05
    sp = rect(s, x, 2.85, 2.75, 0.85, fill=PALE, line_color="BDD7EE", radius=0.12)
    shape_text(sp, [(t1 + " → ", {"bold": True, "color": BLUE}), (t2, {})], size=13)
cb, ctf = tb(s, 0.62, 4.00, 12.1, 1.45)
for i, seg in enumerate([
    [("① 严谨是化工的底色", {"bold": True, "color": BLUE}), ("——化学计量、参数窗口、安全联锁、标准边界，不可妥协。", {})],
    [("② 绿色是系统工程", {"bold": True, "color": BLUE}), ("——ODC、废盐、绿电、数字化分别改写方程式的阴极、废物项、能源项与控制项。", {})],
    [("③ 百年氯碱的下一程", {"bold": True, "color": BLUE}), ("，是电化学与新能源、数字技术的深度融合。", {})]]):
    p = para(ctf, first=(i == 0), space_after=6, line=1.2)
    rich(p, seg, size=14)
concl(s, [("靠对规律的敬畏、对路径的重写，", {}), ("这瓶“国民碱”还会继续反应下去", {"bold": True, "color": RED}), ("。", {})], y=5.62, h=0.80)
notes(s, "【35秒】三句话收尾。第一，严谨是化工的底色：化学计量、参数窗口、安全联锁、标准边界，不可妥协。第二，绿色是系统工程——ODC改写阴极，废盐改写废物项，绿电改写能源项，数字化改写控制项，全在那一个方程式的框架里。第三，百年氯碱的下一程，是电化学和新能源、数字技术的融合。靠对规律的敬畏、对路径的重写，这瓶'国民碱'还会继续反应下去。")

# ================= S12 参考文献 =================
s = new_slide()
title_bar(s, "参考文献（精选；完整56条见汇报文档）", size=18)
nav_pills(s, -1); pagenum(s, 12)
refs_l = [
    "[41] GB 21257-2024 烧碱、聚氯乙烯树脂和甲烷氯化物单位产品能源消耗限额[S]. 2024.",
    "[46] 开源证券化工团队. 氯碱行业深度报告[R/OL]. 2026-03-20.",
    "[48] 中国氯碱工业协会. 2026烧碱行业技术年会[EB/OL]. 2026-06-29.",
    "LI K, et al. Revisiting chlor-alkali electrolyzers: from materials to devices[J]. Trans. Tianjin Univ. 2021, 27(3): 202-216.",
    "HO M, et al. A clean and membrane-free chlor-alkali process[J]. Nat. Commun. 2018, 9: 438.",
    "XIAO M, et al. Self-adaptive amorphous CoOxCly electrocatalyst[J]. Nat. Commun. 2023, 14.",
]
refs_r = [
    "GEBHARD M, et al. Design of an in-operando cell for X-ray and neutron imaging of ODC[J]. Materials 2019, 12(8): 1275.",
    "MOUSALLEM I, et al. Chlor-alkali electrolysis with oxygen depolarized cathodes[J]. J. Appl. Electrochem. 2008, 38: 1177-1194.",
    "NOPUO P S A, et al. Ultralow-Pt carbon cloth cathodes[J]. Chem & Bio Engineering 2026.",
    "SUBRAMANIAN S, DE GROOT M T. Chlor-alkali electrolysis for battery grade LiOH[J]. Appl. Energy 2026, 426: 128755.",
    "NOBLE B B, et al. Electrochemical chlor-iron process[J]. Joule 2024, 8(3): 714-727.",
    "ZHOU H, et al. Photoelectrocatalytic treatment of industrial waste salt[J]. J. Appl. Electrochem. 2023, 53: 963-975.",
]
for col, refs in ((0.42, refs_l), (6.75, refs_r)):
    bx, tf = tb(s, col, 1.80, 6.15, 3.7)
    for i, rtxt in enumerate(refs):
        p = para(tf, first=(i == 0), space_after=8, line=1.12)
        rich(p, [(rtxt, {})], size=9.5, color=DARK)
concl(s, [("图注中标注CC-BY的文献为开放获取，图按其许可复用并注明出处；", {}),
          ("闭刊文献只引数据与观点，不截取原图", {"bold": True, "color": RED}), ("。", {})], y=5.62, h=0.80)
notes(s, "参考文献页不念；被问文献时指此页并说明完整清单在汇报文档第五部分（56条，DOI经Crossref核验）。")

# ================= S13 Q&A =================
s = new_slide()
rect(s, 0, 2.30, 13.33, 2.20, fill=BLUE, shape=MSO_SHAPE.RECTANGLE)
qb, qtf = tb(s, 1.2, 2.75, 10.93, 1.3)
rich(para(qtf, first=True, align=PP_ALIGN.CENTER), [("欢迎提问・批评指正", {})], size=40, bold=True, color=WHITE)
sub2, s2tf = tb(s, 1.2, 4.75, 10.93, 0.6)
rich(para(s2tf, first=True, align=PP_ALIGN.CENTER), [("严谨是底色，绿色是方向 —— 谢谢！", {})], size=16, color=GRAY)
s.shapes.add_picture(os.path.join(FIGS, "logo_ustc.png"), Inches(9.17), Inches(0.19), width=Inches(3.88))
notes(s, "提问环节：数据口径→备查页A1；问答十题→备查页A2；热力学推导→A3；技术与案例→A4（均在《烧碱工艺汇报-8分钟浓缩版方案与讲稿》文档第四部分）。")

prs.save(OUT)
print("SAVED:", OUT)
print("slides:", len(prs.slides._sldIdLst))