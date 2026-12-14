# -*- coding: utf-8 -*-
import io

def patch(path, pairs):
    s = open(path, encoding='utf-8').read()
    for old, new in pairs:
        if old not in s:
            raise SystemExit("NOT FOUND in %s: %s" % (path, old[:60]))
        s = s.replace(old, new)
    open(path, 'w', encoding='utf-8', newline='').write(s)
    print('patched', path)

patch('work/build/part2.py', [
    ('aside(s, "高被引保证“站得住”，连续工作保证“讲得通”——两者叠加，才形成一条能自圆其说的问题链。", y=6.44)',
     'aside(s, "高被引保证“站得住”，连续工作保证“讲得通”——两者叠加，才形成一条能自圆其说的问题链。", y=6.34)'),
    ('作者分布按 WoS Analyze Results 截图重绘。", y=7.02)',
     '作者分布按 WoS Analyze Results 截图重绘。", y=6.94)'),
])

patch('work/build/part3.py', [
    # S11 right column: a bit taller cards, tighter bottom
    ('evidence_card(s, 6.20, 1.56, 6.48, 1.30, "结构证据｜氧空位是“抓手”",',
     'evidence_card(s, 6.20, 1.56, 6.48, 1.38, "结构证据｜氧空位是“抓手”",'),
    ('evidence_card(s, 6.20, 2.96, 3.16, 1.06, "催化证据｜级联更快", "",',
     'evidence_card(s, 6.20, 3.04, 3.16, 1.06, "催化证据｜级联更快", "",'),
    ('evidence_card(s, 9.52, 2.96, 3.16, 1.06, "光热证据｜NIR-II 响应", "",',
     'evidence_card(s, 9.52, 3.04, 3.16, 1.06, "光热证据｜NIR-II 响应", "",'),
    ('evidence_card(s, 6.20, 4.12, 6.48, 1.30, "功能结果｜把代谢“断供”",',
     'evidence_card(s, 6.20, 4.20, 6.48, 1.38, "功能结果｜把代谢“断供”",'),
    ('rect(s, 6.20, 5.60, 6.48, 0.60, fill=GRAY, line=GRAY2, radius=0.16)',
     'rect(s, 6.20, 5.70, 6.48, 0.54, fill=GRAY, line=GRAY2, radius=0.16)'),
    ('add_text(s, 6.36, 5.60, 6.18, 0.60,',
     'add_text(s, 6.36, 5.70, 6.18, 0.54,'),
    ('aside(s, "缺陷协同让一种材料同时具备多酶样活性与光热能力，把“催化增强”变成了“代谢断供”。", y=6.30)',
     'aside(s, "缺陷协同让一种材料同时具备多酶样活性与光热能力，把“催化增强”变成了“代谢断供”。", y=6.36)'),
    # S13: fuller cards + one more line in the mechanism box
    ('accent=NAVY, body_size=9.2)', 'accent=NAVY, body_size=9.5)'),
    ('accent=MID, body_size=9.2)', 'accent=MID, body_size=9.5)'),
    ('accent=BLUE, body_size=9.2)', 'accent=BLUE, body_size=9.5)'),
    ('才能持续把 NADH 氧化成 NAD⁺。若只做一半，反应会因产物堆积而自限。", 9.4, False, TXT, line=1.15, space_after=0)])',
     '才能持续把 NADH 氧化成 NAD⁺。若只做一半，反应会因产物堆积而自限。因此 Km、Vmax 与电子转移数必须同时报告，'
     '才能说明是“耦合”而非“单半反应”。", 9.4, False, TXT, line=1.16, space_after=0)])'),
    # S15: aside slightly higher
    ('aside(s, "溶酶体组装不只是“定位结果”，它把结构变化 → 催化增强 → 膜损伤 → 铁死亡连成了一条完整因果链。", y=6.40)',
     'aside(s, "溶酶体组装不只是“定位结果”，它把结构变化 → 催化增强 → 膜损伤 → 铁死亡连成了一条完整因果链。", y=6.34)'),
])

patch('work/build/part4.py', [
    ('被引数据：OpenAlex（2026-11-24）；WoS 被引与 ESI 标识见检索页截图。',
     '被引：综述为 Web of Science（3,357，2026-11-24）；三篇原始研究取 OpenAlex 同日数据。'),
])
