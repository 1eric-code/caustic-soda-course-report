# -*- coding: utf-8 -*-
"""Slides 10-15: three original papers (gap+idea / key evidence)."""
from pptx.enum.shapes import MSO_SHAPE


def evidence_card(s, x, y, w, h, title, body, num=None, num_label="", accent=BLUE,
                  fill=WHITE, border=SKY2, body_size=9.4, title_size=10.2):
    rect(s, x, y, w, h, fill=fill, line=border, radius=0.07)
    rect(s, x, y, 0.055, h, fill=accent, line=None, radius=0)
    tx = x + 0.16
    tw = w - 0.30
    add_text(s, tx, y + 0.08, tw, 0.26, [P(title, title_size, True, NAVY, line=1.0, space_after=0)])
    if num:
        add_text(s, tx, y + 0.32, tw, 0.40, [P(num, 16.5, True, accent, line=1.0, space_after=0)])
        add_text(s, tx, y + 0.74, tw, 0.26, [P(num_label, 8.4, False, MUTED, line=1.0, space_after=0)])
        if body and h >= 1.18:
            add_text(s, tx + 0.02, y + 1.00, tw, h - 1.04, [P(body, 7.6, False, TXT, line=1.08, space_after=0)])
    else:
        add_text(s, tx, y + 0.38, tw, h - 0.46, [P(body, body_size, False, TXT, line=1.16, space_after=0)])


def idea_page(s, tag, title, subtitle, gap_items, pain, fig, fig_cap, new_rows,
              concl, src, note):
    header(s, tag, title, subtitle)
    # left: gap card
    rect(s, 0.62, 1.58, 3.98, 2.14, fill=GRAY, line=GRAY2, radius=0.07)
    add_text(s, 0.78, 1.64, 3.6, 0.26, [P("RESEARCH GAP｜前人留下的缺口", 8.0, True, RED, line=1.0, space_after=0)])
    bullets(s, 0.78, 1.92, 3.68, 1.40, gap_items, size=8.4, gap=4)
    add_text(s, 0.78, 3.40, 3.68, 0.28, [P(pain, 8.2, True, NAVY, line=1.0, space_after=0)])

    # left: what's new
    add_text(s, 0.62, 3.86, 3.8, 0.24, [P("创新点｜这篇填上了什么", 8.2, True, NAVY, line=1.0, space_after=0)])
    for i, (k, v) in enumerate(new_rows):
        y = 4.12 + i * 0.46
        rect(s, 0.62, y, 3.98, 0.42, fill=SKY if i % 2 == 0 else WHITE, line=SKY2, radius=0.18)
        add_text(s, 0.74, y, 0.90, 0.42, [P(k, 7.2, True, BLUE, line=1.0, space_after=0)],
                 anchor=MSO_ANCHOR.MIDDLE)
        add_text(s, 1.62, y, 2.88, 0.42, [P(v, 7.6, False, TXT, line=1.0, space_after=0)],
                 anchor=MSO_ANCHOR.MIDDLE)

    # right: idea figure
    rect(s, 4.78, 1.58, 7.95, 4.32, fill=WHITE, line=SKY2, radius=0.05)
    add_figure(s, fig, 4.90, 1.64, 7.71, 4.18, caption=fig_cap, cap_size=7.2)

    aside(s, concl, y=6.18)
    source(s, src, y=6.86)
    notes(s, note)


