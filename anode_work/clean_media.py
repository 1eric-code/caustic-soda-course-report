# -*- coding: utf-8 -*-
"""Drop orphan slide parts + unreferenced media from a pptx zip."""
import os, re, zipfile, sys, posixpath

src = sys.argv[1]
with zipfile.ZipFile(src) as z:
    names = z.namelist()
    data = {n: z.read(n) for n in names}

kept = set()
for tag in re.findall(rb'<Relationship[^>]*>', data['ppt/_rels/presentation.xml.rels']):
    if re.search(rb'Type="[^"]*/slide"', tag):
        m = re.search(rb'Target="([^"]+)"', tag)
        t = m.group(1).decode()
        kept.add(t[1:] if t.startswith('/') else posixpath.normpath(posixpath.join('ppt', t)))

drop = set()
for n in names:
    m = re.match(r'ppt/slides/(slide\d+\.xml)$', n)
    if m and n not in kept:
        drop.add(n)
        drop.add('ppt/slides/_rels/%s.rels' % m.group(1))

used = set()
for n, d in data.items():
    if n in drop or not n.endswith('.rels'):
        continue
    if not (n.startswith(('ppt/slides/_rels/', 'ppt/slideLayouts/_rels/',
                          'ppt/slideMasters/_rels/', 'ppt/notesSlides/_rels/'))
            or n == 'ppt/_rels/presentation.xml.rels'):
        continue
    base = posixpath.dirname(posixpath.dirname(n))
    for mm in re.finditer(rb'Target="([^"]+)"', d):
        t = mm.group(1).decode('utf-8', 'replace')
        if t.endswith(('.png', '.jpg', '.jpeg', '.emf', '.wmf', '.gif', '.svg')):
            used.add(t[1:] if t.startswith('/') else posixpath.normpath(posixpath.join(base, t)))

for n in names:
    if n.startswith('ppt/media/') and n not in used:
        drop.add(n)

strip_fonts = len(sys.argv) > 2 and sys.argv[2] == 'stripfonts'
if strip_fonts:
    for n in names:
        if n.startswith('ppt/fonts/'):
            drop.add(n)
    pres = data['ppt/presentation.xml'].decode('utf-8')
    pres2 = re.sub(r'<p:embeddedFontLst>.*?</p:embeddedFontLst>', '', pres, flags=re.S)
    data['ppt/presentation.xml'] = pres2.encode('utf-8')
    rels = data['ppt/_rels/presentation.xml.rels'].decode('utf-8')
    rels2 = re.sub(r'<Relationship[^>]*fonts/[^>]*>', '', rels)
    data['ppt/_rels/presentation.xml.rels'] = rels2.encode('utf-8')
    ct = data['[Content_Types].xml'].decode('utf-8')
    ct = re.sub(r'<Override[^>]*PartName="/ppt/fonts/[^>]*>', '', ct)
    data['[Content_Types].xml'] = ct.encode('utf-8')

out = sys.argv[3] if strip_fonts else src
tmp = out + '.tmp'
seen = set()
with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as z:
    for n in names:
        if n in drop or n in seen:
            continue
        seen.add(n)
        z.writestr(n, data[n])
os.replace(tmp, out)
print('dropped %d parts; out %s size %.1f MB' % (len(drop), out, os.path.getsize(out) / 1e6))