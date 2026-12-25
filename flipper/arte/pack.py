from PIL import Image;import os
o='/home/claude/igortime-src/flipper/img/'
for t in('home','carib','lake','shroom'):
    p=f'/home/claude/art/full_{t}.png'
    if not os.path.exists(p):p=f'/home/claude/art/{t}.png'
    Image.open(p).convert('RGB').save(o+t+'.jpg',quality=80,optimize=True,progressive=True)
for n in('headL','headLc','headR','headRc','tongue','kick','snare','cymbal','screw','post','hole','ant','plug','drop','target'):
    Image.open(f'/home/claude/art/o_{n}.png').save(o+n+'.webp',quality=88,method=6)
