# -*- coding: utf-8 -*-
"""Rewrite lead/sub/conclusion texts on the 3 COF slides (phys 19-21) with paper-original wording."""
import os
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

WORK = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(WORK, 'huizong.pptx')
DST = os.path.join(WORK, '汇总版_文字修订.pptx')

BLUE = RGBColor(0x15, 0x4C, 0x97)
DBLUE = RGBColor(0x10, 0x3A, 0x78)
RED = RGBColor(0xC0, 0x00, 0x00)
BLACK = RGBColor(0x00, 0x00, 0x00)

NEW = {
    18: {  # printed 17
        'lead': [('有机电极材料存在可逆容量小、活性物种溶出与导电性差等严重问题。', BLUE), ('', BLUE)],
        'sub_l': 'COF 在碳纳米管上受控生长少层 2D 结构',
        'sub_r': '少层 COF 经 π–π 作用包覆于 CNT',
        'concl': [('COF 的紧密堆叠 2D 层使锂离子难以渗入内部活性位点；在碳纳米管上原位少层化', BLACK), ('提高了氧化还原活性位点的利用率', RED), ('。', BLACK)],
    },
    19: {  # printed 18
        'lead': [('锂存储氧化还原反应', BLUE), ('不仅关联常见 C=N 基团', RED), ('，还关联少层 COF 的苯环（C=C）。', BLUE)],
        'sub_l': '每个 C=N 基团结合 1 个锂离子',
        'sub_r': '每个苯环结合 6 个锂离子',
        'concl': [('储锂机制由', RED), ('14 电子氧化还原化学主导：C=N 与苯环共同可逆参与储锂。', BLACK)],
    },
    20: {  # printed 19
        'lead': [('活化后该有机电极提供', BLUE), ('1536 mAh g⁻¹', RED), ('大可逆容量，并可在 100 mA g⁻¹ 下维持 500 圈。', BLUE)],
        'sub_l': '复合物 500 圈达 1021 mAh g⁻¹',
        'sub_r': 'COF 容量贡献 1536 mAh g⁻¹',
        'concl': [('首圈库仑效率 41.3% 主要源于电解液分解与 SEI 膜形成；Rct 由 337 Ω 降至 44 Ω，证实', BLACK), ('渐进活化', RED), ('。', BLACK)],
    },
}

prs = Presentation(SRC)
slides = list(prs.slides)


def set_runs(sh, runs, size, align):
    tf = sh.text_frame
    p = tf.paragraphs[0]
    # keep first run as template, remove the rest
    for r in list(p.runs)[1:]:
        r._r.getparent().remove(r._r)
    if not p.runs:
        r = p.add_run()
    tmpl = p.runs[0]
    base_size = tmpl.font.size
    base_bold = tmpl.font.bold
    base_name = tmpl.font.name
    for r in p.runs:
        r.text = ''
    for text, color in runs:
        r = p.add_run()
        r.text = text
        r.font.size = base_size or Pt(size)
        r.font.bold = base_bold if base_bold is not None else True
        r.font.name = base_name or 'Arial'
        r.font.color.rgb = color
    p.alignment = align


for idx, conf in NEW.items():
    s = slides[idx]
    for sh in s.shapes:
        if not sh.has_text_frame:
            continue
        top = (sh.top or 0) / 360000.0
        left = (sh.left or 0) / 360000.0
        if 2.2 < top < 3.0:
            set_runs(sh, conf['lead'], 20, PP_ALIGN.CENTER)
        elif 4.0 < top < 4.8:
            txt = conf['sub_l'] if left < 10 else conf['sub_r']
            set_runs(sh, [(txt, DBLUE)], 18, PP_ALIGN.CENTER)
        elif 14.7 < top < 15.4 and left < 5:
            set_runs(sh, conf['concl'], 18, PP_ALIGN.LEFT)

prs.save(DST)
print('saved', DST)