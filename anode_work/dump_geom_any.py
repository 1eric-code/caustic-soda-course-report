# -*- coding: utf-8 -*-
"""Dump geometry for chosen slides. Usage: dump_geom_any.py in.pptx out.txt s1,s2,... (1-based)"""
import os, sys
from pptx import Presentation

src, dst, slist = sys.argv[1], sys.argv[2], sys.argv[3]
p = Presentation(src)
EMU_CM = 360000.0
out = ['size=%sx%s' % (p.slide_width, p.slide_height)]
for idx in [int(x) for x in slist.split(',')]:
    s = p.slides[idx - 1]
    out.append('===== slide %d | layout=%s' % (idx, s.slide_layout.name))
    for sh in s.shapes:
        out.append('%-30s type=%-18s L=%.2f T=%.2f W=%.2f H=%.2f' % (
            sh.name, str(sh.shape_type),
            (sh.left or 0) / EMU_CM, (sh.top or 0) / EMU_CM,
            (sh.width or 0) / EMU_CM, (sh.height or 0) / EMU_CM))
        if sh.shape_type == 13:
            try:
                out.append('    img %dx%d ext=%s' % (sh.image.size[0], sh.image.size[1], sh.image.ext))
            except Exception as e:
                out.append('    img err %s' % e)
        if sh.has_text_frame and sh.text_frame.text.strip():
            for pi, para in enumerate(sh.text_frame.paragraphs):
                fonts = []
                for r in para.runs:
                    fonts.append('%s/%s/%s' % (r.font.name, r.font.size and r.font.size.pt, r.font.bold))
                out.append('    p%d [%s] %s' % (pi, ','.join(fonts[:2]), para.text[:150]))
with open(dst, 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))
print('ok')