import io
from pptx import Presentation
from pptx.util import Emu
p = Presentation(r"C:\Users\18397\Desktop\纳米酶文献汇报 专业英语.pptx")
out = io.StringIO()
w = out.write
w(f"SIZE {p.slide_width/914400:.2f} x {p.slide_height/914400:.2f}\n")
w(f"SLIDES {len(p.slides)}\n")
for i, s in enumerate(p.slides, 1):
    w("="*70+"\n")
    w(f"SLIDE {i} layout={s.slide_layout.name}\n")
    try:
        bg = s.background.fill.type
        w(f"  background fill type={bg}\n")
    except Exception as e:
        w(f"  bg err {e}\n")
    for sh in s.shapes:
        w(f"  [{sh.shape_type}] {sh.name!r} pos=({Emu(sh.left).inches:.2f},{Emu(sh.top).inches:.2f}) size=({Emu(sh.width).inches:.2f}x{Emu(sh.height).inches:.2f})\n")
        if sh.shape_type == 13:
            try:
                w(f"      IMG {sh.image.filename} {sh.image.size} ext={sh.image.ext}\n")
            except Exception as e:
                w(f"      IMG err {e}\n")
        if sh.has_text_frame:
            for para in sh.text_frame.paragraphs:
                runs = [(r.text, r.font.size.pt if r.font.size else None, r.font.bold, r.font.name, (str(r.font.color.type))) for r in para.runs]
                if not runs: continue
                w("      P: " + " || ".join(f"{t!r}[{sz},{b},{fn},{col}]" for t,sz,b,fn,col in runs) + "\n")
        if sh.has_table:
            for r in sh.table.rows:
                w("      ROW: " + " | ".join(c.text for c in r.cells) + "\n")
    if s.has_notes_slide:
        nt = s.notes_slide.notes_text_frame.text
        if nt.strip():
            w("  NOTES: " + nt.replace("\n", " / ") + "\n")
open("work/dump.txt","w",encoding="utf-8").write(out.getvalue())
print("ok")

