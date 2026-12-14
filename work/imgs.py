import glob, os, warnings, logging, io
logging.disable(logging.CRITICAL)
import pypdf
out=[]
for f in glob.glob(r'C:\Users\18397\Desktop\专业英语文献\*.pdf'):
    r=pypdf.PdfReader(f)
    out.append(f"FILE {os.path.basename(f)} pages={len(r.pages)}")
    for pi,page in enumerate(r.pages,1):
        try:
            ims=page.images
        except Exception as e:
            out.append(f"  p{pi} err {e}"); continue
        for im in ims:
            try:
                out.append(f"  p{pi} {im.name} {im.image.size} {im.image.mode}")
            except Exception as e:
                out.append(f"  p{pi} {im.name} ? {e}")
open('work/pdf_images.txt','w',encoding='utf-8').write("\n".join(out))
print(len(out))
