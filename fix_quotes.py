# -*- coding: utf-8 -*-
import io
p = r"C:\Users\18397\AppData\Roaming\tokenworks-desktop-harness\imported-workspaces\27b734eb498dc6a6\build_ppt.py"
src = io.open(p, encoding="utf-8").read()
Q = chr(34)  # ASCII double quote
LQ = chr(0x201C)
RQ = chr(0x201D)
pairs = [
    ("到" + Q + "双碳" + Q + "路径", "到" + LQ + "双碳" + RQ + "路径"),
    ("（" + Q + "以碱定氯" + Q + "）", "（" + LQ + "以碱定氯" + RQ + "）"),
    ("天生是" + Q + "绑定" + Q + "的产业", "天生是" + LQ + "绑定" + RQ + "的产业"),
    ("被" + Q + "改写" + Q + "了三次", "被" + LQ + "改写" + RQ + "了三次"),
    ("Q4" + Q + "双吨利润" + Q, "Q4" + LQ + "双吨利润" + RQ),
    ("走向" + Q + "回用" + Q + "。", "走向" + LQ + "回用" + RQ + "。"),
    ("参数开始" + Q + "长眼睛" + Q + "。", "参数开始" + LQ + "长眼睛" + RQ + "。"),
    (Q + "十五五" + Q + "是碳达峰决胜期", LQ + "十五五" + RQ + "是碳达峰决胜期"),
    ("这瓶" + Q + "国民碱" + Q + "还会继续反应下去", "这瓶" + LQ + "国民碱" + RQ + "还会继续反应下去"),
]
n = 0
for old, new in pairs:
    if old in src:
        src = src.replace(old, new)
        n += 1
    else:
        print("NOT FOUND:", old)
io.open(p, "w", encoding="utf-8").write(src)
print("replaced pairs:", n)