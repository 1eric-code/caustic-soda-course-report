# -*- coding: utf-8 -*-
"""Slides 6-9: WoS overview (trend), search process, selection rationale, logic map."""
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION


def trend_chart(s, x, y, w, h, cats, vals):
    cd = CategoryChartData()
    cd.categories = cats
    cd.add_series("发文量", vals)
    gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(x), Inches(y),
                            Inches(w), Inches(h), cd)
    ch = gf.chart
    ch.has_title = False
    ch.has_legend = False
    ch.font.size = Pt(10.5)
    ch.font.name = FONT
    ch.font.color.rgb = MUTED
    plot = ch.plots[0]
    plot.gap_width = 55
    plot.has_data_labels = True
    dl = plot.data_labels
    dl.font.size = Pt(11)
    dl.font.bold = True
    dl.font.color.rgb = NAVY
    dl.position = XL_LABEL_POSITION.OUTSIDE_END
    ser = plot.series[0]
    ser.format.fill.solid()
    ser.format.fill.fore_color.rgb = MID
    ch.value_axis.has_major_gridlines = True
    ch.value_axis.major_gridlines.format.line.color.rgb = RGBColor(0xEC, 0xEF, 0xF4)
    ch.value_axis.maximum_scale = 10
    ch.value_axis.minimum_scale = 0
    ch.value_axis.major_unit = 2
    ch.value_axis.tick_labels.font.size = Pt(9.5)
    ch.value_axis.format.line.fill.background()
    ch.category_axis.tick_labels.font.size = Pt(10.5)
    ch.category_axis.format.line.color.rgb = GRAY2
    ch.category_axis.has_major_gridlines = False
    return ch


def rank_bars(s, x, y, w, rows, max_val, label_w=2.55, color=NAVY,
              bar_max=None, row_h=0.34, size=9.4, value_size=None):
    bar_max = bar_max or (w - label_w - 0.62)
    for i, (name, val) in enumerate(rows):
        yy = y + i * row_h
        add_text(s, x, yy, label_w, row_h, [P(name, size, False, TXT, line=1.0, space_after=0)],
                 anchor=MSO_ANCHOR.MIDDLE)
        bw = max(0.06, bar_max * val / max_val)
        rect(s, x + label_w, yy + row_h * 0.26, bw, row_h * 0.48,
             fill=color, line=None, radius=0.3)
        add_text(s, x + label_w + bw + 0.06, yy, 0.55, row_h,
                 [P(str(val), value_size or size, True, color, line=1.0, space_after=0)],
                 anchor=MSO_ANCHOR.MIDDLE)


# =====================================================================
# S6  领域概况：趋势 + 学科分布
# =====================================================================
s = content_slide(prs)
header(s, "02 文献检索 ｜ Web of Science",
       "领域概况：发文量持续上升，学科集中在化学与纳米",
       "以 Web of Science 核心合集为数据源（检索至 2026 年 11 月），先看体量与走向，再决定“选哪几篇”。")

rect(s, 0.62, 1.50, 6.18, 3.16, fill=WHITE, line=SKY2, radius=0.05)
add_text(s, 0.80, 1.58, 5.8, 0.26,
         [PR([("年度发文分布　", 8.6, True, NAVY), ("2019–2026，单位：篇", 7.4, False, MUTED)],
             line=1.0, space_after=0)])
trend_chart(s, 0.72, 1.86, 5.98, 2.42, ["2019", "2020", "2021", "2022", "2023", "2024", "2025", "2026"],
            [1, 0, 1, 2, 4, 6, 7, 9])
add_text(s, 0.80, 4.32, 5.86, 0.26,
         [P("2022 年起持续上升：2024–2026 年分别为 6、7、9 篇", 7.4, False, MUTED, line=1.0, space_after=0)])

rect(s, 6.98, 1.50, 5.73, 3.16, fill=WHITE, line=SKY2, radius=0.05)
add_text(s, 7.16, 1.58, 5.4, 0.26,
         [PR([("Web of Science 学科分类　", 8.6, True, NAVY), ("前 6 位，单位：篇", 7.4, False, MUTED)],
             line=1.0, space_after=0)])
