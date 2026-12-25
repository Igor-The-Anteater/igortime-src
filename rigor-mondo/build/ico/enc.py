from PIL import Image;import os,glob
os.makedirs('/home/claude/igortime-src/rigor-prova-t3x9/mondo/menu',exist_ok=True);O='/home/claude/igortime-src/rigor-prova-t3x9/mondo/menu/'
for k in('shoe','hat','cup','bell','gloves'):
    F=[Image.open(f).convert('RGB') for f in sorted(glob.glob(f'/home/claude/v79/ico/{k}/*.png'))]
    if not F:continue
    L=F+F[-2:0:-1];F[len(F)//2].save(O+k+'_f.webp',quality=84,method=6)
    # sfondo fermo: dove il fotogramma non cambia si riusa il primo, cosi' il file resta piccolo e lo sfondo non sfarfalla
    import numpy as np
    b=np.median(np.stack([np.asarray(f) for f in F]),0).astype(np.float32);R=[]
    from PIL import ImageFilter
    for f in F:
        a=np.asarray(f).astype(np.float32);d=np.abs(a-b).max(2);m=Image.fromarray(((d>11)*255).astype('uint8')).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(2.5));m=np.asarray(m).astype(np.float32)[...,None]/255
        R.append(Image.fromarray((a*m+b*(1-m)).round().astype('uint8')))
    L=R+R[-2:0:-1];L[0].save(O+k+'.webp',save_all=True,append_images=L[1:],duration=95,loop=0,quality=68,method=5,minimize_size=False,allow_mixed=False)
    print(k,len(L),os.path.getsize(O+k+'.webp')//1024,'KB')
