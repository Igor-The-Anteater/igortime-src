"""Hyperurania: ogni galassia una nazione, ogni corpo celeste una squadra (stile fabiomachiavelli.com)"""
import math,random,base64,openpyxl
R=random.Random(12); r=R.random; U=R.uniform
T=[t for t in list(openpyxl.load_workbook('squadre_e_nazioni.xlsx')['Teams'].values)[1:] if t[2]=='Hyperurania']
by={}
for t in T: by.setdefault(t[1],[]).append(t[3])
N={ # x,y,raggio,colore,secondo colore,forma,inclinazione,rotazione
'Ideonia':(170,150,112,'#e9e2c8','#8fd3e0','solid',.8,0),'Auroria':(470,132,122,'#8df0c0','#a58bff','curtain',.55,-6),'Pulsaria':(792,176,104,'#7fe3ef','#ffffff','beam',.9,35),'Nebulia':(1190,170,158,'#f09ac8','#8fa8ff','cloud',.7,0),
'Photonia':(128,470,108,'#ffe08a','#ff8f5a','fan',.9,-14),'Quarkia':(415,440,112,'#9a8cff','#5fe0d0','atom',.8,0),'Eclipsia':(735,482,102,'#ffc06a','#fff3d0','eclipse',1,0),'Gravitonia':(1052,478,122,'#9fc4ff','#dfe9ff','ripple',.62,-10),'Ringia':(1366,488,108,'#e8b98a','#b6d6e0','ring',.36,-18),
'Stellaria':(270,790,166,'#cfe0ff','#ffd9a0','const',.72,0),'Cometia':(706,810,140,'#a8f0ff','#ffffff','comet',.55,-20),'Singularia':(1140,806,146,'#ff9a5a','#ffd9a0','spiral',.6,18)}
dots=lambda L,c,o=1:''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s:.1f}" fill="{c}" opacity="{min(1,a*o):.2f}"/>' for x,y,s,a in L)
def rot(x,y,t): t=math.radians(t); return x*math.cos(t)-y*math.sin(t),x*math.sin(t)+y*math.cos(t)
def dust(k,cx,cy,Rr,ti,ro):
    o=[];n=int(Rr*10)
    for i in range(n):
        g=abs(R.gauss(0,.42))
        if k in('spiral','comet','atom','eclipse','ripple') :
            arms={'spiral':3,'comet':1,'atom':2,'eclipse':2,'ripple':4}[k]; q=r()**.62; a=(i%arms)*2*math.pi/arms+q*(5.2 if k!='ripple' else 7)+R.gauss(0,.17+.1*(1-q)); x,y=Rr*1.12*q*math.cos(a),Rr*1.12*q*math.sin(a)
            if k=='comet': x=x*.35+Rr*(1.15-2.3*r()**.7)*.95; y*=.4*(1.2-x/Rr)*.8
        elif k=='cloud': m=R.choice([(-.45,-.1,.5),(.35,.15,.5),(0,-.3,.4),(.6,-.3,.3),(-.1,.35,.4)]); x,y=Rr*(m[0]+R.gauss(0,m[2]*.5)),Rr*(m[1]+R.gauss(0,m[2]*.55))
        elif k=='curtain': x=U(-1.1,1.1)*Rr; y=math.sin(x/Rr*4.2)*Rr*.24+R.choice([-.38,0,.38])*Rr-abs(R.gauss(0,.24))*Rr
        elif k=='fan': a=U(-.62,.62); q=r()**.6; x,y=Rr*(2*q-1)*1.0,Rr*q*1.5*math.sin(a)
        elif k=='beam': s_=R.choice([-1,1]); q=r()**.7; x,y=s_*q*Rr*1.15,R.gauss(0,.05+.18*q)*Rr
        elif k=='ring': a=U(0,6.28); q=R.choice([1.05,.86,1.18])+R.gauss(0,.025); x,y=Rr*q*math.cos(a),Rr*q*math.sin(a)
        else: a=U(0,6.28); q=r()**.5*1.05; x,y=Rr*q*math.cos(a),Rr*q*math.sin(a)
        x,y=rot(x,y*ti,ro); o.append((cx+x,cy+y,U(.5,1.5),U(.22,.85)))
    for _ in range(int(Rr*2.6)):
        x,y=rot(R.gauss(0,Rr*.2),R.gauss(0,Rr*.2)*ti,ro); o.append((cx+x,cy+y,U(.5,1.4),U(.3,.9)))
    return o
