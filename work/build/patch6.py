# -*- coding: utf-8 -*-
p = 'work/build/part2.py'
s = open(p, encoding='utf-8').read()
old = '[P("2022 年后阶梯式上升：近三年合计 22 篇，占近八年总量的七成以上", 8.6, False, MUTED, line=1.0, space_after=0)])'
new = '[P("2022 年起阶梯式上升：2024–2026 年分别为 6、7、9 篇（截至 2026 年 11 月）", 8.6, False, MUTED, line=1.0, space_after=0)])'
assert old in s
s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
