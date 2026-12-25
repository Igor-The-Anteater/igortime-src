"""Loghi delle tre confederazioni. Versione istituzionale: tinte piatte, due colori per logo, 12 segni = 12 nazioni."""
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
    o=f'<clipPath id="b{uid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'+circ(cx,cy,r,a)+f'<g clip-path="url(#b{uid})">'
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
    o+=f'</g>'
    return o+(circ(cx,cy,r,'none',f'stroke="{out}" stroke-width="{ow}"') if out else '')
def curl(x0,y0,x1,y1,bx,by,R,turn,s):
    """dal fondo a un ricciolo finale"""
    a=[((1-t)**2*x0+2*(1-t)*t*bx+t*t*x1,(1-t)**2*y0+2*(1-t)*t*by+t*t*y1) for t in np.linspace(0,1,60)]
    dx,dy=a[-1][0]-a[-2][0],a[-1][1]-a[-2][1]; th=math.atan2(dy,dx); x,y=a[-1]; st=math.hypot(dx,dy) ; st=3
    L=0; T=2*math.pi*turn; n=90
    for i in range(n): k=i/n; r=R*(1-.80*k); d=T/n; th+=s*d; x+=r*d*math.cos(th); y+=r*d*math.sin(th); a.append((x,y))
    # passo uniforme
    p=np.array(a); D=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; u=np.linspace(0,D[-1],150); return np.c_[np.interp(u,D,p[:,0]),np.interp(u,D,p[:,1])]
def wave(x0,x1,y,a,n,th,c):
    """onda a spessore costante, estremi dritti"""
    X=np.linspace(x0,x1,120); f=lambda x:a*math.sin((x-x0)/(x1-x0)*2*math.pi*n)
    return P([(x,y+f(x)-th/2) for x in X]+[(x,y+f(x)+th/2) for x in X[::-1]],c)
def word(n,f,c,y,w,mx,sp): return put(n,f,w,mx,c,line(C,y),sp)
# tema: (scuro, accento, chiaro). neg=versione per fondi scuri
AXA=1.02
def confaps(neg=0,sig='CONFAPS'):
    G,A,L='#0b4a3f','#d9542b','#ffffff'; T=L if neg else G; R=205; cy=262
    o=circ(C,cy,R+34,G)+circ(C,cy,R+25,L)+circ(C,cy,R+19,G)
    o+=put('CONFEDERATION ARCHIPELAGIAN SOCCER','montserrat',(R-6)*math.radians(262),21,L,arc(C,cy,R-6,1),3.4)
    # 12 isole-tacche in basso, sull'anello
    for i in range(12):
        a=math.radians(90+(i-5.5)*6.4); x,y=C+(R-6)*math.cos(a),cy+(R-6)*math.sin(a); o+=f'<path transform="translate({x:.1f} {y:.1f}) rotate({math.degrees(a)-90:.1f})" d="M-7.500 6L0 -8L7.500 6Z" fill="{A if i%2 else L}"/>'
    r=R-34; o+=circ(C,cy,r,L)+f'<clipPath id="a1"><circle cx="{C}" cy="{cy}" r="{r-7}"/></clipPath><g clip-path="url(#a1)">'+R_(C-r,cy-r,2*r,2*r,A)
    hz=cy+46
    # raggi: 12, netti
    for i in range(12):
        a=math.radians(-172+i*14.9); da=.052; o+=P([(C+118*math.cos(a-da),hz+118*math.sin(a-da)),(C+330*math.cos(a-da),hz+330*math.sin(a-da)),(C+330*math.cos(a+da),hz+330*math.sin(a+da)),(C+118*math.cos(a+da),hz+118*math.sin(a+da))],L)
    o+=f'<clipPath id="a2"><rect x="0" y="0" width="600" height="{hz}"/></clipPath><g clip-path="url(#a2)">'+circ(C,hz,113,L)+ball(C,hz,101,L,G,G,AXA,0,math.pi,G,7,'ap')+'</g>'
    # tre isole in sagoma e mare a strisce
    o+=P([(C-200,hz),(C-172,hz-30),(C-150,hz-16),(C-132,hz-40),(C-88,hz)],G,f'stroke="{L}" stroke-width="8" stroke-linejoin="round" paint-order="stroke"')+P([(C+200,hz),(C+168,hz-22),(C+140,hz-46),(C+118,hz-20),(C+88,hz)],G,f'stroke="{L}" stroke-width="8" stroke-linejoin="round" paint-order="stroke"')
    o+=R_(C-r,hz-1.5,2*r,200,G)
    for q,(y,a) in enumerate(((22,5),(44,5),(66,5),(88,5))): o+=wave(C-r,C+r,hz+y,a,5-q*.0,8-q*1.4,L)
    o+='</g>'
    return o+word(sig,'montserrat',T,590,470,82,7)+R_(C-235,648,470,7,A)
