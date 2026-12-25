"""Mappa in rilievo, stile igortime.com: faccette, coni, Instrument Serif"""
import math,random,re,base64,sys
import numpy as np
from scipy.spatial import Delaunay
from shapely.geometry import Point,Polygon,LineString
import shapely
src=open('map.py').read(); src=src[:src.index("LAB={")]          # stesse isole e posizioni
i=src.index("'Lemonia':[Polygon("); j=src.index('\n',i)
src=src[:i]+"'Lemonia':[Polygon([(372,650),(398,606),(446,590),(480,612),(536,612),(576,640),(588,690),(560,724),(568,764),(528,790),(512,836),(476,850),(486,886),(458,922),(418,926),(404,886),(384,852),(392,800),(362,768),(368,716),(350,690)]),ell(596,800,15,14),ell(338,606,14,16),ell(524,914,18,12)],"+src[j:]
exec(src)
rng=np.random.default_rng(5)
B={ # colori: basso, medio, alto, cima ; catene montuose ; alberi
'Shroomland':('#6d9a58','#4f7f4a','#6f7a63','#e9efe8',[[(140,190),(170,250),(214,320),(250,380)]],'pine',90),
'Frostland':('#dfe8ec','#cfdde6','#b9ccd8','#ffffff',[[(530,110),(570,80),(600,100)]],'pine',5),
'Tubaland':('#86a964','#6a9156','#8b8a78','#eef0ea',[[(690,280),(740,262),(790,272)]],'pine',26),
'Pistachia':('#a9ac74','#8a9a62','#93897a','#f1f1ec',[[(960,300),(1040,250),(1130,238),(1200,190),(1260,150)],[(1010,170),(1030,250)]],'pine',70),
'Antaria':('#cdb377','#b99a5c','#a07c50','#c9b08a',[[(610,430),(660,400),(720,405)],[(820,480),(840,430)]],'acacia',58),
'Kalimbia':('#b98a56','#a06f45','#8a5f45','#b99c84',[[(850,640),(840,720),(810,800)]],'acacia',38),
'Gingera':('#c2a765','#a48f55','#97805f','#eceae0',[[(970,410),(1030,402),(1096,415)],[(1000,470),(1016,560)]],'palm',26),
'Radishia':('#9aa565','#a98566','#a2735f','#d9c4b0',[[(315,460),(350,505),(410,545)]],'palm',12),
'Lemonia':('#5f9150','#4b7d48','#a39257','#efeee6',[[(385,650),(392,720),(412,790),(424,850),(436,905)]],'palm',72),
'Riceland':('#66a05c','#4b864f','#7c8f63','#c9cfb4',[[(1178,440),(1186,500)],[(1240,592),(1280,586)]],'palm',30),
'Tofuland':('#7fa565','#61894f','#7f8779','#f7f7f4',[[(1412,235),(1430,340)],[(1388,420),(1346,490)]],'pine',24),
'Fireflia':('#a98a5f','#6f8a58','#8d6b52','#c4a78a',[[(1320,740),(1390,760)]],'palm',22)}
hx=lambda c:np.array([int(c[k:k+2],16) for k in(1,3,5)],float)
grid=rng.normal(size=(60,80)); 
def noise(x,y,s):
    x,y=x/s%70,y/s%50; a,b=int(x),int(y); u,v=x-a,y-b; u,v=u*u*(3-2*u),v*v*(3-2*v); g=lambda i,j:grid[j%60,i%80]
    return (g(a,b)*(1-u)+g(a+1,b)*u)*(1-v)+(g(a,b+1)*(1-u)+g(a+1,b+1)*u)*v
