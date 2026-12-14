import os, glob, math
from PIL import Image, ImageDraw, ImageFont
files=sorted(glob.glob('work/figs/*.png'))
groups={}
for f in files:
    tag=os.path.basename(f).split('_')[0]
    groups.setdefault(tag,[]).append(f)
try:
    font=ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 22)
except Exception:
    font=ImageFont.load_default()
CELL=460
for tag, fs in groups.items():
    per=9
    for si in range(0, len(fs), per):
        chunk=fs[si:si+per]
        cols=3; rows=math.ceil(len(chunk)/cols)
        sheet=Image.new('RGB',(cols*CELL, rows*(CELL+30)),'white')
        d=ImageDraw.Draw(sheet)
        for i,f in enumerate(chunk):
            im=Image.open(f).convert('RGB')
            im.thumbnail((CELL-10, CELL-10))
            x=(i%cols)*CELL; y=(i//cols)*(CELL+30)
            sheet.paste(im,(x+5,y+30+(CELL-10-im.height)//2))
            d.text((x+6,y+4), f"{os.path.basename(f)}", fill='black', font=font)
            d.rectangle([x,y,x+CELL-1,y+CELL+29], outline='#cccccc')
        out=f"work/sheet_{tag}_{si//per+1}.png"
        sheet.save(out)
        print(out)
