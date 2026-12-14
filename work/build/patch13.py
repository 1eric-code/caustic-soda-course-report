# -*- coding: utf-8 -*-
"""part4 layout fixes: tiles, progress bullets, challenge cards."""

p = 'work/build/part4.py'
s = open(p, encoding='utf-8').read()
pairs = [
    # S16 key-number / scale tiles
    ('    rect(s, x + 0.16, 4.62, 1.24, 1.12, fill=WHITE, line=SKY2, radius=0.08)',
     '    rect(s, x + 0.16, 4.58, 1.24, 1.24, fill=WHITE, line=SKY2, radius=0.08)'),
    ('    add_text(s, x + 0.20, 4.66, 1.16, 0.40, [P(num, 15, True, col, align=PP_ALIGN.CENTER, line=1.0, space_after=0)])',
     '    add_text(s, x + 0.20, 4.62, 1.16, 0.42, [P(num, 14, True, col, align=PP_ALIGN.CENTER, line=1.0, space_after=0)])'),
    ('    add_text(s, x + 0.20, 5.06, 1.16, 0.62,\n             [P(numlab, 7.6, False, MUTED, align=PP_ALIGN.CENTER, line=1.0, space_after=0)])',
     '    add_text(s, x + 0.20, 5.06, 1.16, 0.72,\n             [P(numlab, 7.2, False, MUTED, align=PP_ALIGN.CENTER, line=1.04, space_after=0)])'),
    ('    rect(s, x + 1.48, 4.62, 2.32, 1.12, fill=SKY, line=SKY2, radius=0.08)',
     '    rect(s, x + 1.48, 4.58, 2.32, 1.24, fill=SKY, line=SKY2, radius=0.08)'),
    ('    add_text(s, x + 1.58, 4.66, 2.14, 0.24, [P("问题尺度的变化", 8.2, True, BLUE, line=1.0, space_after=0)])',
     '    add_text(s, x + 1.58, 4.64, 2.14, 0.24, [P("问题尺度的变化", 7.6, True, BLUE, line=1.0, space_after=0)])'),
    ('    add_text(s, x + 1.58, 4.92, 2.14, 0.76, [P(shift, 9.2, False, NAVY, line=1.10, space_after=0)])',
     '    add_text(s, x + 1.58, 4.92, 2.14, 0.84, [P(shift, 8.4, False, NAVY, line=1.08, space_after=0)])'),
    # S17 bullets vs 对应 tile
    ('    bullets(s, x + 0.18, 3.66, 3.60, 1.58, points, size=9.6, gap=13, bullet_color=col)',
     '    bullets(s, x + 0.18, 3.64, 3.60, 1.48, points, size=8.6, gap=9, bullet_color=col)'),
    ('    rect(s, x + 0.18, 5.28, 3.60, 0.50, fill=GRAY, line=GRAY2, radius=0.12)',
     '    rect(s, x + 0.18, 5.36, 3.60, 0.48, fill=GRAY, line=GRAY2, radius=0.12)'),
    ('    add_text(s, x + 0.18, 5.28, 3.60, 0.50, [P("对应："',
     '    add_text(s, x + 0.18, 5.36, 3.60, 0.48, [P("对应："'),
    # S18 challenge cards: taller, wider line gaps
    ('    y = 1.55 + (i // 2) * 2.14\n    rect(s, x, y, 5.96, 2.02, fill=WHITE, line=SKY2, radius=0.07)\n    rect(s, x, y, 0.06, 2.02, fill=col, line=None, radius=0)',
     '    y = 1.52 + (i // 2) * 2.22\n    rect(s, x, y, 5.96, 2.12, fill=WHITE, line=SKY2, radius=0.07)\n    rect(s, x, y, 0.06, 2.12, fill=col, line=None, radius=0)'),
    ('    add_text(s, x + 0.22, y + 0.44, 5.56, 0.46, [PR([("挑战�porcelain　", 9.2, True, RED)', 'SKIP'),
    ('    add_text(s, x + 0.22, y + 0.44, 5.56, 0.46, [PR([("挑战　", 9.2, True, RED), (chal, 9.2, False, TXT)], line=1.06, space_after=0)])',
     '    add_text(s, x + 0.22, y + 0.42, 5.56, 0.48, [PR([("挑战　", 8.6, True, RED), (chal, 8.6, False, TXT)], line=1.08, space_after=0)])'),
    ('    add_text(s, x + 0.22, y + 0.94, 5.56, 0.46, [PR([("进展　", 9.2, True, MID), (prog_txt, 9.2, False, TXT)], line=1.06, space_after=0)])',
     '    add_text(s, x + 0.22, y + 0.92, 5.56, 0.48, [PR([("进展　", 8.6, True, MID), (prog_txt, 8.6, False, TXT)], line=1.08, space_after=0)])'),
    ('    add_text(s, x + 0.22, y + 1.44, 5.56, 0.50, [PR([("未来　", 9.2, True, BLUE), (fut, 9.2, False, TXT)], line=1.06, space_after=0)])',
     '    add_text(s, x + 0.22, y + 1.44, 5.56, 0.52, [PR([("未来　", 8.6, True, BLUE), (fut, 8.6, False, TXT)], line=1.08, space_after=0)])'),
]
skip = []
clean = []
for old, new in pairs:
    if new == 'SKIP':
        continue
    clean.append((old, new))
for old, new in clean:
    if old not in s:
        raise SystemExit("NOT FOUND: " + old[:60])
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('part4 patched')
