import glob, os, io, logging, re
logging.disable(logging.CRITICAL)
import pypdf
from PIL import Image
base='C:/Users/18397/Desktop/专业英语文献'
outdir='work/figs'
os.makedirs(outdir, exist_ok=True)
tags={'Adv Healthcare Materials':'AHM','jacs':'JACS','nano today':'NT','综述':'REV'}
sheet=[]
for f in glob.glob(base+'/*.pdf'):
    nm=os.path.basename(f)[:-4]
    tag=next((v for k,v in tags.items() if k in nm), 'X')
    r=pypdf.PdfReader(f)
    for pi,page in enumerate(r.pages,1):
        try:
            ims=page.images
        except Exception:
            continue
        for im in ims:
            try:
                img=im.image
            except Exception:
                continue
            w,h=img.size
            if w<150 or h<150:
                continue
            if img.mode in ('1','L','P','CMYK','LA'):
                img=img.convert('RGB')
            name=f"{tag}_p{pi:02d}_{im.name.split('.')[0]}.png"
            path=os.path.join(outdir,name)
            img.save(path)
            sheet.append((name,w,h))
open('work/figs_index.txt','w',encoding='utf-8').write("\n".join(f"{n} {w}x{h}" for n,w,h in sheet))
print(len(sheet))
