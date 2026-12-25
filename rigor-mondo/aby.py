"""Abyssia: gli stessi mari di arc.py, senza isole: restano i fondali"""
src=open('arc.py').read(); exec(src[:src.index("def svg(lab=True)")])
ON={'Kalimbia':'Corallia','Pistachia':'Kelpia','Fireflia':'Crabia','Shroomland':'Whalia','Tubaland':'Ventia','Lemonia':'Pearlia','Tofuland':'Lanternia','Radishia':'Tentacula','Gingera':'Medusia','Antaria':'Sharkonia','Riceland':'Anchovia','Frostland':'Seahorsia'}
P_={ # bordo, basso, medio, alto, cima, ornamento, quanti
'Corallia':('#2f7f8a','#3f8f8c','#c06a68','#d98a72','#f0b89a','coral',60),'Kelpia':('#2a6a66','#2f7a5c','#3a7d4c','#5d8f4a','#93a95c','kelp',78),
'Crabia':('#3a6a78','#6d7a78','#8a7468','#a8705c','#c99a80','rock',34),'Whalia':('#1f5570','#2a6580','#3a7890','#5a93a4','#93bcc4','rock',26),
'Ventia':('#27485a','#3a4550','#4a4248','#7a4038','#ff8a3c','vent',20),'Pearlia':('#4a8f9a','#7ab0b0','#a9c4bd','#d3d6cc','#f7f1e6','shell',36),
'Lanternia':('#1d4259','#12293c','#0b1a2a','#071019','#03070c','lamp',46),'Tentacula':('#35586e','#4a5a78','#5f5684','#7d6296','#a98ab8','arch',26),
'Medusia':('#2f6f88','#3a7f98','#5a8fae','#8aa6c6','#c2cfe6','jelly',34),'Sharkonia':('#5a8a8c','#8fa08c','#b3ad8a','#cbbf98','#e2d8b4','rock',22),
'Anchovia':('#2f7080','#3f8088','#5a9490','#7aa89a','#a8c8b4','fish',46),'Seahorsia':('#2f7a72','#3f8f70','#5aa278','#8ab88a','#c6d8a8','grass',70)}
G={ON[k]:v for k,v in G.items()}; RDG={ON[k]:v for k,v in RDG.items()}; names=list(G)
rs=random.Random(3)
def deco(k,x,y,s):
    r=rs.random
    if k=='coral':
        c,d=rs.choice([('#ff8f7a','#d9604f'),('#ffc27a','#d98f3f'),('#f28fb4','#c0587f'),('#f6e3c8','#cbb08c')]); b=''.join(f'<path d="M0 0L{a} {-h}" stroke="{c if a<1 else d}" stroke-width="1.700"/>' for a,h in((-5,5),(-3,9),(0,11),(3,8.5),(5,4.5))); return f'<g stroke-linecap="round">{b}<path d="M-3.600 -6L-6 -8.500M3.200 -7L5.500 -9.500" stroke="{c}" stroke-width="1.300"/></g>'
    if k=='kelp': h=rs.uniform(12,20); w=rs.uniform(2,3.4); return f'<path d="M0 0Q{w} {-h*.3:.1f} 0 {-h*.55:.1f}T0 {-h:.1f}" fill="none" stroke="#7fae4e" stroke-width="1.500"/><path d="M3 0Q{3-w:.1f} {-h*.25:.1f} 3 {-h*.45:.1f}T3 {-h*.8:.1f}" fill="none" stroke="#4f8a44" stroke-width="1.500"/>'
    if k=='grass': return '<path d="M-2 0L-4 -6M0 0V-8M2 0L4 -6.500" stroke="#8fc67a" stroke-width="1" fill="none" stroke-linecap="round"/>'
    if k=='rock': return '<path d="M-5 0L-2 -6L1 0Z" fill="#7f95a0"/><path d="M-2 -6L3 -3.500L5 0H1Z" fill="#4a616e"/>'
    if k=='vent': return '<g fill="#cfd6d8"><circle cx="1" cy="-13" r="2" opacity=".5"/><circle cx="-1" cy="-18" r="3" opacity=".32"/><circle cx="2" cy="-24" r="4" opacity=".18"/></g><path d="M-4 0L-1.500 -10H1.500L4 0Z" fill="#2a2a30"/><path d="M0 -10H1.500L4 0H.8Z" fill="#17171c"/><ellipse cy="-10" rx="1.800" ry=".8" fill="#ff8a3c"/>'
    if k=='shell': return '<path d="M-4 0L-3 -4L0 -5.500L3 -4L4 0Z" fill="#fff4e4"/><path d="M0 -5.500L3 -4L4 0H0Z" fill="#dcc6b4"/><circle cy="-.6" r="1.500" fill="#fff"/>'
    if k=='lamp': c=rs.choice(['#7fe3ef','#b6f59a','#ffe27a']); return f'<circle r="5.500" fill="{c}" opacity=".16"/><circle r="2.800" fill="{c}" opacity=".35"/><circle r="1.200" fill="#fff"/>'
    if k=='arch': return '<path d="M-6 0C-7 -9 -2 -11 1 -9C6 -7 6 -3 5 0H2.500C3 -4 1 -6 -1 -6C-3 -6 -4 -3 -3.200 0Z" fill="#8d79ac"/><path d="M1 -9C6 -7 6 -3 5 0H2.500C3 -3 2 -5 .5 -5.800Z" fill="#5c4d7a"/>'
    if k=='jelly': c=rs.choice(['#cfe8ff','#f3c9ec','#c9d4ff']); return f'<circle cy="-9" r="7" fill="{c}" opacity=".13"/><path d="M-4 -8C-4 -14 4 -14 4 -8Z" fill="{c}" opacity=".85"/><path d="M-2.800 -8Q-3.600 -5 -2.500 -2M0 -8Q-1 -4 0 0M2.800 -8Q3.600 -5 2.500 -2" stroke="{c}" stroke-width=".7" fill="none" opacity=".7"/>'
    if k=='fish': f=rs.choice([1,1,1,-1]); return f'<path transform="scale({f} 1)" d="M-4 -4L2 -6L5 -4L2 -2ZM-4 -4L-7 -6.200V-1.800Z" fill="#dcebee" opacity=".9"/>'
