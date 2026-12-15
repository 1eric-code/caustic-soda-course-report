# -*- coding: utf-8 -*-
"""解析模板与实例PPTX：主题色、版式、页面结构模式。"""
import sys
from pptx import Presentation
from pptx.util import Emu

def dump(path, tag, max_slides=99):
    prs = Presentation(path)
    print("=" * 20, tag, "=" * 20)
    print("slide size:", prs.slide_width, "x", prs.slide_height,
          "=", round(Emu(prs.slide_width).inches, 2), "x", round(Emu(prs.slide_height).inches, 2), "in")
    print("slide count:", len(prs.slides.__iter__.__self__._sldIdLst))
    print("--- layouts ---")
    for i, layout in enumerate(prs.slide_masters[0].slide_layouts):
        print(f"  [{i}] {layout.name}")
    print("--- theme colors (master) ---")
    from pptx.oxml.ns import qn
    master = prs.slide_masters[0]
    theme = master.element.getroottree()
    # theme part
    try:
        tp = master.part.part_related_by.__self__  # fallback
    except Exception:
        pass
    for rel in master.part.rels.values():
        if "theme" in rel.reltype:
            theme_part = rel.target_part
            xml = theme_part.blob.decode("utf-8", "ignore")
            import re
            for m in re.finditer(r'<a:(dk1|lt1|dk2|lt2|accent1|accent2|accent3|accent4|accent5|accent6)>.*?(?:val="([0-9A-Fa-f]{6})"|lastClr="([0-9A-Fa-f]{6})")', xml):
                print("  ", m.group(1), m.group(2) or m.group(3))
            for m in re.finditer(r'<a:(majorFont|minorFont)>\s*<a:latin typeface="([^"]*)"(?:[^>]*>)?(?:\s*<a:ea typeface="([^"]*)")?', xml):
                print("   font", m.group(1), m.group(2), m.group(3))
            break
    print("--- slides ---")
    for si, slide in enumerate(prs.slides):
        if si >= max_slides:
            print("  ... (truncated)")
            break
        texts = []
        for shp in slide.shapes:
            t = ""
            if shp.has_text_frame:
                t = " / ".join(p.text for p in shp.text_frame.paragraphs if p.text.strip())[:60]
            texts.append(f"{shp.shape_type},{shp.name[:18]},'{t}'")
        print(f"  [S{si+1}] layout='{slide.slide_layout.name}' shapes={len(slide.shapes)}")
        for t in texts[:14]:
            print("      ", t)

dump(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 99)