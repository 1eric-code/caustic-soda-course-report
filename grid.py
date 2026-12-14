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

def series(fn):
    data = load(fn)
    t0 = secs(data[0][0])
    tm = np.array([secs(d[0]) - t0 for d in data])
    L = np.array([d[1] for d in data])
    return tm, L

def fit(tt, LL, L0):
    y = (L0 - LL)/tt
    A = np.vstack([LL, np.ones_like(LL)]).T
    (s, ic), *_ = np.linalg.lstsq(A, y, rcond=None)
    yh = A @ np.array([s, ic])
    r2 = 1 - np.sum((y-yh)**2)/np.sum((y-y.mean())**2)
    return s, ic, r2

cases = [("PB24030782xzy30L.xlsx", 8.14621e-4, -0.53503, 0.9985, [1462,1463,1464,1465,1466], "30C"),
         ("PB24030782xzy35L.xlsx", 1.04e-3, -0.61967, 0.99757, [1600,1601,1601.3,1602,1603], "34.7C")]
for fn, ts_, ti_, r2t, L0s, tag in cases:
    tm, L = series(fn)
    best = []
    for L0 in L0s:
        for delta in np.arange(-200, 301, 5):
            t = tm - delta
            for tmin in [0, 30, 60, 90, 120, 150, 180, 210, 240, 300]:
                m = t > tmin
                if m.sum() < 40: continue
                s, ic, r2 = fit(t[m], L[m], L0)
                err = abs(s-ts_)/ts_ + abs(ic-ti_)/abs(ti_) + abs(r2-r2t)
                best.append((err, L0, delta, tmin, s, ic, r2, int(m.sum())))
    best.sort()
    print(f"== {tag}: top matches (err, L0, delta_s, tmin_s, slope, icept, R2, n)")
    for b in best[:6]:
        print(f"   err={b[0]:.5f} L0={b[1]} delta={b[2]:+.0f} tmin={b[3]:3d} slope={b[4]:.6e} icept={b[5]:+.5f} R2={b[6]:.5f} n={b[7]}")