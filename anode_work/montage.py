# -*- coding: utf-8 -*-
import os
from PIL import Image

WORK = os.path.dirname(os.path.abspath(__file__))
FIGS = os.path.join(WORK, 'deliverables', 'figs')


def sheet(prefix, out):
    paths = sorted(os.path.join(FIGS, f) for f in os.listdir(FIGS) if f.startswith(prefix))
    cols = 2
    cw, ch = 780, 360
    rows = (len(paths) + cols - 1) // cols
    canvas = Image.new('RGB', (cols * cw, rows * ch), 'white')
    for i, p in enumerate(paths):
        im = Image.open(p).convert('RGB')
        r = min((cw - 20) / im.width, (ch - 20) / im.height)
        im = im.resize((int(im.width * r), int(im.height * r)))
        x = (i % cols) * cw + (cw - im.width) // 2
        y = (i // cols) * ch + (ch - im.height) // 2
        canvas.paste(im, (x, y))
    canvas.save(os.path.join(WORK, out))
    print(out, len(paths))


sheet('p27_', 'check_p27.png')
sheet('p28_', 'check_p28.png')