# -*- coding: utf-8 -*-
"""Final crops: lei fig6abc & fig5ab; six summary single-panel figures."""
import os, glob, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pylibs'))
import pymupdf

WORK = os.path.dirname(os.path.abspath(__file__))
REFS = os.path.join(WORK, 'refs')
OUT = os.path.join(WORK, 'deliverables', 'figs')
K = 72.0 / 140.0

CROPS = [
    ('files/1232/*.pdf', 8, (112, 95, 1045, 335), 'p17_lei_fig6abc_循环后形貌.png'),
    ('files/1232/*.pdf', 7, (240, 100, 930, 350), 'p18_lei_fig5ab_XPS.png'),
    ('files/1300/*.pdf', 5, (700, 615, 1030, 845), 'sum_fast_time.png'),
    ('files/1285/*.pdf', 7, (110, 665, 575, 1005), 'sum_fast_pouch.png'),
    ('files/1278/*.pdf', 4, (90, 378, 560, 628), 'sum_sn_cycle.png'),
    ('files/1242/*.pdf', 5, (310, 128, 600, 460), 'sum_sic_cycle.png'),
    ('files/1236/*.pdf', 3, (330, 458, 575, 645), 'sum_mos_cycle.png'),
]
docs = {}
for pat, page_no, box, name in CROPS:
    if pat not in docs:
        docs[pat] = pymupdf.open(glob.glob(os.path.join(REFS, pat))[0])
    page = docs[pat][page_no - 1]
    clip = pymupdf.Rect(box[0] * K, box[1] * K, box[2] * K, box[3] * K)
    pix = page.get_pixmap(dpi=300, clip=clip)
    pix.save(os.path.join(OUT, name))
    print('saved', name, pix.width, pix.height)