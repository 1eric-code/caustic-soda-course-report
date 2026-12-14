# -*- coding: utf-8 -*-
"""Main build: cover fixes + background slides (2-5) — large-type version."""
import sys, os
sys.path.insert(0, "work/build")
from deck import *  # noqa
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches, Pt

SRC = "work/src.pptx"
OUT = "work/out/纳米酶文献汇报 专业英语_优化版.pptx"
os.makedirs("work/out", exist_ok=True)

prs = Presentation(SRC)

# ---- drop old content slides, keep the cover -------------------------------
sldIdLst = prs.slides._sldIdLst
for sldId in list(sldIdLst)[1:]:
    rId = sldId.get(qn('r:id'))
    prs.part.drop_rel(rId)
    sldIdLst.remove(sldId)

cover = prs.slides[0]


def cover_fix():
    for sh in cover.shapes:
        if sh.name == '矩形 21':          # 汇报人：程筑
            sh.left, sh.top = Inches(3.71), Inches(5.40)
            sh.width, sh.height = Inches(2.55), Inches(0.42)
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    set_run(r, 15, True, NAVY)
        if sh.name == 'TextBox 5':        # 汇报时间
            sh.left, sh.top = Inches(6.55), Inches(5.40)
            sh.width, sh.height = Inches(4.30), Inches(0.42)
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    set_run(r, 15, True, NAVY)
    # course tag above the university logo block
    add_text(cover, 3.70, 0.94, 8.2, 0.32,
             [PR([("专业英语课程 · 文献检索与阅读汇报", 13, True, MID),
                  ("　｜　1 篇高被引综述 + 3 篇原始研究", 11, False, MUTED)], line=1.0, space_after=0)])


cover_fix()
notes(cover, "各位老师、同学好。我汇报的题目是《从缺陷活性中心到细胞器精准组装》，"
             "内容是逯乐慧课题组近五年在纳米酶肿瘤治疗上的三项工作，外加一篇高被引综述作为背景坐标。"
             "整场汇报的主线是：纳米酶如何从“活性中心的精细构筑”，走向“适应肿瘤代谢异质性”，"
             "最终实现“溶酶体内的精准催化”。")

# =====================================================================
# S2  背景① 天然酶 vs 纳米酶
# =====================================================================
s = content_slide(prs)
header(s, "01 研究背景 ｜ 从大领域到具体问题",
       "从天然酶到纳米酶：为什么需要人工催化",
       "天然酶依靠蛋白活性中心实现高选择性催化；纳米酶用纳米材料实现同类反应，本质是催化功能的材料化。")

# left card
rect(s, 0.62, 1.58, 5.62, 2.24, fill=GRAY, line=GRAY2, radius=0.08)
card_title(s, 0.86, 1.68, 5.2, "天然酶", "高选择性，但稳定性差", color=MUTED, size=14.0)
bullets(s, 0.88, 2.06, 5.14, 1.30, [
    ("活性中心　", "蛋白折叠决定识别，专一性极高"),
    ("环境敏感　", "极端 pH、高温、蛋白酶下易失活"),
    ("成本高　", "制备纯化昂贵，难规模化、难长存"),
], size=10.3, gap=6)

# right card
rect(s, 7.08, 1.58, 5.62, 2.24, fill=SKY, line=SKY2, radius=0.08)
card_title(s, 7.32, 1.68, 5.2, "纳米酶", "催化功能集成到材料", color=BLUE, size=14.0)
bullets(s, 7.34, 2.06, 5.14, 1.30, [
    ("定义　", "类酶活性的纳米材料；2007 年 Fe₃O₄ 起步"),
    ("优势　", "稳定、便宜，组成与缺陷可调"),
    ("可集成　", "光热、靶向、免疫可写进同一材料"),
], size=10.3, gap=6)

# middle arrow
arrow = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(6.32), Inches(2.62), Inches(0.70), Inches(0.44))
arrow.fill.solid(); arrow.fill.fore_color.rgb = MID
arrow.line.fill.background(); arrow.shadow.inherit = False

# five enzyme-like activity chips
add_text(s, 0.62, 3.96, 8.4, 0.28,
         [P("纳米酶能模拟哪些“酶”？——五种最常见的类酶活性", 9.8, True, NAVY, line=1.0, space_after=0)])
