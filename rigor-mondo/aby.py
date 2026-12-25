"""Abyssia: gli negativo di arc.py. Le isole restano vuote (bianche); 12 nazioni riempiono i mari, piu' scuri dove sono piu' profondi"""
src=open('arc.py').read(); exec(src[:src.index("def svg(lab=True)")])
ON={'Kalimbia':'Corallia','Pistachia':'Kelpia','Fireflia':'Crabia','Shroomland':'Whalia','Tubaland':'Ventia','Lemonia':'Pearlia','Tofuland':'Lanternia','Radishia':'Tentacula','Gingera':'Medusia','Antaria':'Sharkonia','Riceland':'Anchovia','Frostland':'Seahorsia'}
P_={ # bordo, basso, medio, alto, cima, ornamento, quanti
'Corallia':('#2f7f8a','#3f8f8c','#c06a68','#d98a72','#f0b89a','coral',60),'Kelpia':('#2a6a66','#2f7a5c','#3a7d4c','#5d8f4a','#93a95c','kelp',78),
'Crabia':('#3a6a78','#6d7a78','#8a7468','#a8705c','#c99a80','crab',34),'Whalia':('#1f5570','#2a6580','#3a7890','#5a93a4','#93bcc4','tail',26),
'Ventia':('#27485a','#3a4550','#4a4248','#7a4038','#ff8a3c','vent',20),'Pearlia':('#4a8f9a','#7ab0b0','#a9c4bd','#d3d6cc','#f7f1e6','shell',36),
'Lanternia':('#1d4259','#12293c','#0b1a2a','#071019','#03070c','lamp',46),'Tentacula':('#35586e','#4a5a78','#5f5684','#7d6296','#a98ab8','arch',26),
'Medusia':('#2f6f88','#3a7f98','#5a8fae','#8aa6c6','#c2cfe6','jelly',34),'Sharkonia':('#5a8a8c','#8fa08c','#b3ad8a','#cbbf98','#e2d8b4','fin',22),
'Anchovia':('#2f7080','#3f8088','#5a9490','#7aa89a','#a8c8b4','fish',46),'Seahorsia':('#2f7a72','#3f8f70','#5aa278','#8ab88a','#c6d8a8','grass',70)}
rs=random.Random(3)
def deco(k,x,y,s):
    r=rs.random
    if k=='coral':
        c,d=rs.choice([('#ff8f7a','#d9604f'),('#ffc27a','#d98f3f'),('#f28fb4','#c0587f'),('#f6e3c8','#cbb08c')]); b=''.join(f'<path d="M0 0L{a} {-h}" stroke="{c if a<1 else d}" stroke-width="1.700"/>' for a,h in((-5,5),(-3,9),(0,11),(3,8.5),(5,4.5))); return f'<g stroke-linecap="round">{b}<path d="M-3.600 -6L-6 -8.500M3.200 -7L5.500 -9.500" stroke="{c}" stroke-width="1.300"/></g>'
    if k=='kelp': h=rs.uniform(12,20); w=rs.uniform(2,3.4); return f'<path d="M0 0Q{w} {-h*.3:.1f} 0 {-h*.55:.1f}T0 {-h:.1f}" fill="none" stroke="#7fae4e" stroke-width="1.500"/><path d="M3 0Q{3-w:.1f} {-h*.25:.1f} 3 {-h*.45:.1f}T3 {-h*.8:.1f}" fill="none" stroke="#4f8a44" stroke-width="1.500"/>'
    if k=='grass': return '<path d="M-2 0L-4 -6M0 0V-8M2 0L4 -6.500" stroke="#8fc67a" stroke-width="1" fill="none" stroke-linecap="round"/>'
    if k=='rock': return '<path d="M-5 0L-2 -6L1 0Z" fill="#7f95a0"/><path d="M-2 -6L3 -3.500L5 0H1Z" fill="#4a616e"/>'
    if k=='crab': return '<g stroke="#d9835a" stroke-width="1" fill="none" stroke-linecap="round"><path d="M-3.500 -2L-6.500 -3.500M-3.500 -1L-6.500 0M3.500 -2L6.500 -3.500M3.500 -1L6.500 0M-3 -4L-5.500 -7M3 -4L5.500 -7"/></g><path d="M-4 -2.200C-4 -5.500 4 -5.500 4 -2.200C4 .6 -4 .6 -4 -2.200Z" fill="#e0906a"/><path d="M0 -4.700C3 -4.700 4 -4 4 -2.200C4 0 2 0 0 0Z" fill="#b8623f"/><path d="M-7.200 -7.500L-5.500 -9L-5.300 -7.400L-3.900 -7.800L-5 -5.800ZM7.200 -7.500L5.500 -9L5.300 -7.400L3.900 -7.800L5 -5.800Z" fill="#e8a07a"/>'
    if k=='tail': return '<path d="M-1.300 0C-1 -4 -2 -6 -8 -9C-5 -10.500 -1.500 -9.500 0 -7C1.500 -9.500 5 -10.500 8 -9C2 -6 1 -4 1.300 0Z" fill="#a9cfe6"/><path d="M0 -7C1.500 -9.500 5 -10.500 8 -9C2 -6 1 -4 1.300 0H0Z" fill="#6c9cbd"/><path d="M-5 .8Q0 -1 5 .8" stroke="#d5ebf5" stroke-width=".8" fill="none" opacity=".7"/>'
    if k=='fin': return '<path d="M-5 0C-3.500 -5 -.5 -8.500 4 -9.500C2.500 -6 3 -3 5 0Z" fill="#b9c4cc"/><path d="M1 -8.200L4 -9.500C2.500 -6 3 -3 5 0H1.500Z" fill="#7d8b96"/><path d="M-8 1Q0 -.8 8 1" stroke="#dbe6ea" stroke-width=".7" fill="none" opacity=".6"/>'
    if k=='vent': return '<g fill="#cfd6d8"><circle cx="1" cy="-13" r="2" opacity=".5"/><circle cx="-1" cy="-18" r="3" opacity=".32"/><circle cx="2" cy="-24" r="4" opacity=".18"/></g><path d="M-4 0L-1.500 -10H1.500L4 0Z" fill="#2a2a30"/><path d="M0 -10H1.500L4 0H.8Z" fill="#17171c"/><ellipse cy="-10" rx="1.800" ry=".8" fill="#ff8a3c"/>'
    if k=='shell': return '<path d="M-4 0L-3 -4L0 -5.500L3 -4L4 0Z" fill="#fff4e4"/><path d="M0 -5.500L3 -4L4 0H0Z" fill="#dcc6b4"/><circle cy="-.6" r="1.500" fill="#fff"/>'
    if k=='lamp': c=rs.choice(['#7fe3ef','#b6f59a','#ffe27a']); return f'<circle r="5.500" fill="{c}" opacity=".16"/><circle r="2.800" fill="{c}" opacity=".35"/><circle r="1.200" fill="#fff"/>'
    if k=='arch': return '<path d="M-6 0C-7 -9 -2 -11 1 -9C6 -7 6 -3 5 0H2.500C3 -4 1 -6 -1 -6C-3 -6 -4 -3 -3.200 0Z" fill="#8d79ac"/><path d="M1 -9C6 -7 6 -3 5 0H2.500C3 -3 2 -5 .5 -5.800Z" fill="#5c4d7a"/>'
    if k=='jelly': c=rs.choice(['#cfe8ff','#f3c9ec','#c9d4ff']); return f'<circle cy="-9" r="7" fill="{c}" opacity=".13"/><path d="M-4 -8C-4 -14 4 -14 4 -8Z" fill="{c}" opacity=".85"/><path d="M-2.800 -8Q-3.600 -5 -2.500 -2M0 -8Q-1 -4 0 0M2.800 -8Q3.600 -5 2.500 -2" stroke="{c}" stroke-width=".7" fill="none" opacity=".7"/>'
    if k=='fish': f=rs.choice([1,1,1,-1]); return f'<path transform="scale({f} 1)" d="M-4 -4L2 -6L5 -4L2 -2ZM-4 -4L-7 -6.200V-1.800Z" fill="#dcebee" opacity=".9"/>'

