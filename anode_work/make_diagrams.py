# -*- coding: utf-8 -*-
"""Self-made infographics for slides 29 & 30 (PIL, CJK font)."""
import os
from PIL import Image, ImageDraw, ImageFont

WORK = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(WORK, 'deliverables', 'figs_selfmade')
os.makedirs(OUT, exist_ok=True)

FONT = None
for cand in ['C:/Windows/Fonts/msyh.ttc', 'C:/Windows/Fonts/msyh.ttf', 'C:/Windows/Fonts/simhei.ttf']:
    if os.path.exists(cand):
        FONT = cand
        break
if FONT is None:
    raise SystemExit('no CJK font')


def F(size, bold=False):
    return ImageFont.truetype(FONT, size, index=0)


BLUE = (23, 76, 151)
BLUE_D = (12, 48, 105)
LIGHT = (235, 242, 250)
LIGHT2 = (214, 229, 246)
RED = (185, 50, 40)
GRAY = (95, 95, 95)
DARK = (45, 45, 45)
WHITE = (255, 255, 255)


def wrap(draw, text, font, maxw):
    lines, cur = [], ''
    for ch in text:
        if draw.textlength(cur + ch, font=font) > maxw:
            lines.append(cur)
            cur = ch
        else:
            cur += ch
    if cur:
        lines.append(cur)
    return lines


