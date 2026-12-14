# -*- coding: utf-8 -*-
"""Render key papers to PNG pages + text, probe keywords, dump tables of slides 29-30."""
import os, glob, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pylibs'))
import pymupdf
from pptx import Presentation

WORK = r'C:\Users\18397\AppData\Roaming\tokenworks-desktop-harness\imported-workspaces\27b734eb498dc6a6\anode_work'
REFS = os.path.join(WORK, 'refs')


def probe(pattern, outdir, keywords):
    hits = glob.glob(os.path.join(REFS, pattern))
    if not hits:
        print('NO FILE for', pattern)
        return
    path = hits[0]
    doc = pymupdf.open(path)
    os.makedirs(os.path.join(WORK, outdir), exist_ok=True)
    texts = []
    for i, page in enumerate(doc):
        pix = page.get_pixmap(dpi=140)
        pix.save(os.path.join(WORK, outdir, 'p%02d.png' % (i + 1)))
        t = page.get_text()
        texts.append(t)
        for kw in keywords:
            if kw in t:
                print('HIT %s p%d kw=%s' % (os.path.basename(outdir), i + 1, kw))
    with open(os.path.join(WORK, outdir, 'fulltext.txt'), 'w', encoding='utf-8') as f:
        f.write('\n\n=====PAGE=====\n\n'.join(texts))
    print('%s pages=%d' % (outdir, len(doc)))


probe('files/1232/*.pdf', 'figs/lei2018',
      ['1021', '41.3', '576', 'nanotube', 'CNT', 'Raman', 'FTIR', '500'])
probe('files/1310/*.pdf', 'figs/wu2024',
      ['HAHATN', 'PMDA', '99', '150', '400', 'e202319355', 'Li-Cu', 'coulombic'])

p = Presentation(os.path.join(WORK, 'deck.pptx'))
for idx in [28, 29]:
    s = p.slides[idx]
    print('===== slide', idx + 1)
    for sh in s.shapes:
        if sh.has_table:
            for r in sh.table.rows:
                print(' | '.join(c.text.strip().replace('\n', ' / ') for c in r.cells))