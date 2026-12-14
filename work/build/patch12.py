# -*- coding: utf-8 -*-
"""Layout fixes for the enlarged type: shorter lines + taller boxes."""

def patch(path, pairs, allow_missing=False):
    s = open(path, encoding='utf-8').read()
    for old, new in pairs:
        if old not in s:
            if allow_missing:
                print("skip:", old[:40]); continue
            raise SystemExit("NOT FOUND %s: %s" % (path, old[:60]))
        s = s.replace(old, new)
    open(path, 'w', encoding='utf-8', newline='').write(s)

# ---------------- S8: rows rebuilt for 14pt titles -------------------------
patch('work/build/part2.py', [
    ('("REVIEW", "Huang 等｜纳米酶：分类、机制与调控"', '("REVIEW", "Huang 等｜纳米酶综述"'),
    ('("ORIGINAL 1", "Yu 等｜缺陷工程实现活性中心协同"', '("ORIGINAL 1", "Yu 等｜缺陷工程实现协同"'),
    ('("ORIGINAL 2", "Liu 等｜铜缺陷 NOX 纳米酶对异质性"', '("ORIGINAL 2", "Liu 等｜铜缺陷 NOX 纳米酶"'),
    ('("ORIGINAL 3", "Rong 等｜COF 在溶酶体内自组装"', '("ORIGINAL 3", "Rong 等｜溶酶体内自组装"'),
    ('    y = 1.50 + i * 0.98\n    rect(s, 0.62, y, 7.95, 0.90,',
     '    y = 1.50 + i * 1.04\n    rect(s, 0.62, y, 7.95, 0.96,'),
    ('    pill(s, 0.72, y + 0.30, 1.04, 0.30, typ, fill=col, color=WHITE, size=6.8)',
     '    pill(s, 0.72, y + 0.32, 1.26, 0.32, typ, fill=col, color=WHITE, size=6.2)'),
    ('    add_text(s, 1.88, y + 0.07, 3.55, 0.30, [P(title, 9.4, True, NAVY, line=1.0, space_after=0)])',
     '    add_text(s, 2.08, y + 0.06, 3.30, 0.34, [P(title, 8.8, True, NAVY, line=1.0, space_after=0)])'),
    ('    add_text(s, 1.88, y + 0.42, 3.55, 0.26, [P(jn, 7.4, False, MUTED, line=1.0, space_after=0)])',
     '    add_text(s, 2.08, y + 0.46, 3.45, 0.28, [P(jn, 7.0, False, MUTED, line=1.0, space_after=0)])'),
    ('    add_text(s, 5.46, y + 0.04, 0.95, 0.30, [P(cite, 10.2, True, BLUE, align=PP_ALIGN.RIGHT, line=1.0, space_after=0)])',
     '    add_text(s, 5.60, y + 0.04, 0.92, 0.32, [P(cite, 9.4, True, BLUE, align=PP_ALIGN.RIGHT, line=1.0, space_after=0)])'),
    ('    add_text(s, 5.46, y + 0.38, 0.95, 0.24, [P(src, 6.4, False, MUTED, align=PP_ALIGN.RIGHT, line=1.0, space_after=0)])',
     '    add_text(s, 5.58, y + 0.44, 0.94, 0.26, [P(src, 5.8, False, MUTED, align=PP_ALIGN.RIGHT, line=1.0, space_after=0)])'),
    ('    add_text(s, 6.50, y + 0.04, 2.00, 0.80,\n             [P(role, 8.2, True, TXT, line=1.04, space_after=0)], anchor=MSO_ANCHOR.MIDDLE)',
     '    add_text(s, 6.62, y + 0.06, 1.90, 0.84,\n             [P(role, 7.6, True, TXT, line=1.04, space_after=0)], anchor=MSO_ANCHOR.MIDDLE)'),
    ('    rect(s, x, 5.46, 1.90, 0.58, fill=SKY, line=SKY2, radius=0.10)',
     '    rect(s, x, 5.70, 1.90, 0.62, fill=SKY, line=SKY2, radius=0.10)'),
    ('    add_text(s, x + 0.10, 5.48, 1.70, 0.26, [P(k, 7.4, True, NAVY, line=1.0, space_after=0)])',
     '    add_text(s, x + 0.10, 5.72, 1.70, 0.26, [P(k, 6.8, True, NAVY, line=1.0, space_after=0)])'),
    ('    add_text(s, x + 0.10, 5.74, 1.70, 0.24, [P(v, 6.8, False, MUTED, line=1.0, space_after=0)])',
     '    add_text(s, x + 0.10, 5.98, 1.70, 0.24, [P(v, 6.2, False, MUTED, line=1.0, space_after=0)])'),
    ('rect(s, 8.78, 1.50, 3.93, 2.86, fill=WHITE, line=SKY2, radius=0.05)',
     'rect(s, 8.78, 1.50, 3.93, 3.06, fill=WHITE, line=SKY2, radius=0.05)'),
    ('add_text(s, 8.94, 4.06, 3.66, 0.26,', 'add_text(s, 8.94, 4.24, 3.66, 0.26,'),
    ('rect(s, 8.78, 4.52, 3.93, 1.52, fill=SKY, line=SKY2, radius=0.07)',
     'rect(s, 8.78, 4.66, 3.93, 1.42, fill=SKY, line=SKY2, radius=0.07)'),
    ('add_text(s, 8.94, 4.60, 3.6, 0.24, [P("由此得到的两点判断"', 'add_text(s, 8.94, 4.74, 3.6, 0.24, [P("由此得到的两点判断"'),
    ('bullets(s, 8.94, 4.88, 3.62, 1.10, [', 'bullets(s, 8.94, 5.02, 3.62, 1.00, ['),
    ('aside(s, "高被引综述提供领域坐标，同课题组的连续工作提供完整的问题链。", y=6.20)',
     'aside(s, "高被引综述提供领域坐标，同课题组的连续工作提供完整的问题链。", y=6.32)'),
    # S9 strategy trim
    ('"铜缺陷 + NOX 样 NADH 氧化"', '"铜缺陷 + NOX 样氧化"'),
    ('"酸响应自组装 + 808 nm 光热"', '"酸响应组装 + 光热"'),
])

