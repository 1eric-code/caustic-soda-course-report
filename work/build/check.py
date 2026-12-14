from pptx import Presentation
from pptx.util import Emu

p = Presentation("纳米酶文献汇报 专业英语_优化版.pptx")
out = []
out.append("slides=%d  size=%.2fx%.2f" % (len(p.slides), p.slide_width / 914400, p.slide_height / 914400))
W = p.slide_width / 914400
H = p.slide_height / 914400
for i, s in enumerate(p.slides, 1):
    texts = []
    oob = []
    for sh in s.shapes:
        if sh.left is None:
            continue
        l, t = Emu(sh.left).inches, Emu(sh.top).inches
        r, b = Emu(sh.left + sh.width).inches, Emu(sh.top + sh.height).inches
        if l < -0.02 or t < -0.02 or r > W + 0.02 or b > H + 0.02:
            oob.append("%s(%.2f,%.2f,%.2f,%.2f)" % (sh.name, l, t, r, b))
        if sh.has_text_frame and sh.text_frame.text.strip():
            texts.append(sh.text_frame.text.strip().replace("\n", " / "))
    title = ""
    for t in texts:
        if len(t) > 8:
            title = t[:48]
            break
    nt = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ""
    out.append("[%02d] %s" % (i, title))
    out.append("     shapes=%d notes=%dch oob=%s" % (len(s.shapes), len(nt), oob if oob else "-"))
open("work/final_check.txt", "w", encoding="utf-8").write("\n".join(out))
print("ok")
