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
def bodies(n):
    cx,cy,Rr,c,d,k,ti,ro=N[n]; o=[]; B=[]
    for tr in range(9000):
        if len(B)==12: break
        i=len(B); a=i*2.399+U(-.5,.5); q=Rr*math.sqrt((i+.9)/12.5)*U(.88,1.08) if k not in('eclipse','spiral') else (48+(Rr-40)*math.sqrt(i/11.5))*U(.94,1.12)
        x,y=(rot(q*math.cos(a),q*math.sin(a)*max(ti,.78),0)); x+=cx;y+=cy
        if (k not in('eclipse','spiral') or math.hypot(x-cx,y-cy)>42) and all(math.hypot(x-u,y-v)>Rr*.36-tr*.002 for u,v in B) and 26<x<1474 and 34<y<970: B.append((x,y))
    return B
def svg():
    cs={v for q in N.values() for v in q[3:5]}; o='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1000" font-family="Instrument Serif"><defs>'+''.join(f'<radialGradient id="g{c[1:]}"><stop offset="0" stop-color="{c}" stop-opacity=".9"/><stop offset=".35" stop-color="{c}" stop-opacity=".28"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>' for c in cs)+'<radialGradient id="bg" cx=".5" cy=".45" r=".8"><stop offset="0" stop-color="#0a0d18"/><stop offset="1" stop-color="#030408"/></radialGradient></defs><rect width="1500" height="1000" fill="url(#bg)"/>'
    o+=dots([(U(0,1500),U(0,1000),U(.4,1.1),U(.12,.6)) for _ in range(900)],'#dfe6ee')+dots([(U(0,1500),U(0,1000),U(1.2,2.1),U(.4,.9)) for _ in range(46)],'#ffffff')
    C={n:bodies(n) for n in N}; ks=list(N)
    for a,b in [(0,1),(1,2),(2,3),(0,4),(1,5),(2,6),(3,7),(3,8),(4,5),(5,6),(6,7),(7,8),(4,9),(5,9),(6,10),(7,11),(8,11),(9,10),(10,11)]:
        p,q=min(((p,q) for p in C[ks[a]] for q in C[ks[b]]),key=lambda z:math.dist(*z)); o+=f'<path d="M{p[0]:.0f} {p[1]:.0f}L{q[0]:.0f} {q[1]:.0f}" stroke="#aebfca" stroke-width=".7" opacity=".28"/>'
    for n,(cx,cy,Rr,c,d,k,ti,ro) in N.items():
        o+=f'<g id="{n}"><ellipse cx="{cx}" cy="{cy}" rx="{Rr*1.3:.0f}" ry="{Rr*1.3*max(ti,.62):.0f}" fill="url(#g{c[1:]})" opacity=".34" transform="rotate({ro} {cx} {cy})"/>'
        D=dust(k,cx,cy,Rr,ti,ro); o+=dots(D[::2],c,.8)+dots(D[1::2],d,.7)
        if k=='ripple': o+=''.join(f'<ellipse cx="{cx}" cy="{cy}" rx="{Rr*f:.0f}" ry="{Rr*f*ti:.0f}" transform="rotate({ro} {cx} {cy})" fill="none" stroke="{c}" stroke-width=".8" opacity="{.55-f*.3:.2f}"/>' for f in(.25,.45,.65,.85,1.05,1.22))
        if k=='spiral': o+=f'<circle cx="{cx}" cy="{cy}" r="34" fill="url(#g{d[1:]})"/><circle cx="{cx}" cy="{cy}" r="15" fill="#020205" stroke="{d}" stroke-width="2.500"/>'
        if k=='eclipse': o+=f'<circle cx="{cx}" cy="{cy}" r="52" fill="url(#g{c[1:]})"/><circle cx="{cx}" cy="{cy}" r="20" fill="#05060b" stroke="{d}" stroke-width="1.500"/>'
        if k=='atom': o+=''.join(f'<ellipse cx="{cx}" cy="{cy}" rx="{Rr*1.08:.0f}" ry="{Rr*.4:.0f}" transform="rotate({t} {cx} {cy})" fill="none" stroke="{c}" stroke-width=".7" opacity=".4"/>' for t in(0,60,120))
        B=C[n]; ed=set(); inn={0}
        while len(inn)<12: i,j=min(((i,j) for i in inn for j in range(12) if j not in inn),key=lambda e:math.dist(B[e[0]],B[e[1]])); ed.add((i,j)); inn.add(j)
        for _ in range(3): i,j=min(((i,j) for i in range(12) for j in range(i) if (i,j) not in ed and (j,i) not in ed),key=lambda e:math.dist(B[e[0]],B[e[1]])*U(.9,1.5)); ed.add((i,j))
        for i,j in ed: o+=f'<path d="M{B[i][0]:.1f} {B[i][1]:.1f}L{B[j][0]:.1f} {B[j][1]:.1f}" stroke="{mix(c,"#ffffff",.4)}" stroke-width="{1.1 if k=="const" else .8}" opacity="{.75 if k=="const" else .42}"/>'
        mixk={'const':'ssssssssPsWs','comet':'cccccPccsccP','ring':'RPRPRPRPPRPR','solid':'gggWggWggggW','eclipse':'PsPsWPsPPsPP','cloud':'DDsDPDsDDsDW','atom':'WWDWsWWDWWWs','spiral':'WDPsWRDsPWDs','ripple':'WPWRWPsWPWWP','beam':'sWsPsWssDsWs','fan':'sPsDsPssWsRs','curtain':'DsDPDsWDsDPs'}[k]
        for i,(x,y) in enumerate(B):
            q=U(7.5,12.5)*(1.12 if i<3 else 1); col=c if i%3 else d; col=col if col!='#ffffff' else c; z=mixk[i]
            o+=f'<g id="{by[n][i]}"><title>{by[n][i]}</title>'+{'s':lambda:star(x,y,q*.8,col),'P':lambda:poly(x,y,q,col),'W':lambda:wire(x,y,q,col),'R':lambda:ringed(x,y,q*.8,col,d if d!='#ffffff' else c),'c':lambda:comet(x,y,q*.62,col),'D':lambda:cloudb(x,y,q*1.05,col),'g':lambda:solid(x,y,q,col)}[z]()+'</g>'
        o+='</g>'
    for n,(cx,cy,Rr,c,*_) in N.items():
        w=len(n)*14; best=min(((sum(max(0,30-math.hypot(max(0,abs(x-u)-w/2),y-10-v)) for u,v in C[n])*4+abs(y-(cy+Rr*1.08))*.35+abs(x-cx)*.5+(300 if n=="Eclipsia" and y<cy+Rr*1.2 else 0)+(999 if y>985 or y<32 or x-w/2<10 or x+w/2>1490 else 0),x,y) for y in range(int(cy+Rr*.72),int(cy+Rr*1.42),6) for x in range(int(cx-50),int(cx+51),10)))
        o+=f'<text x="{best[1]}" y="{best[2]}" font-size="33" text-anchor="middle" fill="#efe9d6" stroke="#04050a" stroke-opacity=".85" stroke-width="6" stroke-linejoin="round" paint-order="stroke" letter-spacing=".6">{n}</text>'
    return o+'</svg>'
t=svg(); open('sky.svg','w').write(t); print(len(t)//1024,'KB')
f=base64.b64encode(open('fn/node_modules/@fontsource/instrument-serif/files/instrument-serif-latin-400-normal.woff2','rb').read()).decode()
open('sky.html','w').write('<meta charset=utf8><style>@font-face{font-family:"Instrument Serif";src:url(data:font/woff2;base64,'+f+')}body{margin:0;background:#000}svg{display:block;width:100vw}</style>'+t)
