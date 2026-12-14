# -*- coding: utf-8 -*-
"""Slides 15-18: synthesis, progress, challenges, references."""

# =====================================================================
# S15  三篇递进
# =====================================================================
s = content_slide(prs)
header(s, "05 总结",
       "三篇工作的递进关系：问题尺度逐级扩展",
       "每一步都保留上一层的催化基础，同时加入新的生物学约束。")

cols = [
    ("01｜材料活性中心", "JACS 2021", NAVY,
     "类酶中心数量多但协同差",
     "Fe 取代 + 氧空位 + NIR-II 光耦合",
     "化学活性与光响应写进同一结构",
     "催化从“单点强”变成“级联强”", "25.0%", "氧空位含量"),
    ("02｜细胞代谢网络", "Nano Today 2024", MID,
     "常氧 / 缺氧敏感性不同，覆盖不全",
     "Cu₂₋ₓSe + 两半反应耦合",
     "用 NAD/NADH 节点干预两条通路",
     "从“杀伤一种细胞”到“适应一群细胞”", "91.8%", "14 d 抑瘤率"),
    ("03｜亚细胞动态结构", "Adv. Healthcare Mater. 2024", BLUE,
     "活性有了，但送不到溶酶体",
     "酸响应组装 + 光热",
     "pH 从限制条件变成定位信号",
     "从“催化强”到“催化准”", "0.91", "溶酶体共定位 PCC"),
]
for i, (name, jn, col, gap, strat, adv, shift, num, numlab) in enumerate(cols):
    x = 0.62 + i * 4.14
    rect(s, x, 1.58, 3.96, 4.36, fill=WHITE, line=SKY2, radius=0.06)
    rect(s, x, 1.58, 3.96, 0.56, fill=col, line=None, radius=0.06)
    rect(s, x, 1.92, 3.96, 0.22, fill=col, line=None, radius=0)
    add_text(s, x + 0.16, 1.58, 3.2, 0.56, [P(name, 13.2, True, WHITE, line=1.0, space_after=0)],
             anchor=MSO_ANCHOR.MIDDLE)
    add_text(s, x + 0.16, 2.20, 3.4, 0.24, [P(jn, 8.8, False, MUTED, line=1.0, space_after=0)])
    add_text(s, x + 0.16, 2.48, 3.6, 0.22, [P("GAP", 7.8, True, RED, line=1.0, space_after=0)])
    add_text(s, x + 0.16, 2.70, 3.66, 0.50, [P(gap, 9.2, False, TXT, line=1.06, space_after=0)])
    add_text(s, x + 0.16, 3.24, 3.6, 0.22, [P("STRATEGY", 7.8, True, MUTED, line=1.0, space_after=0)])
    add_text(s, x + 0.16, 3.46, 3.66, 0.30, [P(strat, 9.6, True, NAVY, line=1.02, space_after=0)])
    add_text(s, x + 0.16, 3.86, 3.6, 0.22, [P("ADVANCE", 7.8, True, MID, line=1.0, space_after=0)])
    add_text(s, x + 0.16, 4.08, 3.66, 0.50, [P(adv, 9.2, False, TXT, line=1.06, space_after=0)])
    # key number + scale-shift tiles
    rect(s, x + 0.16, 4.58, 1.24, 1.24, fill=WHITE, line=SKY2, radius=0.08)
    add_text(s, x + 0.20, 4.62, 1.16, 0.42, [P(num, 14, True, col, align=PP_ALIGN.CENTER, line=1.0, space_after=0)])
    add_text(s, x + 0.20, 5.06, 1.16, 0.72,
             [P(numlab, 7.2, False, MUTED, align=PP_ALIGN.CENTER, line=1.04, space_after=0)])
    rect(s, x + 1.48, 4.58, 2.32, 1.24, fill=SKY, line=SKY2, radius=0.08)
    add_text(s, x + 1.58, 4.64, 2.14, 0.24, [P("问题尺度的变化", 7.6, True, BLUE, line=1.0, space_after=0)])
    add_text(s, x + 1.58, 4.92, 2.14, 0.84, [P(shift, 8.4, False, NAVY, line=1.08, space_after=0)])

conclusion(s, "结论：进展的关键在于让催化活性服从生物学约束：位置、代谢状态与细胞器定位。", y=6.10)
source(s, "说明：三篇工作的“递进”是笔者基于科学问题的分析性归纳，并非作者原文声明；各篇结论以原文为准。", y=6.80)
notes(s, "总结第一页：把三篇放回同一条线上。第一篇优化材料内部的位点协同，第二篇追问能否覆盖不同代谢状态的细胞，"
         "第三篇研究能否在特定细胞器里启动并增强催化。要说清楚：这个“递进”是我基于科学问题的归纳，"
         "不是作者在原文里写的，所以措辞要留有余地。")

# =====================================================================
# S16  研究进展
# =====================================================================
s = content_slide(prs)
header(s, "05 总结",
       "研究进展：可控、适配、精准",
       "三篇工作的贡献可归纳为三个维度，也可作为评价新一代纳米酶的参考。")

