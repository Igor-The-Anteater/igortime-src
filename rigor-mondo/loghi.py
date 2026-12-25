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
def ribbonp(q,w,c,ex=''):
    """nastro rastremato lungo i punti q, larghezza w(k)"""
    p=np.array(q,float); t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; n=np.c_[-t[:,1],t[:,0]]; W_=np.array([w(k) for k in np.linspace(0,1,len(p))])[:,None]
    return P(list(p+n*W_)+list((p-n*W_)[::-1]),c,ex)
def bez(p0,p1,p2,n=40): return [((1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0],(1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1]) for t in np.linspace(0,1,n)]
def palm(m,c,k):
    """palma araldica: fusto rastremato con anelli e fronde a pettine. m=1 destra, -1 sinistra"""
    X=lambda x:C+m*x; tr=bez((134,318),(146,250),(118,186)); tr=[(X(x),y) for x,y in tr]; tx,ty=tr[-1]; F=''
    for ex,ey,h in((62,30,-52),(-64,26,-54),(38,58,-34),(-42,56,-36),(40,-24,-40),(-38,-28,-40)):
        top=bez((tx,ty),(tx+m*ex*.62,ty+min(ey,8)+h*.75),(tx+m*ex,ty+ey),22); bot=bez((tx,ty),(tx+m*ex*.42,ty+ey*.45+h*.12),(tx+m*ex,ty+ey),22); e=[]
        for q in range(21,-1,-1): # bordo inferiore a denti
            x,y=bot[q]; d=5.5*math.sin(math.pi*q/21) if q%3==1 else -1.5*math.sin(math.pi*q/21); e.append((x+m*(1 if ex>0 else -1)*d*.45,y+d))
        F+=P(top+e,c)
    o=f'<g stroke="{k}" stroke-width="5" stroke-linejoin="round">'+ribbonp(tr,lambda u:8.5-4*u,c)+F+'</g>'+ribbonp(tr,lambda u:8.5-4*u,c)+F
    for u in range(4,38,5): x,y=tr[u]; w=8-4*u/40; o+=f'<path d="M{x-w:.1f} {y-2:.1f}Q{x:.1f} {y+3:.1f} {x+w:.1f} {y-2:.1f}" fill="none" stroke="{k}" stroke-width="1.600"/>'
    return o
def conarch(neg=0,sig='CONARCH'):
    G,A,L='#f04e23','#ffc21a','#ffffff'; M='#ffe373'; V='#0a7a45'; Z_='#0fb5c9'; T=L if neg else G; R=205; cy=262
    o=circ(C,cy,R+34,G)+circ(C,cy,R+25,L)+circ(C,cy,R+19,G)
    o+=put('CONFEDERATION ARCHIPELAGIAN SOCCER','montserrat',(R-6)*math.radians(262),21,L,arc(C,cy,R-6,1),3.4)
    for i in range(12):
        a=math.radians(90+(i-5.5)*6.4); x,y=C+(R-6)*math.cos(a),cy+(R-6)*math.sin(a); o+=f'<path transform="translate({x:.1f} {y:.1f}) rotate({math.degrees(a)-90:.1f})" d="M-7.500 6L0 -8L7.500 6Z" fill="{M if i%2 else L}"/>'
    r=R-34; hz=cy+56; by=cy-6; o+=circ(C,cy,r,L)+f'<clipPath id="a1"><circle cx="{C}" cy="{cy}" r="{r-7}"/></clipPath><g clip-path="url(#a1)">'+R_(C-r,cy-r,2*r,2*r,A)
    for i in range(12):
        a=math.radians(i*30+15); da=.125; o+=P([(C,by),(C+330*math.cos(a-da),by+330*math.sin(a-da)),(C+330*math.cos(a+da),by+330*math.sin(a+da))],M)
    o+=circ(C,by,85,L)+ball(C,by,75,L,G,G,.52,0,math.pi,G,7,'ap')
    sk=f'stroke="{L}" stroke-width="7" stroke-linejoin="round" paint-order="stroke"'
    o+=palm(-1,V,L)+palm(1,V,L)
    for m in(1,-1): o+=P([(C+m*x,y) for x,y in((200,hz+4),(182,hz-16),(160,hz-10),(136,hz-27),(112,hz-10),(92,hz-7),(70,hz+4))],V,sk)
    X=np.linspace(C-r,C+r,120); f=lambda x:6*math.sin((x-C)/(2*r)*2*math.pi*5+math.pi/2)
    o+=P([(x,hz+f(x)) for x in X]+[(C+r,hz+200),(C-r,hz+200)],Z_,sk)
    for q,y in enumerate((20,39,58,77)): o+=wave(C-r,C+r,hz+y,5,5,7-q*1.3,L if q%2==0 else '#a8f0ea')
    o+='</g>'
    return o+word(sig,'montserrat',T,592,474,82,7)
