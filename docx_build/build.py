# -*- coding: utf-8 -*-
"""Assemble the CTHM7101 W10-13 bilingual review + exam-pack DOCX."""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))

from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

import helpers
from helpers import setup_styles, setup_page, add_page_number_footer, add_toc, render_blocks
from docx.oxml.ns import qn

from content import (
    part0_intro,
    part1a_qc1_foundations,
    part1b_qc1_methods,
    part2a_qc2_pes,
    part2b_qc2_inter,
    part3a_ai1_basics,
    part3b_ai1_arch,
    part4a_ai2_learning,
    part4b_ai2_chem,
    part5a_exam1,
    part5b_exam2,
    part6_practice,
    part7_appendix,
)

OUT = HERE.parent / "CTHM7101_W10-13_复习精要·双语知识点·模拟大题含答案.docx"


def add_cover(doc):
    for _ in range(4):
        doc.add_paragraph()
    t = doc.add_paragraph(style="Title")
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = t.add_run("CTHM7101 复习精要")
    r.font.name = "Calibri"
    helpers._set_ea(r._element, "微软雅黑")
    sub = doc.add_paragraph()
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = sub.add_run("Advanced Chemical Instrumentation and Data Analysis")
    r.font.size = Pt(15)
    r.font.color.rgb = helpers.C_H2
    r.italic = True
    sub2 = doc.add_paragraph()
    sub2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = sub2.add_run(u"Week 10–13 ｜ 量子化学 + 化学人工智能 ｜ 中英双语知识点梳理 + 仿真大题（含答案）")
    r.font.size = Pt(11.5)
    r.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
    helpers._set_ea(r._element, "微软雅黑")
    doc.add_paragraph()
    meta = doc.add_paragraph()
    meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = meta.add_run(u"覆盖：W10 量子化学 I · W11 量子化学 II · W12 人工智能在化学中 I · W13 人工智能在化学中 II\n"
                     u"编制：2026-12-13 ｜ 依据：课程幻灯片 CTHM7101-W10～W13（Zhang Jun）")
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(0x77, 0x77, 0x77)
    helpers._set_ea(r._element, "微软雅黑")
    doc.add_page_break()


def main():
    doc = Document()
    setup_styles(doc)
    setup_page(doc)
    add_page_number_footer(doc)
    props = doc.core_properties
    props.title = "CTHM7101 W10-13 复习精要（双语）与模拟大题"
    props.author = "DSH assistant"
    props.subject = "Advanced Chemical Instrumentation and Data Analysis"

    add_cover(doc)

    # TOC page
    h = doc.add_paragraph(style="Heading 1")
    h.add_run(u"目录 / Contents")
    add_toc(doc)
    doc.add_page_break()

    modules = [
        part0_intro, part1a_qc1_foundations, part1b_qc1_methods,
        part2a_qc2_pes, part2b_qc2_inter,
        part3a_ai1_basics, part3b_ai1_arch,
        part4a_ai2_learning, part4b_ai2_chem,
        part5a_exam1, part5b_exam2,
        part6_practice, part7_appendix,
    ]
    for i, mod in enumerate(modules):
        render_blocks(doc, mod.BLOCKS)
        if i < len(modules) - 1:
            doc.add_page_break()

    doc.save(str(OUT))
    print("saved:", OUT)

    # ---- verification pass ----
    from docx import Document as D2
    d = D2(str(OUT))
    paras = d.paragraphs
    text = "\n".join(p.text for p in paras)
    heads = [p.text for p in paras if p.style.name.startswith("Heading")]
    print("paragraphs:", len(paras), "| tables:", len(d.tables), "| headings:", len(heads))
    keys = ["CCSD(T)", "Hohenberg", "counterpoise", "Transformer", "ACSF",
            "King", "Q-learning", "KV Cache", "Slater", "Metadynamics",
            "评分要点", "English Summary", "全局优化", "幻觉", "赝势"]
    missing = [k for k in keys if k not in text]
    print("missing keys:", missing if missing else "none")
    h1 = [t for t in heads if t]
    print("H1/H2 outline:")
    for p in paras:
        if p.style.name in ("Heading 1", "Heading 2"):
            print("  ", p.style.name[-1], p.text)


if __name__ == "__main__":
    main()