# -*- coding: utf-8 -*-
"""解析版式内含形状 + 实例PPT页面几何网格。"""
import sys
from pptx import Presentation
from pptx.util import Emu

def inch(v):
    return round(Emu(v).inches, 2) if v is not None else None

tpl = Presentation(sys.argv[1])
print("=== TEMPLATE LAYOUT SHAPES ===")
for i, layout in enumerate(tpl.slide_masters[0].slide_layouts):
    print(f"[{i}] {layout.name}:")
    for shp in layout.shapes:
        t = ""
        if shp.has_text_frame:
            t = shp.text_frame.text.replace("\n", "/")[:40]
        print(f"    {shp.shape_type} '{shp.name[:22]}' @({inch(shp.left)},{inch(shp.top)}) {inch(shp.width)}x{inch(shp.height)} '{t}'")
print("=== MASTER SHAPES ===")
for shp in tpl.slide_masters[0].shapes:
    t = ""
    if shp.has_text_frame:
        t = shp.text_frame.text.replace("\n", "/")[:40]
    print(f"    {shp.shape_type} '{shp.name[:22]}' @({inch(shp.left)},{inch(shp.top)}) {inch(shp.width)}x{inch(shp.height)} '{t}'")

ex = Presentation(sys.argv[2])
print("=== EXAMPLE 汇总版 ===")
print("size:", inch(ex.slide_width), "x", inch(ex.slide_height), "slides:", len(ex.slides._sldIdLst))
for si, slide in enumerate(ex.slides):
    if si >= int(sys.argv[3]):
        print("...truncated")
        break
    print(f"[S{si+1}] layout='{slide.slide_layout.name}'")
    for shp in slide.shapes:
        t = ""
        if shp.has_text_frame:
            t = " / ".join(p.text for p in shp.text_frame.paragraphs if p.text.strip())[:70]
        fill = ""
        try:
            if shp.fill.type is not None and str(shp.fill.type) != "MSO_FILL_TYPE.BACKGROUND (5)":
                fill = str(shp.fill.fore_color.rgb) if shp.fill.type == 1 else str(shp.fill.type)
        except Exception:
            pass
        print(f"    {shp.shape_type} '{shp.name[:20]}' @({inch(shp.left)},{inch(shp.top)}) {inch(shp.width)}x{inch(shp.height)} fill={fill} '{t}'")