subjects = [
    ("Chemistry, Multidisciplinary", 7),
    ("Nanoscience & Nanotechnology", 7),
    ("Chemistry, Analytical", 5),
    ("Chemistry, Inorganic & Nuclear", 5),
    ("Materials Science, Multidisciplinary", 5),
    ("Chemistry, Physical", 4),
]
rank_bars(s, 7.16, 1.92, 5.36, subjects, 7, label_w=3.28, color=MID, row_h=0.40, size=8.0, value_size=9.6)
add_text(s, 7.16, 4.32, 5.36, 0.26,
         [P("集中在化学与纳米科学：材料化学 + 生物医学是主线", 7.4, False, MUTED, line=1.0, space_after=0)])

ins = [
    ("体量", "发文量持续上升", "2019–2021 年年均不足 1 篇；2022 年起连续上升，2026 年已达 9 篇。"),
    ("结构", "高被引集中在少数综述", "高被引 + 综述精炼后仅 8 篇，头部为《Nano Today》与《Chem. Rev.》两篇。"),
    ("走向", "研究重心转向微环境", "近三年关键词转向微环境调控、铁死亡与免疫原性。"),
]
for i, (tag, t, body) in enumerate(ins):
    x = 0.62 + i * 4.14
    rect(s, x, 4.84, 3.96, 1.30, fill=SKY if i == 1 else GRAY, line=SKY2 if i == 1 else GRAY2, radius=0.07)
    pill(s, x + 0.14, 4.94, 0.62, 0.28, tag, fill=NAVY, color=WHITE, size=7.6)
    add_text(s, x + 0.84, 4.94, 3.0, 0.28, [P(t, 8.8, True, NAVY, line=1.0, space_after=0)])
    add_text(s, x + 0.14, 5.28, 3.70, 0.80, [P(body, 7.6, False, TXT, line=1.16, space_after=0)])

quoteline(s, "解读：领域持续扩张，高被引集中在少数综述与团队。", y=6.32, w=11.6)
source(s, "数据来源：Web of Science 核心合集 Analyze Results 截图（Publication Years / Categories），2026-11-24；柱状图按截图数值重绘。", y=6.94)
notes(s, "这一页回答“这个领域有多大、往哪里长”。左边是年度发文：2022 年以后阶梯式上升，2026 年到 11 月已经有 9 篇；"
         "右边是学科分布：化学和纳米科学各 7 篇，说明这是材料化学与生物医学的交叉地带。"
         "要提醒一句：这个集合里高被引的只有 8 篇综述，说明被反复引用的往往是“把问题讲清楚”的文章，而不是材料数量的堆叠。")

# =====================================================================
# S7  检索过程
# =====================================================================
s = content_slide(prs)
header(s, "02 文献检索 ｜ 检索过程",
       "检索过程：一个可复现的检索式，两次精炼",
       "先检综述建坐标，再按作者与主题找原始研究；每一步都能回溯，也都能复现。")

add_text(s, 0.62, 1.46, 6.2, 0.28, [P("① 主题检索：Advanced Search → Topic 字段", 8.8, True, NAVY, line=1.0, space_after=0)])
rect(s, 0.62, 1.76, 6.16, 1.80, fill=WHITE, line=SKY2, radius=0.05)
add_figure(s, "wos/search.png", 0.70, 1.82, 6.00, 1.68,
           caption="Topic = “Nanozymes: Classification, Catalytic Mechanisms, …”", cap_size=7.4)

rect(s, 0.62, 3.68, 6.16, 0.94, fill=GRAY, line=GRAY2, radius=0.07)
add_text(s, 0.76, 3.72, 5.9, 0.26, [P("检索参数（可复现）", 8.4, True, NAVY, line=1.0, space_after=0)])
add_text(s, 0.76, 3.98, 5.90, 0.60,
         [P("数据库：WoS 核心合集（Editions: All）｜日期：2026-11-24\n"
            "辅助：SciFinder 补词｜限定：Article 进主体，Review 仅背景", 7.4, False, TXT, line=1.12, space_after=0)])