R_=lambda x,y,w,h,c:f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}"/>'
def confsa(neg=0,sig='CONFSA'):
    N,A,L='#00343d','#12a5a0','#ffffff'; T=L if neg else N; cy=262
    S=lambda d:f'M{C-196+d} {24+d}H{C+196-d}V{270+d*.1:.1f}C{C+196-d} {390-d*.4:.1f} {C+104-d*.6:.1f} {462-d*.8:.1f} {C} {504-d*1.12:.1f}C{C-104+d*.6:.1f} {462-d*.8:.1f} {C-196+d} {390-d*.4:.1f} {C-196+d} {270+d*.1:.1f}Z'
    o=f'<path d="{S(0)}" fill="{N}"/><path d="{S(9)}" fill="{L}"/><path d="{S(15)}" fill="{N}"/><clipPath id="s1"><path d="{S(15)}"/></clipPath><g clip-path="url(#s1)">'
    o+=R_(90,30,420,218,A)
    # tridente al centro, pallone sul tridente, tentacoli araldici ai lati: una sola tinta
    def half(m):
        q=curl(C-8,252,C-150,118,C-158,246,27,1.35,1); p=np.array(q); t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; n=np.c_[-t[:,1],t[:,0]]; k=np.linspace(0,1,len(p)); w=(20*(1-k)**.8+2.8)[:,None]; f=lambda L_:[(C+m*(x-C),y) for x,y in L_]
        z=P(f(p+n*w)+f((p-n*w)[::-1]),N); d=0
        for i in range(1,len(p)-8):
            d+=np.linalg.norm(p[i]-p[i-1])
            if d>w[i,0]*1.0+5: d=0; x,y=p[i]+n[i]*w[i,0]*.42; z+=circ(C+m*(x-C),y,max(1.5,w[i,0]*.27),A)
        return z
    o+=half(1)+half(-1)+circ(C,138,80,A)+ball(C,138,71,L,N,N,.52,0,math.pi,N,7,'sa')
    # fascia centrale con il nome
    o+=R_(90,240,420,96,L)+R_(90,246,420,84,N)
    o+=put('CONFEDERATION','cinzel',330,28,L,line(C,271),3.5)+put('SOCCER ABYSSIA','cinzel',330,28,L,line(C,308),3.5)
    # profondita': righe d'onda sempre piu' rade verso il fondo
    for i,(y,th) in enumerate(((360,13),(386,10.5),(411,8),(435,5.5),(457,3.5))): o+=wave(C-200,C+200,y,6,6,th,A)
    o+='</g>'
    # 12 perle sotto il bordo superiore? no: ai lati della fascia bassa
    return o+word(sig,'cinzel',T,590,440,78,9)+''.join(circ(C-198+i*36,652,5.5,A) for i in range(12))