B={n:(p[1],p[2],p[3],p[4],RDG[n],'pine',0) for n,p in P_.items()}
def formation(n):
    g=G[n]; h=land(n,g,9); q=P_[n]; lo=hx('#d9c89c')
    return h
# bordo: niente sabbia, sfuma nel fondale
code=s[a+9:s.index("LAB={'Tofuland'")]
i=code.index("def land("); L_=code[i:].replace("hx('#d9c89c') if n!='Frostland' else hx('#c3d3dc')","hx(P_[n][0])").replace("[LineString(r) for r in rd]","RDG[n]").replace("math.exp(-(l.distance(Point(x,y))/(17 if g.area>30000 else 12 if g.area>15000 else 8))**2) for l in RD)","0 for l in [0])+max([math.exp(-(l.distance(Point(x,y))/9)**2) for l in RD]+[0])").replace("out=[]; T3=[]","out=[]; T3=[]; BB=g.boundary; shapely.prepare(BB)").replace("g.boundary.distance","BB.distance").replace("while len(tr_)<nt","while 0")
exec(L_)
def svg():
    ALL=[(n,p) for n,g in G.items() for p in g.geoms]; o='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 1000" font-family="Instrument Serif"><defs><radialGradient id="v" cx=".5" cy=".46" r=".78"><stop offset=".45" stop-color="#02070d" stop-opacity="0"/><stop offset="1" stop-color="#02070d" stop-opacity=".62"/></radialGradient><filter id="bl" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="16"/></filter></defs><rect width="1500" height="1000" fill="#0c2233"/>'
    # fondale a faccette: piu' chiaro vicino alle formazioni, nero nelle fosse
    st=24; pts=[(x+rng.uniform(-.34,.34)*st,y+rng.uniform(-.34,.34)*st) for y in np.arange(-24,1050,st*.87) for x in np.arange(-24,1550,st)]; P=np.array(pts)
    un=unary_union([p for n,p in ALL if n!='Lanternia']); shapely.prepare(un); la=unary_union([p for n,p in ALL if n=='Lanternia']); shapely.prepare(la)
    def dep(x,y): d=un.distance(Point(x,y)); e=la.distance(Point(x,y)); return .16*noise(x,y,120)+.10*noise(x+500,y,48)+.05*noise(x,y,22)+.62*math.exp(-d/34)-.42*math.exp(-e/46)
    h=np.array([dep(x,y) for x,y in P]); ramp=[(-.6,'#040a12'),(-.25,'#0a1a29'),(0,'#112d42'),(.25,'#1b4660'),(.5,'#2a677c'),(.8,'#3f8c96')]
    for t in Delaunay(P).simplices:
        z=h[t]*62; v1=np.array([*(P[t[1]]-P[t[0]]),z[1]-z[0]]); v2=np.array([*(P[t[2]]-P[t[0]]),z[2]-z[0]]); w=np.cross(v1,v2); w=w/np.linalg.norm(w); w=w if w[2]>0 else -w; e=h[t].mean()
        l=max(0,np.dot(w,np.array([-.5,-.55,.67])/.998)); c=hx(ramp[0][1])
        for (a0,c0),(a1,c1) in zip(ramp,ramp[1:]):
            if e>=a0: k=min(1,(e-a0)/(a1-a0)); c=hx(c0)*(1-k)+hx(c1)*k
        c=np.clip(c*(.5+.74*l),0,255); f='#%02x%02x%02x'%tuple(int(v) for v in c); q=P[t]; o+=f'<path d="M{q[0][0]:.0f} {q[0][1]:.0f}L{q[1][0]:.0f} {q[1][1]:.0f}L{q[2][0]:.0f} {q[2][1]:.0f}Z" fill="{f}" stroke="{f}" stroke-width=".8"/>'
    for n,g in G.items(): o+=f'<path d="{path(H0(g).simplify(3))}" fill="{P_[n][3]}" fill-opacity=".045" stroke="#cfe6ea" stroke-opacity=".22" stroke-width="1.500" stroke-dasharray="2 7" stroke-linecap="round"/>'
    for n,g in G.items():
        p=path(g); o+=f'<g id="{n}"><path d="{p}" fill="{P_[n][0]}" opacity=".55" filter="url(#bl)"/>'+land(n,g,9)
        k,nn=P_[n][5:]; q=g.buffer(-4); H=unary_union([q,H0(g).intersection(g.buffer(26))]) if k in('kelp','grass','fish','jelly','rock','lamp') else q; shapely.prepare(H); a0,b0,c0,d0=H.bounds; D=[]; tr=0
        while len(D)<nn and tr<5000:
            tr+=1; x,y=rs.uniform(a0,c0),rs.uniform(b0,d0)
            if H.contains(Point(x,y)) and all(math.hypot(x-u,(y-v)*1.3)>9 for u,v in D): D.append((x,y))
        for x,y in sorted(D,key=lambda t:t[1]): o+=f'<g transform="translate({x:.1f} {y-6 if q.contains(Point(x,y)) else y:.1f}) scale({rs.uniform(.95,1.45):.2f})">{deco(k,x,y,1)}</g>'
        o+='</g>'
    for _ in range(170): o+=f'<circle cx="{rs.uniform(0,1500):.0f}" cy="{rs.uniform(0,1000):.0f}" r="{rs.uniform(.6,1.8):.1f}" fill="#dff4f6" opacity="{rs.uniform(.1,.35):.2f}"/>'
    o+='<rect width="1500" height="1000" fill="url(#v)"/>'
    for n in G: x,y=label(n); o+=f'<text x="{x}" y="{y}" font-size="33" text-anchor="middle" fill="#f2fbfa" stroke="#06121c" stroke-opacity=".82" stroke-width="5.500" stroke-linejoin="round" paint-order="stroke" letter-spacing="1">{n}</text>'
    return o+'</svg>'
t=svg(); open('aby.svg','w').write(t); print(len(t)//1024,'KB'); FN='<meta charset=utf8><style>@font-face{font-family:"Instrument Serif";src:url(data:font/woff2;base64,'+f64('normal')+')}body{margin:0;background:#000}svg{display:block;width:100vw}</style>'
open('aby.html','w').write(FN+t)