def wire(x,y,q,c,k=0): # sfera a reticolo
    t=U(-30,30); o=f'<g transform="translate({x:.1f} {y:.1f}) rotate({t:.0f})" fill="none" stroke="{c}" stroke-width=".8"><circle r="{q}" fill="#05060b" stroke-opacity=".95"/>'
    for f in(.33,.72): o+=f'<ellipse rx="{q*f:.1f}" ry="{q}" stroke-opacity=".6"/>'
    for f in(-.55,0,.55): w=q*math.sqrt(1-f*f); o+=f'<ellipse cy="{f*q:.1f}" rx="{w:.1f}" ry="{w*.2:.1f}" stroke-opacity=".6"/>'
    return o+'</g>'
mix=lambda a,b,t:'#%02x%02x%02x'%tuple(round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t) for i in(1,3,5))
gid=[0]
def poly(x,y,q,c): # pianeta low-poly
    from scipy.spatial import Delaunay; import numpy as np
    P=[(math.cos(a)*q,math.sin(a)*q) for a in [i*2*math.pi/12 for i in range(12)]]+[(q*.62*math.cos(a+r()*.5),q*.62*math.sin(a+r()*.5)) for a in [i*2*math.pi/7 for i in range(7)]]+[(U(-.2,.2)*q,U(-.2,.2)*q)]; P=np.array(P); o=f'<g transform="translate({x:.1f} {y:.1f})">'
    for t in Delaunay(P).simplices:
        m=P[t].mean(0)/q; l=max(0,min(1,.5-.42*m[0]-.46*m[1]+U(-.1,.1))); b=mix('#0a0e18',mix(c,'#ffffff',max(0,l-.72)*.9),.22+.78*l); p=P[t]; o+=f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f}L{p[1][0]:.1f} {p[1][1]:.1f}L{p[2][0]:.1f} {p[2][1]:.1f}Z" fill="{b}" stroke="{b}" stroke-width=".5"/>'
    return o+'</g>'