def confhu(neg=0,sig='CONFFHU'):
    B,V,L='#141b5c','#8f7bff','#ffffff'; T=L if neg else B; cy=262; R=205
    o=circ(C,cy,R+34,B)+circ(C,cy,R+25,L)+circ(C,cy,R+19,B)
    o+=put('CONFEDERATION FOR FOOTBALL IN HYPERURANIA','russo-one',(R-6)*math.radians(262),20,L,arc(C,cy,R-6,1),3)
    r=R-34; o+=circ(C,cy,r,V)+circ(C,cy,r-6,B)
    # 12 stelle: costellazione in basso sull'anello
    Z=[]
    for i in range(12): a=math.radians(90-(i-5.5)*6.5); q=R-6+(6 if i%2 else -6); Z.append((C+q*math.cos(a),cy+q*math.sin(a)))
    st=lambda x,y,q,c:P([(x+(q if k%2==0 else q*.36)*math.sin(k*math.pi/4),y-(q if k%2==0 else q*.36)*math.cos(k*math.pi/4)) for k in range(8)],c)
    o+='<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in Z)+f'" fill="none" stroke="{V}" stroke-width="2"/>'+''.join(st(x,y,9 if i%3 else 12,L) for i,(x,y) in enumerate(Z))
    def orb(a,b,t,c,w,h,e=0):
        t=math.radians(t); F=lambda e:'M'+'L'.join(f'{C+a*math.cos(u)*math.cos(t)-b*math.sin(u)*math.sin(t):.1f} {cy+a*math.cos(u)*math.sin(t)+b*math.sin(u)*math.cos(t):.1f}' for u in np.linspace(math.pi*(1-h)-e,math.pi*(2-h)+e,90))
        return f'<path d="{F(0)}" fill="none" stroke="{B}" stroke-width="{w+12}"/><path d="{F(.1)}" fill="none" stroke="{c}" stroke-width="{w}"/>'
    Q=[(150,42,-28,L,9),(150,42,28,V,9)]
    for q in Q: o+=orb(*q,0)
    o+=ball(C,cy,88,L,B,B,.15,.5,.3,B,8,'hu')
    for q in Q: o+=orb(*q,1)
    for x,y,q in((C,cy-134,15),(C,cy+134,15),(C-58,cy-124,6),(C+62,cy-122,6),(C-64,cy+121,6),(C+56,cy+124,6)): o+=st(x,y,q,L)
    return o+word(sig,'russo-one',T,590,470,78,8)+R_(C-235,648,470,7,V)
L={'CONFAPS':confaps,'CONFSA':confsa,'CONFFHU':confhu}
def svg(n,neg=0,em=0,sig=None): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{"50 14 500 500" if em else "50 14 500 660"}">{L[n](neg,sig or n) if not em else L[n](neg,sig or n)}</svg>'
if __name__=='__main__':
    for n in L:
        open(f'logo_{n}.svg','w').write(svg(n)); open(f'logo_{n}_neg.svg','w').write(svg(n,1)); open(f'logo_{n}_simbolo.svg','w').write(svg(n,0,1))
    row=lambda bg,w,p,k:f'<div style="background:{bg};display:flex;justify-content:space-around;align-items:center;padding:{p}px 30px">'+''.join(f'<img src="logo_{n}{k}.svg" width="{w}">' for n in L)+'</div>'
    open('loghi.html','w').write('<meta charset=utf8><style>body{margin:0;width:1800px}</style>'+row('#ffffff',500,40,'')+row('#0f1722',230,28,'_neg')+row('#ffffff',76,20,'_simbolo'))
    A=['CONFAPS','CONARCH','CONFAS']
    for a in A: open(f'alt_{a}.svg','w').write(svg('CONFAPS',0,0,a))
    open('alt.html','w').write('<meta charset=utf8><style>body{margin:0;width:1500px;background:#fff}</style><div style="display:flex;justify-content:space-around;padding:30px">'+''.join(f'<img src="alt_{a}.svg" width="420">' for a in A)+'</div>')
