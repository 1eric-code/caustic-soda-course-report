# -*- coding: utf-8 -*-
"""Dump deck structure: per-slide shape/picture counts and all text, to deck_structure.txt."""
import os
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

WORK = r'C:\Users\18397\AppData\Roaming\tokenworks-desktop-harness\imported-workspaces\27b734eb498dc6a6\anode_work'
p = Presentation(os.path.join(WORK, 'deck.pptx'))
out = ['slide_width=%s slide_height=%s' % (p.slide_width, p.slide_height),
       'slide_count=%d' % len(list(p.slides))]


def walk(shapes, depth):
    pics = 0
    texts = []
    for sh in shapes:
        if sh.shape_type == MSO_SHAPE_TYPE.GROUP:
            sub_p, sub_t = walk(sh.shapes, depth + 1)
            pics += sub_p
            texts += sub_t
            continue
        if sh.shape_type == MSO_SHAPE_TYPE.PICTURE:
            pics += 1
        if sh.has_text_frame:
            t = sh.text_frame.text.strip()
            if t:
                texts.append('  ' * depth + t.replace('\n', ' | '))
    return pics, texts


for i, s in enumerate(p.slides, 1):
    pics, texts = walk(s.shapes, 0)
    out.append('--- slide %d | pics=%d | shapes=%d' % (i, pics, len(list(s.shapes))))
    for t in texts:
        out.append('    ' + t[:300])

with open(os.path.join(WORK, 'deck_structure.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))
print('slides:', len(list(p.slides)))