# =====================================================================
# S10  Paper 1 — gap + idea
# =====================================================================
s = content_slide(prs)
idea_page(
    s, "04 原始研究 01 ｜ JACS 2021",
    "缺陷工程：实现多活性位点协同",
    "J. Am. Chem. Soc. 2021, 143, 8855–8865｜Yu, Wang, Sun, Jiang, Lu（逯乐慧课题组）",
    [("单点强　", "多数人工酶只有单一活性位点"),
     ("级联弱　", "多酶反应需位点接力"),
     ("难兼顾　", "催化与光热需两种材料")],
    "痛点：活性位点数量多但协同差",
    "JACS_p05_Im6.png",
    "DFT + 示意图：氧空位解离 H₂O₂、Fe 稳定中间体、Mo 放出 O₂（Fig. 4）",
    [("新结构", "Fe 掺杂 + 氧空位"),
     ("新方法", "缺陷工程 + NIR-II"),
     ("新性能", "多酶级联 + 光热"),
     ("解决问题", "活性中心协同")],
    "创新在于把化学活性与光电子响应集成到同一缺陷结构；协同来自结构设计，而非简单掺杂。",
    "Yu, B. et al. J. Am. Chem. Soc. 2021, 143, 8855–8865. DOI: 10.1021/jacs.1c03510；图为原文 Fig. 4。",
    "第一篇的研究缺口在材料内部：以前很多纳米酶是“单点活性”，一个位点干一件事。作者的思路是把两种“缺陷”叠在一起——"
    "Fe 取代改变电子结构，氧空位负责抓取并解离 H₂O₂，两者在同一晶格里分工，形成多活性位点协同。"
    "请强调：这不是“多掺一种元素”，而是让化学活性和光响应长在同一个结构上。")

# =====================================================================
# S11  Paper 1 — key evidence
# =====================================================================
s = content_slide(prs)
header(s, "04 原始研究 01 ｜ JACS 2021",
       "核心结果：同一结构实现多酶催化、代谢抑制与光热",
       "关键数字都回原文核对过：氧空位含量、GSH 转化率、光热转换效率与体内疗效。")

add_text(s, 0.62, 1.52, 5.4, 0.24,
         [P("图 A｜催化动力学与活性氧证据（Fig. 3）", 7.8, True, NAVY, line=1.0, space_after=0)])
add_figure(s, "JACS_p04_Im5.png", 0.62, 1.76, 5.30, 2.22,
           caption="米氏动力学、GSH 转化、EPR 捕获 ·OH / O₂⁻、NADH 氧化（Fig. 3）", cap_size=7.0)
add_text(s, 0.62, 4.08, 5.4, 0.24,
         [P("图 B｜细胞层面的氧化还原与代谢扰动（Fig. 5）", 7.8, True, NAVY, line=1.0, space_after=0)])
add_figure(s, "JACS_p06_Im7.png", 0.62, 4.32, 5.30, 1.66,
           caption="细胞内 ROS 升高、NAD⁺/NADH 失衡、线粒体膜电位下降（Fig. 5）", cap_size=7.0)

evidence_card(s, 6.20, 1.54, 6.48, 1.40, "结构证据｜氧空位是“抓手”",
              "EPR g = 2.003 与 XPS O_v 峰互证；DFT 显示 O_v 优先结合并解离 H₂O₂。",
              num="25.0%", num_label="氧空位含量（对照 MoOₓ 仅 4.2%）", accent=NAVY)
evidence_card(s, 6.20, 3.06, 3.16, 1.10, "催化证据｜级联更快", "",
              num="80%", num_label="GSH 转化率（MoOₓ 50%）", accent=MID)
evidence_card(s, 9.52, 3.06, 3.16, 1.10, "光热证据｜NIR-II 响应", "",
              num="61.5%", num_label="1064 nm 光热转换效率", accent=MID)
evidence_card(s, 6.20, 4.28, 6.48, 1.40, "功能结果｜把代谢“断供”",
              "NADH 氧化 → ATP 下降 → 线粒体损伤；NIR-II 联合组显著优于单催化组。",
              num="4 d", num_label="4T1 肿瘤消退，16 d 未复发（n = 5）", accent=BLUE)

rect(s, 6.20, 5.82, 6.48, 0.54, fill=GRAY, line=GRAY2, radius=0.16)
add_text(s, 6.34, 5.82, 6.20, 0.54,
         [PR([("一句话机制｜", 7.4, True, NAVY),
              ("H₂O₂ 在氧空位解离 → Fe 稳定中间体 → Mo 放出 O₂。", 7.2, False, TXT)], line=1.0, space_after=0)],
         anchor=MSO_ANCHOR.MIDDLE)

aside(s, "缺陷协同使同一材料兼具多酶活性与光热能力，并抑制肿瘤能量代谢。", y=6.44)
source(s, "数据来源：Yu et al., JACS 2021, 143, 8855–8865, Fig. 3–5 与正文结果；图注为原文图号。", y=7.06)
notes(s, "结果页建议按“结构—催化—细胞—体内”四步讲。结构上，氧空位是抓手，EPR 的 g=2.003 和 XPS 都能看到；"
         "催化上，GSH 转化率 80%；细胞上 NADH 被氧化、ATP 掉下来；"
         "体内 4 天肿瘤消退、16 天没复发。最后用一句话把机制收住：它让肿瘤既缺氧又缺还原力。")