# ---------------- S10 / S12 / S14: gap bullets fit one line ----------------
patch('work/build/part3.py', [
    ('("级联弱　", "多酶反应靠位点接力，各自为战则效率低")', '("级联弱　", "多酶反应需位点接力")'),
    ('("难兼顾　", "催化与光热需两种材料分别实现")', '("难兼顾　", "催化与光热需两种材料")'),
    ('("敏感性不同", "常氧走 OXPHOS，缺氧走糖酵解")', '("敏感性不同", "常氧与缺氧通路不同")'),
    ('("覆盖不全", "单一 ROS 只打掉部分亚群")', '("覆盖不全", "单一 ROS 只打部分亚群")'),
    ('("节点难找", "要找到两类细胞共用的总开关")', '("节点难找", "需两类细胞共用的节点")'),
    ('("酸性不够　", "细胞外仅 pH 6.5–6.9")', '("酸性不够　", "细胞外仅 pH 6.5–6.9")'),
    ('("送不到位　", "不能在溶酶体富集就是空转")', '("送不到位　", "不能在溶酶体富集")'),
    ('("两者分家　", "活性与定位长期分开优化")', '("两者分家　", "活性与定位分开优化")'),
    # S15: efficacy card taller, captions shorter
    ('evidence_card(s, 8.96, 5.54, 3.75, 0.56, "疗效",', 'evidence_card(s, 8.96, 5.52, 3.75, 0.74, "疗效",'),
    ('caption="CAT / OXD / SOD / POD 样活性随 pH 降低而增强（Fig. 4）"',
     'caption="多酶样活性随 pH 降低而增强（Fig. 4）"'),
    ('caption="LPO / GSH / MDA、JC-1、凋亡流式与铁死亡救援（Fig. 5）"',
     'caption="LPO / GSH / MDA、凋亡流式与铁死亡救援（Fig. 5）"'),
])
