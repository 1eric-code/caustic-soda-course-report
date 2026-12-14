# -*- coding: utf-8 -*-
"""Dump shape geometry for slides 27-31 (1-based) to geometry.txt."""
import os
from pptx import Presentation
from pptx.util import Emu

WORK = r'C:\Users\18397\AppData\Roaming\tokenworks-desktop-harness\imported-workspaces\27b734eb498dc6a6\anode_work'
p = Presentation(os.path.join(WORK, 'deck.pptx'))
EMU_CM = 360000.0
out = []
for idx in [26, 27, 28, 29, 30]:
    s = p.slides[idx]
    out.append('===== slide %d | layout=%s' % (idx + 1, s.slide_layout.name))
    for sh in s.shapes:
        line = '%-28s type=%-22s L=%.2f T=%.2f W=%.2f H=%.2f' % (
            sh.shape_id and sh.name or '?', str(sh.shape_type),
            sh.left / EMU_CM if sh.left is not None else -1,
            sh.top / EMU_CM if sh.top is not None else -1,
            sh.width / EMU_CM if sh.width is not None else -1,
            sh.height / EMU_CM if sh.height is not None else -1)
        out.append(line)
        if sh.shape_type == 13 or 'PICTURE' in str(sh.shape_type):
            try:
                line2 = '    image: %s' % sh.image.filename_or_url if hasattr(sh.image, 'filename_or_url') else '    image: blob'
                out.append(line2)
                out.append('    ext=%s dpi=%s px=%sx%s' % (sh.image.ext, sh.image.dpi, sh.image.size[0], sh.image.size[1]))
            except Exception as e:
                out.append('    image err %s' % e)
        if sh.has_text_frame and sh.text_frame.text.strip():
            t = sh.text_frame.text.strip().replace('\n', ' | ')
            out.append('    text: ' + t[:220])
        if sh.has_table:
            out.append('    TABLE rows=%d cols=%d' % (len(sh.table.rows), len(sh.table.columns)))
with open(os.path.join(WORK, 'geometry.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))
print('done')