import numpy as np
from scipy.spatial import Delaunay
from scipy.ndimage import distance_transform_edt,gaussian_filter,zoom,label as lab_
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.optimize import linear_sum_assignment
LAND=unary_union([p for g in G.values() for p in g.geoms])
S=4; W_,H_=375,250
gx,gy=np.meshgrid((np.arange(W_)+.5)*S,(np.arange(H_)+.5)*S)
sea=~shapely.contains_xy(LAND,gx,gy)
pad=np.pad(sea,1,constant_values=True); D=distance_transform_edt(pad)[1:-1,1:-1]*S   # profondita' = distanza dalla costa
nr=np.random.default_rng(5)
nz=lambda k:(lambda a:(a-a.mean())/a.std())(gaussian_filter(nr.normal(size=(H_,W_)),k))
DP=np.clip(D/95,0,1.25)+.05*nz(9)*(D>14)
# 12 bacini: centri nelle zone profonde, confini nei bassi fondali
w=np.where(sea,np.clip(D-10,0,95)**1.5,0).ravel(); XY=np.c_[gx.ravel(),gy.ravel()]
best=None
for tr in range(14):
    C=XY[nr.choice(len(XY),12,p=w/w.sum())]
    for _ in range(40):
        a=((XY[:,None]-C[None])**2).sum(2).argmin(1); C=np.array([np.average(XY[a==i],axis=0,weights=w[a==i]+1e-9) for i in range(12)])
    A=np.bincount(a,w,12); q=A.min()/A.max()
    if best is None or q>best[0]: best=(q,C,a)
