# -*- coding: utf-8 -*-
"""Crop paper figures at 300 dpi using measured layout anchors (140-dpi px coords)."""
import os, glob, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pylibs'))
import pymupdf

WORK = os.path.dirname(os.path.abspath(__file__))
REFS = os.path.join(WORK, 'refs')
OUT = os.path.join(WORK, 'deliverables', 'figs')
os.makedirs(OUT, exist_ok=True)

K = 72.0 / 140.0

CROPS = [
    # Lei et al. Nat. Commun. 2018, 9, 576 (files/1232)
    ('files/1232/*.pdf', 3, (85, 95, 1073, 425), 'p27_lei_fig1a_COF合成.png'),
    ('files/1232/*.pdf', 3, (85, 430, 1073, 645), 'p27_lei_fig1b_COF@CNTs示意.png'),
    ('files/1232/*.pdf', 4, (85, 630, 1073, 895), 'p27_lei_fig2ef_复合形貌.png'),
    ('files/1232/*.pdf', 5, (85, 95, 1073, 370), 'p27_lei_fig3a_循环.png'),
    ('files/1232/*.pdf', 5, (85, 410, 1073, 690), 'p27_lei_fig3b_容量贡献.png'),
    ('files/1232/*.pdf', 5, (85, 730, 1073, 1000), 'p27_lei_fig3cd_EIS.png'),
    ('files/1232/*.pdf', 6, (85, 95, 660, 350), 'p27_lei_fig4a_原位Raman.png'),
    ('files/1232/*.pdf', 6, (690, 95, 940, 350), 'p27_lei_fig4c_FTIR.png'),
    # Wu et al. Angew. 2024, 63, e202319355 (files/1310)
    ('files/1310/*.pdf', 2, (85, 770, 1073, 1130), 'p28_wu_fig1ac_合成与结构.png'),
    ('files/1310/*.pdf', 2, (85, 1112, 1073, 1318), 'p28_wu_fig1dg_电镜与孔结构.png'),
    ('files/1310/*.pdf', 3, (85, 100, 1073, 690), 'p28_wu_fig2a_静电势.png'),
    ('files/1310/*.pdf', 3, (85, 685, 1073, 885), 'p28_wu_fig2b_涂层机理.png'),
    ('files/1310/*.pdf', 4, (85, 98, 1073, 440), 'p28_wu_fig3a_锂铜首效.png'),
    ('files/1310/*.pdf', 5, (85, 98, 545, 358), 'p28_wu_fig4a_倍率.png'),
    ('files/1310/*.pdf', 5, (85, 365, 560, 645), 'p28_wu_fig4d_全电池.png'),
]

for glob_pat, page_no, box, name in CROPS:
    hits = glob.glob(os.path.join(REFS, glob_pat))
    doc = pymupdf.open(hits[0])
    page = doc[page_no - 1]
    clip = pymupdf.Rect(box[0] * K, box[1] * K, box[2] * K, box[3] * K)
    pix = page.get_pixmap(dpi=300, clip=clip)
    pix.save(os.path.join(OUT, name))
    print('saved', name, pix.width, 'x', pix.height)
print('done')