prog = [
    ("可控", "Controllable", NAVY,
     "缺陷化学、电子结构与 NIR-II 响应可以被合并设计，而不是各做各的。",
     ["氧空位 25.0% 与光热 61.5% 同时实现",
      "合成—结构—性能之间建立起可预测关系",
      "光热与缺陷在同一合成窗口内协同调节"],
     "设计端"),
    ("适配", "Adaptive", MID,
     "以 NAD/NADH 稳态为共同节点，把干预从“单一 ROS”扩展到能量代谢。",
     ["常氧与缺氧细胞的 ATP 同时下降",
      "乳酸生成受抑，糖酵解被“截流”",
      "两类细胞共用一个节点"],
     "生物学端"),
    ("精准", "Precise", BLUE,
     "用溶酶体的酸性触发原位组装，把亚细胞环境变成催化开关。",
     ["PCC 0.91 的溶酶体共定位",
      "pH 3.5 时多酶活性最高，GSH / GPX4 联动",
      "定位与活性增强由同一个 pH 信号驱动"],
     "空间端"),
]
for i, (name, en, col, lead, points, side) in enumerate(prog):
    x = 0.62 + i * 4.14
    rect(s, x, 1.58, 3.96, 4.36, fill=WHITE, line=SKY2, radius=0.06)
    rect(s, x, 1.58, 3.96, 1.12, fill=col, line=None, radius=0.06)
    rect(s, x, 2.28, 3.96, 0.42, fill=col, line=None, radius=0)
    add_text(s, x + 0.18, 1.66, 3.6, 0.56, [PR([(name, 30, True, WHITE), ("   " + en, 9.6, False, RGBColor(0xD8, 0xE2, 0xF2))], line=1.0, space_after=0)],
             anchor=MSO_ANCHOR.MIDDLE)
    add_text(s, x + 0.18, 2.32, 3.6, 0.30, [P("评价维度：" + side, 9.2, True, WHITE, line=1.0, space_after=0)])
    add_text(s, x + 0.18, 2.88, 3.60, 0.72, [P(lead, 10.6, True, NAVY, line=1.18, space_after=0)])
    bullets(s, x + 0.18, 3.64, 3.60, 1.48, points, size=8.6, gap=9, bullet_color=col)
    rect(s, x + 0.18, 5.36, 3.60, 0.48, fill=GRAY, line=GRAY2, radius=0.12)
    add_text(s, x + 0.18, 5.36, 3.60, 0.48, [P("对应：" + ["JACS 2021", "Nano Today 2024", "AHM 2024"][i], 9.0, True, MUTED, align=PP_ALIGN.CENTER, line=1.0, space_after=0)],
             anchor=MSO_ANCHOR.MIDDLE)

conclusion(s, "结论：纳米酶正从孤立的催化剂发展为可响应、可组装、可调控细胞稳态的功能材料。", y=6.10)
notes(s, "总结第二页把贡献抽象成三个词：可控、适配、精准。可控是设计端，适配是生物学端，精准是空间端。"
         "这三个词也可以当作评价新一代纳米酶的三把尺子：光有活性不够，还要能控、能适配、能到位。")

# =====================================================================
# S17  挑战与未来
# =====================================================================
s = content_slide(prs)
header(s, "05 总结",
       "挑战与未来：机制定量、选择性与可转化",
       "这个方向真正难的地方，不在“做出更高活性”，而在“证明活性在体内、在该去的地方起了作用”。")

