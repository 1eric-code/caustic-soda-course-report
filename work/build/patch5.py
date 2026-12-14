# -*- coding: utf-8 -*-
p = 'work/build/part2.py'
s = open(p, encoding='utf-8').read()
pairs = [
    ('rect(s, x, 1.56, 3.96, 4.34, fill=WHITE, line=SKY2, radius=0.06)',
     'rect(s, x, 1.56, 3.96, 4.42, fill=WHITE, line=SKY2, radius=0.06)'),
    ('add_text(s, x + 0.14, 5.42, 3.68, 0.22, [P("ADVANCE"',
     'add_text(s, x + 0.14, 5.44, 3.68, 0.22, [P("ADVANCE"'),
    ('add_text(s, x + 0.14, 5.60, 3.68, 0.24, [P(adv',
     'add_text(s, x + 0.14, 5.62, 3.68, 0.24, [P(adv'),
    ('y=6.06, w=11.8, size=12.2, color=NAVY)', 'y=6.14, w=11.8, size=12.2, color=NAVY)'),
]
for old, new in pairs:
    if old not in s:
        raise SystemExit("NOT FOUND: " + old[:50])
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
