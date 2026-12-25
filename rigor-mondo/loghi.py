"""Loghi delle tre confederazioni. In tutti: pallone con 12 pentagoni e 12 segni = 12 nazioni."""
import math,random,itertools
import numpy as np
from crests2 import put,mix,line
arc=lambda cx,cy,r,top=1:(lambda d:(cx+r*math.sin(d/r),cy-r*math.cos(d/r),math.degrees(d/r)) if top else (cx+r*math.sin(d/r),cy+r*math.cos(d/r),-math.degrees(d/r)))
C=300; Y=300; PH=(1+5**.5)/2
def P(L,c,ex=''): return '<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in L)+f'Z" fill="{c}" {ex}/>'
circ=lambda x,y,r,c,ex='':f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}" {ex}/>'
def ball(cx,cy,r,a,b,seam,ax=.35,ay=.5,az=.2,out=None,ow=6,uid='x',hi='#ffffff',sh='#000000'):
    """pallone vero (icosaedro troncato) proiettato sulla sfera"""
    V=np.array([p for s in itertools.product((1,-1),(PH,-PH)) for p in((0,s[0],s[1]),(s[0],s[1],0),(s[1],0,s[0]))],float); V/=np.linalg.norm(V[0])
    rx,ry,rz=[np.array(m) for m in([[1,0,0],[0,math.cos(ax),-math.sin(ax)],[0,math.sin(ax),math.cos(ax)]],[[math.cos(ay),0,math.sin(ay)],[0,1,0],[-math.sin(ay),0,math.cos(ay)]],[[math.cos(az),-math.sin(az),0],[math.sin(az),math.cos(az),0],[0,0,1]])]; V=V@(rz@ry@rx).T
    L=min(np.linalg.norm(V[0]-v) for v in V[1:]); E=[(i,j) for i in range(12) for j in range(12) if i!=j and np.linalg.norm(V[i]-V[j])<L*1.1]
    pr=lambda p:(cx+r*p[0],cy+r*p[1])
    def seg(u,v,n=9): q=[u+(v-u)*t for t in np.linspace(0,1,n)]; return [z/np.linalg.norm(z) for z in q]
    o=f'<clipPath id="b{uid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><radialGradient id="s{uid}" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="{hi}" stop-opacity=".5"/><stop offset=".4" stop-color="{hi}" stop-opacity="0"/><stop offset=".62" stop-color="{sh}" stop-opacity="0"/><stop offset="1" stop-color="{sh}" stop-opacity=".5"/></radialGradient>'+circ(cx,cy,r,a)+f'<g clip-path="url(#b{uid})">'
    for i,j in E:
        if i<j:
            q=[p for p in seg(V[i]*2/3+V[j]/3,V[i]/3+V[j]*2/3) if p[2]>-.02]
            if len(q)>1: o+='<path d="M'+'L'.join('%.1f %.1f'%pr(p) for p in q)+f'" fill="none" stroke="{seam}" stroke-width="{r*.035:.1f}"/>'
    for i in range(12):
        N=[j for a_,j in E if a_==i]; n=V[i]; e1=V[N[0]]-n*(V[N[0]]@n); e1/=np.linalg.norm(e1); e2=np.cross(n,e1); N.sort(key=lambda j:math.atan2(V[j]@e2,V[j]@e1)); c=[(V[i]*2+V[j])/3 for j in N]
        q=[p for a_,b_ in zip(c,c[1:]+c[:1]) for p in seg(a_,b_)[:-1]]
        if n[2]>-.36:
            z=[]
            for p in q:
                if p[2]<0: m=math.hypot(p[0],p[1]); p=np.array([p[0]/m*1.05,p[1]/m*1.05,0])
                z.append(pr(p))
            if any(p[2]>0 for p in q): o+=P(z,b,f'stroke="{seam}" stroke-width="{r*.03:.1f}" stroke-linejoin="round"')
    o+=f'</g>'+circ(cx,cy,r,f'url(#s{uid})')
    return o+(circ(cx,cy,r,'none',f'stroke="{out}" stroke-width="{ow}"') if out else '')
