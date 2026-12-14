# -*- coding: utf-8 -*-
"""Locate single-panel figure pages in 5 papers + Lei p7-9; output montages."""
import os, glob, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pylibs'))
import pymupdf
from PIL import Image

WORK = os.path.dirname(os.path.abspath(__file__))
REFS = os.path.join(WORK, 'refs')

PAPERS = [
    ('files/1300/*.pdf', ['13.1', '6.5'], '1300'),
    ('files/1285/*.pdf', ['80.8', '6 min', '10 C'], '1285'),
    ('files/1278/*.pdf', ['522', '900'], '1278'),
    ('files/1242/*.pdf', ['74%', '1000'], '1242'),
    ('files/1236/*.pdf', ['509', '126'], '1236'),
]


def montage(paths, out, cols=2, th=900):
    ims = []
    for p in paths:
        im = Image.open(p)
        r = th / im.height
        ims.append(im.resize((int(im.width * r), th)))
    rows = (len(ims) + cols - 1) // cols
    cw = max(i.width for i in ims)
    canvas = Image.new('RGB', (cols * cw, rows * th), 'white')
    for i, im in enumerate(ims):
        canvas.paste(im, ((i % cols) * cw, (i // cols) * th))
    canvas.save(os.path.join(WORK, out))
    print(out, canvas.size)


for pat, kws, tagname in PAPERS:
    path = glob.glob(os.path.join(REFS, pat))[0]
    doc = pymupdf.open(path)
    hit_pages = []
    for i, page in enumerate(doc):
        t = page.get_text()
        if any(k in t for k in kws):
            hit_pages.append(i)
    print(tagname, 'hit pages:', [h + 1 for h in hit_pages])
    sel = hit_pages[:2]
    tmp = []
    for h in sel:
        pix = doc[h].get_pixmap(dpi=100)
        fp = os.path.join(WORK, 'tmp_%s_p%d.png' % (tagname, h + 1))
        pix.save(fp)
        tmp.append(fp)
    if tmp:
        montage(tmp, 'probe_%s.png' % tagname)

# Lei p7-9 montage
doc = pymupdf.open(glob.glob(os.path.join(REFS, 'files/1232/*.pdf'))[0])
tmp = []
for h in [6, 7, 8]:
    pix = doc[h].get_pixmap(dpi=90)
    fp = os.path.join(WORK, 'tmp_lei_p%d.png' % (h + 1))
    pix.save(fp)
    tmp.append(fp)
montage(tmp, 'probe_lei789.png', cols=3, th=800)