chips = [
    ("POD 类过氧化物酶", "H₂O₂ → ·OH　氧化损伤"),
    ("CAT 类过氧化氢酶", "H₂O₂ → H₂O + O₂　缓解缺氧"),
    ("SOD 类超氧化物歧化酶", "·O₂⁻ → H₂O₂　清除超氧"),
    ("OXD 类氧化酶", "O₂ → ·O₂⁻　不依赖 H₂O₂"),
    ("GPx / GSHOx", "GSH → GSSG　破坏抗氧化"),
]
cw, gapx = 2.33, 0.155
for i, (name, desc) in enumerate(chips):
    x = 0.62 + i * (cw + gapx)
    rect(s, x, 4.28, cw, 1.04, fill=WHITE, line=SKY2, radius=0.10)
    add_text(s, x + 0.08, 4.34, cw - 0.16, 0.30, [P(name, 8.2, True, BLUE, line=1.0, space_after=0)])
    add_text(s, x + 0.08, 4.66, cw - 0.16, 0.60,
             [P(desc, 7.5, False, MUTED, line=1.06, space_after=0)])

# timeline strip
rect(s, 0.62, 5.52, 12.09, 0.40, fill=GRAY, line=None, radius=0.5)
add_text(s, 0.86, 5.56, 11.7, 0.38,
         [PR([("时间线　", 8.6, True, NAVY),
              ("2004 提出“纳米酶” → 2007 Fe₃O₄ 类过氧化物酶 → 2019 领域综述 → 2021–2024 精准治疗", 8.6, False, TXT)],
             line=1.0, space_after=0)], anchor=MSO_ANCHOR.MIDDLE)

aside(s, "纳米酶的意义在于把高选择性催化转化为可设计、可放大、可多功能集成的材料功能。", y=6.14)
source(s, "概念与分类依据：Huang, Ren & Qu, Chem. Rev. 2019, 119, 4357–4412；“nanozyme”研究起点见 Gao et al., Nat. Nanotechnol. 2007, 2, 577–583。")
notes(s, "先讲清一个朴素问题：天然酶这么好，为什么非要造纳米酶？天然酶靠蛋白折叠出的活性中心实现高度专一的催化，"
         "但它怕酸、怕热、怕蛋白酶，也贵。纳米酶把催化位点搬到纳米材料上：稳定、便宜、可调，还能顺手把光热、靶向等功能集成进来。"
         "下面这五种类酶活性，是后面三篇文章反复用到的“工具箱”。")

# =====================================================================
# S3  背景② 领域版图（综述）
# =====================================================================
s = content_slide(prs)
header(s, "01 研究背景 ｜ 领域版图",
       "领域框架：一篇高被引综述的四条主线",
       "Chem. Rev. 2019 把纳米酶研究分为分类、机制、活性调控、应用四部分；其中“活性调控”与本报告三篇工作直接相关。")

cards = [
    ("01  分类", "金属/氧化物、碳基、MOF/COF、单原子与复合结构。", NAVY),
    ("02  机制", "类 POD / CAT / SOD / OXD / GPx 反应；底物吸附与 ROS 生成。", MID),
    ("03  活性调控", "组成、缺陷、晶面、尺寸与表面修饰，以及光、热、pH 外场。", BLUE),
    ("04  应用", "传感诊断、抗菌、抗氧化、环境治理与肿瘤催化治疗。", MID),
]
for i, (t, body, col) in enumerate(cards):
    x = 0.62 + i * 3.06
    rect(s, x, 1.56, 2.92, 1.56, fill=WHITE, line=SKY2, radius=0.07)
    rect(s, x, 1.56, 2.92, 0.055, fill=col, line=None, radius=0)
    add_text(s, x + 0.14, 1.68, 2.64, 0.30, [P(t, 10.6, True, NAVY, line=1.0, space_after=0)])
    add_text(s, x + 0.14, 2.00, 2.64, 1.04, [P(body, 7.6, False, TXT, line=1.20, space_after=0)])

add_text(s, 0.62, 3.28, 6.0, 0.26,
         [P("综述的两个“全景图”", 9.8, True, NAVY, line=1.0, space_after=0)])
add_figure(s, "REV_p01_Im1.png", 0.62, 3.56, 2.90, 2.20, caption="分类—机制—调控—应用（TOC 图）", cap_size=7.4)
add_figure(s, "REV_p02_Im2.png", 3.66, 3.56, 2.90, 2.20, caption="纳米酶应用分布（Fig. 2）", cap_size=7.4)

rect(s, 6.72, 3.28, 5.99, 2.46, fill=GRAY, line=GRAY2, radius=0.07)
add_text(s, 6.90, 3.38, 5.6, 0.28, [P("为什么这篇综述值得先读？", 9.8, True, NAVY, line=1.0, space_after=0)])
bullets(s, 6.90, 3.70, 5.62, 1.94, [
    ("高被引坐标　", "被引 3000+，概念与术语在此统一"),
    ("概念对齐　", "讲清“纳米酶 ≠ 天然酶”"),
    ("承上启下　", "“活性调控”指向缺陷、微环境与定位"),
    ("本报告用法　", "只建背景坐标，结论全来自原始研究"),
], size=8.6, gap=5)