R_=lambda x,y,w,h,c:f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{c}"/>'
def confsa(neg=0,sig='CONFSA'):
    N,D_,A,L='#00303a','#0d5f69','#19b3ab','#ffffff'; T=L if neg else N
    S=lambda d:f'M{C-206+d} {24+d}H{C+206-d}V{290+d*.1:.1f}C{C+206-d} {406-d*.4:.1f} {C+112-d*.6:.1f} {466-d*.8:.1f} {C} {504-d*1.12:.1f}C{C-112+d*.6:.1f} {466-d*.8:.1f} {C-206+d} {406-d*.4:.1f} {C-206+d} {290+d*.1:.1f}Z'
    o=f'<path d="{S(0)}" fill="{N}"/><path d="{S(9)}" fill="{L}"/><path d="{S(15)}" fill="{N}"/><clipPath id="s1"><path d="{S(15)}"/></clipPath><g clip-path="url(#s1)">'+R_(80,30,440,292,A)
    bx,by,br=C,132,72
    def tn(q,w0,w1,side):
        z=''
        for m in(1,-1):
            p=np.array(q); p=np.c_[C+m*(p[:,0]-C),p[:,1]]; t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; n=np.c_[-t[:,1],t[:,0]]*side*m; k=np.linspace(0,1,len(p)); w=(w0*(1-k)**.8+w1)[:,None]
            z+=P(list(p+n*w)+list((p-n*w)[::-1]),N,f'stroke="{A}" stroke-width="8" stroke-linejoin="round" paint-order="stroke"')+P(list(p-n*w*.28)+list((p-n*w)[::-1]),D_); d=0
            for i in range(2,len(p)-7):
                d+=np.linalg.norm(p[i]-p[i-1])
                if d>w[i,0]*.92+3.5: d=0; x,y=p[i]+n[i]*w[i,0]*.45; rr=max(1.3,w[i,0]*.27); z+=circ(x,y,rr,L)+(circ(x,y,rr*.42,N) if rr>2.4 else '')
        return z
    # otto braccia: tre coppie salgono intorno al pallone, una scende sotto la fascia
    o+=tn(curl(C-26,300,C-178,104,C-190,266,24,1.45,1),20,2.8,1)
    o+=ball(bx,by,br,L,N,N,.52,0,math.pi,N,7,'sa')
    o+=tn(curl(C-22,304,C-106,166,C-128,268,18,1.4,1),17,2.4,1)
    o+=tn(curl(C-16,306,C-66,212,C-78,276,13,1.35,1),15,2.2,1)
    # corpo: sagoma realistica, occhi a fessura
    bd=f'M{C} 190C{C+34} 190 {C+46} 216 {C+42} 242C{C+40} 256 {C+48} 264 {C+50} 280L{C+54} 330H{C-54}L{C-50} 280C{C-48} 264 {C-40} 256 {C-42} 242C{C-46} 216 {C-34} 190 {C} 190Z'
    o+=f'<path d="{bd}" fill="{N}" stroke="{A}" stroke-width="8" paint-order="stroke" stroke-linejoin="round"/><path d="M{C} 190C{C+34} 190 {C+46} 216 {C+42} 242C{C+40} 256 {C+48} 264 {C+50} 280L{C+54} 330H{C}Z" fill="{D_}" opacity=".55"/>'
    for m in(1,-1): o+=f'<ellipse cx="{C+m*25}" cy="268" rx="9.500" ry="7.500" fill="{L}"/><rect x="{C+m*25-6.5}" y="266" width="13" height="4" rx="2" fill="{N}"/>'
    # sotto la fascia: onde e ultima coppia di braccia
    o+=R_(80,322,440,200,N)
    for y,th in((404,8),(424,6.5),(443,5),(460,3.5),(475,2.4)): o+=wave(C-200,C+200,y,5,7,th,A)
    o+=R_(80,304,440,92,L)+R_(80,310,440,80,N)
    o+=put('CONFEDERATION','cinzel',322,27,L,line(C,333),3.5)+put('SOCCER ABYSSIA','cinzel',322,27,L,line(C,367),3.5)
    return o+'</g>'+word(sig,'cinzel',T,592,440,80,9)