def star(x,y,q,c): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{q*2.4:.1f}" fill="url(#g{c[1:]})" opacity=".75"/><path transform="translate({x:.1f} {y:.1f})" d="M0 {-q*1.7:.1f}L{q*.2:.1f} {-q*.2:.1f}L{q*1.7:.1f} 0L{q*.2:.1f} {q*.2:.1f}L0 {q*1.7:.1f}L{-q*.2:.1f} {q*.2:.1f}L{-q*1.7:.1f} 0L{-q*.2:.1f} {-q*.2:.1f}Z" fill="#fff" opacity=".9"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{q*.5:.1f}" fill="#fff"/>'
def cloudb(x,y,q,c): return dots([(x+q*1.15*math.sqrt(r())*math.cos(a),y+q*1.15*math.sqrt(r())*math.sin(a),U(.6,1.5),U(.5,1)) for a in [U(0,6.28) for _ in range(46)]],c)
def ringed(x,y,q,c,d): t=U(-30,30); return f'<g transform="translate({x:.1f} {y:.1f}) rotate({t:.0f})"><path d="M{-q*1.9:.1f} 0A{q*1.9:.1f} {q*.55:.1f} 0 0 1 {q*1.9:.1f} 0" fill="none" stroke="{d}" stroke-width="1.800" opacity=".8"/></g>'+poly(x,y,q,c)+f'<g transform="translate({x:.1f} {y:.1f}) rotate({t:.0f})" fill="none" stroke="{d}"><path d="M{-q*1.9:.1f} 0A{q*1.9:.1f} {q*.55:.1f} 0 0 0 {q*1.9:.1f} 0" stroke-width="1.800"/><path d="M{-q*1.55:.1f} 0A{q*1.55:.1f} {q*.42:.1f} 0 0 0 {q*1.55:.1f} 0" stroke-width=".8" opacity=".7"/></g>'
def comet(x,y,q,c): a=U(150,215); L=[]; 
def comet(x,y,q,c):
    a=math.radians(U(-35,15)); L=[(x+math.cos(a)*d*q*4.4+R.gauss(0,.1+d*.55)*q,y+math.sin(a)*d*q*4.4+R.gauss(0,.1+d*.55)*q,U(.5,1.3)*(1.3-d),.95*(1-d)) for d in [r()**1.3 for _ in range(60)]]; return dots(L,c)+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{q*.62:.1f}" fill="#fff"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{q*1.7:.1f}" fill="url(#g{c[1:]})" opacity=".8"/>'
def solid(x,y,q,c):
    k=R.choice([3,4,6]); P=[(q*1.1*math.cos(-math.pi/2+i*2*math.pi/k),q*1.1*math.sin(-math.pi/2+i*2*math.pi/k)) for i in range(k)]; m=(q*.15,q*.05); p=' '.join(f'{a:.1f},{b:.1f}' for a,b in P); return f'<g transform="translate({x:.1f} {y:.1f}) rotate({U(-20,20):.0f})" fill="none" stroke="{c}" stroke-width=".9"><polygon points="{p}" fill="#05060b"/>'+''.join(f'<path d="M{a:.1f} {b:.1f}L{m[0]:.1f} {m[1]:.1f}"/>' for a,b in P)+'</g>'
import numpy as np
from scipy.spatial import Voronoi
from scipy.optimize import linear_sum_assignment
from shapely.geometry import Polygon,box,LineString,Point
from shapely.ops import unary_union,linemerge
NR=np.random.default_rng(4)
# 144 corpi sparsi su tutto il cielo, a densita' irregolare, poi divisi in 12 nazioni che si toccano
BND=lambda x:470+(.5-x/1500)*330+70*math.sin(x/260)          # via lattea in diagonale
def field():
    P=[];tr=0
    while len(P)<144:
        tr+=1; x,y=U(34,1466),U(40,962); d=64+34*math.sin(x/150+1.3)*math.cos(y/120)-tr*.0011
        if all(math.hypot(x-u,y-v)>d for u,v in P): P.append((x,y))
    return np.array(P)
PT=field(); NM=list(N); CE=np.array([N[n][:2] for n in NM],float)
for _ in range(14):
    d=((PT[:,None]-CE[None])**2).sum(2)**.92; a=linear_sum_assignment(np.repeat(d,12,1))[1]//12; CE=np.array([PT[a==i].mean(0) for i in range(12)])*.8+CE*.2
CP={n:[tuple(p) for p in PT[a==i]] for i,n in enumerate(NM)}
def regions():
    far=[(-900,-900),(2400,-900),(-900,1900),(2400,1900),(750,-1500),(750,2500),(-1500,500),(3000,500)]; V=Voronoi(np.vstack([PT,far])); fr=box(0,0,1500,1000)
    return {n:unary_union([Polygon(V.vertices[V.regions[V.point_region[j]]]).intersection(fr).buffer(.3) for j in range(144) if a[j]==i]) for i,n in enumerate(NM)}
RG=regions()
def svg():
    cs={v for q in N.values() for v in q[3:5]}; o='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1000" font-family="Instrument Serif"><defs>'+''.join(f'<radialGradient id="g{c[1:]}"><stop offset="0" stop-color="{c}" stop-opacity=".9"/><stop offset=".35" stop-color="{c}" stop-opacity=".28"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>' for c in cs)+'<filter id="b" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="38"/></filter><radialGradient id="bg" cx=".5" cy=".45" r=".8"><stop offset="0" stop-color="#080b15"/><stop offset="1" stop-color="#04060d"/></radialGradient></defs><rect width="1500" height="1000" fill="url(#bg)"/>'
    # colore di ogni nazione, sfumato in quello delle vicine
    for n in NM: o+=f'<path d="M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in (max(getattr(RG[n],"geoms",[RG[n]]),key=lambda g:g.area)).exterior.coords)+f'Z" fill="{N[n][3]}" opacity=".075" filter="url(#b)"/>'
    mw=' '.join(('M' if i==0 else 'L')+f'{x} {BND(x):.0f}' for i,x in enumerate(range(-60,1580,30)))
    for w,c,al in((230,'#5f78c8',.10),(110,'#a893c8',.09),(40,'#e8c9a8',.09)): o+=f'<path d="{mw}" fill="none" stroke="{c}" stroke-width="{w}" opacity="{al}" filter="url(#b)"/>'
    # stelle di fondo: ovunque, piu' fitte lungo la via lattea
    L=[(U(0,1500),U(0,1000),U(.35,1.0),U(.15,.7)) for _ in range(5200)]
    for _ in range(9000): x=U(0,1500); g=R.gauss(0,1); L.append((x,BND(x)+g*(62+22*math.sin(x/90)),U(.3,.95),U(.15,.7)))
    for i,c in enumerate(('#dfe6ee','#ffe9cf','#cfdcff')): o+=dots(L[i::3],c)
    o+=dots([(U(0,1500),U(0,1000),U(1.1,2.2),U(.5,1)) for _ in range(210)],'#ffffff')
    # confini fra costellazioni, come nelle carte del cielo
    E=[]; 
    for i in range(12):
        for j in range(i): g=RG[NM[i]].buffer(.8).intersection(RG[NM[j]].buffer(.8)); E+= [g.simplify(3)] if not g.is_empty else []
    for g in E:
        for p in getattr(g,'geoms',[g]):
            if p.geom_type=='Polygon' and p.area>8: o+='<path d="M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in p.exterior.coords)+'Z" fill="none" stroke="#9fb2cc" stroke-width=".7" stroke-dasharray="1.500 6" opacity=".42"/>'
    used=[]; txt=''; allB=[p for n in NM for p in CP[n]]
    for n in NM:
        cx0,cy0,R0,c,d,k,ti,ro=N[n]; B=CP[n]; m=np.array(B); cx,cy=m.mean(0); Rr=max(120,np.hypot(*(m-[cx,cy]).T).max()*.86); ew,ev=np.linalg.eigh(np.cov((m-[cx,cy]).T)); ro2=math.degrees(math.atan2(ev[1,1],ev[0,1])); ti2=max(.5,math.sqrt(ew[0]/ew[1])) if k not in('ring',) else .42
        if k in('eclipse','spiral'): cx,cy=min(((x,y) for x in range(int(cx-60),int(cx+61),6) for y in range(int(cy-60),int(cy+61),6)),key=lambda q:-min(min(math.dist(q,b) for b in B),46)*3+math.dist(q,(cx,cy))*.6)
        o+=f'<g id="{n}">'; Q=dust(k,cx,cy,Rr,ti2,ro2)
        # la polvere segue anche le linee della costellazione e sfuma verso le vicine
        o+=dots(Q[::2],c,.75)+dots(Q[1::2],d,.62)
        if k=='ripple': o+=''.join(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{Rr*f:.0f}" ry="{Rr*f*ti2:.0f}" transform="rotate({ro2:.0f} {cx:.0f} {cy:.0f})" fill="none" stroke="{c}" stroke-width=".7" opacity="{.42-f*.22:.2f}"/>' for f in(.25,.5,.75,1,1.22))
        if k=='spiral': o+=f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="44" fill="url(#g{c[1:]})"/><circle cx="{cx:.0f}" cy="{cy:.0f}" r="15" fill="#020205" stroke="{d}" stroke-width="2.500"/>'
        if k=='eclipse': o+=f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="56" fill="url(#g{c[1:]})"/><circle cx="{cx:.0f}" cy="{cy:.0f}" r="20" fill="#05060b" stroke="{d}" stroke-width="1.500"/>'
        if k=='atom': o+=''.join(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{Rr*.95:.0f}" ry="{Rr*.36:.0f}" transform="rotate({t} {cx:.0f} {cy:.0f})" fill="none" stroke="{c}" stroke-width=".7" opacity=".34"/>' for t in(0,60,120))
        ed=set(); inn={0}
        while len(inn)<12: i,j=min(((i,j) for i in inn for j in range(12) if j not in inn),key=lambda e:math.dist(B[e[0]],B[e[1]])); ed.add((i,j)); inn.add(j)
        cr=lambda e:any(len({*e,*f})==4 and LineString([B[e[0]],B[e[1]]]).crosses(LineString([B[f[0]],B[f[1]]])) for f in ed)
        for _ in range(2):
            q=[(i,j) for i in range(12) for j in range(i) if (i,j) not in ed and (j,i) not in ed and not cr((i,j)) and math.dist(B[i],B[j])<150]
            if q: ed.add(min(q,key=lambda e:math.dist(B[e[0]],B[e[1]])*U(.9,1.5)))
        for i,j in ed: o+=f'<path d="M{B[i][0]:.1f} {B[i][1]:.1f}L{B[j][0]:.1f} {B[j][1]:.1f}" stroke="{mix(c,"#ffffff",.35)}" stroke-width="1.100" opacity=".62"/>'
        mixk={'const':'ssssssssPsWs','comet':'cccccPccsccP','ring':'RPRPRPRPPRPR','solid':'gggWggWggggW','eclipse':'PsPsWPsPPsPP','cloud':'DDsDPDsDDsDW','atom':'WWDWsWWDWWWs','spiral':'WDPsWRDsPWDs','ripple':'WPWRWPsWPWWP','beam':'sWsPsWssDsWs','fan':'sPsDsPssWsRs','curtain':'DsDPDsWDsDPs'}[k]
        for i,(x,y) in enumerate(B):
            q=U(7.5,12.5)*(1.12 if i<3 else 1); col=c if i%3 else d; col=col if col!='#ffffff' else c; z=mixk[i]
            o+=f'<g id="{by[n][i]}"><title>{by[n][i]}</title>'+{'s':lambda:star(x,y,q*.8,col),'P':lambda:poly(x,y,q,col),'W':lambda:wire(x,y,q,col),'R':lambda:ringed(x,y,q*.8,col,d if d!='#ffffff' else c),'c':lambda:comet(x,y,q*.62,col),'D':lambda:cloudb(x,y,q*1.05,col),'g':lambda:solid(x,y,q,col)}[z]()+'</g>'
        o+='</g>'
        w=len(n)*13; best=None
        for y in range(int(m[:,1].min()),int(m[:,1].max())+40,6):
            for x in range(int(m[:,0].min())-20,int(m[:,0].max())+20,8):
                if x-w/2<12 or x+w/2>1488 or y>985 or y<34: continue
                bx=box(x-w/2,y-24,x+w/2,y+6); pt=bx.buffer(0)
                if any(bx.intersects(u) for u in used): continue
                sc=sum(max(0,22-pt.distance(Point(p)))*(5 if pt.distance(Point(p))<15 else 1) for p in allB if abs(p[0]-x)<140 and abs(p[1]-y)<70)*3+sum(bx.intersection(LineString([B[i],B[j]])).length for i,j in ed)*.7+(bx.area-bx.intersection(RG[n]).area)*.12+math.hypot(x-cx,y-cy)*.35+(400 if k in('eclipse','spiral') and pt.distance(Point(cx,cy))<26 else 0)
                if best is None or sc<best[0]: best=(sc,x,y,bx)
        used.append(best[3]); txt+=f'<text x="{best[1]}" y="{best[2]}" font-size="31" text-anchor="middle" fill="#f1ead6" stroke="#04050a" stroke-opacity=".85" stroke-width="6" stroke-linejoin="round" paint-order="stroke" letter-spacing=".6">{n}</text>'
    return o+txt+'</svg>'

t=svg(); open('sky.svg','w').write(t); print(len(t)//1024,'KB')
f=base64.b64encode(open('fn/node_modules/@fontsource/instrument-serif/files/instrument-serif-latin-400-normal.woff2','rb').read()).decode()
open('sky.html','w').write('<meta charset=utf8><style>@font-face{font-family:"Instrument Serif";src:url(data:font/woff2;base64,'+f+')}body{margin:0;background:#000}svg{display:block;width:100vw}</style>'+t)
