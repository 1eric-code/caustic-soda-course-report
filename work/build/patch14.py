# -*- coding: utf-8 -*-
p = 'work/build/part4.py'
s = open(p, encoding='utf-8').read()
pairs = [
    ('"类酶中心“有数量、没协同”，级联效率低"', '"类酶中心数量多但协同差"'),
    ('"Cu₂₋ₓSe 铜缺陷 + NOX 样两个半反应耦合"', '"Cu₂₋ₓSe + 两半反应耦合"'),
    ('    add_text(s, x + 0.16, 3.82, 3.6, 0.22, [P("ADVANCE"',
     '    add_text(s, x + 0.16, 3.86, 3.6, 0.22, [P("ADVANCE"'),
    ('    add_text(s, x + 0.16, 4.04, 3.66, 0.50, [P(adv',
     '    add_text(s, x + 0.16, 4.08, 3.66, 0.50, [P(adv'),
    ('"把三篇的贡献抽象一下，正好是三个词——它们也是评价新一代纳米酶的三把尺子。"',
     '"三篇工作的贡献可归纳为三个维度，也可作为评价新一代纳米酶的参考。"'),
    ('"氧空位 25.0%、光热 61.5% 可同时实现"', '"氧空位 25.0% 与光热 61.5% 同时实现"'),
]
for old, new in pairs:
    if old not in s:
        print("MISS:", old[:40])
        continue
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)

p = 'work/build/part2.py'
s = open(p, encoding='utf-8').read()
s = s.replace('2022 年起阶梯式上升：2024–2026 年分别为 6、7、9 篇', '2022 年起持续上升：2024–2026 年分别为 6、7、9 篇')
open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
