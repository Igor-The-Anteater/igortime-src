"""Archipelagia v4: 12 arcipelaghi inventati, stesso rilievo di rel.py"""
import math,random,sys,shapely,shapely.prepared
s=open('rel.py').read(); a=s.index("exec(src)"); b=s.index("f64=lambda")
pre=s[:a]; pre=pre[:pre.index("src=open(")]; exec(pre)
m=open('map.py').read(); exec(m[:m.index("from shapely import affinity")].replace("import math,random,json,openpyxl,crest","import math,random,json,openpyxl")); exec(m[m.index("def path(g)"):m.index("L=f'stroke")])
exec(s[a+9:s.index("LAB={'Tofuland'")].replace("[LineString(r) for r in rd]","RDG[n]").replace("max(math.exp(-(l.distance(Point(x,y))/(17 if g.area>30000 else 12 if g.area>15000 else 8))**2) for l in RD)","max([math.exp(-(l.distance(Point(x,y))/9)**2) for l in RD]+[0])").replace("g.buffer(-8).contains","GB.contains").replace("out=[]; T3=[]","out=[]; T3=[]; GB=shapely.prepared.prep(g.buffer(-5)); BB=g.boundary; shapely.prepare(BB)").replace("g.boundary.distance","BB.distance").replace("rng.uniform(1.25,1.7)","rng.uniform(.95,1.3)").replace("tries<9000","tries<2500"))
random.seed(21)
from shapely.ops import unary_union
def pat(k,n,R):
    if k=='ring': return [(R*math.cos(t+.3)*random.uniform(.88,1.08),R*.78*math.sin(t+.3)*random.uniform(.88,1.08)) for t in [i*2*math.pi/n for i in range(n)]]
    if k=='arc': return [(R*1.15*math.cos(t),R*.95*math.sin(t)+18) for t in [math.pi*1.02+i*math.pi*1.02/(n-1) for i in range(n)]]
    if k=='spiral': return [((28+R*.96*i/(n-1))*math.cos(1.15*i+.6),(24+R*.8*i/(n-1))*math.sin(1.15*i+.6)) for i in range(n)]
    if k=='chain': return [(-R*1.12+2.24*R*i/(n-1),(-1)**i*R*.2+R*.62*math.sin(i*2*math.pi/(n-1))) for i in range(n)]
    if k=='ess': return [(R*.62*math.sin(2*math.pi*i/(n-1)),-R*.98+1.96*R*i/(n-1)) for i in range(n)]
    if k=='twin': return [((-1)**i*R*.66+random.uniform(-26,26),-R*.8+1.6*R*(i//2)/(n//2-.5)+random.uniform(-10,10)) for i in range(n)]
    o=[]
    for _ in range(4000):
        p=(random.uniform(-R,R),random.uniform(-R*.8,R*.8))
        if len(o)<n and all(math.hypot(p[0]-u,p[1]-v)>R*.52 for u,v in o): o.append(p)
    return o
PL={ # centro, disegno, isole, raggio, misura
'Kalimbia':(178,176,'ring',9,112,33),'Pistachia':(520,168,'scatter',9,136,42),'Fireflia':(868,176,'arc',9,118,27),'Shroomland':(1240,186,'scatter',9,146,41),
'Tubaland':(166,494,'ess',9,122,31),'Lemonia':(462,500,'spiral',9,116,36),'Tofuland':(806,484,'chain',10,98,31),'Radishia':(1086,500,'twin',10,104,26),'Gingera':(1356,520,'ring',8,104,31),
'Antaria':(250,812,'scatter',9,146,41),'Riceland':(712,822,'scatter',11,138,30),'Frostland':(966,820,'spiral',9,116,31)}
PL['Frostland']=(1192,832,'spiral',9,120,31)
ell=lambda x,y,a,b,r:AF.rotate(AF.scale(Point(x,y).buffer(1,12),a,b),r)
from shapely import affinity as AF
G={};RDG={};allg=[]
for n,(cx,cy,k,num,R,sz) in PL.items():
    isl=[];RDG[n]=[]
    ps=pat(k,num,R)
    for i,(x,y) in enumerate(ps):
        r=sz*random.choice([.62,.8,1,1.2,1.38]) if k!='scatter' else sz*random.choice([.55,.8,1.05,1.3])
        e=random.uniform(.62,.95); rot=random.uniform(0,180); x+=cx;y+=cy
        for _ in range(14):
            q=ell(x,y,r,r*e,rot); d=min([q.distance(o) for o in allg]+[99])
            if d>13 and q.bounds[0]>18 and q.bounds[1]>20 and q.bounds[2]<1482 and q.bounds[3]<980: break
            r*=.9
        if r<9: continue
        ex=q.exterior; K=max(7,int(ex.length/19)); g=rough([ex.interpolate(j/K,normalized=True).coords[0] for j in range(K)],.2,3)
        isl.append(g); allg.append(g)
        if r>25: t=math.radians(rot); RDG[n].append(LineString([(x-r*.6*math.cos(t),y-r*.6*math.sin(t)),(x+random.uniform(-5,5),y+random.uniform(-5,5)),(x+r*.6*math.cos(t),y+r*.6*math.sin(t))]))
        elif r>17 and random.random()<.5: RDG[n].append(LineString([(x-2,y),(x+2,y)]))
        if random.random()<.55:
            t=random.uniform(0,6.28); w=ell(x+(r+15)*math.cos(t),y+(r+15)*math.sin(t),6,4.5,40)
            if min(w.distance(o) for o in allg)>5 and w.bounds[0]>10 and w.bounds[1]>10 and w.bounds[2]<1490: isl.append(w); allg.append(w)
    G[n]=MultiPolygon(isl)
def H0(g): return unary_union([p.buffer(46) for p in g.geoms]).convex_hull.buffer(-20)
from PIL import ImageFont
def label(n):
    g=G[n]; s=31; w=len(n)*14.5; best=None; c=H0(g).centroid
    near=[o.simplify(2) for o in allg if o.distance(g)<60]; HO=[H0(G[k]) for k in G if k!=n]
    for y in range(int(g.bounds[1])-20,int(g.bounds[3])+48,8):
        for x in range(int(g.bounds[0]),int(g.bounds[2]),10):
            if x-w/2<14 or x+w/2>1486 or y>985 or y<34: continue
            bx=Polygon([(x-w/2-4,y-25),(x+w/2+4,y-25),(x+w/2+4,y+7),(x-w/2-4,y+7)]); ov=sum(bx.intersection(o).area for o in near)
            sc=ov*.5+math.hypot(x-c.x,(y-c.y)*1.2)*.8+(60 if any(bx.intersects(k) for k in HO) else 0)
            if best is None or sc<best[0]: best=(sc,x,y)
    return best[1:]
f64=None
exec(s[b:s.index("def svg():")])
def svg(lab=True):
    allp=' '.join(path(g) for g in G.values())
    o='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1000" font-family="Instrument Serif"><defs><radialGradient id="s" cx=".5" cy=".45" r=".8"><stop offset="0" stop-color="#2c5872"/><stop offset=".55" stop-color="#1f4259"/><stop offset="1" stop-color="#142a3b"/></radialGradient></defs><rect width="1500" height="1000" fill="url(#s)"/>'
    for w,c,a in((74,'#35677f',.28),(48,'#3f7a90',.32),(26,'#5195a5',.42),(11,'#8dc0c0',.55)): o+=f'<path d="{allp}" fill="none" stroke="{c}" stroke-opacity="{a}" stroke-width="{w}" stroke-linejoin="round"/>'
    for n,g in G.items(): o+=f'<path d="{path(H0(g).simplify(3))}" fill="{B[n][0]}" fill-opacity=".05" stroke="#dbe7ea" stroke-opacity=".26" stroke-width="1.500" stroke-dasharray="2 7" stroke-linecap="round"/>'
    for n,g in G.items():
        P=path(g); o+=f'<g id="{n}"><path d="{P}" transform="translate(2.500 5)" fill="#0b1622" opacity=".45"/><path d="{P}" transform="translate(0 2)" fill="#7a6a4c"/>'+land(n,g,9)+'</g>'
    for n in G:
        x,y=label(n); o+=f'<text x="{x}" y="{y}" font-size="33" text-anchor="middle" fill="#fffdf6" stroke="#14202b" stroke-opacity=".8" stroke-width="5.500" stroke-linejoin="round" paint-order="stroke" letter-spacing="1">{n}</text>'
    return o+'</svg>'
if __name__=='__main__':
    t=svg(); open('arc.svg','w').write(t); print(len(t)//1024,'KB',{n:len(g.geoms) for n,g in G.items()})
    open('arc.html','w').write('<meta charset=utf8><style>@font-face{font-family:"Instrument Serif";src:url(data:font/woff2;base64,'+f64('normal')+')}body{margin:0}svg{display:block;width:100vw}</style>'+t)