C=best[1]
idx=np.arange(W_*H_).reshape(H_,W_); ed=[]
cst=np.where(sea,1+7*np.exp(-D/16)+.5*np.abs(nz(5)),1e4)
for dy,dx,l in((0,1,1),(1,0,1),(1,1,1.414),(1,-1,1.414)):
    a=idx[:H_-dy,max(0,-dx):W_-max(0,dx)]; b=idx[dy:,max(0,dx):W_+min(0,dx)]; ed.append((a.ravel(),b.ravel(),(cst.ravel()[a]+cst.ravel()[b]).ravel()*l/2))
I,J,V=[np.concatenate(z) for z in zip(*ed)]; M=coo_matrix((V,(I,J)),shape=(W_*H_,)*2).tocsr()
src=[]
for i in range(12): m=np.where((best[2]==i)&sea.ravel())[0]; src.append(m[(D.ravel()[m]-np.hypot(*(XY[m]-C[i]).T)*.35).argmax()])
DD=dijkstra(M,directed=False,indices=src); own=DD.argmin(0).reshape(H_,W_)
cen=np.array([np.average(XY[(own==i).ravel()&(w>0)],axis=0,weights=w[(own==i).ravel()&(w>0)]) for i in range(12)])
# nazione -> bacino: Lanternia nel punto piu' profondo, le altre vicino a dove stavano
KN=list(ON.values()); old=np.array([G[k].centroid.coords[0] for k in ON]); cost=np.hypot(*(old[:,None]-cen[None]).transpose(2,0,1))
mx=np.array([np.sort(D[own==i])[-250:].mean() for i in range(12)]); cost[KN.index('Lanternia')]=(mx.max()-mx)*60
r_,c_=linear_sum_assignment(cost); NB={KN[a]:b for a,b in zip(r_,c_)}
from shapely.geometry import box
ZO={}
for n,i in NB.items():
    m=(own==i)&(D>17); L,k=lab_(m); z=np.bincount(L.ravel())[1:]; m=np.isin(L,[j+1 for j in range(k) if z[j]>70])
    g=unary_union([box(x*S,y*S,x*S+S+.1,y*S+S+.1) for y,x in zip(*np.where(m))]); ZO[n]=g.buffer(9).buffer(-15).buffer(4.5).intersection(box(-2,-2,1502,1002)).simplify(1.2)