def chip(draw, xy, text, font, fill, txtcolor, padx=18, pady=8):
    x, y = xy
    w = draw.textlength(text, font=font)
    h = (font.size or 30) + pady * 2
    draw.rounded_rectangle([x, y, x + w + padx * 2, y + h], radius=h // 2, fill=fill)
    draw.text((x + padx, y + pady - 2), text, font=font, fill=txtcolor)
    return h


# ---------------- slide 29 ----------------
W, H = 2200, 1240
img = Image.new('RGB', (W, H), WHITE)
d = ImageDraw.Draw(img)
cards = [
    ('① 材料半电池', ['首效', '比容量', '平均电位'], '以锂片补偿的不可逆损失，在全电池中仍存在'),
    ('② 复合极片', ['面容量', '压实密度', '厚度变化'], '按活性组分质量计算的高容量，未必抵消孔隙损失'),
    ('③ 全电池快充', ['充电区间', '温度', '恒压时间'], '到达截止电压时，电池可能尚未充到目标容量'),
    ('④ 长期循环', ['锂库存', 'N/P 容量比', '膨胀'], '浅循环的对称电池寿命不能代表全电池寿命'),
]
mx, gap = 40, 36
cw = (W - 2 * mx - 3 * gap) // 4
cy, ch = 50, 950
f_name = F(40)
f_lab = F(30)
f_body = F(32)
f_red = F(30)
for i, (name, mets, bad) in enumerate(cards):
    x = mx + i * (cw + gap)
    d.rounded_rectangle([x, cy, x + cw, cy + ch], radius=24, fill=LIGHT, outline=LIGHT2, width=3)
    d.rounded_rectangle([x, cy, x + cw, cy + 96], radius=24, fill=BLUE)
    d.rectangle([x, cy + 60, x + cw, cy + 96], fill=BLUE)
    d.text((x + 28, cy + 24), name, font=f_name, fill=WHITE)
    y = cy + 140
    d.text((x + 28, y), '优先测量', font=f_lab, fill=BLUE_D)
    y += 56
    for m in mets:
        d.rectangle([x + 30, y + 12, x + 46, y + 28], fill=BLUE)
        d.text((x + 62, y), m, font=f_body, fill=DARK)
        y += 62
    y += 24
    d.line([x + 28, y, x + cw - 28, y], fill=LIGHT2, width=3)
    y += 26
    d.text((x + 28, y), '常见误判', font=f_lab, fill=RED)
    y += 56
    for ln in wrap(d, bad, f_red, cw - 60):
        d.text((x + 28, y), ln, font=f_red, fill=RED)
        y += 46
    if i < 3:
        ax = x + cw + 4
        d.polygon([(ax, cy + ch // 2 - 16), (ax + gap - 8, cy + ch // 2), (ax, cy + ch // 2 + 16)], fill=BLUE)
by = cy + ch + 40
d.rounded_rectangle([mx, by, W - mx, by + 130], radius=24, fill=BLUE_D)
d.text((mx + 40, by + 26), '评价原则：同一研究、相同工况下作对照；不按比容量跨体系排名。', font=F(38), fill=WHITE)
d.text((mx + 40, by + 76), '半电池看"能不能"，极片看"做得出"，电芯看"用得起"，循环看"留得住"。', font=F(30), fill=LIGHT2)
img.save(os.path.join(OUT, 'd29_评价分层.png'))
print('d29 saved')

# ---------------- slide 30 ----------------
W, H = 2200, 1240
img = Image.new('RGB', (W, H), WHITE)
d = ImageDraw.Draw(img)
LW = 1280
RX = LW + 70
RW = W - RX - 40
chip(d, (40, 40), '总结 · 五类路线，各有一对核心矛盾', F(40), BLUE, WHITE)
rows = [
    ('嵌入型 · 石墨/硬碳', '瓶颈：快充传输与首效', '策略：界面/包碳改性、孔口调控'),
    ('合金型 · Si/Sn/Sb/Ge', '瓶颈：数百%体积膨胀', '策略：空隙、蛋黄壳与碳包覆缓冲形变'),
    ('转化型 · 氧化物/硫化物', '瓶颈：电压滞后、产物再生', '策略：纳米化并构建连续导电网络'),
    ('嵌入型 · LTO/TNO/铌基', '瓶颈：电压平台低、倍率', '策略：纳米化/包碳实现快充'),
    ('框架型 · MOF/COF', '瓶颈：导电差、首效低', '策略：导电骨架复合、活性位点激活'),
]
y = 130
rh = 168
for fam, bot, strat in rows:
    d.rounded_rectangle([40, y, 40 + LW, y + rh - 14], radius=18, fill=LIGHT)
    chip(d, (64, y + 22), fam, F(32), WHITE, BLUE_D, padx=16, pady=6)
    d.text((530, y + 30), bot, font=F(32), fill=RED)
    d.text((530, y + 84), strat, font=F(32), fill=DARK)
    y += rh
chip(d, (RX, 40), '展望 · 出实验室前先问三件事', F(40), BLUE_D, WHITE)
qs = [
    ('加厚极片后，传输改善还保得住吗？', '低温快充：是否出现析锂？'),
    ('扣掉空隙与碳层，体积能量真的提高吗？', '高能量：按电芯口径核算，而非半电池比容量'),
    ('循环后框架是否完整？导电剂贡献多大？', '框架材料：先做同形貌对照'),
]
y = 130
for q, sub in qs:
    d.rounded_rectangle([RX, y, RX + RW, y + 200], radius=18, fill=LIGHT)
    d.line([RX, y, RX, y + 200], fill=BLUE, width=10)
    d.text((RX + 36, y + 34), q, font=F(36), fill=BLUE_D)
    d.text((RX + 36, y + 108), sub, font=F(30), fill=GRAY)
    y += 232
by = 1010
d.rounded_rectangle([40, by, W - 40, by + 150], radius=24, fill=BLUE)
steps = ['材料半电池', '复合极片', '全电池', '软包/模组']
sx = 90
fw = F(36)
for i, s in enumerate(steps):
    w = d.textlength(s, font=fw)
    d.rounded_rectangle([sx, by + 40, sx + w + 56, by + 112], radius=36, fill=WHITE)
    d.text((sx + 28, by + 52), s, font=fw, fill=BLUE)
    if i < 3:
        ax = sx + w + 70
        d.polygon([(ax, by + 60), (ax + 46, by + 76), (ax, by + 92)], fill=LIGHT2)
    sx += w + 130
img.save(os.path.join(OUT, 'd30_总结与展望.png'))
print('d30 saved')