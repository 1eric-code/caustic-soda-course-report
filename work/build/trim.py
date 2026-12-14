# -*- coding: utf-8 -*-
"""Trim uniform white borders from extracted figures so they fill their frames."""
import os, glob
from PIL import Image, ImageChops

SRC = "work/figs"
DST = "work/figs_t"
os.makedirs(DST, exist_ok=True)

def trim_white(im, thr=250):
    rgb = im.convert("RGB")
    w, h = rgb.size
    # bbox of pixels that are NOT near-white
    gray = rgb.convert("L")
    mask = gray.point(lambda v: 0 if v >= thr else 255)
    bbox = mask.getbbox()
    if not bbox:
        return im, (0, 0, 0, 0)
    x0, y0, x1, y1 = bbox
    pad = 4
    x0 = max(0, x0 - pad); y0 = max(0, y0 - pad)
    x1 = min(w, x1 + pad); y1 = min(h, y1 + pad)
    if (x1 - x0) * (y1 - y0) < 0.4 * w * h:
        return im, (0, 0, 0, 0)   # too aggressive, keep original
    return rgb.crop((x0, y0, x1, y1)), (x0, y0, x1, y1)

report = []
for f in sorted(glob.glob(os.path.join(SRC, "*.png"))):
    im = Image.open(f)
    out, box = trim_white(im)
    out.save(os.path.join(DST, os.path.basename(f)))
    report.append("%s %s -> %s %s" % (os.path.basename(f), im.size, out.size,
                                      "" if box == (0, 0, 0, 0) else box))
open("work/figs_trim.txt", "w", encoding="utf-8").write("\n".join(report))
print(len(report))
