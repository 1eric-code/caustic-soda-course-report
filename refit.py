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

def fit(t, L, L0):
    y = (L0 - L) / t
    A = np.vstack([L, np.ones_like(L)]).T
    (slope, icept), *_ = np.linalg.lstsq(A, y, rcond=None)
    yhat = A @ np.array([slope, icept])
    ss = 1 - np.sum((y - yhat)**2) / np.sum((y - y.mean())**2)
    return slope, icept, ss

for fn, L0, tag in [("PB24030782xzy30L.xlsx", 1464, "30C"), ("PB24030782xzy35L.xlsx", 1601.3, "34.7C")]:
    data = load(fn)
    def secs(tm):
        return tm.hour * 3600 + tm.minute * 60 + tm.second + tm.microsecond / 1e6
    t0 = secs(data[0][0])
    ts = np.array([secs(d[0]) - t0 for d in data])
    Ls = np.array([d[1] for d in data])
    print(f"== {tag} {fn}: N={len(data)}, span 0..{ts[-1]:.0f}s, L {Ls[0]:.0f}->{Ls[-1]:.0f}")
    for N in [0, 5, 10, 15, 18, 20, 25, 30]:
        idx = np.where(ts > 0)[0][N:]
        if len(idx) < 10: continue
        s, i, r2 = fit(ts[idx], Ls[idx], L0)
        print(f"   drop first {N:2d}: slope={s:.6e} icept={i:+.5f} R2={r2:.5f} n={len(idx)} Lmax={Ls[idx].max():.0f}")