ch = [
    ("01｜活性中心的原位证据", "缺陷在反应与体内环境中可能动态重构，“测到的”未必是“起效的”。",
     "JACS 用 EPR + XPS + DFT 互证氧空位，是可借鉴的“多证据链”范式。",
     "原位 / operando 谱学 + 同位素动力学 + 理论计算，闭环定量真实活性位点。", NAVY),
    ("02｜选择性与正常组织安全", "ROS、GSH、NADH 并非肿瘤专属，全身干预存在脱靶氧化风险。",
     "酸性、缺氧等微环境信号已被用作“天然门控”，但选择性仍不够。",
     "空间与时间双重门控；系统评价脱靶氧化、长期毒性与免疫反应。", MID),
    ("03｜异质模型与药代真实性", "单一细胞系或小鼠模型，难以覆盖患者的代谢与免疫差异。",
     "三篇均设置了常氧 / 缺氧对照、多细胞球或多种荷瘤模型。",
     "类器官、空间组学、蛋白冠与清除路径联合评估。", BLUE),
    ("04｜治疗窗口与可重复制造", "NIR-II 穿透深度、剂量、组装一致性与批次差异仍需统一。",
     "1064 nm 光热与酸响应组装已显示出可操作性，但离标准化还有距离。",
     "标准化缺陷表征、剂量—光照窗口与可放大制备工艺。", MID),
]
for i, (title, chal, prog_txt, fut, col) in enumerate(ch):
    x = 0.62 + (i % 2) * 6.14
    y = 1.52 + (i // 2) * 2.22
    rect(s, x, y, 5.96, 2.12, fill=WHITE, line=SKY2, radius=0.07)
    rect(s, x, y, 0.06, 2.12, fill=col, line=None, radius=0)
    add_text(s, x + 0.22, y + 0.10, 5.5, 0.30, [P(title, 12, True, NAVY, line=1.0, space_after=0)])
    add_text(s, x + 0.22, y + 0.42, 5.56, 0.48, [PR([("挑战　", 8.6, True, RED), (chal, 8.6, False, TXT)], line=1.08, space_after=0)])
    add_text(s, x + 0.22, y + 0.92, 5.56, 0.48, [PR([("进展　", 8.6, True, MID), (prog_txt, 8.6, False, TXT)], line=1.08, space_after=0)])
    add_text(s, x + 0.22, y + 1.44, 5.56, 0.52, [PR([("未来　", 8.6, True, BLUE), (fut, 8.6, False, TXT)], line=1.08, space_after=0)])

conclusion(s, "结论：下一步的核心不是继续堆叠功能，而是建立“结构—活性—定位—体内结局”的可验证因果链。", y=6.10)
source(s, "挑战归纳综合三篇原始研究的讨论部分与 Chem. Rev. 2019 综述的展望章节。", y=6.80)
notes(s, "总结第三页讲挑战，四条：机制要能原位定量；选择性要能时空门控；模型要更接近真实患者；"
         "制造要能标准化。最后落一句：真正缺的不是新功能，而是“结构—活性—定位—体内结局”的可验证因果链。")

# =====================================================================
# S18  参考文献 + 致谢
# =====================================================================
s = content_slide(prs)
header(s, "05 结束",
       "核心参考文献", "四篇文献的完整题录与 DOI；原图均在对应页标注图号与来源。")

refs = [
    ("综述｜背景坐标", "Huang, Y.; Ren, J.; Qu, X. Nanozymes: Classification, Catalytic Mechanisms, Activity Regulation, and Applications. ",
     "Chem. Rev.", " 2019, 119, 4357–4412. DOI: 10.1021/acs.chemrev.8b00672"),
    ("原始研究 1｜活性中心", "Yu, B.; Wang, W.; Sun, W.; Jiang, C.; Lu, L. Defect Engineering Enables Synergistic Action of Enzyme-Mimicking Active Centers for High-Efficiency Tumor Therapy. ",
     "J. Am. Chem. Soc.", " 2021, 143, 8855–8865. DOI: 10.1021/jacs.1c03510"),
    ("原始研究 2｜代谢异质性", "Liu, J.; Yu, B.; Rong, M.; Sun, W.; Lu, L. A New Strategy to Fight Tumor Heterogeneity: Integrating Metal-Defect Active Centers within NADH Oxidase Nanozymes. ",
     "Nano Today", " 2024, 54, 102113. DOI: 10.1016/j.nantod.2023.102113"),
    ("原始研究 3｜溶酶体组装", "Rong, M.; Liu, J.; Lu, L. Self-Assembly of 2D Polyphthalocyanine in Lysosome Enables Multienzyme Activity Enhancement to Induce Tumor Ferroptosis. ",
     "Adv. Healthcare Mater.", " 2024, 13, e2400325. DOI: 10.1002/adhm.202400325"),
]
for i, (tag, body, jn, tail) in enumerate(refs):
    y = 1.50 + i * 0.94
    rect(s, 0.62, y, 12.09, 0.84, fill=WHITE if i % 2 == 0 else GRAY, line=GRAY2, radius=0.05)
    pill(s, 0.74, y + 0.26, 1.52, 0.32, tag, fill=NAVY if i == 0 else MID, color=WHITE, size=7.4)
    add_text(s, 2.38, y + 0.02, 10.14, 0.80,
             [PR([(body, 9.8, False, TXT), (jn, 9.8, True, BLUE), (tail, 9.8, False, TXT)], line=1.16, space_after=0)],
             anchor=MSO_ANCHOR.MIDDLE)

rect(s, 0.62, 5.46, 12.09, 1.30, fill=NAVY, line=None, radius=0.08)
add_text(s, 0.94, 5.54, 8.2, 0.38,
         [P("核心观点：纳米酶设计的核心目标：在体内、在特定细胞器发挥催化作用。", 13, True, WHITE, line=1.0, space_after=0)])
add_text(s, 0.94, 5.98, 8.2, 0.34,
         [P("谢谢各位老师与同学｜请批评指正", 12.5, False, RGBColor(0xD6, 0xE2, 0xF4), line=1.0, space_after=0)])
add_text(s, 9.10, 5.58, 3.30, 1.06,
         [P("汇报人：程筑", 11, True, WHITE, align=PP_ALIGN.RIGHT, line=1.2, space_after=2),
          P("2026.11.24　专业英语课程", 9.4, False, RGBColor(0xD6, 0xE2, 0xF4), align=PP_ALIGN.RIGHT, line=1.2, space_after=0)])
source(s, "被引：综述为 Web of Science（3,357，2026-11-24）；三篇原始研究取 OpenAlex 同日数据。", y=6.94)
notes(s, "最后一页：四篇文献的完整题录和 DOI。收尾一句话——纳米酶设计的终点不是体外活性更高，"
         "而是在体内、在该去的位置起效。谢谢大家，请批评指正。")