quoteline(s, "综述把活性视为可调控变量；三篇原始研究沿这一思路继续推进。", y=6.30, w=11.6)
source(s, "Huang, Y.; Ren, J.; Qu, X. Nanozymes: Classification, Catalytic Mechanisms, Activity Regulation, and Applications. Chem. Rev. 2019, 119, 4357–4412.")
notes(s, "背景的第二页：不要一上来就讲某一种材料，先让听众知道这个领域怎么分。这篇 Chem. Rev. 综述把纳米酶分成分类、机制、调控、应用四块，"
         "图的左边是领域版图，右边是应用分布——可以看到肿瘤治疗只是其中一块，但它是最需要“催化发生在正确位置”的一块。"
         "请特别注意“活性调控”：后面三篇文章其实都在调控活性，只是调控的层次越来越高。")

# =====================================================================
# S4  背景③ 肿瘤微环境
# =====================================================================
s = content_slide(prs)
header(s, "01 研究背景 ｜ 为什么瞄准肿瘤",
       "肿瘤微环境：纳米酶的反应条件与限制",
       "肿瘤是弱酸、缺氧、富 H₂O₂、高 GSH 的异质环境；这些参数既限制活性，也可作为调控信号。")

add_text(s, 0.62, 1.52, 6.3, 0.26, [P("肿瘤微环境的五个关键参数", 9.8, True, NAVY, line=1.0, space_after=0)])
feats = [
    ("pH 6.5–6.9", "细胞外弱酸；溶酶体内 pH 3.5–5.5", "酸响应开关"),
    ("H₂O₂ 10–100 μM", "肿瘤内过氧化氢高于正常组织", "POD / Fenton 底物"),
    ("缺氧 O₂ < 2%", "糖酵解↑、乳酸↑、ATP 供应改变", "需“不依赖 O₂”"),
    ("GSH 可达 mM", "抗氧化缓冲强，抵消 ROS 杀伤", "耗 GSH 放大损伤"),
    ("代谢异质性", "常氧走 OXPHOS，缺氧走糖酵解", "单一机制难覆盖"),
]
for i, (name, desc, tag) in enumerate(feats):
    y = 1.84 + i * 0.84
    rect(s, 0.62, y, 6.30, 0.76, fill=WHITE if i % 2 == 0 else GRAY, line=GRAY2, radius=0.08)
    add_text(s, 0.74, y + 0.06, 1.90, 0.32, [P(name, 9.2, True, BLUE, line=1.0, space_after=0)])
    add_text(s, 0.74, y + 0.38, 3.50, 0.32, [P(desc, 7.4, False, MUTED, line=1.0, space_after=0)])
    pill(s, 4.72, y + 0.16, 2.02, 0.40, tag, fill=SKY, color=NAVY, size=7.4)

rect(s, 7.18, 1.52, 5.52, 4.42, fill=SKY, line=SKY2, radius=0.06)
add_text(s, 7.36, 1.60, 5.1, 0.28, [P("催化链条：从底物到细胞死亡", 9.8, True, NAVY, line=1.0, space_after=0)])
steps = [
    ("底物就在肿瘤里", "H₂O₂ · O₂ · NADH · GSH", SKY2, NAVY),
    ("纳米酶催化转化", "POD / CAT / OXD 反应", WHITE, NAVY),
    ("氧化还原失衡", "ROS↑、GSH↓、NAD⁺ 紊乱", WHITE, NAVY),
    ("代谢与结构损伤", "线粒体、溶酶体受损", WHITE, NAVY),
    ("细胞死亡", "凋亡 / 铁死亡，可协同光热", NAVY, WHITE),
]
for i, (t1, t2, fill, col) in enumerate(steps):
    y = 1.98 + i * 0.70
    rect(s, 7.44, y, 5.00, 0.60, fill=fill, line=None if fill is NAVY else SKY2, radius=0.16)
    add_text(s, 7.56, y + 0.02, 1.96, 0.56, [P(t1, 8.6, True, col, line=1.0, space_after=0)],
             anchor=MSO_ANCHOR.MIDDLE)
    add_text(s, 9.56, y + 0.02, 2.80, 0.56, [P(t2, 7.8, False, col, line=1.02, space_after=0)],
             anchor=MSO_ANCHOR.MIDDLE)

add_text(s, 7.44, 5.50, 5.0, 0.36,
         [P("注意：pH 与缺氧会削弱催化活性。", 7.8, True, RED, line=1.0, space_after=0)])

