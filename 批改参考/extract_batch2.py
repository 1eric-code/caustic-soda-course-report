# -*- coding: utf-8 -*-
"""Phase1: 批量提取47份报告 -> digest文本 + media图片（docx内嵌图、pdf整页渲染）"""
import os, re, glob, zipfile, io, sys, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
import docx
from pypdf import PdfReader
import pymupdf

BASE = r"C:\Users\18397\Desktop\批改工作区\batch2\extracted"
OUT = r"C:\Users\18397\Desktop\批改工作区\batch2\digests"
MEDIA = os.path.join(OUT, "media")
os.makedirs(MEDIA, exist_ok=True)

CJK = re.compile(r'[\u4e00-\u9fff]')

def omath_and_txbx(path):
    eqs, txb = [], []
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml").decode("utf-8", errors="replace")
        for eq in re.findall(r"<m:oMath[ >].*?</m:oMath>", xml, re.S):
            ts = re.findall(r"<m:t[^>]*>([^<]*)</m:t>", eq)
            s = "".join(ts).strip()
            if s: eqs.append(s)
        for tb in re.findall(r"<w:txbxContent>(.*?)</w:txbxContent>", xml, re.S):
            ts = re.findall(r"<w:t[^>]*>([^<]*)</w:t>", tb)
            s = "".join(ts).strip()
            if s: txb.append(s)
    return eqs, txb

stats = []
for stu in sorted(os.listdir(BASE)):
    d = os.path.join(BASE, stu)
    if not os.path.isdir(d): continue
    mdir = os.path.join(MEDIA, stu)
    os.makedirs(mdir, exist_ok=True)
    dig = [f"=== STUDENT DIR: {stu} ==="]
    docxs = sorted(glob.glob(os.path.join(d, "*.docx")))
    pdfs = sorted(glob.glob(os.path.join(d, "*.pdf")))
    others = [os.path.basename(p) for p in glob.glob(os.path.join(d, "*"))
              if not p.endswith((".docx", ".pdf"))]
    n_media = 0
    for f in docxs:
        base = os.path.splitext(os.path.basename(f))[0]
        dig.append(f"\n##### DOCX: {os.path.basename(f)} #####")
        doc = docx.Document(f)
        dig.append("--- PARAGRAPHS ---")
        for p in doc.paragraphs:
            if p.text.strip(): dig.append(p.text)
        dig.append("--- TABLES ---")
        for i, t in enumerate(doc.tables):
            dig.append(f"[table {i+1}]")
            for row in t.rows:
                dig.append(" | ".join(c.text.strip() for c in row.cells))
        eqs, txb = omath_and_txbx(f)
        if eqs:
            dig.append("--- EQUATIONS(oMath) ---")
            for i, e in enumerate(eqs): dig.append(f"EQ{i+1}: {e}")
        if txb:
            dig.append("--- TEXTBOX ---")
            dig.extend(txb)
        with zipfile.ZipFile(f) as z:
            for m in z.namelist():
                if m.startswith("word/media/") and z.getinfo(m).file_size > 0:
                    dest = os.path.join(mdir, f"{base}__{os.path.basename(m)}")
                    with open(dest, "wb") as fh: fh.write(z.read(m))
                    n_media += 1
                    dig.append(f"[media] {os.path.basename(dest)}")
    for f in pdfs:
        base = os.path.splitext(os.path.basename(f))[0]
        dig.append(f"\n##### PDF: {os.path.basename(f)} #####")
        doc = pymupdf.open(f)
        alltext = ""
        for pno in range(len(doc)):
            txt = doc[pno].get_text()
            alltext += txt
            dig.append(f"--- page {pno+1} ---")
            dig.append(txt.strip())
            pix = doc[pno].get_pixmap(matrix=pymupdf.Matrix(2.0, 2.0))
            dest = os.path.join(mdir, f"{base}__p{pno+1:02d}.png")
            pix.save(dest)
            n_media += 1
            dig.append(f"[page-raster] {os.path.basename(dest)}")
        n = max(1, len(alltext))
        cjk = len(CJK.findall(alltext)) / n
        dig.append(f"--- CJK ratio = {cjk:.2f} {'(GARBLED - rely on rasters)' if cjk < 0.25 else ''} ---")
        doc.close()
    if others:
        dig.append("--- OTHER FILES(attachments) ---")
        dig.extend(others)
    digest_path = os.path.join(OUT, f"{stu}.txt")
    with open(digest_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(dig))
    txt_chars = sum(len(x) for x in dig)
    stats.append((stu, len(docxs), len(pdfs), n_media, txt_chars, os.path.getsize(digest_path)))

print(f"{'student':<22}{'docx':>5}{'pdf':>4}{'media':>6}{'dchars':>8}{'dsize':>8}")
for s in stats:
    print(f"{s[0]:<22}{s[1]:>5}{s[2]:>4}{s[3]:>6}{s[4]:>8}{s[5]:>8}")
print("total students:", len(stats))