def land(n,g,st):
    lo,mi,hi,pk,rd,tr,nt=B[n]; lo,mi,hi,pk=map(hx,(lo,mi,hi,pk)); sand=hx('#d9c89c') if n!='Frostland' else hx('#c3d3dc'); RD=[LineString(r) for r in rd]
    out=[]; T3=[]
    def H(x,y):
        d=g.boundary.distance(Point(x,y)); r=max(math.exp(-(l.distance(Point(x,y))/(17 if g.area>30000 else 12 if g.area>15000 else 8))**2) for l in RD)
        return max(0,min(1,d/26))*(.16+.09*noise(x,y,34)+.05*noise(x,y,13)+r*(.52+.34*noise(x,y,19)+.2*noise(x+90,y,46)))
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        s=st if p.area>5000 else st*.72; e=p.exterior; k=max(9,int(e.length/(s*.8))); P=[e.interpolate(i/k,normalized=True).coords[0] for i in range(k)]; nb=len(P)
        a,b,c,d=p.bounds; q=p.buffer(-s*.55)
        for yy in np.arange(b,d,s*.87):
            for xx in np.arange(a+(s/2 if int((yy-b)/(s*.87))%2 else 0),c,s):
                u=(xx+rng.uniform(-.3,.3)*s,yy+rng.uniform(-.3,.3)*s)
                if not q.is_empty and q.contains(Point(u)): P.append(u)
        P=np.array(P); h=np.array([0. if i<nb else H(*P[i]) for i in range(len(P))])
        for t in Delaunay(P).simplices:
            m=P[t].mean(0)
            if not p.contains(Point(m)): continue
            z=h[t]*34; v1=np.array([*(P[t[1]]-P[t[0]]),z[1]-z[0]]); v2=np.array([*(P[t[2]]-P[t[0]]),z[2]-z[0]]); w=np.cross(v1,v2); w=w/np.linalg.norm(w); w=w if w[2]>0 else -w
            L=.30+.70*max(0,np.dot(w,np.array([-.5,-.55,.67])/np.linalg.norm([.5,.55,.67]))); e=h[t].mean(); bd=p.exterior.distance(Point(m))
            mix=lambda a,b,k:a*(1-k)+b*k; S=lambda a,b:max(0,min(1,(e-a)/(b-a)))
            col=mix(lo,mi,S(.10,.26)); col=mix(col,hi,S(.32,.5)); col=mix(col,pk,S(.6,.74))
            if bd<s*.42: col=sand
            col=np.clip(col*(.36+.86*L)+rng.uniform(-3.5,3.5),0,255); T3.append((P[t],h[t],col))
    for P,h,c in T3:
        q=P.copy(); q[:,1]-=h*20
        o='#%02x%02x%02x'%tuple(int(v) for v in c); out.append((P[:,1].mean(),f'<path d="M{q[0][0]:.1f} {q[0][1]:.1f}L{q[1][0]:.1f} {q[1][1]:.1f}L{q[2][0]:.1f} {q[2][1]:.1f}Z" fill="{o}" stroke="{o}" stroke-width=".7"/>'))
    tr_=[]; tries=0
    while len(tr_)<nt and tries<9000:
        tries+=1; a,b,c,d=g.bounds; x,y=rng.uniform(a,c),rng.uniform(b,d)
        if g.buffer(-8).contains(Point(x,y)) and H(x,y)<.36 and noise(x+300,y,40)>-.25 and all(math.hypot(x-u,(y-v)*1.4)>8 for u,v in tr_): tr_.append((x,y))
    for x,y in tr_:
        yy=y-H(x,y)*20; s=rng.uniform(1.25,1.7)
        k={'pine':f'<path d="M0 -10L4 0L0 1.300Z" fill="#2f5238"/><path d="M0 -10L-4 0L0 1.300Z" fill="#55804f"/>','palm':'<path d="M-.4 0V-5H.4V0Z" fill="#6b4a2e"/><path d="M0 -9L4 -4.500L0 -3.500Z" fill="#3a6b3f"/><path d="M0 -9L-4 -4.500L0 -3.500Z" fill="#5d9450"/>','acacia':'<path d="M-.4 0V-5H.4V0Z" fill="#6b4a2e"/><path d="M-5 -4.500L-2 -7.500H2.500L5 -4.500Z" fill="#7d9150"/><path d="M.5 -7.500H2.500L5 -4.500H.5Z" fill="#5f7440"/>'}[tr]
        if n=='Frostland': k=k.replace('#55804f','#7f9c95').replace('#2f5238','#5d7f7c')
        out.append((y+1,f'<g transform="translate({x:.1f} {yy:.1f}) scale({s:.2f})"><ellipse cx="2" cy=".6" rx="4" ry="1.300" fill="#0b1622" opacity=".25"/>{k}</g>'))
    return ''.join(z for _,z in sorted(out,key=lambda a:a[0]))
