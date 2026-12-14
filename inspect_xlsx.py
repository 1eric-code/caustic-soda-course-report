import openpyxl, os, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
base = r"C:\Users\18397\Desktop\批改工作区\batch2\extracted\PB24030782-徐致远"
for fn in ["PB24030782xzy30L.xlsx","PB24030782xzy30L0.xlsx","PB24030782xzy35L.xlsx","PB24030782xzy35L0.xlsx"]:
    p = os.path.join(base, fn)
    wb = openpyxl.load_workbook(p, data_only=True)
    print("="*20, fn)
    ws = wb["Data"]
    rows = list(ws.iter_rows(values_only=True))
    # find header row (contains 'Time' or 'Conductivity')
    hdr_idx = None
    for i, r in enumerate(rows):
        vals = [str(v) for v in r if v is not None]
        if any(("Time" in v) or ("Conductivity" in v) or ("温度" in v) or ("Temp" in v) for v in vals):
            hdr_idx = i
            print("header row", i+1, ":", vals)
            break
    data = []
    if hdr_idx is not None:
        for r in rows[hdr_idx+1:]:
            if any(v is not None for v in r):
                data.append(r)
    print("data rows:", len(data))
    for r in data[:5]:
        print("  first:", tuple(v for v in r if v is not None))
    if len(data) > 10:
        print("   ...")
        for r in data[-5:]:
            print("  last :", tuple(v for v in r if v is not None))