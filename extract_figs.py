# -*- coding: utf-8 -*-
"""从4篇OA论文PDF提取插图清单 + 从汇总版提取校徽logo。"""
import os, sys, io
PDFDIR = r"C:\Users\18397\AppData\Roaming\tokenworks-desktop-harness\imported-workspaces\27b734eb498dc6a6\paper_pdfs"
OUT = r"C:\Users\18397\AppData\Roaming\tokenworks-desktop-harness\imported-workspaces\27b734eb498dc6a6\figs"
os.makedirs(OUT, exist_ok=True)

fitz = None
try:
    sys.path.insert(0, r"C:\Users\18397\AppData\Roaming\tokenworks-desktop-harness\imported-workspaces\27b734eb498dc6a6\anode_work\pylibs")
    import fitz as _fitz
    fitz = _fitz
    print("pymupdf via anode pylibs OK")
except Exception as e:
    print("pymupdf fail:", e)

if fitz:
    for name in ["hou2018_natcommun", "xiao2023_natcommun", "li2021_transTJU", "gebhard2019_materials"]:
        path = os.path.join(PDFDIR, name + ".pdf")
        doc = fitz.open(path)
        print(f"--- {name}: {doc.page_count} pages")
        seen = set()
        for pno in range(doc.page_count):
            page = doc[pno]
            for img in page.get_images(full=True):
                xref = img[0]
                if xref in seen:
                    continue
                seen.add(xref)
                try:
                    pix = fitz.Pixmap(doc, xref)
                    if pix.n - pix.alpha > 3:
                        pix = fitz.Pixmap(fitz.csRGB, pix)
                    w, h = pix.width, pix.height
                    if w < 350 or h < 250:
                        continue
                    fn = os.path.join(OUT, f"{name}_p{pno+1}_x{xref}_{w}x{h}.png")
                    pix.save(fn)
                    print(f"    saved {os.path.basename(fn)} ({os.path.getsize(fn)//1024} KB)")
                except Exception as e:
                    print("    skip xref", xref, e)
        doc.close()
else:
    from pypdf import PdfReader
    for name in ["hou2018_natcommun", "xiao2023_natcommun", "li2021_transTJU", "gebhard2019_materials"]:
        r = PdfReader(os.path.join(PDFDIR, name + ".pdf"))
        print(f"--- {name} (pypdf): {len(r.pages)} pages")
        for pno, page in enumerate(r.pages):
            try:
                imgs = page.images
            except Exception as e:
                print("    no images attr:", e); continue
            for i, im in enumerate(imgs):
                try:
                    data = im.data
                    from PIL import Image
                    p = io.BytesIO(data)
                    with Image.open(p) as img0:
                        w, h = img0.size
                    if w < 350 or h < 250:
                        continue
                    fn = os.path.join(OUT, f"{name}_p{pno+1}_i{i}_{w}x{h}.png")
                    with open(fn, "wb") as f:
                        f.write(data)
                    print(f"    saved {os.path.basename(fn)} ({len(data)//1024} KB)")
                except Exception as e:
                    print("    skip:", e)

# 校徽logo：从汇总版S3的 图片 11
from pptx import Presentation
ex = Presentation(r"C:\Users\18397\xwechat_files\wxid_hl0ktbya7rwo29_af97\msg\file\2026-12\汇总版.pptx")
sl = ex.slides[2]
for shp in sl.shapes:
    if shp.shape_type == 13 and shp.name.startswith("图片 11"):
        blob = shp.image.blob
        ext = shp.image.ext
        fn = os.path.join(OUT, f"logo_ustc.{ext}")
        with open(fn, "wb") as f:
            f.write(blob)
        print("LOGO saved:", fn, shp.image.size, len(blob) // 1024, "KB")
        break