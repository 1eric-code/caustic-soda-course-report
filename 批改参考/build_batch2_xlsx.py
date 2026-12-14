# -*- coding: utf-8 -*-
"""Phase3: 聚合 results/*.json -> 批改结果_实验六_12.12批47份.xlsx（汇总+每人明细）"""
import os, sys, io, json, glob
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter

RES = r"C:\Users\18397\Desktop\批改工作区\batch2\results"
OUT = r"C:\Users\18397\Desktop\所有文件\物理化学实验助教\实验报告汇总\实验6\批改结果_实验六.xlsx"

ITEMS = [("title", "①题目", 1, "若缺失扣分"),
         ("author", "②作者", 1, "若缺失扣分"),
         ("tables", "③滴定与L0数据表格", 6, "表规范、美观；计算正确"),
         ("fit", "④两温度拟合求k", 15, "1.数据的合理取舍 2.线性拟合 3.计算正确 4.图规范、美观，清晰，拟合参数需呈现"),
         ("ea", "⑤活化能", 12, "1.计算正确无误 2.表规范、美观"),
         ("disc", "⑥结果与讨论", 15, "1.结果相对误差在合理范围内 2.误差分析 3.实验体会认识及建议"),
         ("raw", "⑦原始数据照片或截图", 5, "数据记录规范、清晰、完整")]

results = []
missing = []
for f in sorted(glob.glob(os.path.join(RES, "*.json"))):
    with open(f, encoding="utf-8-sig") as fh:
        try:
            results.append(json.load(fh))
        except Exception as e:
            print("bad json:", f, e)
got = {r["sid"] for r in results}
print(f"loaded {len(results)} results: {sorted(got)}")

# 期望的47人（从digest目录推）
DIG = r"C:\Users\18397\Desktop\批改工作区\batch2\digests"
expect = sorted([os.path.splitext(os.path.basename(x))[0] for x in glob.glob(os.path.join(DIG, "*.txt"))])
for e in expect:
    sid = e.split("-")[0]
    if sid not in got:
        missing.append(e)
print("missing:", missing if missing else "none")

# 排序与名次（总分降序，同分同名次）
results.sort(key=lambda r: -sum(r["scores"][k] for k, _, _, _ in ITEMS))
ranks = {}
prev_total, prev_rank = None, 0
for i, r in enumerate(results):
    t = round(sum(r["scores"][k] for k, _, _, _ in ITEMS), 1)
    if t == prev_total:
        ranks[r["sid"]] = prev_rank
    else:
        prev_rank, prev_total = i + 1, t
        ranks[r["sid"]] = prev_rank

wb = openpyxl.Workbook()
thin = Side(style="thin", color="BFBFBF")
border = Border(left=thin, right=thin, top=thin, bottom=thin)
head_fill = PatternFill("solid", fgColor="DDEBF7")
bold = Font(bold=True)
wrap = Alignment(wrap_text=True, vertical="top")
center = Alignment(horizontal="center", vertical="center", wrap_text=True)

ws = wb.active
ws.title = "汇总"
ws["A1"] = "实验六 乙酸乙酯皂化反应动力学研究 —— 数据处理报告批改结果（满分 55 分）"
ws["A1"].font = Font(bold=True, size=12)
headers = ["学号", "姓名", "①题目(1)", "②作者(1)", "③滴定与L0表格(6)", "④拟合求k(15)",
           "⑤活化能(12)", "⑥结果与讨论(15)", "⑦原始数据(5)", "总分(55)", "名次", "主要问题"]
for c, h in enumerate(headers, 1):
    cell = ws.cell(row=2, column=c, value=h)
    cell.font = bold; cell.fill = head_fill; cell.alignment = center; cell.border = border