def ring(n,f,rt,mx,c,sp,dn=None,rb=None,f2=None):
    o=put(n,f,rt*math.radians(236),mx,c,arc(C,Y,rt,1),sp)
    return o+(put(dn,f2 or f,rb*math.radians(90),mx,c,arc(C,Y,rb,0),sp) if dn else '')
def word(n,f,c,oc,y=640,w=520,mx=92,sp=6,hl=None): return put(n,f,w,mx,oc,line(C,y),sp,26,oc)+put(n,f,w,mx,c,line(C,y),sp)
# ---------- Archipelagia
def palm(x,y,h,lean,s,dk_):
    tx,ty=x+lean,y-h; o=f'<path d="M{x-7*s:.0f} {y}C{x-3*s:.0f} {y-h*.5:.0f} {x+lean*.5:.0f} {y-h*.8:.0f} {tx-2:.0f} {ty}L{tx+5:.0f} {ty+2}C{x+lean*.6+8*s:.0f} {y-h*.75:.0f} {x+8*s:.0f} {y-h*.45:.0f} {x+9*s:.0f} {y}Z" fill="{dk_}"/>'
    for a,l,c in((-168,62,'#0e5a3c'),(-14,62,'#0e5a3c'),(-205,54,'#0e5a3c'),(24,54,'#0e5a3c'),(-140,56,'#1f8a4c'),(-42,56,'#1f8a4c'),(-186,60,'#3fb45a'),(4,60,'#3fb45a')):
        a=math.radians(a); l*=s; ex,ey=tx+l*math.cos(a),ty+l*math.sin(a)+l*.34; mx_,my=tx+l*.55*math.cos(a),ty+l*.55*math.sin(a)-l*.22; o+=f'<path d="M{tx:.0f} {ty:.0f}Q{mx_-0:.0f} {my-l*.14:.0f} {ex:.0f} {ey:.0f}Q{mx_:.0f} {my+l*.2:.0f} {tx:.0f} {ty:.0f}Z" fill="{c}" stroke="#0b3a2c" stroke-width="1.500"/>'
    return o+circ(tx-5*s,ty+6*s,5.5*s,'#7a4a22')+circ(tx+6*s,ty+7*s,5.5*s,'#93602f')
def waves(y,amp,wl,c,ph=0,line_=None):
    q=f'M{C-300} {y}'; x=C-300-ph
    q=f'M{x} {y}'
    while x<C+300: q+=f'q{wl*.25} {-amp} {wl*.5} 0t{wl*.5} 0'; x+=wl
    return f'<path d="{q}V640H{C-400}Z" fill="{c}"'+(f' stroke="{line_}" stroke-width="4"' if line_ else '')+'/>'