# =====================================================================
# S12  Paper 2 — gap + idea
# =====================================================================
s = content_slide(prs)
idea_page(
    s, "04 原始研究 02 ｜ Nano Today 2024",
    "从材料到细胞：如何同时作用于两种代谢状态",
    "Nano Today 2024, 54, 102113｜Liu, Yu, Rong, Sun, Lu（逯乐慧课题组）",
    [("敏感性不同", "常氧与缺氧通路不同"),
     ("覆盖不全", "单一 ROS 只打部分亚群"),
     ("节点难找", "需两类细胞共用的节点")],
    "痛点：从“杀伤一种细胞”到“适应一群细胞”",
    "NT_p04_X1.png",
    "NOX 样“乒乓机制”：两个半反应耦合，偏向四电子生成 H₂O（Fig. 3）",
    [("新结构", "Cu₂₋ₓSe 铜缺陷"),
     ("新方法", "两半反应耦合"),
     ("新性能", "NADH 氧化"),
     ("解决问题", "代谢异质性")],
    "调控对象从材料内部位点扩展到肿瘤细胞的代谢分工。",
    "Liu, J. et al. Nano Today 2024, 54, 102113. DOI: 10.1016/j.nantod.2023.102113；图为原文 Fig. 3。",
    "第二篇把问题从材料内部搬到细胞群体。肿瘤里常氧细胞和缺氧细胞用的能量通路不同，"
    "只打 ROS 往往只伤一部分。作者找的共同节点是 NADH/NAD⁺：铜缺陷位点催化 NADH 脱氢，"
    "同时把氧气按接近四电子的方式还原成水；两个半反应耦合，两条供能通路一起被掐住。")

# =====================================================================
# S13  Paper 2 — key evidence
# =====================================================================
s = content_slide(prs)
header(s, "04 原始研究 02 ｜ Nano Today 2024",
       "核心结果：抑制 NADH 氧化，阻断两条供能通路",
       "常氧与缺氧细胞的还原力同时下降：NAD(P)H 降低、乳酸受抑、ATP 低于对照 30%。")

add_figure(s, "NT_p05_X1.png", 0.62, 1.54, 4.34, 4.62,
           caption="NAD(P)H / 乳酸 / ATP、ROS 与膜电位、多细胞球活死染色（Fig. 4）", cap_size=7.0)

add_text(s, 5.16, 1.52, 7.5, 0.26, [P("四组证据，其实说的是同一件事：代谢被掐断", 8.6, True, NAVY, line=1.0, space_after=0)])
evidence_card(s, 5.16, 1.84, 3.66, 1.34, "① 代谢读出",
              "常氧 / 缺氧下 NAD(P)H 均下降；缺氧乳酸受抑；两组 ATP 均低于对照 30%。",
              accent=NAVY, body_size=7.6)
evidence_card(s, 8.98, 1.84, 3.66, 1.34, "② 细胞响应",
              "DCFH-DA 显示 ROS 升高、JC-1 显示膜电位下降；MCTS 内部出现死细胞区。",
              accent=MID, body_size=7.6)
evidence_card(s, 5.16, 3.30, 3.66, 1.34, "③ 催化本质",
              "NOX 样 Km = 1.18 mM、Vmax = 0.395 μM·s⁻¹；电子转移数 n ≈ 3.3，H₂O 选择性约 62%。",
              accent=MID, body_size=7.6)
evidence_card(s, 8.98, 3.30, 3.66, 1.34, "④ 体内疗效",
              "Cu₂₋ₓSe + NIR-II 组 14 d 抑瘤率 91.8%（n = 5）；H&E / Ki67 / TUNEL 结果一致。",
              accent=BLUE, body_size=7.6)

