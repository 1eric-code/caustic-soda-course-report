# -*- coding: utf-8 -*-
p = 'work/build/part4.py'
s = open(p, encoding='utf-8').read()
pairs = [
    ('"酸响应组装 + 808 nm 光热"', '"酸响应组装 + 光热"'),
    ('"两类细胞共用一个节点，不只对一种状态有效"', '"两类细胞共用一个节点"'),
]
for old, new in pairs:
    if old not in s:
        raise SystemExit("NOT FOUND: " + old[:50])
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
