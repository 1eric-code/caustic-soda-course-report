import openpyxl, os, sys, io
import numpy as np
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
base = r"C:\Users\18397\Desktop\批改工作区\batch2\extracted\PB24030782-徐致远"

def load(fn):
    wb = openpyxl.load_workbook(os.path.join(base, fn), data_only=True)
    ws = wb["Data"]
    rows = list(ws.iter_rows(values_only=True))
    hi = None
    for i, r in enumerate(rows):
        if any(v == "电脑时间" for v in r if v is not None):
            hi = i; break
    hdr = [str(v) if v is not None else "" for v in rows[hi]]
    ic = hdr.index("电导率测量结果"); it = hdr.index("电脑时间"); itmp = hdr.index("温度")
    data = []
    for r in rows[hi+1:]:
        if r[it] is not None and r[ic] is not None:
            data.append((r[it], float(r[ic]), r[itmp] if itmp < len(r) else None))
    return data

for fn, tag in [("PB24030782xzy30L.xlsx", "30C"), ("PB24030782xzy35L.xlsx", "34.7C")]:
    data = load(fn)
    print(f"== {tag} first 24 readings:")
    for d in data[:24]:
        print(f"   {d[0]}  L={d[1]:6.0f}  T={d[2]}")