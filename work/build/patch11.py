# -*- coding: utf-8 -*-
"""Final type scale (body capped at 14.6pt) + remove metaphor strips."""

p = 'work/build/deck.py'
s = open(p, encoding='utf-8').read()
start = s.index("def _scale(s):")
end = s.index("def set_run(")
new_scale = '''def _scale(s):
    """Presentation legibility: body copy lands at 12-14.6 pt, titles unchanged."""
    if s < 10.4:
        return min(s * 1.55, 14.6)
    if s < 12.6:
        return s * 1.30
    if s < 16.5:
        return s * 1.08
    return s


'''
s = s[:start] + new_scale + s[end:]
open(p, 'w', encoding='utf-8', newline='').write(s)

# drop the two metaphor strips (rect + text) from S2
p = 'work/build/part1.py'
lines = open(p, encoding='utf-8').read().split('\n')
out, skip_rect = [], False
for ln in lines:
    if '打个比方' in ln:
        continue
    if 'rect(s, 0.86, 3.40' in ln or 'rect(s, 7.32, 3.40' in ln:
        continue
    out.append(ln)
s = '\n'.join(out)
# card heights no longer need strip room; move the chip row up
s = s.replace('rect(s, 0.62, 1.58, 5.62, 2.44, fill=GRAY', 'rect(s, 0.62, 1.58, 5.62, 2.24, fill=GRAY')
s = s.replace('rect(s, 7.08, 1.58, 5.62, 2.44, fill=SKY', 'rect(s, 7.08, 1.58, 5.62, 2.24, fill=SKY')
s = s.replace('add_text(s, 0.62, 4.16, 8.4, 0.28,', 'add_text(s, 0.62, 3.96, 8.4, 0.28,')
s = s.replace('rect(s, x, 4.48, cw, 0.94, fill=WHITE', 'rect(s, x, 4.28, cw, 1.04, fill=WHITE')
s = s.replace('add_text(s, x + 0.08, 4.52, cw - 0.16, 0.30,', 'add_text(s, x + 0.08, 4.34, cw - 0.16, 0.30,')
s = s.replace('add_text(s, x + 0.08, 4.84, cw - 0.16, 0.54,', 'add_text(s, x + 0.08, 4.66, cw - 0.16, 0.60,')
s = s.replace('rect(s, 0.62, 5.56, 12.09, 0.38, fill=GRAY', 'rect(s, 0.62, 5.52, 12.09, 0.40, fill=GRAY')
open(p, 'w', encoding='utf-8', newline='').write(s)
print("ok, 打个比方 left:", s.count("打个比方"))
