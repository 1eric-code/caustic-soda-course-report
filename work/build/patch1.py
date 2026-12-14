# -*- coding: utf-8 -*-
p = 'work/build/part1.py'
s = open(p, encoding='utf-8').read()
pairs = [
    ('conclusion(s, "纳米酶的价值不在“更像酶”，而在“更好用”：把高选择性催化变成可设计、可放大、可多功能集成的材料功能。", y=6.12)',
     'aside(s, "纳米酶的价值不在“更像酶”，而在“更好用”：把高选择性催化变成可设计、可放大、可多功能集成的材料功能。", y=6.14)'),
    ('conclusion(s, "综述告诉我们：纳米酶的活性是“可调控变量”，不是材料标签。三篇原始研究正是沿“调控”继续往下走。", y=6.12)',
     'quoteline(s, "综述告诉我们：纳米酶的活性是“可调控变量”，不是材料标签；三篇原始研究正是沿“调控”继续往下走。", y=6.34, w=11.6)'),
    ('conclusion(s, "TME 既是限制、也是信号——把低 pH、H₂O₂、GSH、NADH 变成催化开关，正是纳米酶设计的核心思路。", y=6.12)',
     'aside(s, "TME 既是限制、也是信号——把低 pH、H₂O₂、GSH、NADH 变成催化开关，正是纳米酶设计的核心思路。", y=6.14)'),
    ('conclusion(s, "三问层层递进：材料 → 细胞群体 → 细胞器。这条“问题尺度”链，就是本报告选择三篇原始研究的逻辑主线。", y=6.12)',
     'quoteline(s, "从“材料好不好”到“催化对不对位”——这条尺度链，就是后面三篇文章各自要回答的问题。", y=6.30, w=11.6)'),
]
for old, new in pairs:
    if old not in s:
        raise SystemExit("NOT FOUND: " + old[:40])
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('part1 conclusion calls left:', s.count('conclusion(s,'))
