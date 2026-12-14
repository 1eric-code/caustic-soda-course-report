"""Extract full text from the four CTHM7101 weekly PDFs into .txt files."""
from pypdf import PdfReader
from pathlib import Path

src = Path("source")
for pdf in sorted(src.glob("CTHM7101-W*.pdf")):
    reader = PdfReader(pdf)
    parts = []
    for i, page in enumerate(reader.pages, 1):
        try:
            text = page.extract_text() or ""
        except Exception as exc:  # keep going on malformed pages
            text = f"[extraction error: {exc}]"
        parts.append(f"===== PAGE {i} =====\n{text.strip()}")
    out = src / (pdf.stem + ".txt")
    out.write_text("\n\n".join(parts), encoding="utf-8")
    print(f"{pdf.name}: {len(reader.pages)} pages -> {out.name} ({out.stat().st_size} bytes)")