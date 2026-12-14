# -*- coding: utf-8 -*-
p = 'work/build/part3.py'
s = open(p, encoding='utf-8').read()

pairs = [
    # idea pages: light aside instead of a band
    ('    conclusion(s, concl, y=6.10)\n    source(s, src, y=6.80)',
     '    aside(s, concl, y=6.14)\n    source(s, src, y=6.82)'),
    # P11 JACS results: drop band, let figures/boxes fill the page
    ('add_figure(s, "JACS_p06_Im7.png", 0.62, 4.34, 5.30, 1.64,',
     'add_figure(s, "JACS_p06_Im7.png", 0.62, 4.34, 5.30, 1.82,'),
    ('rect(s, 6.20, 5.54, 6.48, 0.42, fill=GRAY, line=GRAY2, radius=0.16)',
     'rect(s, 6.20, 5.60, 6.48, 0.60, fill=GRAY, line=GRAY2, radius=0.16)'),
    ('add_text(s, 6.36, 5.54, 6.18, 0.42,',
     'add_text(s, 6.36, 5.60, 6.18, 0.60,'),
    ('conclusion(s, "结论：缺陷协同让一种材料同时具备多酶样活性与光热能力，把“催化增强”变成了“代谢断供”。", y=6.10)',
     'aside(s, "缺陷协同让一种材料同时具备多酶样活性与光热能力，把“催化增强”变成了“代谢断供”。", y=6.30)'),
    # P13 NT results
    ('add_figure(s, "NT_p05_X1.png", 0.62, 1.54, 4.34, 4.44,',
     'add_figure(s, "NT_p05_X1.png", 0.62, 1.54, 4.34, 4.62,'),
    ('rect(s, 5.16, 4.58, 7.48, 1.36, fill=GRAY, line=GRAY2, radius=0.07)',
     'rect(s, 5.16, 4.58, 7.48, 1.58, fill=GRAY, line=GRAY2, radius=0.07)'),
    ('add_text(s, 5.32, 4.92, 7.16, 0.94,',
     'add_text(s, 5.32, 4.92, 7.16, 1.16,'),
    ('conclusion(s, "结论：以 NAD/NADH 为共同节点，一种纳米酶就能同时干预 OXPHOS 与糖酵解——这是“适应异质性”的可行路径。", y=6.10)',
     'aside(s, "以 NAD/NADH 为共同节点，一种纳米酶就能同时干预 OXPHOS 与糖酵解——这是“适应异质性”的可行路径。", y=6.30)'),
    # P15 AHM results
    ('add_figure(s, "AHM_p08_Im6.png", 0.62, 1.78, 4.00, 4.20,',
     'add_figure(s, "AHM_p08_Im6.png", 0.62, 1.78, 4.00, 4.34,'),
    ('add_figure(s, "AHM_p09_Im7.png", 4.74, 1.78, 4.24, 4.20,',
     'add_figure(s, "AHM_p09_Im7.png", 4.74, 1.78, 4.24, 4.34,'),
    ('conclusion(s, "结论：溶酶体组装不只是“定位结果”，它把结构变化 → 催化增强 → 膜损伤 → 铁死亡连成了一条完整因果链。", y=6.10)',
     'aside(s, "溶酶体组装不只是“定位结果”，它把结构变化 → 催化增强 → 膜损伤 → 铁死亡连成了一条完整因果链。", y=6.40)'),
]
for old, new in pairs:
    if old not in s:
        raise SystemExit("NOT FOUND: " + old[:50])
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('part3 conclusion calls left:', s.count('conclusion(s,'))