rect(s, 5.16, 4.82, 7.48, 1.36, fill=GRAY, line=GRAY2, radius=0.07)
add_text(s, 5.32, 4.88, 7.2, 0.24, [P("为什么“半反应耦合”很关键？", 8.2, True, NAVY, line=1.0, space_after=0)])
add_text(s, 5.32, 5.16, 7.16, 0.96,
         [P("NADH 脱氢把还原力抽走，O₂ 还原又把电子“花掉”；两个半反应互相供给，才能持续把 NADH 氧化成 NAD⁺。"
            "若只做一半，反应会因产物堆积而自限。", 7.6, False, TXT, line=1.20, space_after=0)])

aside(s, "以 NAD/NADH 为共同节点，可同时干预 OXPHOS 与糖酵解，这是应对代谢异质性的可行路径。", y=6.40)
source(s, "数据来源：Liu et al., Nano Today 2024, 54, 102113, Fig. 3–5 与正文；Km、Vmax、n 值均为原文报道。", y=7.02)
notes(s, "结果页先看左边这张图：常氧和缺氧两种条件下 NAD(P)H 都掉，缺氧的乳酸被抑制，两种条件的 ATP 都不到对照的 30%。"
         "右边四个证据里，第三张最容易被追问：Km 1.18 mM、Vmax 0.395，电子转移数 3.3，所以严谨说法是“偏向四电子”，"
         "不是绝对四电子。最后落到体内 91.8% 的抑制率。")

# =====================================================================
# S14  Paper 3 — gap + idea
# =====================================================================
s = content_slide(prs)
header(s, "04 原始研究 03 ｜ Adv. Healthcare Mater. 2024",
       "亚细胞定位：在溶酶体内实现活性增强",
       "Adv. Healthcare Mater. 2024, 13, e2400325｜Rong, Liu, Lu（逯乐慧课题组）")

rect(s, 0.62, 1.58, 3.98, 1.90, fill=GRAY, line=GRAY2, radius=0.07)
add_text(s, 0.78, 1.64, 3.6, 0.26, [P("RESEARCH GAP｜前人留下的缺口", 8.0, True, RED, line=1.0, space_after=0)])
bullets(s, 0.78, 1.92, 3.68, 1.16, [
    ("酸性不够　", "细胞外仅 pH 6.5–6.9"),
    ("送不到位　", "不能在溶酶体富集"),
    ("两者分家　", "活性与定位分开优化")], size=8.4, gap=4)
add_text(s, 0.78, 3.14, 3.68, 0.26, [P("痛点：活性与定位脱节", 8.2, True, NAVY, line=1.0, space_after=0)])

rect(s, 0.62, 3.60, 3.98, 2.26, fill=WHITE, line=SKY2, radius=0.07)
add_text(s, 0.78, 3.68, 3.6, 0.24, [P("酸响应自组装三部曲", 8.2, True, NAVY, line=1.0, space_after=0)])
flows = [("pH 8.5", "碱性剥离：分散的二维纳米片"),
         ("pH 6.5", "内吞进入细胞，位于溶酶体"),
         ("pH 3.5", "质子化聚集，浓度与活性齐升")]
for i, (ph, txt) in enumerate(flows):
    y = 4.02 + i * 0.60
    pill(s, 0.80, y + 0.02, 0.80, 0.30, ph, fill=SKY2 if i < 2 else NAVY,
         color=NAVY if i < 2 else WHITE, size=7.0)
    add_text(s, 1.68, y - 0.02, 2.80, 0.58, [P(txt, 7.6, False, TXT, line=1.10, space_after=0)])

rect(s, 4.78, 1.58, 3.72, 4.28, fill=WHITE, line=SKY2, radius=0.05)
add_figure(s, "AHM_p02_Im2.png", 4.86, 1.64, 3.56, 4.14,
           caption="COF_FePc：酸响应组装 + 多酶活性 + 铁死亡（Fig. 1）", cap_size=7.0)

add_text(s, 8.70, 1.58, 4.0, 0.24, [P("创新点｜这篇填上了什么", 8.2, True, NAVY, line=1.0, space_after=0)])
news = [("新材料", "富含羟基的二维 FePc-COF"),
        ("新方法", "溶酶体酸性触发原位组装"),
        ("新性能", "pH 越低，多酶活性越强"),
        ("解决问题", "让催化与定位合一")]
