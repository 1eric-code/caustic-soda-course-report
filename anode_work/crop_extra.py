# -*- coding: utf-8 -*-
"""Extra crops: Lei fig2 a-b and c-d panels."""
import os, glob, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pylibs'))
import pymupdf

WORK = os.path.dirname(os.path.abspath(__file__))
REFS = os.path.join(WORK, 'refs')
OUT = os.path.join(WORK, 'deliverables', 'figs')
K = 72.0 / 140.0

CROPS = [
    (3 + 1, (225, 95, 935, 392), 'p27_lei_fig2ab_COF形貌.png'),
    (4, (225, 390, 935, 645), 'p27_lei_fig2cd_HRTEM.png'),
    (4, (225, 628, 935, 895), 'p27_lei_fig2ef_复合形貌.png'),
]
path = glob.glob(os.path.join(REFS, 'files/1232/*.pdf'))[0]
doc = pymupdf.open(path)
for page_no, box, name in CROPS:
    page = doc[page_no - 1]
    clip = pymupdf.Rect(box[0] * K, box[1] * K, box[2] * K, box[3] * K)
    pix = page.get_pixmap(dpi=300, clip=clip)
    pix.save(os.path.join(OUT, name))
    print('saved', name, pix.width, pix.height)