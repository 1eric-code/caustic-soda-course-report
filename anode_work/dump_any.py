# -*- coding: utf-8 -*-
"""Dump any pptx structure: slides, shapes geometry, text, tables, images. Usage: dump_any.py in.pptx out.txt"""
import os, sys
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

src, dst = sys.argv[1], sys.argv[2]
p = Presentation(src)
EMU_CM = 360000.0
out = ['slide_count=%d  size=%sx%s' % (len(list(p.slides)), p.slide_width, p.slide_height)]


def walk(shapes, depth):
    pics, texts = 0, []
    for sh in shapes:
        if sh.shape_type == MSO_SHAPE_TYPE.GROUP:
            sp, st = walk(sh.shapes, depth + 1)
            pics += sp
            texts += st
            continue
        if sh.shape_type == MSO_SHAPE_TYPE.PICTURE:
            pics += 1
            w, h = sh.image.size
            texts.append('  ' * depth + '[PIC %dx%d pos=%.1f,%.1f size=%.1fx%.1f]' % (
                w, h, sh.left / EMU_CM if sh.left is not None else -1,
                sh.top / EMU_CM if sh.top is not None else -1,
                sh.width / EMU_CM if sh.width is not None else -1,
                sh.height / EMU_CM if sh.height is not None else -1))
        if sh.has_text_frame and sh.text_frame.text.strip():
            texts.append('  ' * depth + sh.text_frame.text.strip().replace('\n', ' | ')[:260])
        if sh.has_table:
            texts.append('  ' * depth + '[TABLE %dx%d]' % (len(sh.table.rows), len(sh.table.columns)))
            for r in sh.table.rows:
                texts.append('  ' * depth + '   ' + ' | '.join(c.text.strip()[:60] for c in r.cells))
    return pics, texts


for i, s in enumerate(p.slides, 1):
    pics, texts = walk(s.shapes, 0)
    out.append('--- slide %d | pics=%d' % (i, pics))
    out += texts

with open(dst, 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))
print('slides:', len(list(p.slides)))