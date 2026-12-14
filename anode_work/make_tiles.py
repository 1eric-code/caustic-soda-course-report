# -*- coding: utf-8 -*-
"""Normalize figures onto uniform white canvases (same size/aspect) for tiled grids."""
import os
from PIL import Image

WORK = os.path.dirname(os.path.abspath(__file__))
FIGS = os.path.join(WORK, 'deliverables', 'figs')
CW = 2418
CH_MAP = {'t17': 916, 't18': 916, 't19': 1003}
PAD_MAP = {'t17': 16, 't18': 16, 't19': 10}

GROUPS = {
    't17': ['p27_lei_fig1a_COF合成.png', 'p27_lei_fig2ab_COF形貌.png', 'p27_lei_fig2cd_HRTEM.png',
            'p27_lei_fig1b_COF@CNTs示意.png', 'p27_lei_fig2ef_复合形貌.png', 'p17_lei_fig6abc_循环后形貌.png'],
    't18': ['p27_lei_fig4a_原位Raman.png', 'p27_lei_fig4c_FTIR.png', 'p18_lei_fig5ab_XPS.png',
            'p27_lei_fig3a_循环.png', 'p27_lei_fig3b_容量贡献.png', 'p27_lei_fig3cd_EIS.png'],
    't19': ['sum_fast_time.png', 'sum_fast_pouch.png', 'sum_sn_cycle.png',
            'sum_sic_cycle.png', 'sum_mos_cycle.png', 'p27_lei_fig3a_循环.png'],
}

for prefix, names in GROUPS.items():
    ch, pad = CH_MAP[prefix], PAD_MAP[prefix]
    for i, n in enumerate(names, 1):
        im = Image.open(os.path.join(FIGS, n)).convert('RGB')
        r = min((CW - 2 * pad) / im.width, (ch - 2 * pad) / im.height)
        im = im.resize((int(im.width * r), int(im.height * r)))
        canvas = Image.new('RGB', (CW, ch), 'white')
        canvas.paste(im, ((CW - im.width) // 2, (ch - im.height) // 2))
        canvas.save(os.path.join(FIGS, '%s_%d.png' % (prefix, i)))
    print(prefix, 'done')