polys=lambda g:[p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon']
pth=lambda g:' '.join('M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in r.coords)+'Z' for p in polys(g) for r in [p.exterior,*p.interiors])
def smp(F,x,y): return F[min(H_-1,max(0,int(y/S))),min(W_-1,max(0,int(x/S)))]
TI={'Corallia':'#c8465a','Kelpia':'#3f9a3c','Crabia':'#c8683a','Whalia':'#3a78c8','Ventia':'#b03a22','Pearlia':'#b9a7a0','Lanternia':'#0a1c3a','Tentacula':'#7a3fb0','Medusia':'#b04a9a','Sharkonia':'#7f8a96','Anchovia':'#2a9a9a','Seahorsia':'#a8a02e'}
QN={'coral':120,'kelp':120,'crab':46,'tail':34,'fin':56,'vent':50,'shell':95,'lamp':130,'arch':70,'jelly':70,'fish':110,'grass':130}
def lerp(R,e):
    c=hx(R[0][1])
    for (a0,c0),(a1,c1) in zip(R,R[1:]):
        if e>=a0: k=min(1,(e-a0)/(a1-a0)); c=hx(c0)*(1-k)+hx(c1)*k
    return c
RAMP=[(0,'#86b9ba'),(.13,'#5c979f'),(.27,'#336f84'),(.46,'#1a4a64'),(.72,'#0b2539'),(1.0,'#040d17')]
def lbl(n,used):
    g=ZO[n]; best=None; w=len(n)*14.5; a,b,c,d=g.bounds; ct=cen[NB[n]]; mg=26
    for y in np.arange(b+20,d,8):
        for x in np.arange(a,c,10):
            if x-w/2<mg or x+w/2>1500-mg or y>1000-mg or y<54: continue
            bx=box(x-w/2-4,y-25,x+w/2+4,y+7)
            if any(bx.intersects(u) for u in used): continue
            sc=LANDP.intersection(bx).area*3+(bx.area-g.intersection(bx).area)*.35-smp(D,x,y-9)*9+math.hypot(x-ct[0],y-ct[1])*.6
            if best is None or sc<best[0]: best=(sc,x,y,bx)
    used.append(best[3]); return best[1:3]
LANDP=LAND
def svg():
    o='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1000" font-family="Instrument Serif"><defs><filter id="bl" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="9"/></filter></defs><rect width="1500" height="1000" fill="#174a68"/><g id="sea">'
    st=17; P=np.array([(x+rng.uniform(-.36,.36)*st,y+rng.uniform(-.36,.36)*st) for y in np.arange(-17,1030,st*.87) for x in np.arange(-17,1530,st)])
    R1=zoom(nz(3.2),1); R2=nz(8); h=np.array([-smp(DP,x,y)*.62+min(1,smp(D,x,y)/40)*(.10*smp(R1,x,y)+.13*smp(R2,x,y)) for x,y in P])
    for g in ZO.values(): shapely.prepare(g)
    names=list(ZO)
    for t in Delaunay(P).simplices:
        q=P[t]; mx_,my_=q.mean(0)
        if LAND.contains(Polygon(q).buffer(2)): continue
        z=h[t]*70; v1=np.array([*(q[1]-q[0]),z[1]-z[0]]); v2=np.array([*(q[2]-q[0]),z[2]-z[0]]); u=np.cross(v1,v2); u=u/np.linalg.norm(u); u=u if u[2]>0 else -u; l=max(0,np.dot(u,np.array([-.5,-.55,.67])/.998))
        e=np.mean([smp(DP,*p) for p in q]); c=lerp(RAMP,e); pt=Point(mx_,my_)
        for n in names:
            if ZO[n].contains(pt): k=.52 if n!='Lanternia' else .6; k*=min(1,max(0,(e-.1)/.16)); c=c*(1-k)+hx(TI[n])*k*(1.0-.78*min(1,e)); break
        c=np.clip(c*(.50+.72*l),0,255); f='#%02x%02x%02x'%tuple(int(v) for v in c); o+=f'<path d="M{q[0][0]:.0f} {q[0][1]:.0f}L{q[1][0]:.0f} {q[1][1]:.0f}L{q[2][0]:.0f} {q[2][1]:.0f}Z" fill="{f}" stroke="{f}" stroke-width=".8"/>'
    lp=pth(LAND); o+=f'</g><g id="land"><path d="{lp}" fill="none" stroke="#b9d6d2" stroke-opacity=".22" stroke-width="6" stroke-linejoin="round"/><path d="{lp}" fill="#e6e9e4" stroke="#f6f7f3" stroke-width="1.200" fill-rule="evenodd"/></g>'
    used=[]; LB={n:lbl(n,used) for n in sorted(ZO,key=lambda n:ZO[n].area)}
    for n,g in ZO.items():
        o+=f'<g id="{n}"><path d="{pth(g)}" fill="{TI[n]}" fill-opacity=".04" stroke="#dff2f4" stroke-opacity=".38" stroke-width="1.400" stroke-dasharray="1.500 6" stroke-linecap="round"/>'
        k=P_[n][5]; q=g.buffer(-7); shapely.prepare(q); a0,b0,c0,d0=q.bounds; L=[]; tr=0; bx=[u.buffer(3) for u in used]; lim=np.percentile(D[own==NB[n]],99)
        while len(L)<QN[k] and tr<26000:
            tr+=1; x,y=rs.uniform(a0,c0),rs.uniform(b0,d0)
            if rs.random()>(max(0,smp(D,x,y)-16)/(lim-16)*1.15+.03)**1.25: continue   # piu' fitti dove e' piu' profondo
            pt=Point(x,y)
            if q.contains(pt) and all(math.hypot(x-u,(y-v)*1.25)>13 for u,v in L) and not any(b.contains(Point(x,y-5)) for b in bx): L.append((x,y))
        for x,y in sorted(L,key=lambda t:t[1]): o+=f'<g transform="translate({x:.1f} {y+4:.1f}) scale({rs.uniform(1.05,1.75):.2f})">{deco(k,x,y,1)}</g>'
        o+='</g>'
    for _ in range(150):
        x,y=rs.uniform(0,1500),rs.uniform(0,1000)
        if smp(D,x,y)>12: o+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rs.uniform(.6,1.6):.1f}" fill="#dff4f6" opacity="{rs.uniform(.1,.35):.2f}"/>'
    for n,(x,y) in LB.items(): o+=f'<text x="{x:.0f}" y="{y:.0f}" font-size="33" text-anchor="middle" fill="#f2fbfa" stroke="#04101a" stroke-opacity=".85" stroke-width="5.500" stroke-linejoin="round" paint-order="stroke" letter-spacing="1">{n}</text>'
    return o+'</svg>'
if __name__=='__main__':
    print({n:(round(ZO[n].area),round(mx[NB[n]])) for n in ZO})
    t=svg(); open('aby.svg','w').write(t); print(len(t)//1024,'KB'); FN='<meta charset=utf8><style>@font-face{font-family:"Instrument Serif";src:url(data:font/woff2;base64,'+f64('normal')+')}body{margin:0;background:#000}svg{display:block;width:100vw}</style>'
    open('aby.html','w').write(FN+t)