def confaps():
    N='#0c2b4a'; o=circ(C,Y,268,N)+circ(C,Y,258,'#ffc93c')+circ(C,Y,250,N)
    o+=ring('CONFEDERATION ARCHIPELAGIAN SOCCER','lilita-one',222,27,'#fff6dc',3.2)
    # 12 isolette lungo il bordo in basso
    for i in range(12):
        a=math.radians(147-i*10.36); x,y=C+222*math.cos(a),Y+222*math.sin(a); r=11.5
        o+=f'<g transform="translate({x:.1f} {y:.1f}) rotate({math.degrees(a)-90:.0f}) scale(1.4)"><path d="M-13 4Q-12 -3 -6 -5L-1 -11L4 -6Q12 -4 13 4Q0 11 -13 4Z" fill="{["#3fb45a","#ff8a3c","#ffd85a","#4fc3c9"][i%4]}"/><path d="M-1 -11L4 -6Q12 -4 13 4Q6 8 0 7.500Z" fill="#000" opacity=".2"/></g>'
    o+=f'<clipPath id="ca"><circle cx="{C}" cy="{Y}" r="192"/></clipPath>'+circ(C,Y,199,'#ffc93c')+f'<g clip-path="url(#ca)">'+circ(C,Y,193,'#ff9a3c')
    cy=Y-8
    for i in range(12): a=math.radians(i*30+15); o+=P([(C,cy),(C+420*math.cos(a-.131),cy+420*math.sin(a-.131)),(C+420*math.cos(a+.131),cy+420*math.sin(a+.131))],'#ffc24a')
    o+=circ(C,cy,128,'#ffe08a')+ball(C,cy,108,'#fffaf0',N,N,.52,.0,.0,N,7,'ap',sh='#8a3a00')
    # isole a faccette davanti al pallone
    o+=waves(Y+78,9,64,'#1b8fa0',0)
    o+=P([(C-196,Y+112),(C-172,Y+76),(C-140,Y+58),(C-108,Y+66),(C-76,Y+92),(C-58,Y+112)],'#2f9a50')+P([(C-140,Y+58),(C-108,Y+66),(C-76,Y+92),(C-58,Y+112),(C-124,Y+112)],'#1d7440')+P([(C-200,Y+116),(C-190,Y+104),(C-62,Y+104),(C-44,Y+116)],'#f3dca0')
    o+=P([(C+196,Y+112),(C+176,Y+72),(C+146,Y+50),(C+112,Y+70),(C+84,Y+94),(C+62,Y+112)],'#1d7440')+P([(C+146,Y+50),(C+112,Y+70),(C+84,Y+94),(C+62,Y+112),(C+134,Y+112)],'#2f9a50')+P([(C+200,Y+116),(C+190,Y+104),(C+66,Y+104),(C+46,Y+116)],'#f3dca0')
    o+=palm(C-126,Y+76,146,-10,1.2,'#8a5a2c')+palm(C+128,Y+76,146,10,1.2,'#8a5a2c')
    o+=waves(Y+114,10,62,'#23a5ad',20,'#dff6ee')+waves(Y+136,10,62,'#14788f',50,'#7fd6d4')+waves(Y+160,10,62,'#0f5472',10,'#4fb0bf')
    o+='</g>'+circ(C,Y,192,'none',f'stroke="{N}" stroke-width="5"')
    return o+word('CONFAPS','lilita-one','#ffc93c',N,sp=5)
# ---------- Abyssia
def tent(pts,w0,w1,c,c2,sk,side):
    """tentacolo: larghezza che cala lungo la curva, ventose sul lato interno"""
    p=np.array(pts,float); t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; n=np.c_[-t[:,1],t[:,0]]*side; k=np.linspace(0,1,len(p)); w=(w0*(1-k)**.85+w1)[:,None]
    A=p+n*w; B=p-n*w; o=P(list(A)+list(B[::-1]),c,'stroke="#04101f" stroke-width="7" stroke-linejoin="round" paint-order="stroke"')+P(list(p-n*w*.15)+list(B[::-1]),c2)
    s=0; L=0
    for i in range(1,len(p)-6):
        L+=np.linalg.norm(p[i]-p[i-1])
        if L>w[i,0]*.95+2.5: L=0; q=p[i]+n[i]*w[i,0]*.5; r=max(1.3,w[i,0]*.3); o+=circ(*q,r,sk)+circ(*q,r*.45,'#5a2370')
    return o
def curl(x0,y0,x1,y1,bx,by,R,turn,s):
    """dal fondo a un ricciolo finale"""
    a=[((1-t)**2*x0+2*(1-t)*t*bx+t*t*x1,(1-t)**2*y0+2*(1-t)*t*by+t*t*y1) for t in np.linspace(0,1,60)]
    dx,dy=a[-1][0]-a[-2][0],a[-1][1]-a[-2][1]; th=math.atan2(dy,dx); x,y=a[-1]; st=math.hypot(dx,dy) ; st=3
    L=0; T=2*math.pi*turn; n=90
    for i in range(n): k=i/n; r=R*(1-.80*k); d=T/n; th+=s*d; x+=r*d*math.cos(th); y+=r*d*math.sin(th); a.append((x,y))
    # passo uniforme
    p=np.array(a); D=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; u=np.linspace(0,D[-1],150); return np.c_[np.interp(u,D,p[:,0]),np.interp(u,D,p[:,1])]
