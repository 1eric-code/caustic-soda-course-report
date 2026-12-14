# -*- coding: utf-8 -*-
"""Print layout anchors (in 140-dpi px coords) for figure cropping."""
import os, glob, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pylibs'))
import pymupdf

WORK = os.path.dirname(os.path.abspath(__file__))
REFS = os.path.join(WORK, 'refs')
S = 140.0 / 72.0  # pt -> px140

TARGETS = [('files/1232/*.pdf', [3, 4, 5, 6]), ('files/1310/*.pdf', [2, 3, 4, 5])]

for pat, pages in TARGETS:
    path = glob.glob(os.path.join(REFS, pat))[0]
    doc = pymupdf.open(path)
    for pno in pages:
        page = doc[pno - 1]
        print('===== %s p%d  size_px=%.0fx%.0f' % (pat, pno, page.rect.width * S, page.rect.height * S))
        for b in page.get_text('blocks'):
            txt = b[4].strip().replace('\n', ' ')
            if txt.startswith(('Fig.', 'Fig ', 'Figure')):
                print('  CAPTION y %.0f-%.0f x %.0f-%.0f : %s' % (b[1] * S, b[3] * S, b[0] * S, b[2] * S, txt[:60]))
            elif len(txt) <= 2 and txt in 'abcdefgh':
                print('  LABEL %s y %.0f-%.0f x %.0f-%.0f' % (txt, b[1] * S, b[3] * S, b[0] * S, b[2] * S))
        # raster images
        for info in page.get_image_info():
            r = info['bbox']
            print('  RASTER y %.0f-%.0f x %.0f-%.0f' % (r[1] * S, r[3] * S, r[0] * S, r[2] * S))
        # vector drawings: cluster rects by y
        rects = [d['rect'] for d in page.get_drawings() if d['rect'].width > 3 and d['rect'].height > 3]
        if rects:
            rs = sorted(rects, key=lambda r: r.y0)
            clusters = []
            cur = [rs[0]]
            for r in rs[1:]:
                if r.y0 <= cur[-1].y1 - 2 or abs(r.y0 - (cur[-1].y0 + cur[-1].y1) / 2) < 30:
                    cur.append(r)
                else:
                    clusters.append(cur)
                    cur = [r]
            clusters.append(cur)
            for c in clusters:
                y0 = min(r.y0 for r in c) * S
                y1 = max(r.y1 for r in c) * S
                x0 = min(r.x0 for r in c) * S
                x1 = max(r.x1 for r in c) * S
                if (y1 - y0) > 40:
                    print('  VECCL y %.0f-%.0f x %.0f-%.0f (n=%d)' % (y0, y1, x0, x1, len(c)))