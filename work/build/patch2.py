# -*- coding: utf-8 -*-
p = 'work/build/part2.py'
s = open(p, encoding='utf-8').read()

# ---- S6: hide the auto chart title
s = s.replace("    ch = gf.chart\n    ch.has_legend = False",
              "    ch = gf.chart\n    ch.has_title = False\n    ch.has_legend = False")

# ---- S7: relayout (bigger result screenshot, tighter step cards)
start = s.index("# =====================================================================\n# S7  检索过程")
end = s.index("# =====================================================================\n# S8  选文依据")
new_s7 = '''# =====================================================================
# S7  检索过程
# =====================================================================
s = content_slide(prs)
header(s, "02 文献检索 ｜ 检索过程",
       "检索过程：一个可复现的检索式，两次精炼",
       "先检综述建坐标，再按作者与主题找原始研究；每一步都能回溯，也都能复现。")

add_text(s, 0.62, 1.46, 6.2, 0.26, [P("① 主题检索：Advanced Search → Topic 字段", 10.4, True, NAVY, line=1.0, space_after=0)])
rect(s, 0.62, 1.74, 6.16, 1.78, fill=WHITE, line=SKY2, radius=0.05)
add_figure(s, "wos/search.png", 0.70, 1.80, 6.00, 1.66,
           caption="Topic = “Nanozymes: Classification, Catalytic Mechanisms, Activity Regulation, and Applications”", cap_size=7.4)

rect(s, 0.62, 3.64, 6.16, 0.90, fill=GRAY, line=GRAY2, radius=0.07)
add_text(s, 0.76, 3.68, 5.9, 0.24, [P("检索参数（可复现）", 9.4, True, NAVY, line=1.0, space_after=0)])
add_text(s, 0.76, 3.92, 5.90, 0.58,
         [P("数据库：WoS 核心合集（Editions: All）｜检索日期：2026-11-24\\n"
            "辅助：SciFinder 补物质/反应词｜限定：Article 进主体，Review 仅作背景", 8.2, False, TXT, line=1.10, space_after=0)])

add_text(s, 6.95, 1.46, 5.8, 0.26, [P("② 两次精炼：Highly Cited Papers ＋ Review Article", 10.4, True, NAVY, line=1.0, space_after=0)])
rect(s, 6.95, 1.74, 5.76, 2.80, fill=WHITE, line=SKY2, radius=0.05)
add_figure(s, "wos/results.png", 7.03, 1.80, 5.60, 2.66,
           caption="精炼后 8 篇；《Chem. Rev.》综述被引 3,357 次（Highly Cited）", cap_size=7.4)

add_text(s, 0.62, 4.72, 6.0, 0.26, [P("③ 从检索到选文：四步走完", 10.4, True, NAVY, line=1.0, space_after=0)])
steps = [
    ("01", "主题检索", "Topic 字段；WoS 核心合集", NAVY),
    ("02", "两次精炼", "Highly Cited + Review → 8 篇综述", MID),
    ("03", "扩展检索", "作者 / 机构：Lu Lehui、长春应化所", MID),
    ("04", "全文核验", "题录、图注与数值回原文 → 1 + 3 篇", BLUE),
]
for i, (num, t, body, col) in enumerate(steps):
    x = 0.62 + i * 3.06
    rect(s, x, 5.00, 2.90, 0.90, fill=WHITE, line=SKY2, radius=0.07)
    rect(s, x, 5.00, 0.06, 0.90, fill=col, line=None, radius=0)
    add_text(s, x + 0.16, 5.06, 0.6, 0.26, [P(num, 10.5, True, col, line=1.0, space_after=0)])
    add_text(s, x + 0.58, 5.06, 2.18, 0.26, [P(t, 9.8, True, NAVY, line=1.0, space_after=0)])
    add_text(s, x + 0.16, 5.34, 2.62, 0.48, [P(body, 8.2, False, TXT, line=1.06, space_after=0)])
    if i < 3:
        ar = s.shapes.add_shape(MSO_SHAPE.CHEVRON, Inches(x + 2.94), Inches(5.33), Inches(0.10), Inches(0.22))
        ar.fill.solid(); ar.fill.fore_color.rgb = SKY2
        ar.line.fill.background(); ar.shadow.inherit = False

quoteline(s, "两次精炼只留下 8 篇综述——这正是“用高被引综述建坐标、用原始研究讲机制”的分工依据。", y=6.16, w=11.6)
source(s, "截图来源：Web of Science 核心合集（检索日期 2026-11-24）；被引数为检索结果页显示值。", y=6.86)
notes(s, "这一页是检索过程的“证据页”，老师很可能追问“你怎么检的”。第一步用 Topic 字段检索综述标题，锁定《Chem. Rev.》那篇；"
         "第二步两次精炼——Highly Cited Papers + Review Article，从全库收窄到 8 篇；"
         "第三步换入口，用作者与机构（Lu Lehui、长春应化所）加上材料与反应词去找原始研究；"
         "第四步逐篇核对全文与图注。要强调：综述只作背景，主体全部是原始研究。")

'''
s = s[:start] + new_s7 + s[end:]

# ---- S9: taller cards / figure so the page is balanced
pairs9 = [
    ('rect(s, x, 1.56, 3.96, 4.10, fill=WHITE, line=SKY2, radius=0.06)',
     'rect(s, x, 1.56, 3.96, 4.34, fill=WHITE, line=SKY2, radius=0.06)'),
    ('add_figure(s, fig, x + 0.10, 2.22, 3.76, 1.78, caption=cap, cap_size=7.8)',
     'add_figure(s, fig, x + 0.10, 2.22, 3.76, 1.96, caption=cap, cap_size=7.8)'),
    ('add_text(s, x + 0.14, 4.06, 3.68, 0.22, [P("GAP"',
     'add_text(s, x + 0.14, 4.22, 3.68, 0.22, [P("GAP"'),
    ('add_text(s, x + 0.14, 4.26, 3.68, 0.44, [P(gap',
     'add_text(s, x + 0.14, 4.42, 3.68, 0.44, [P(gap'),
    ('add_text(s, x + 0.14, 4.70, 3.68, 0.22, [P("STRATEGY"',
     'add_text(s, x + 0.14, 4.88, 3.68, 0.22, [P("STRATEGY"'),
    ('add_text(s, x + 0.14, 4.90, 3.68, 0.28, [P(strat',
     'add_text(s, x + 0.14, 5.08, 3.68, 0.28, [P(strat'),
    ('add_text(s, x + 0.14, 5.22, 3.68, 0.22, [P("ADVANCE"',
     'add_text(s, x + 0.14, 5.42, 3.68, 0.22, [P("ADVANCE"'),
    ('add_text(s, x + 0.14, 5.40, 3.68, 0.24, [P(adv',
     'add_text(s, x + 0.14, 5.60, 3.68, 0.24, [P(adv'),
]
for old, new in pairs9:
    if old not in s:
        raise SystemExit("S9 NOT FOUND: " + old[:50])
    s = s.replace(old, new)

open(p, 'w', encoding='utf-8', newline='').write(s)
print('part2 patched')