for i, r in enumerate(results):
    row = 3 + i
    tot = round(sum(r["scores"][k] for k, _, _, _ in ITEMS), 1)
    ws.cell(row=row, column=1, value=r["sid"])
    ws.cell(row=row, column=2, value=r["name"])
    for j, (k, _, mx, _) in enumerate(ITEMS):
        ws.cell(row=row, column=3 + j, value=r["scores"][k])
    ws.cell(row=row, column=10, value=tot).font = bold
    ws.cell(row=row, column=11, value=ranks[r["sid"]])
    mc = ws.cell(row=row, column=12, value=r["main"]); mc.alignment = wrap
    for c in range(1, 13):
        ws.cell(row=row, column=c).border = border
        if 3 <= c <= 11:
            ws.cell(row=row, column=c).alignment = center
last = 3 + len(results)
for c, w in enumerate([12, 8, 9, 9, 13, 11, 10, 12, 10, 9, 6, 62], 1):
    ws.column_dimensions[get_column_letter(c)].width = w
ws.freeze_panes = "A3"

# 提交形式核查：每人应只交一份报告（Word最好、PDF可、无需Excel）
EXT = r"C:\Users\18397\Desktop\批改工作区\batch2\extracted"
compose = {}
for stu in os.listdir(EXT):
    p = os.path.join(EXT, stu)
    if not os.path.isdir(p): continue
    sid_ = stu.split("-")[0]
    reports, extras = [], []
    for fn in os.listdir(p):
        if fn.lower().endswith((".docx", ".pdf")): reports.append(fn)
        else: extras.append(fn)
    compose[sid_] = (reports, extras)

for r in results:
    sid = r["sid"]
    d = wb.create_sheet(f"{r['name']}{sid}")
    tot = round(sum(r["scores"][k] for k, _, _, _ in ITEMS), 1)
    d["A1"] = (f"实验数据处理报告批改 —— {r['name']}（{sid}）　实验六 乙酸乙酯皂化反应动力学研究")
    d["A1"].font = Font(bold=True, size=12)
    for c, h in enumerate(["项目", "满分", "评分要点", "实际得分", "评分说明"], 1):
        cell = d.cell(row=2, column=c, value=h)
        cell.font = bold; cell.fill = head_fill; cell.alignment = center; cell.border = border
    for i, (k, label, mx, pts) in enumerate(ITEMS):
        row = 3 + i
        comment = r["comments"][k]
        if k == "author":
            reports, extras = compose.get(sid, ([], []))
            rem = ""
            if len(reports) > 1:
                rem += (f"提交形式提醒：本次提交了{len(reports)}份报告文件（{'、'.join(reports)}）；"
                        f"课程要求只需上传一份报告（最好Word、PDF亦可、无需Excel），请仅保留最终版。")
            if extras:
                rem += (f"提交形式提醒：课程只需一份报告（无需Excel）；本次随附的{'、'.join(extras)}"
                        f"非必需提交物，可自便但请注意按规整理。")
            comment = comment + rem
        d.cell(row=row, column=1, value=label)
        d.cell(row=row, column=2, value=mx)
        d.cell(row=row, column=3, value=pts)
        d.cell(row=row, column=4, value=r["scores"][k])
        d.cell(row=row, column=5, value=comment)
        for c in range(1, 6):
            cell = d.cell(row=row, column=c); cell.border = border
            cell.alignment = wrap if c in (3, 5) else center
    d.cell(row=10, column=1, value="总分").font = bold
    d.cell(row=10, column=2, value=55)
    d.cell(row=10, column=3, value="得分右列合计")
    d.cell(row=10, column=4, value=tot).font = bold
    for c in range(1, 6):
        d.cell(row=10, column=c).border = border
        d.cell(row=10, column=c).alignment = center if c < 5 else wrap
    for c, w in enumerate([20, 6, 34, 9, 95], 1):
        d.column_dimensions[get_column_letter(c)].width = w
    for row in range(3, 10):
        d.row_dimensions[row].height = 115
    d.freeze_panes = "A3"

wb.save(OUT)
print("saved:", OUT)
print(f"{'名次':<4}{'学号':<12}{'姓名':<8}{'总分':<7}{'得分率'}")
for r in results:
    tot = round(sum(r["scores"][k] for k, _, _, _ in ITEMS), 1)
    print(f"{ranks[r['sid']]:<4}{r['sid']:<12}{r['name']:<8}{tot:<7}{tot/55*100:>6.1f}%")