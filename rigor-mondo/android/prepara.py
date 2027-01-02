#!/usr/bin/env python3
"""Mette il gioco dentro l'app: copia la cartella web in assets/gioco e sostituisce Firebase in rete con la copia locale.
uso: python3 prepara.py <cartella web con index.html>"""
import pathlib, re, shutil, sys
here = pathlib.Path(__file__).resolve().parent
src = pathlib.Path(sys.argv[1]).resolve()
dst = here / 'app/src/main/assets/gioco'
if dst.exists(): shutil.rmtree(dst)
shutil.copytree(src, dst)
CDN = re.compile(r'https://www\.gstatic\.com/firebasejs/[\d.]+/(firebase-(?:app|auth|firestore)\.js)')
(dst / 'fb').mkdir()
for f in (here / 'fb').glob('*.js'):
    t = re.sub(r'\n//# sourceMappingURL=.*', '', f.read_text(encoding='utf-8'))
    (dst / 'fb' / f.name).write_text(CDN.sub(r'./\1', t), encoding='utf-8')
i = dst / 'index.html'
t, n = CDN.subn(r'./fb/\1', i.read_text(encoding='utf-8'))
assert n == 3, f'Firebase: attesi 3 collegamenti, trovati {n}'
i.write_text(t, encoding='utf-8')
l = dst / 'licenze.html'
x = l.read_text(encoding='utf-8')
x = x.replace('<h2>Fluent Emoji</h2>', '<h2>Firebase JavaScript SDK</h2><p>Solo nell’app. / App only. © Google LLC, <a href="https://www.apache.org/licenses/LICENSE-2.0">Apache License 2.0</a>.</p>\n<h2>Fluent Emoji</h2>', 1)
l.write_text(x, encoding='utf-8')
miss = sorted({m for m in re.findall(r'(?:src|href)=["\']((?!https?:|data:|#|\$|mailto:)[\w./-]+\.\w+)["\']', t) if not (dst / m).exists()})
assert not miss, miss
tot = sum(p.stat().st_size for p in dst.rglob('*') if p.is_file())
print(f'{sum(1 for p in dst.rglob("*") if p.is_file())} file, {tot/1e6:.1f} MB')
