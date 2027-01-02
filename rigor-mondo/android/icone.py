#!/usr/bin/env python3
"""Icone dell'app dalla testa di Igor che sta nel gioco. uso: python3 icone.py <index.html>"""
import base64, io, os, re, sys
from PIL import Image, ImageDraw, ImageFilter
s = open(sys.argv[1], encoding='utf-8').read()
im = Image.open(io.BytesIO(base64.b64decode(re.search(r"const IGOR_SRC='data:image/webp;base64,([^']+)'", s).group(1)))).convert('RGBA')
im = im.crop(im.getbbox()); N = 864; c = N // 2
bg = Image.new('RGB', (N, N), '#2f9a3a'); d = ImageDraw.Draw(bg)
for i in range(0, 8, 2): d.rectangle([i*N//8, 0, (i+1)*N//8, N], fill='#278a32')
r = int(N*.27); d.line([c, 0, c, N], fill='#fff', width=N//70); d.ellipse([c-r, c-r, c+r, c+r], outline='#fff', width=N//70)
h = int(N*.47); w = int(h*im.width/im.height); g = Image.new('RGBA', (N, N)); k = im.resize((w, h), Image.LANCZOS); g.paste(k, ((N-w)//2, (N-h)//2), k)
a = g.split()[3].filter(ImageFilter.GaussianBlur(7)).point(lambda v: 255 if v > 18 else 0).filter(ImageFilter.GaussianBlur(1.5))
sh = Image.new('RGBA', (N, N), (7, 22, 50, 255)); sh.putalpha(a); f = Image.alpha_composite(sh, g)
lum = g.convert('L').point(lambda v: 255 if v > 70 else 0); mono = Image.new('RGBA', (N, N), (255, 255, 255, 0))
mono.putalpha(Image.composite(g.split()[3], Image.new('L', (N, N), 0), lum))
for q, px in dict(mdpi=108, hdpi=162, xhdpi=216, xxhdpi=324, xxxhdpi=432).items():
    p = f'app/src/main/res/mipmap-{q}'; os.makedirs(p, exist_ok=True)
    for n, x in (('sfondo', bg), ('igor', f), ('mono', mono)): x.resize((px, px), Image.LANCZOS).save(f'{p}/ic_{n}.webp', quality=92)
full = Image.alpha_composite(bg.convert('RGBA'), f); z = N*72//108; o = (N-z)//2
os.makedirs('negozio', exist_ok=True); full.crop((o, o, o+z, o+z)).resize((512, 512), Image.LANCZOS).convert('RGB').save('negozio/icona-512.png')