for i, (k, v) in enumerate(news):
    y = 1.86 + i * 1.02
    rect(s, 8.70, y, 4.01, 0.92, fill=SKY if i % 2 == 0 else WHITE, line=SKY2, radius=0.07)
    add_text(s, 8.82, y + 0.10, 1.0, 0.26, [P(k, 7.2, True, BLUE, line=1.0, space_after=0)])
    add_text(s, 8.82, y + 0.38, 3.78, 0.46, [P(v, 8.0, False, TXT, line=1.06, space_after=0)])

aside(s, "酸性从限制条件变为调控信号：pH 越低，组装与催化越强，定位与活性增强同步实现。", y=6.16)
source(s, "Rong, M.; Liu, J.; Lu, L. Adv. Healthcare Mater. 2024, 13, e2400325. DOI: 10.1002/adhm.202400325；图为原文 Fig. 1。", y=6.84)
notes(s, "第三篇加入空间约束。肿瘤细胞外只是弱酸，pH 6.5 左右，不足以让很多反应跑起来；但溶酶体里是 pH 3.5–5.5。"
         "作者用一张二维 COF 纳米片：碱性下剥离、酸性下质子化聚集。进入细胞后被溶酶体的酸触发原位组装，"
         "局部浓度上去、多酶活性跟着上去，再加上 808 nm 光热把膜打漏，最终走向铁死亡。")

# =====================================================================
# S15  Paper 3 — key evidence
# =====================================================================
s = content_slide(prs)
header(s, "04 原始研究 03 ｜ Adv. Healthcare Mater. 2024",
       "核心结果：溶酶体内组装，诱导铁死亡",
       "定位（PCC 0.91）→ 多酶活性随 pH 下降而增强 → GSH 耗竭、GPX4 下调、脂质过氧化升高。")

add_text(s, 0.62, 1.52, 3.9, 0.24, [P("图 A｜多酶活性随酸增强（Fig. 4）", 7.8, True, NAVY, line=1.0, space_after=0)])
add_figure(s, "AHM_p08_Im6.png", 0.62, 1.76, 3.86, 4.24,
           caption="多酶样活性随 pH 降低而增强（Fig. 4）", cap_size=7.0)

add_text(s, 4.62, 1.52, 4.2, 0.24, [P("图 B｜铁死亡与体内疗效（Fig. 5、6）", 7.8, True, NAVY, line=1.0, space_after=0)])
add_figure(s, "AHM_p09_Im7.png", 4.62, 1.76, 4.12, 4.24,
           caption="LPO / GSH / MDA、凋亡流式与铁死亡救援（Fig. 5）", cap_size=7.0)

evidence_card(s, 8.96, 1.52, 3.75, 1.24, "定位证据",
              "4 h 溶酶体共定位 PCC = 0.91；Bio-TEM 见溶酶体内聚集。", accent=NAVY, body_size=7.6)
evidence_card(s, 8.96, 2.86, 3.75, 1.24, "催化证据",
              "pH 3.5 时 OXD / SOD / POD 样活性显著高于 pH 7.4。", accent=MID, body_size=7.6)
evidence_card(s, 8.96, 4.20, 3.75, 1.24, "铁死亡证据",
              "GSH↓、LPO↑、GPX4↓；Ferrostatin-1 可部分逆转。", accent=BLUE, body_size=7.6)
evidence_card(s, 8.96, 5.52, 3.75, 0.74, "疗效",
              "808 nm 联合组总凋亡率 49.6%。", accent=AMBER, body_size=7.6)

aside(s, "溶酶体组装把结构变化、催化增强、膜损伤与铁死亡连成完整因果链。", y=6.42)
source(s, "数据来源：Rong et al., Adv. Healthcare Mater. 2024, 13, e2400325, Fig. 2、4–6 与正文；PCC 与凋亡率为原文报道。", y=7.04)
notes(s, "结果页的关键词是“先聚、再催化、后死亡”。定位上，4 小时共定位 PCC 0.91，Bio-TEM 能看到溶酶体里的聚集体；"
         "催化上，pH 从 7.4 降到 3.5，OXD、SOD、POD 活性依次升高；功能上 GSH 下降、脂质过氧化升高、GPX4 下调，"
         "铁死亡抑制剂能救回来一部分，说明铁死亡确实是主要死法之一。")