aside(s, "TME 参数既限制活性也可作为信号，纳米酶设计的关键是把这些参数转化为催化开关的调控条件。", y=6.14)
source(s, "TME 参数范围综合 Chem. Rev. 2019 综述与三篇原始研究引言；右侧链条为概念整合示意图，不代表任何单篇实验数据。")
notes(s, "为什么偏偏选肿瘤？因为肿瘤微环境天然提供了三类东西：一是底物（H₂O₂ 高、GSH 高、NADH 代谢旺），二是信号（弱酸、缺氧），"
         "三是需求（传统化疗选择性差、易耐药）。但同时要提醒听众：低 pH 和缺氧会让很多纳米酶“活性下降”，所以限制和机会是一体两面，"
         "这正是后面三篇文章各自出招的地方。")

# =====================================================================
# S5  背景④ 三个问题（收窄）
# =====================================================================
s = content_slide(prs)
header(s, "01 研究背景 ｜ 问题收窄",
       "三个待回答的问题：活性中心、代谢状态与区室定位",
       "把大领域收窄成三个可回答的问题——它们分别对应后面三篇原始研究的 research gap。")

qs = [
    ("Q1", "活性中心如何“协同”？", "材料尺度", NAVY,
     ["人工酶常只有“单点活性”，吸附、转化、脱附不能同步优化",
      "多酶样活性靠不同位点分工，各自为战则级联效率互相拖累"],
     "→ 对应 Paper 1：JACS 2021（缺陷工程）",
     ["缺陷工程", "活性中心", "多酶级联"]),
    ("Q2", "如何适应代谢异质性？", "细胞群体尺度", MID,
     ["常氧与缺氧细胞供能通路不同，对氧化应激敏感性也不同",
      "单一 ROS 机制只覆盖部分亚群，留下复发根源"],
     "→ 对应 Paper 2：Nano Today 2024（NOX 纳米酶）",
     ["代谢异质性", "NADH 节点", "无氧耐性"]),
    ("Q3", "催化应发生在哪个区室？", "亚细胞尺度", BLUE,
     ["细胞外仅弱酸，未必能触发足够的催化活性",
      "不能进入溶酶体并富集，体外活性就难以变成选择性损伤"],
     "→ 对应 Paper 3：Adv. Healthcare Mater. 2024",
     ["溶酶体", "酸响应", "原位组装"]),
]
for i, (num, title, scale, col, points, paper, tags) in enumerate(qs):
    x = 0.62 + i * 4.14
    rect(s, x, 1.56, 3.96, 3.66, fill=WHITE, line=SKY2, radius=0.06)
    rect(s, x, 1.56, 3.96, 0.52, fill=col, line=None, radius=0.06)
    rect(s, x, 1.88, 3.96, 0.20, fill=col, line=None, radius=0)
    add_text(s, x + 0.16, 1.60, 3.1, 0.40, [PR([(num + "  ", 9.6, True, WHITE), (title, 10.6, True, WHITE)], line=1.0, space_after=0)],
             anchor=MSO_ANCHOR.MIDDLE)
    pill(s, x + 0.16, 2.20, 1.05, 0.30, scale, fill=SKY, color=NAVY, size=7.6)
    bullets(s, x + 0.14, 2.60, 3.68, 1.60, points, size=8.8, gap=6, bullet_color=col)
    add_text(s, x + 0.14, 4.02, 3.68, 0.50, [P(paper, 8.6, True, col, line=1.04, space_after=0)])
    for j, tg in enumerate(tags):
        pill(s, x + 0.14 + j * 1.20, 4.62, 1.14, 0.30, tg, fill=SKY2 if i == 2 else SKY,
             color=NAVY, size=7.2)

# scale-progression strip
rect(s, 0.62, 5.36, 12.09, 0.56, fill=GRAY, line=GRAY2, radius=0.10)
add_text(s, 0.80, 5.36, 1.5, 0.56, [P("问题尺度", 8.8, True, NAVY, line=1.0, space_after=0)],
         anchor=MSO_ANCHOR.MIDDLE)
steps = ["原子 / 缺陷（1 Å）", "细胞亚群（10 μm）", "细胞器（1 μm）", "整体动物（1 cm）"]
for i, st in enumerate(steps):
    x = 2.28 + i * 2.66
    pill(s, x, 5.48, 0.22, 0.32, "", fill=NAVY if i < 3 else MID, color=WHITE, size=6)
    add_text(s, x + 0.28, 5.36, 2.2, 0.56, [P(st, 8.4, False, TXT, line=1.0, space_after=0)],
             anchor=MSO_ANCHOR.MIDDLE)

quoteline(s, "这条尺度链对应后面三篇文章各自回答的问题。", y=6.20, w=11.6)
notes(s, "到这里完成从“大领域”到“具体问题”的收窄。三个问题分别对应材料、细胞群体、亚细胞三个尺度：第一问是活性中心内部怎么协同；"
         "第二问是同一材料怎么对付常氧和缺氧两种细胞；第三问是催化到底在哪个细胞器里发生。"
         "这三问不是硬凑的，它们恰好是三篇文章引言里各自承认的 gap。")