def confsa():
    N='#061a33'; T='#2fd3c6'
    sh=lambda r:f'M{C} {Y-r}C{C+r*.42:.0f} {Y-r*.86:.0f} {C+r*.86:.0f} {Y-r*.80:.0f} {C+r*.93:.0f} {Y-r*.72:.0f}C{C+r*1.06:.0f} {Y-r*.1:.0f} {C+r*.86:.0f} {Y+r*.62:.0f} {C} {Y+r*1.06:.0f}C{C-r*.86:.0f} {Y+r*.62:.0f} {C-r*1.06:.0f} {Y-r*.1:.0f} {C-r*.93:.0f} {Y-r*.72:.0f}C{C-r*.86:.0f} {Y-r*.80:.0f} {C-r*.42:.0f} {Y-r*.86:.0f} {C} {Y-r}Z'
    o=f'<path d="{sh(272)}" fill="{N}"/><path d="{sh(261)}" fill="{T}"/><path d="{sh(252)}" fill="{N}"/><clipPath id="cs"><path d="{sh(243)}"/></clipPath><g clip-path="url(#cs)">'
    # fasce di profondita': sempre piu' scure
    for y,c in((20,'#4fc6d4'),(150,'#2a9dba'),(196,'#1c78a0'),(250,'#145884'),(310,'#0e3d66'),(380,'#092a4c'),(450,'#061c36')): o+=waves(y,9,86,c,(y*7)%80)
    for a in(-24,-8,9,25): o+=P([(C+a*3.4,20),(C+a*3.4+26,20),(C+a*12+44,430),(C+a*12-26,430)],'#ffffff','opacity=".07"')
    o+='</g>'
    cx,cy,r=C,Y-6,104
    o+=f'<radialGradient id="gl"><stop offset=".5" stop-color="#ffe27a" stop-opacity=".75"/><stop offset="1" stop-color="#ffe27a" stop-opacity="0"/></radialGradient>'+circ(cx,cy,172,'url(#gl)')
    A,B_,S_='#a03fc0','#6d2494','#ffc4e4'
    def pair(*q,w0,w1,s,side):
        L=curl(*q,s); M=L.copy(); M[:,0]=2*C-M[:,0]; return tent(L,w0,w1,A,B_,S_,side)+tent(M,w0,w1,A,B_,S_,-side)
    # dietro il pallone
    o+=pair(C-30,Y+212,C-166,Y-70,C-196,Y+110,30,1.35,w0=25,w1=3,s=1,side=1)
    o+=ball(cx,cy,r,'#fff3c4','#0a2a4c','#0a2a4c',.52,0,math.pi,'#061a33',7,'sa',sh='#b05a00')
    # davanti: abbracciano il pallone dal basso
    o+=pair(C-20,Y+214,C-104,Y+38,C-150,Y+128,24,1.3,w0=24,w1=3,s=1,side=1)
    o+=pair(C-10,Y+216,C-46,Y+94,C-84,Y+140,17,1.25,w0=20,w1=2.6,s=1,side=1)
    # testa del polpo in basso
    o+=f'<path d="M{C-44} {Y+204}C{C-60} {Y+150} {C-34} {Y+118} {C} {Y+118}C{C+34} {Y+118} {C+60} {Y+150} {C+44} {Y+204}Q{C} {Y+236} {C-44} {Y+204}Z" fill="{A}" stroke="#04101f" stroke-width="7"/><path d="M{C} {Y+118}C{C+34} {Y+118} {C+60} {Y+150} {C+44} {Y+204}Q{C+22} {Y+220} {C} {Y+220}Z" fill="{B_}"/>'
    for m in(-1,1): o+=f'<path d="M{C+m*8} {Y+176}L{C+m*32} {Y+164}Q{C+m*32} {Y+186} {C+m*18} {Y+187}Q{C+m*9} {Y+186} {C+m*8} {Y+176}Z" fill="#ffe27a" stroke="#04101f" stroke-width="4" stroke-linejoin="round"/>'+circ(C+m*20,Y+177,4.2,'#04101f')
    o+=f'<g clip-path="url(#cs)">'+P([(C-150,Y+262),(C-92,Y+196),(C-62,Y+206),(C-34,Y+190),(C,Y+204),(C+34,Y+190),(C+62,Y+206),(C+92,Y+196),(C+150,Y+262)],'#04101f')+P([(C-150,Y+266),(C-90,Y+204),(C-62,Y+214),(C-34,Y+198),(C,Y+212),(C,Y+266)],'#ff8f7a')+P([(C,Y+212),(C+34,Y+198),(C+62,Y+214),(C+90,Y+204),(C+150,Y+266),(C,Y+266)],'#d9604f')+'</g>'
    # 12 bolle
    for x,y,q in((-186,-128,9),(-150,-158,6),(-206,-84,6),(-118,-134,8),(-200,-20,7),(-66,-156,6)):
        for m in(1,-1): o+=circ(C+m*x,Y+y,q,'#ffffff','fill-opacity=".22" stroke="#e8fdff" stroke-width="2.500"')+circ(C+m*x-q*.3,Y+y-q*.35,q*.25,'#fff')
    o+=put('CONFEDERATION SOCCER ABYSSIA','bowlby-one',360,21,'#fff',lambda d:(C+d,Y-198+abs(d/210)**1.6*20*(1),math.degrees(math.atan(d/210*.17))),1.5,8,N)
    return o+word('CONFSA','bowlby-one',T,N,sp=4,w=500)
