from pptx import Presentation
from pptx.util import Emu
import io

p = Presentation('work/src.pptx')
out = []
for i, lay in enumerate(p.slide_layouts):
    out.append("LAYOUT %d %r shapes=%d" % (i, lay.name, len(lay.shapes)))
    for sh in lay.shapes:
        txt = sh.text_frame.text[:40] if sh.has_text_frame else ""
        out.append("   %s %r (%.2f,%.2f) %.2fx%.2f txt=%r" % (
            sh.shape_type, sh.name, Emu(sh.left).inches, Emu(sh.top).inches,
            Emu(sh.width).inches, Emu(sh.height).inches, txt))
m = p.slide_masters[0]
out.append("MASTER shapes:")
for sh in m.shapes:
    txt = sh.text_frame.text[:40] if sh.has_text_frame else ""
    out.append("   %s %r (%.2f,%.2f) %.2fx%.2f txt=%r" % (
        sh.shape_type, sh.name, Emu(sh.left).inches, Emu(sh.top).inches,
        Emu(sh.width).inches, Emu(sh.height).inches, txt))
open('work/layouts.txt', 'w', encoding='utf-8').write("\n".join(out))
print('ok')