LAB={'Tofuland':(1424,206,'middle'),'Radishia':(392,470,'start'),'Riceland':(1240,676,'middle'),'Frostland':(638,98,'start'),'Tubaland':(596,300,'end'),'Fireflia':(1348,770,'middle'),'Lemonia':(482,712,'middle'),'Pistachia':(1088,306,'middle'),'Shroomland':(270,238,'middle'),'Antaria':(728,480,'middle'),'Kalimbia':(792,712,'middle'),'Gingera':(1042,482,'middle')}
f64=lambda s:base64.b64encode(open(f'fn/node_modules/@fontsource/instrument-serif/files/instrument-serif-latin-400-{s}.woff2','rb').read()).decode()
def svg():
    allp=' '.join(path(g) for g in G.values())
    o='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1000" font-family="Instrument Serif"><defs><radialGradient id="s" cx=".5" cy=".45" r=".8"><stop offset="0" stop-color="#2c5872"/><stop offset=".55" stop-color="#1f4259"/><stop offset="1" stop-color="#142a3b"/></radialGradient></defs><rect width="1500" height="1000" fill="url(#s)"/>'
    for k in range(1,12): o+=f'<path d="M{k*125} 0Q{750+(k*125-750)*1.09:.0f} 500 {k*125} 1000" fill="none" stroke="#dbe7ea" stroke-opacity=".07" stroke-width="1"/>'
    for k in range(1,8): o+=f'<path d="M0 {k*125}H1500" stroke="#dbe7ea" stroke-opacity="{.16 if k==4 else .07}" stroke-width="1"/>'
    for w,c,a in((92,'#35677f',.28),(60,'#3f7a90',.32),(32,'#5195a5',.42),(13,'#8dc0c0',.55)): o+=f'<path d="{allp}" fill="none" stroke="{c}" stroke-opacity="{a}" stroke-width="{w}" stroke-linejoin="round"/>'
    for n,g in G.items():
        P=path(g); o+=f'<g id="{n}"><path d="{P}" transform="translate(3 6)" fill="#0b1622" opacity=".45"/><path d="{P}" transform="translate(0 2.500)" fill="#7a6a4c"/>'+land(n,g,11)+'</g>'
    for n,(x,y,a) in LAB.items():
        s=37 if G[n].area>30000 else 30; o+=f'<text x="{x}" y="{y}" font-size="{s}" text-anchor="{a}" fill="#fffdf6" stroke="#14202b" stroke-opacity=".78" stroke-width="5.500" stroke-linejoin="round" paint-order="stroke" letter-spacing="1.200">{n}</text>'
    for x,y,t,r in((180,760,'Tofu Ocean',-8),(1030,820,'Sea of Crumbs',5),(240,60,'',0),(520,430,'',0)): o+=f'<text transform="translate({x} {y}) rotate({r})" font-style="italic" font-size="25" fill="#a9c9d1" fill-opacity=".75" text-anchor="middle" letter-spacing="3">{t}</text>'
    return o+'</svg>'
if __name__=='__main__':
    s=svg(); open('rel.svg','w').write(s); print(len(s)//1024,'KB')
    open('rel.html','w').write('<meta charset=utf8><style>@font-face{font-family:"Instrument Serif";src:url(data:font/woff2;base64,'+f64('normal')+')}@font-face{font-family:"Instrument Serif";font-style:italic;src:url(data:font/woff2;base64,'+f64('italic')+')}body{margin:0}svg{display:block;width:100vw}</style>'+s)
