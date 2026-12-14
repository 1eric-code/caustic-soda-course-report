# -*- coding: utf-8 -*-
"""Safely extract refs.zip: fix cp437 mojibake, create dirs per file, log to refs_list.txt."""
import os, shutil, zipfile

WORK = r'C:\Users\18397\AppData\Roaming\tokenworks-desktop-harness\imported-workspaces\27b734eb498dc6a6\anode_work'
ZIP = os.path.join(WORK, 'refs.zip')
OUT = os.path.join(WORK, 'refs')

if os.path.isdir(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT, exist_ok=True)

INVALID = set('<>:"|?*')
lines = []
with zipfile.ZipFile(ZIP) as z:
    for info in z.infolist():
        name = info.filename
        if not (info.flag_bits & 0x800):
            for enc in ('utf-8', 'gbk'):
                try:
                    name = name.encode('cp437').decode(enc)
                    break
                except Exception:
                    pass
        safe = ''.join(c for c in name if c not in INVALID and ord(c) >= 32)
        # flatten: drop the long top folder, keep numeric group + filename
        parts = safe.replace('\\', '/').split('/')
        parts = [x for x in parts if x not in ('', '.')]
        if len(parts) > 2:
            rel = os.path.join(*parts[1:])
        else:
            rel = os.path.join(*parts) if parts else 'unnamed'
        rel = rel.replace('/', os.sep)
        target = os.path.abspath(os.path.join(OUT, rel))
        if not target.startswith('\\\\?\\'):
            target = '\\\\?\\' + target
        if info.is_dir() or safe.endswith(('/', '\\')):
            os.makedirs(target, exist_ok=True)
            continue
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with z.open(info) as src, open(target, 'wb') as dst:
            shutil.copyfileobj(src, dst, 1024 * 1024)
        lines.append('%d\t%s' % (os.path.getsize(target), rel))

with open(os.path.join(WORK, 'refs_list.txt'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(sorted(lines, key=lambda s: s.split('\t', 1)[1])))
print('extracted files:', len(lines))