add_text(s, 6.95, 1.46, 5.8, 0.28, [P("② 两次精炼：Highly Cited Papers ＋ Review Article", 8.8, True, NAVY, line=1.0, space_after=0)])
rect(s, 6.95, 1.76, 5.76, 2.86, fill=WHITE, line=SKY2, radius=0.05)
add_figure(s, "wos/results.png", 7.03, 1.82, 5.60, 2.72,
           caption="精炼后 8 篇；《Chem. Rev.》综述被引 3,357 次（Highly Cited）", cap_size=7.4)

add_text(s, 0.62, 4.78, 6.0, 0.28, [P("③ 从检索到选文：四步走完", 8.8, True, NAVY, line=1.0, space_after=0)])
steps = [
    ("01", "主题检索", "Topic 字段；WoS 核心合集", NAVY),
    ("02", "两次精炼", "Highly Cited + Review → 8 篇", MID),
    ("03", "扩展检索", "作者 / 机构：Lu Lehui、应化所", MID),
    ("04", "全文核验", "题录、图注与数值回原文", BLUE),
]
for i, (num, t, body, col) in enumerate(steps):
    x = 0.62 + i * 3.06
    rect(s, x, 5.08, 2.90, 0.92, fill=WHITE, line=SKY2, radius=0.07)
    rect(s, x, 5.08, 0.06, 0.92, fill=col, line=None, radius=0)
    add_text(s, x + 0.14, 5.14, 0.55, 0.26, [P(num, 8.8, True, col, line=1.0, space_after=0)])
    add_text(s, x + 0.54, 5.14, 2.22, 0.26, [P(t, 8.4, True, NAVY, line=1.0, space_after=0)])
    add_text(s, x + 0.14, 5.44, 2.66, 0.50, [P(body, 7.2, False, TXT, line=1.08, space_after=0)])
    if i < 3:
        ar = s.shapes.add_shape(MSO_SHAPE.CHEVRON, Inches(x + 2.94), Inches(5.42), Inches(0.10), Inches(0.22))
        ar.fill.solid(); ar.fill.fore_color.rgb = SKY2
        ar.line.fill.background(); ar.shadow.inherit = False

quoteline(s, "两次精炼只留下 8 篇综述——这正是“用高被引综述建坐标、用原始研究讲机制”的分工依据。", y=6.22, w=11.6)
source(s, "截图来源：Web of Science 核心合集（检索日期 2026-11-24）；被引数为检索结果页显示值。", y=6.90)
notes(s, "这一页是检索过程的“证据页”，老师很可能追问“你怎么检的”。第一步用 Topic 字段检索综述标题，锁定《Chem. Rev.》那篇；"
         "第二步两次精炼——Highly Cited Papers + Review Article，从全库收窄到 8 篇；"
         "第三步换入口，用作者与机构（Lu Lehui、长春应化所）加上材料与反应词去找原始研究；"
         "第四步逐篇核对全文与图注。要强调：综述只作背景，主体全部是原始研究。")

# =====================================================================
# S8  选文依据
# =====================================================================
s = content_slide(prs)
header(s, "02 文献检索 ｜ 选文依据",
       "选文依据：高被引综述与连续工作",
       "四条标准叠加：问题相关、逻辑递进、高被引代表、全文可核验——不是按引用数排个序。")

