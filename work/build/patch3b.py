# -*- coding: utf-8 -*-
p = 'work/build/part3.py'
s = open(p, encoding='utf-8').read()
old = 'conclusion(s, "它把“酸性”从限制条件变成了开关：pH 越低，组装越强、催化越强、杀伤越准——定位与活性第一次合二为一。", y=6.10)'
new = 'aside(s, "它把“酸性”从限制条件变成了开关：pH 越低，组装越强、催化越强、杀伤越准——定位与活性第一次合二为一。", y=6.14)'
assert old in s
s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('left:', s.count('conclusion(s,'))