# ---------- Hyperurania
def confhu():
    N='#0b0a24'; G='#ffc85a'; V='#7a5cff'; rn=random.Random(8); o=circ(C,Y,268,N)+circ(C,Y,259,V)+circ(C,Y,251,N)
    o+=f'<radialGradient id="hb"><stop offset="0" stop-color="#3a2a9c"/><stop offset=".6" stop-color="#1c1658"/><stop offset="1" stop-color="{N}"/></radialGradient>'
    o+=ring('CONFEDERATION FOR FOOTBALL IN HYPERURANIA','russo-one',224,23,'#f2efff',2.6)
    ST=lambda x,y,q,c:f'<path transform="translate({x:.1f} {y:.1f})" d="M0 {-q}Q{q*.16:.1f} {-q*.16:.1f} {q} 0Q{q*.16:.1f} {q*.16:.1f} 0 {q}Q{-q*.16:.1f} {q*.16:.1f} {-q} 0Q{-q*.16:.1f} {-q*.16:.1f} 0 {-q}Z" fill="{c}"/>'
    # 12 stelle, una costellazione lungo il bordo in basso
    Z=[]
    for i in range(12): a=math.radians(141-i*9.27); q=224+(7 if i%2 else -6); Z.append((C+q*math.cos(a),Y+q*math.sin(a)))
    o+='<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in Z)+f'" fill="none" stroke="{G}" stroke-width="1.800" opacity=".7"/>'+''.join(ST(x,y,12 if i%3 else 16,G if i%3 else '#fff') for i,(x,y) in enumerate(Z))
    o+=circ(C,Y,199,V)+circ(C,Y,192,'url(#hb)')+'<clipPath id="ch"><circle cx="300" cy="300" r="192"/></clipPath><g clip-path="url(#ch)">'
    # galassia a due bracci dietro il pallone
    for i in range(1500):
        k=rn.random()**.7; a=(i%2)*math.pi+k*4.4+rn.gauss(0,.17); x,y=205*k*math.cos(a),205*k*math.sin(a)*.62; t=-.42; o+=circ(C+x*math.cos(t)-y*math.sin(t),Y+x*math.sin(t)+y*math.cos(t),rn.uniform(.8,2.3),rn.choice(['#ff8fd0','#9ad8ff','#fff','#ffd98a']),f'opacity="{rn.uniform(.45,.95):.2f}"')
    for _ in range(80): a=rn.uniform(0,6.28); q=192*rn.random()**.5; o+=circ(C+q*math.cos(a),Y+q*math.sin(a),rn.uniform(.6,1.7),'#fff')
    o+='</g>'
    def orb(a,b,t,c,w,half,x=0): # mezza orbita: dietro (0) o davanti (1)
        t=math.radians(t); L=[(C+a*math.cos(u)*math.cos(t)-b*math.sin(u)*math.sin(t),Y+a*math.cos(u)*math.sin(t)+b*math.sin(u)*math.cos(t)) for u in np.linspace(math.pi*(1-half),math.pi*(2-half),70)]; M=[(C+a*math.cos(u)*math.cos(t)-b*math.sin(u)*math.sin(t),Y+a*math.cos(u)*math.sin(t)+b*math.sin(u)*math.cos(t)) for u in np.linspace(math.pi*(1-half)-.12,math.pi*(2-half)+.12,80)]
        return f'<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in L)+f'" fill="none" stroke="{N}" stroke-width="{w+7}"/><path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in M)+f'" fill="none" stroke="{c}" stroke-width="{w}"/>'
    OR=[(178,46,-24,G,11),(156,38,-24,'#ff7fc2',5)]; 
    for a,b,t,c,w in OR: o+=orb(a,b,t,c,w,0)
    o+=ball(C,Y,102,'#f4f2ff','#1a1450','#1a1450',.15,.5,.3,N,7,'hu',sh='#3a1a8a')
    for a,b,t,c,w in OR: o+=orb(a,b,t,c,w,1)
    # cometa e tre pianeti
    o+=f'<g transform="translate({C+92} {Y-122}) rotate(-38)"><path d="M0 -13L-150 -3Q-90 2 -140 8Q-80 6 -110 17L0 13Z" fill="#9ad8ff" stroke="{N}" stroke-width="5" paint-order="stroke"/><path d="M0 -6L-104 1L0 8Z" fill="#fff"/><circle r="15" fill="#fff" stroke="{N}" stroke-width="5" paint-order="stroke"/></g>'
    for a,r,c,d in((205,15,'#ff8a5a','#c4552c'),(27,12,'#5fe0d0','#2a9c94'),(118,9,G,'#c78a1e')):
        x,y=C+154*math.cos(math.radians(a)),Y+154*math.sin(math.radians(a)); o+=circ(x,y,r+4,N)+circ(x,y,r,c)+f'<path d="M{x+r*.3:.1f} {y-r*.95:.1f}A{r} {r} 0 0 1 {x-r*.6:.1f} {y+r*.8:.1f}Q{x+r*.5:.1f} {y+r*.4:.1f} {x+r*.3:.1f} {y-r*.95:.1f}Z" fill="{d}"/>'
    return o+word('CONFFHU','russo-one',G,N,sp=5)
L={'CONFAPS':confaps,'CONFSA':confsa,'CONFFHU':confhu}
def svg(n): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="10 14 580 700">{L[n]()}</svg>'
if __name__=='__main__':
    D={n:svg(n) for n in L}
    for n,s in D.items(): open(f'logo_{n}.svg','w').write(s)
    im=lambda n,w:f'<img src="logo_{n}.svg" width="{w}">'
    row=lambda bg,w,p:f'<div style="background:{bg};display:flex;justify-content:space-around;align-items:center;padding:{p}px 30px">'+''.join(im(n,w) for n in L)+'</div>'
    open('loghi.html','w').write('<meta charset=utf8><style>body{margin:0;width:1800px}</style>'+row('#f3f4f1',540,34)+row('#142033',210,24)+row('#f3f4f1',72,20))
