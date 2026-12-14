# -*- coding: utf-8 -*-
"""Self-made summary visual for slide 19 of base20 (3 axes + next-step bar)."""
import os
from PIL import Image, ImageDraw, ImageFont

WORK = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(WORK, 'deliverables', 'figs_selfmade')
os.makedirs(OUT, exist_ok=True)
FONT = 'C:/Windows/Fonts/msyh.ttc'


def F(s):
    return ImageFont.truetype(FONT, s, index=0)


BLUE = (21, 76, 151)
DBLUE = (16, 58, 120)
LIGHT = (235, 242, 250)
LIGHT2 = (214, 229, 246)
RED = (185, 50, 40)
DARK = (45, 45, 45)
WHITE = (255, 255, 255)

W, H = 2770, 1440
img = Image.new('RGB', (W, H), WHITE)
d = ImageDraw.Draw(img)

cols = [
    ('快充', '石墨表面包覆 · 氧化物包碳', '8 C：13.1 → 6.5 min；10 C 6 min 达 80.8%',
     '厚极片能否同样快充？是否析锂？'),
    ('循环寿命', '锡表面氧化 · 硅碳预留空隙', '900 圈 522 mAh/g；1000 圈保持 74%',
     '缓冲膨胀后还能装下多少活性材料？'),
    ('可用容量', '硫化物复合 · 框架材料改性', '100 圈 509 vs 126 mAh/g；400 圈 472 vs 235 mAh/g',
     '扣除首圈锂损失后，容量优势还剩多少？'),
]
mx, gap = 40, 40
cw = (W - 2 * mx - 2 * gap) // 3
cy, ch = 40, 1080
for i, (name, strat, data, q) in enumerate(cols):
    x = mx + i * (cw + gap)
    d.rounded_rectangle([x, cy, x + cw, cy + ch], radius=26, fill=LIGHT, outline=LIGHT2, width=3)
    d.rounded_rectangle([x + 30, cy + 30, x + cw - 30, cy + 130], radius=65, fill=BLUE)
    d.text((x + cw // 2 - d.textlength(name, font=F(44)) // 2, cy + 52), name, font=F(44), fill=WHITE)
    y = cy + 210
    d.text((x + 40, y), '策略', font=F(34), fill=BLUE)
    y += 62
    d.text((x + 40, y), strat, font=F(38), fill=DARK)
    y += 130
    d.text((x + 40, y), '关键数据', font=F(34), fill=BLUE)
    y += 62
    cur = ''
    for chr_ in data:
        if d.textlength(cur + chr_, font=F(34)) > cw - 80:
            d.text((x + 40, y), cur, font=F(34), fill=DBLUE)
            y += 52
            cur = chr_
        else:
            cur += chr_
    if cur:
        d.text((x + 40, y), cur, font=F(34), fill=DBLUE)
    y += 120
    d.text((x + 40, y), '待验证', font=F(34), fill=RED)
    y += 62
    # wrap question
    cur = ''
    for chr_ in q:
        if d.textlength(cur + chr_, font=F(36)) > cw - 80:
            d.text((x + 40, y), cur, font=F(36), fill=RED)
            y += 54
            cur = chr_
        else:
            cur += chr_
    if cur:
        d.text((x + 40, y), cur, font=F(36), fill=RED)
by = 1180
d.rounded_rectangle([mx, by, W - mx, by + 200], radius=26, fill=DBLUE)
txt = '下一步：固定正极、面容量与锂库存，比较全电池可用能量、充电时间与寿命。'
d.text(((W - d.textlength(txt, font=F(44))) // 2, by + 70), txt, font=F(44), fill=WHITE)
img.save(os.path.join(OUT, 'd19_总结视觉.png'))
print('d19 saved', img.size)