rows = [
    ("REVIEW", "Huang 等｜纳米酶综述", "Chem. Rev. 2019, 119, 4357–4412", "3,357", "WoS", "建立坐标", MID),
    ("ORIGINAL 1", "Yu 等｜缺陷工程实现协同", "J. Am. Chem. Soc. 2021, 143, 8855–8865", "336", "OpenAlex", "活性中心", NAVY),
    ("ORIGINAL 2", "Liu 等｜铜缺陷 NOX 纳米酶", "Nano Today 2024, 54, 102113", "40", "OpenAlex", "代谢适应", NAVY),
    ("ORIGINAL 3", "Rong 等｜溶酶体内自组装", "Adv. Healthcare Mater. 2024, 13, e2400325", "20", "OpenAlex", "精准定位", NAVY),
]
for i, (typ, title, jn, cite, src, role, col) in enumerate(rows):
    y = 1.50 + i * 1.04
    rect(s, 0.62, y, 7.95, 0.96, fill=WHITE if i % 2 == 0 else GRAY, line=GRAY2, radius=0.06)
    pill(s, 0.72, y + 0.32, 1.26, 0.32, typ, fill=col, color=WHITE, size=6.2)
    add_text(s, 2.08, y + 0.06, 3.30, 0.34, [P(title, 8.8, True, NAVY, line=1.0, space_after=0)])
    add_text(s, 2.08, y + 0.46, 3.45, 0.28, [P(jn, 7.0, False, MUTED, line=1.0, space_after=0)])
    add_text(s, 5.60, y + 0.04, 0.92, 0.32, [P(cite, 9.4, True, BLUE, align=PP_ALIGN.RIGHT, line=1.0, space_after=0)])
    add_text(s, 5.58, y + 0.44, 0.94, 0.26, [P(src, 5.8, False, MUTED, align=PP_ALIGN.RIGHT, line=1.0, space_after=0)])
    add_text(s, 6.62, y + 0.06, 1.90, 0.84,
             [P(role, 7.6, True, TXT, line=1.04, space_after=0)], anchor=MSO_ANCHOR.MIDDLE)

crit = [("① 问题相关", "回答三问之一"), ("② 逻辑递进", "拼成完整链条"),
        ("③ 高被引代表", "结论较稳"), ("④ 全文可核验", "数值回原文")]
for i, (k, v) in enumerate(crit):
    x = 0.62 + i * 2.00
    rect(s, x, 5.70, 1.90, 0.62, fill=SKY, line=SKY2, radius=0.10)
    add_text(s, x + 0.10, 5.72, 1.70, 0.26, [P(k, 6.8, True, NAVY, line=1.0, space_after=0)])
    add_text(s, x + 0.10, 5.98, 1.70, 0.24, [P(v, 6.2, False, MUTED, line=1.0, space_after=0)])

# right: author distribution
rect(s, 8.78, 1.50, 3.93, 3.06, fill=WHITE, line=SKY2, radius=0.05)
add_text(s, 8.94, 1.58, 3.6, 0.26,
         [PR([("作者分布（Top 7）", 8.6, True, NAVY), ("　单位：篇", 6.8, False, MUTED)], line=1.0, space_after=0)])
authors = [("Zhang, Y", 3), ("Feng, KZ", 2), ("Ge, CC", 2), ("Li, B", 2),
           ("Wang, J", 2), ("Wang, L", 2), ("Zhang, H", 2)]
rank_bars(s, 8.94, 1.90, 3.62, authors, 3, label_w=1.32, color=BLUE, row_h=0.32, size=7.4,
          bar_max=1.50, value_size=8.6)
add_text(s, 8.94, 4.24, 3.66, 0.26,
         [P("最高作者也仅 3 篇：领域分散、无垄断团队", 7.2, False, MUTED, line=1.0, space_after=0)])

rect(s, 8.78, 4.66, 3.93, 1.42, fill=SKY, line=SKY2, radius=0.07)
add_text(s, 8.94, 4.74, 3.6, 0.24, [P("由此得到的两点判断", 8.2, True, NAVY, line=1.0, space_after=0)])
bullets(s, 8.94, 5.02, 3.62, 1.00, [
    "被引头部为综述，侧重问题梳理",
    "原始研究靠连续工作构成问题链",
], size=7.6, gap=6)

aside(s, "高被引综述提供领域坐标，同课题组的连续工作提供完整的问题链。", y=6.32)
source(s, "被引：综述为 Web of Science（3,357，2026-11-24）；三篇原始研究取 OpenAlex 同日数据。作者分布按 WoS Analyze Results 截图重绘。", y=6.92)
notes(s, "这一页讲选文依据，也是老师最可能追问的一页。四条标准：问题相关、逻辑递进、高被引代表、全文可核验。"
         "右边的作者分布要主动解释：最高作者也只有 3 篇，说明这个领域很分散，所以“同一课题组的连续工作”反而更适合讲清问题链；"
         "同时数据来源要分开说清楚——综述的 3,357 是 WoS，三篇原始研究用的是 OpenAlex。")

