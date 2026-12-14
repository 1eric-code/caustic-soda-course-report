# -*- coding: utf-8 -*-
p = 'work/build/part1.py'
s = open(p, encoding='utf-8').read()
old = '打个比方：更像“可换头的螺丝刀”——同一平台，换位点就换反应。'
new = '打个比方：像“可换头的螺丝刀”——换位点就换反应。'
assert old in s
s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
