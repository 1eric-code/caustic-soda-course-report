# -*- coding: utf-8 -*-
"""修复 results/*.json：去BOM + 字符串值内未转义的ASCII双引号转全角引号"""
import re, json, glob, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

def fix_inner_quotes(s):
    out, open_q = [], True
    for ch in s:
        if ch == '"':
            out.append('\u201c' if open_q else '\u201d')
            open_q = not open_q
        else:
            out.append(ch)
    return ''.join(out)

KEY_LINE = re.compile(r'^(\s*"[a-zA-Z]+"\s*:\s*)"(.*)"(,?)\s*$')
for f in sorted(glob.glob(r"C:\Users\18397\Desktop\批改工作区\batch2\results\*.json")):
    raw = open(f, encoding='utf-8-sig').read()
    try:
        json.loads(raw)
        # parses fine; just rewrite without BOM if needed
        if raw != open(f, encoding='utf-8').read() or True:
            open(f, 'w', encoding='utf-8').write(raw)
        continue
    except Exception:
        pass
    lines = raw.split('\n')
    fixed, nfix = [], 0
    for ln in lines:
        m = KEY_LINE.match(ln)
        if m and '"' in m.group(2):
            fixed.append(f'{m.group(1)}"{fix_inner_quotes(m.group(2))}"{m.group(3)}')
            nfix += 1
        else:
            fixed.append(ln)
    raw2 = '\n'.join(fixed)
    try:
        json.loads(raw2)
        open(f, 'w', encoding='utf-8').write(raw2)
        print(f"REPAIRED {f.split(chr(92))[-1]} ({nfix} lines)")
    except Exception as e:
        print(f"STILL BAD {f}: {e}")
        print(raw2[:400])
print("done")