# =====================================================================
# S9  三篇文献的逻辑
# =====================================================================
s = content_slide(prs)
header(s, "03 三篇文献的逻辑",
       "一条主线：从活性中心，到代谢异质性，再到细胞器",
       "三篇工作的问题尺度依次升级：材料、细胞群体、细胞器；每一步都保留高效催化，同时加入新的生物学约束。")

layers = [
    ("层次 1｜材料", "JACS 2021", "Fe–MoO_v", NAVY,
     "活性中心各自为战，级联效率低",
     "Fe 取代 + 氧空位 + NIR-II",
     "化学活性与光响应写进同一结构",
     "JACS_p01_Im1.png", "Fig. TOC：多酶样活性中心"),
    ("层次 2｜细胞群", "Nano Today 2024", "Cu₂₋ₓSe", MID,
     "常氧 / 缺氧敏感性不同，覆盖不全",
     "铜缺陷 + NOX 样氧化",
     "一个代谢节点干预两条供能通路",
     "NT_p06_X1.png", "Fig. 1：两类细胞的代谢分工"),
    ("层次 3｜细胞器", "Adv. Healthc. Mater. 2024", "COF_FePc NSs", BLUE,
     "活性有了，但送不到溶酶体区室",
     "酸响应组装 + 光热",
     "pH 从限制条件变成定位信号",
     "AHM_p02_Im2.png", "Fig. 1：溶酶体组装机制"),
]
for i, (layer, jn, mat, col, gap, strat, adv, fig, cap) in enumerate(layers):
    x = 0.62 + i * 4.14
    rect(s, x, 1.56, 3.96, 4.42, fill=WHITE, line=SKY2, radius=0.06)
    rect(s, x, 1.56, 3.96, 0.06, fill=col, line=None, radius=0)
    add_text(s, x + 0.14, 1.66, 2.0, 0.28, [P(layer, 9.4, True, col, line=1.0, space_after=0)])
    add_text(s, x + 0.14, 1.96, 2.2, 0.24, [P(jn, 7.0, False, MUTED, line=1.0, space_after=0)])
    pill(s, x + 2.36, 1.68, 1.46, 0.30, mat, fill=SKY, color=NAVY, size=7.2)
    add_figure(s, fig, x + 0.10, 2.24, 3.76, 1.92, caption=cap, cap_size=6.8)
    add_text(s, x + 0.14, 4.26, 3.68, 0.22, [P("GAP", 6.8, True, RED, line=1.0, space_after=0)])
    add_text(s, x + 0.14, 4.46, 3.68, 0.42, [P(gap, 8.2, False, TXT, line=1.06, space_after=0)])
    add_text(s, x + 0.14, 4.92, 3.68, 0.22, [P("STRATEGY", 6.8, True, MUTED, line=1.0, space_after=0)])
    add_text(s, x + 0.14, 5.12, 3.68, 0.28, [P(strat, 8.4, True, NAVY, line=1.0, space_after=0)])
    add_text(s, x + 0.14, 5.46, 3.68, 0.22, [P("ADVANCE", 6.8, True, MID, line=1.0, space_after=0)])
    add_text(s, x + 0.14, 5.64, 3.68, 0.24, [P(adv, 7.8, False, col, line=1.0, space_after=0)])

for i in range(2):
    ar = s.shapes.add_shape(MSO_SHAPE.CHEVRON, Inches(4.62 + i * 4.14), Inches(3.40), Inches(0.14), Inches(0.28))
    ar.fill.solid(); ar.fill.fore_color.rgb = SKY2
    ar.line.fill.background(); ar.shadow.inherit = False

quoteline(s, "三篇构成“材料 → 细胞群 → 细胞器”的完整因果链。", y=6.16, w=11.8, size=8.8, color=NAVY)
notes(s, "这一页是整个汇报的“地图”。三篇论文分别站在材料、细胞群、细胞器三个尺度上，"
         "每一篇都在上一篇的基础上加一个新的生物学约束：第一篇解决位点协同，第二篇解决细胞状态差异，第三篇解决空间定位。"
         "后面每一篇讲两页：一页 gap + idea，一页核心结果。")
