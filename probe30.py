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
    ic = hdr.index("电导率测量结果"); it = hdr.index("电脑时间")
    data = []
    for r in rows[hi+1:]:
        if r[it] is not None and r[ic] is not None:
            data.append((r[it], float(r[ic])))
    return data

def secs(tm):
    return tm.hour*3600 + tm.minute*60 + tm.second + tm.microsecond/1e6

data = load("PB24030782xzy30L.xlsx")
t0 = secs(data[0][0])
tm = np.array([secs(d[0]) - t0 for d in data])
L = np.array([d[1] for d in data])
L0 = 1464.0

print("series (t, L, y=(L0-L)/t, y_student=8.14621e-4*L-0.53503):")
for i in range(0, len(tm), 12):
    t = tm[i]
    y = (L0-L[i])/t if t > 0 else float("nan")
    ys = 8.14621e-4*L[i] - 0.53503
    print(f"  t={t:6.0f} L={L[i]:6.0f} y={y:7.4f} y_stud={ys:7.4f} diff={y-ys:+7.4f}")

# grid search over clock offset delta (student t = t_mine - delta)
best = []
target_s, target_i = 8.14621e-4, -0.53503
for delta in np.arange(0, 1201, 10):
    t = tm - delta
    m = t > 30
    if m.sum() < 30: continue
    tt, LL = t[m], L[m]
    y = (L0 - LL)/tt
    A = np.vstack([LL, np.ones_like(LL)]).T
    (s, ic), *_ = np.linalg.lstsq(A, y, rcond=None)
    yh = A @ np.array([s, ic])
    r2 = 1 - np.sum((y-yh)**2)/np.sum((y-y.mean())**2)
    err = abs(s-target_s)/target_s + abs(ic-target_i)/abs(target_i)
    best.append((err, delta, s, ic, r2, m.sum()))
best.sort()
print("\nbest offset matches (err, delta_s, slope, icept, R2, n):")
for b in best[:8]:
    print(f"  err={b[0]:.4f} delta={b[1]:.0f}s slope={b[2]:.6e} icept={b[3]:+.5f} R2={b[4]:.5f} n={b[5]}")