def confhu(neg=0,sig='CONFFHU'):
    B,V,L='#141b5c','#8f7bff','#ffffff'; E_='#38309a'; H='#c9c0ff'; T=L if neg else B; cy=262; R=205
    o=circ(C,cy,R+34,B)+circ(C,cy,R+25,L)+circ(C,cy,R+19,B)
    o+=put('CONFEDERATION FOR FOOTBALL IN HYPERURANIA','russo-one',(R-6)*math.radians(262),20,L,arc(C,cy,R-6,1),3)
    r=R-34; o+=circ(C,cy,r,V)+circ(C,cy,r-6,B)
    st=lambda x,y,q,c:P([(x+(q if k%2==0 else q*.3)*math.sin(k*math.pi/4),y-(q if k%2==0 else q*.3)*math.cos(k*math.pi/4)) for k in range(8)],c)
    Z=[]
    for i in range(12): a=math.radians(90-(i-5.5)*6.5); q=R-6+(6 if i%2 else -6); Z.append((C+q*math.cos(a),cy+q*math.sin(a)))
    o+='<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in Z)+f'" fill="none" stroke="{V}" stroke-width="2"/>'+''.join(st(x,y,9 if i%3 else 12,L) for i,(x,y) in enumerate(Z))
    # galassia: quattro bracci netti
    o+=f'<clipPath id="h1"><circle cx="{C}" cy="{cy}" r="{r-6}"/></clipPath><g clip-path="url(#h1)">'
    for i in range(4):
        q=[]
        for u in np.linspace(0,1,70):
            a=i*math.pi/2+.5+u*2.5; d=66+118*u; q.append((C+d*math.cos(a),cy+d*math.sin(a)))
        o+=ribbonp(q,lambda u:17*math.sin(math.pi*min(1,.12+u*.9))**.9+.6,E_ if i%2 else '#272380')
    rn=random.Random(3); n=0
    while n<34:
        a,d=rn.uniform(0,6.28),rn.uniform(104,160); x,y=C+d*math.cos(a),cy+d*math.sin(a); o+=circ(x,y,rn.choice([1.2,1.6,2.2]),rn.choice([L,H,V])); n+=1
    o+='</g>'
    def orb(a,b,t,c,w,h,kl=12):
        t=math.radians(t); F=lambda e:'M'+'L'.join(f'{C+a*math.cos(u)*math.cos(t)-b*math.sin(u)*math.sin(t):.1f} {cy+a*math.cos(u)*math.sin(t)+b*math.sin(u)*math.cos(t):.1f}' for u in np.linspace(math.pi*(1-h)-e,math.pi*(2-h)+e,90))
        return (f'<path d="{F(0)}" fill="none" stroke="{B}" stroke-width="{w+kl}"/>' if kl else '')+f'<path d="{F(.1)}" fill="none" stroke="{c}" stroke-width="{w}"/>'
    Q=[(146,39,-22,V,17),(146,39,-22,L,5),(122,29,-22,H,5)]
    o+=orb(146,39,-22,B,17,0,14)
    for q in Q: o+=orb(*q,0,0)
    o+=ball(C,cy,84,L,B,B,.15,.5,.3,B,8,'hu')+orb(146,39,-22,B,17,1,14)
    for q in Q: o+=orb(*q,1,0)
    # cometa: nucleo e tre code rastremate
    hx_,hy=C+72,cy-122
    for dx,dy,w,c in((-132,58,6,V),(-140,14,5,V),(-168,36,10,H)): o+=ribbonp(bez((hx_,hy),(hx_+dx*.5,hy+dy*.28),(hx_+dx,hy+dy)),lambda u,w=w:w*(1-u)+.3,c)
    o+=st(hx_,hy,25,L)+circ(hx_,hy,11.5,L)
    # pianeti con la fase d'ombra
    for a,d,q in((196,142,12),(36,138,11),(106,134,8)):
        x,y=C+d*math.cos(math.radians(a)),cy+d*math.sin(math.radians(a)); o+=circ(x,y,q+4,B)+circ(x,y,q,H)+f'<path d="M{x} {y-q}A{q} {q} 0 0 1 {x} {y+q}A{q*1.5} {q*1.5} 0 0 0 {x} {y-q}Z" fill="{V}"/>'
    return o+word(sig,'russo-one',T,592,474,78,8)
L={'CONARCH':conarch,'CONFSA':confsa,'CONFFHU':confhu}
def svg(n,neg=0,em=0,sig=None): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{"50 14 500 500" if em else "50 14 500 634"}">{L[n](neg,sig or n) if not em else L[n](neg,sig or n)}</svg>'
if __name__=='__main__':
    for n in L:
        open(f'logo_{n}.svg','w').write(svg(n)); open(f'logo_{n}_neg.svg','w').write(svg(n,1)); open(f'logo_{n}_simbolo.svg','w').write(svg(n,0,1))
    row=lambda bg,w,p,k:f'<div style="background:{bg};display:flex;justify-content:space-around;align-items:center;padding:{p}px 30px">'+''.join(f'<img src="logo_{n}{k}.svg" width="{w}">' for n in L)+'</div>'
    open('loghi.html','w').write('<meta charset=utf8><style>body{margin:0;width:1800px}</style>'+row('#ffffff',500,40,'')+row('#0f1722',230,28,'_neg')+row('#ffffff',76,20,'_simbolo'))
