import math,random,json,openpyxl,crest
from shapely.geometry import Polygon,Point,MultiPolygon
from shapely.ops import unary_union
random.seed(11); K='#10131f'
T=list(openpyxl.load_workbook('squadre_e_nazioni.xlsx')['Teams'].values)[1:]
cities={}
for r in T: cities.setdefault(r[1],[]).append(r[3])
def rough(pts,amp=.16,it=4):
    if hasattr(pts,'exterior'):
        r=pts.exterior; k=max(6,int(r.length/24)); h=pts.interiors; q=rough([r.interpolate(i/k,normalized=True).coords[0] for i in range(k)],amp,it); return q.difference(unary_union([Polygon(x) for x in h])) if h else q
    for _ in range(it):
        o=[]
        for i,(x,y) in enumerate(pts):
            u,v=pts[(i+1)%len(pts)]; d=math.hypot(u-x,v-y); t=random.uniform(.4,.6); k=random.gauss(0,amp)*d
            o+=[(x,y),(x+(u-x)*t-(v-y)/max(d,1e-6)*k,y+(v-y)*t+(u-x)/max(d,1e-6)*k)]
        pts=o; amp*=.85
    p=Polygon(pts).buffer(0); return max(p.geoms,key=lambda g:g.area) if isinstance(p,MultiPolygon) else p
def blob(x,y,r,n=7,e=1): return [(x+r*random.uniform(.75,1.2)*math.cos(a),y+r*e*random.uniform(.75,1.2)*math.sin(a)) for a in [i*2*math.pi/n for i in range(n)]]
from shapely import affinity as AF
def ell(x,y,rx,ry,rot=0): return AF.rotate(AF.scale(Point(x,y).buffer(1,16),rx,ry),rot)
def U(*g,r=0): 
    u=unary_union([x if not isinstance(x,list) else Polygon(x) for x in g]); return u.buffer(r).buffer(-2*r).buffer(r) if r else u
I={
'Antaria':[Polygon([(556, 452), (590, 392), (640, 358), (706, 352), (752, 372), (812, 368), (852, 392), (880, 442), (918, 468), (890, 506), (848, 520), (820, 556), (776, 576), (724, 572), (700, 540), (642, 546), (592, 528), (562, 496)]),ell(860,372,13,10),ell(898,384,10,8)],
'Kalimbia':[Polygon([(704, 650), (722, 628), (744, 662), (766, 622), (794, 616), (806, 650), (834, 614), (866, 622), (884, 656), (902, 696), (886, 746), (858, 780), (846, 828), (808, 872), (774, 858), (752, 808), (728, 772), (722, 720), (700, 690)]),ell(936,640,12,16)],
'Tubaland':[Polygon([(612,272),(640,214),(676,234),(694,178),(730,206),(764,168),(782,222),(836,214),(812,262),(842,306),(784,296),(752,336),(724,296),(676,326),(664,284)]),ell(588,206,17,13),ell(862,176,14,11)],
'Shroomland':[Polygon([(96, 232), (122, 176), (176, 146), (236, 150), (262, 124), (326, 140), (356, 172), (402, 186), (418, 236), (384, 262), (366, 290), (322, 300), (316, 340), (330, 372), (296, 408), (258, 402), (232, 360), (204, 340), (196, 296), (150, 286), (118, 266)]),ell(92,128,22,15),ell(436,150,19,14),ell(140,356,20,14)],
'Fireflia':[ell(1348,768,66,54),ell(1262,722,34,17,28),ell(1436,716,36,17,-28),ell(1246,820,14,11),ell(1448,824,17,12),ell(1392,868,14,11),ell(1310,878,10,8)],
'Frostland':[U(*[ell(560+34*math.cos(t),98+30*math.sin(t),27,24) for t in [i*math.pi/3 for i in range(6)]],ell(560,98,40,36)),ell(646,136,12,9)],
'Radishia':[Polygon([(300, 446), (332, 440), (364, 464), (378, 498), (414, 516), (446, 538), (464, 562), (436, 566), (402, 552), (352, 538), (318, 512), (298, 480)]),ell(462,498,12,10)],
'Gingera':[Polygon([(956, 420), (990, 396), (1024, 408), (1062, 386), (1104, 410), (1100, 450), (1120, 480), (1084, 500), (1068, 548), (1040, 592), (1014, 586), (1004, 540), (978, 520), (980, 478), (952, 456)]),ell(1034,592,15,12)],
'Pistachia':[Polygon([(892, 262), (908, 206), (956, 186), (972, 140), (1040, 132), (1084, 104), (1150, 116), (1202, 100), (1266, 126), (1310, 160), (1296, 206), (1240, 214), (1190, 234), (1244, 252), (1270, 284), (1232, 322), (1180, 334), (1160, 366), (1104, 362), (1066, 346), (1010, 362), (964, 336), (912, 318)]),ell(1318,128,17,13),ell(890,122,16,11)],
'Lemonia':[Polygon([(388, 644), (420, 604), (462, 598), (486, 618), (540, 626), (562, 670), (598, 696), (584, 742), (536, 776), (520, 820), (478, 846), (462, 892), (470, 928), (440, 942), (416, 906), (420, 850), (394, 800), (380, 744), (362, 700)]),ell(342,664,14,18),ell(372,928,13,11)],
'Riceland':[ell(1182,470,17,44,-14),ell(1236,506,16,40,12),ell(1172,566,36,16,18),ell(1258,590,42,16,-10),ell(1204,632,36,14,-6),ell(1300,548,14,24,20)],
'Tofuland':[Polygon(p) for p in ([(1388,222),(1426,214),(1446,246),(1434,286),(1396,282)],[(1402,300),(1450,302),(1466,348),(1442,380),(1400,366)],[(1366,386),(1418,390),(1426,428),(1394,456),(1354,438)],[(1312,462),(1364,460),(1378,498),(1344,522),(1306,504)])],
}
C={'Antaria':'#e9b949','Kalimbia':'#e07a4f','Tubaland':'#8e7cc3','Shroomland':'#5fa463','Fireflia':'#4c6fb1','Frostland':'#eef6fb','Radishia':'#d96a8c','Gingera':'#e39a35','Pistachia':'#a9c26b','Lemonia':'#f2d64b','Riceland':'#5cc09a','Tofuland':'#f3e3c3'}
mix=lambda a,b,t:'#%02x%02x%02x'%tuple(round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t) for i in(1,3,5))
G={n:unary_union([rough(p,.09 if n=='Tofuland' else .1 if p.area<4000 else .15,3) for p in ps]) for n,ps in I.items()}
ns=list(G)
for i,a in enumerate(ns):
    for b in ns[i+1:]:
        d=G[a].distance(G[b])
        if d<16: print('vicine',a,b,round(d,1)); G[b]=G[b].difference(G[a].buffer(16))
def path(g):
    o=''
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        for r in [p.exterior,*p.interiors]:
            c=list(r.coords)[:-1]; m=[((c[i][0]+c[(i+1)%len(c)][0])/2,(c[i][1]+c[(i+1)%len(c)][1])/2) for i in range(len(c))]
            o+=f'M{m[-1][0]:.1f} {m[-1][1]:.1f}'+''.join(f'Q{c[i][0]:.1f} {c[i][1]:.1f} {m[i][0]:.1f} {m[i][1]:.1f}' for i in range(len(c)))+'Z'
    return o
L=f'stroke="{K}" stroke-width="1.500" stroke-linejoin="round" stroke-linecap="round"'
def ic(k):  # piccoli disegni ~20x20, base in 0,0
    P=lambda d,f:f'<path d="{d}" fill="{f}" {L}/>'
    return {
 'tofu':P('M0 -14 L9 -10 L0 -6 L-9 -10Z','#fff')+P('M-9 -10 L0 -6 V4 L-9 0Z','#e6dcc8')+P('M9 -10 L0 -6 V4 L9 0Z','#cbbd9f'),
 'hill':P('M-12 0 C-9 -14 -4 -20 0 -20 C4 -20 9 -14 12 0Z','#b98436')+P('M-3.500 0 v-4 a3.500 3.500 0 0 1 7 0 v4Z',K),
 'acacia':P('M-1.500 0 V-10 H1.500 V0Z','#7a4d2a')+P('M-13 -10 C-10 -20 10 -20 13 -10Z','#6b9a3c'),
 'drum':P('M-8 -14 L-5 0 H5 L8 -14Z','#8c3b1f')+f'<ellipse cy="-14" rx="8" ry="3" fill="#fff3dc" {L}/>',
 'tuba':P('M-9 -20 H9 C8 -12 3 -10 3 -4 a5 5 0 1 1 -8 4 V-6 C-5 -12 -8 -14 -9 -20Z','#ffc93c'),
 'castle':P('M-9 0 V-12 H-5 V-9 H-2 V-16 L0 -22 L2 -16 V-9 H5 V-12 H9 V0Z','#fff'),
 'mush':P('M-3 0 V-9 H3 V0Z','#fff')+P('M-11 -8 C-10 -20 10 -20 11 -8Z','#d62839')+'<circle cx="-4" cy="-13" r="1.800" fill="#fff"/><circle cx="4" cy="-12" r="1.800" fill="#fff"/>',
 'pine':P('M0 -22 L8 -10 H4 L10 0 H-10 L-4 -10 H-8Z','#2f7a45'),
 'lamp':P('M-6 -16 H6 L8 -4 H-8Z','#ffe27a')+P('M-7 -4 H7 V0 H-7Z','#d62839')+P('M-4 -19 H4 V-16 H-4Z','#d62839')+'<circle cy="-10" r="11" fill="#ffe27a" opacity=".3"/>',
 'palm':P('M-1.500 0 C0 -8 0 -10 1 -14 L3 -14 C3 -8 2 -4 1.500 0Z','#8a5a33')+P('M2 -14 C-6 -20 -10 -16 -12 -11 C-6 -14 -2 -14 2 -14 C2 -22 8 -22 13 -14 C8 -16 5 -15 2 -14Z','#3f9b57'),
 'igloo':P('M-11 0 a11 11 0 0 1 22 0Z','#cfe8f6')+P('M-3.500 0 v-3 a3.500 3.500 0 0 1 7 0 v3Z',K),
 'ice':P('M-10 0 L-2 -18 L3 -9 L6 -13 L12 0Z','#fff')+P('M-2 -18 L3 -9 L0 -10 L-5 -9Z','#a9d8ef'),
 'radish':P('M0 2 C-9 -3 -9 -13 0 -13 C9 -13 9 -3 0 2Z','#ffd3e0')+P('M0 -13 C-7 -15 -7 -20 -5 -22 C-1 -20 0 -17 0 -13 C0 -17 1 -20 5 -22 C7 -20 7 -15 0 -13Z','#3f9b57'),
 'pepper':P('M-7 -16 C2 -16 9 -8 9 2 C3 -1 -7 -4 -7 -16Z','#d62839')+P('M-7 -16 l-2 -5','none'),
 'dome':P('M-9 0 V-7 H9 V0Z','#fff3dc')+P('M-8 -7 C-9 -15 -3 -16 0 -21 C3 -16 9 -15 8 -7Z','#c8553d'),
 'nut':P('M-9 -7 C-7 -16 7 -16 9 -7 C6 2 -6 2 -9 -7Z','#e9d8ab')+P('M-6 -7 C-3 -12 4 -12 7 -7 C3 -4 -3 -4 -6 -7Z','#6aa84f'),
 'mount':P('M-14 0 L-3 -20 L3 -10 L7 -15 L15 0Z','#93a07a')+P('M-3 -20 L1 -13 L-3 -14 L-7 -12Z','#fff'),
 'lemon':P('M-11 -7 C-8 -15 8 -15 11 -7 C8 1 -8 1 -11 -7Z','#fff06a')+P('M9 -12 C10 -18 15 -19 18 -18 C17 -13 14 -11 9 -12Z','#3f9b57'),
 'ande':P('M-13 0 L-5 -19 L1 -8 L5 -14 L13 0Z','#c79a3a')+P('M-5 -19 L-2 -13 L-8 -12Z','#fff'),
 'rice':P('M-12 0 H12 L10 -5 H-10Z','#8ed3a8')+P('M-9 -5 H9 L7 -10 H-7Z','#5fb884')+P('M-6 -10 H6 L4 -14 H-4Z','#3d9a68'),
 'pago':P('M-6 0 V-5 H6 V0Z','#fff')+P('M-11 -5 L-7 -10 H7 L11 -5Z','#d62839')+P('M-8 -10 L-4 -15 L0 -19 L4 -15 L8 -10Z','#d62839')}[k]
IC={'Tofuland':'tofu pago','Antaria':'hill acacia acacia','Kalimbia':'drum acacia','Tubaland':'tuba castle','Shroomland':'mush pine pine','Fireflia':'lamp palm','Frostland':'igloo ice','Radishia':'radish pepper','Gingera':'pepper dome','Pistachia':'nut mount dome','Lemonia':'lemon ande palm','Riceland':'rice palm'}
def spots(g,n,d,m,avoid=(),tries=6000):
    a,b,c,e=g.bounds; q=g.buffer(-m); o=[]
    while tries and len(o)<n:
        tries-=1; p=(random.uniform(a,c),random.uniform(b,e))
        if q.contains(Point(p)) and all(math.hypot(p[0]-u,p[1]-v)>d for u,v in [*o,*avoid]): o.append(p)
    return o
LAB={'Pistachia':(1090,186,'middle'),'Kalimbia':(806,730,'middle'),'Tofuland':(1412,204,'middle'),'Radishia':(400,462,'start'),'Riceland':(1240,682,'middle'),'Frostland':(640,92,'start'),'Tubaland':(596,304,'end')}
city={}
for n,g in G.items():
    d=math.sqrt(g.area/12)*.95; s=[]
    while len(s)<12 and d>3: s=spots(g,12,d,(7 if n=='Tofuland' else 4),(),2500); d*=.92
    s.sort(key=lambda p:p[1])
    assert len(s)==12,n; city[n]=s
json.dump({n:[[round(x,1),round(y,1)] for x,y in s] for n,s in city.items()},open('city.json','w'))
def svg(view='0 0 1500 1000',zoom=None):
    allp=' '.join(path(g) for g in G.values())
    o=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}" font-family="Barlow Condensed" font-weight="800"><defs><radialGradient id="sea" cx=".48" cy=".48" r=".8"><stop offset="0" stop-color="#2fa9c9"/><stop offset=".6" stop-color="#1c86b3"/><stop offset="1" stop-color="#125a8c"/></radialGradient></defs><rect x="-300" y="-300" width="2200" height="1700" fill="url(#sea)"/>'
    random.seed(4); late=[]
    for _ in range(90):
        x,y=random.uniform(0,1500),random.uniform(0,1000)
        if all(g.distance(Point(x,y))>42 for g in G.values()): o+=f'<path d="M{x:.0f} {y:.0f} q6 -6 12 0 t12 0" fill="none" stroke="#fff" stroke-opacity=".2" stroke-width="2.500" stroke-linecap="round"/>'
    for w,c,a in((62,'#4fc3d6',.28),(38,'#7fdbe0',.38),(18,'#c4f2ea',.65)): o+=f'<path d="{allp}" fill="none" stroke="{c}" stroke-opacity="{a}" stroke-width="{w}" stroke-linejoin="round"/>'
    for n,g in G.items():
        c=C[n]; P=path(g); random.seed(n)
        o+=f'<g id="{n}"><path d="{P}" transform="translate(0 7)" fill="{mix(c,K,.55)}" stroke="{K}" stroke-width="5" stroke-linejoin="round"/><path d="{P}" fill="{c}" stroke="{K}" stroke-width="5" stroke-linejoin="round"/><clipPath id="k{n}"><path d="{P}"/></clipPath><g clip-path="url(#k{n})"><path d="{P}" fill="none" stroke="{mix(c,"#fff4d6",.6)}" stroke-width="13" stroke-linejoin="round"/>'
        for x,y in spots(g,int(g.area/5200)+1,46,18): 
            r=random.uniform(16,34); o+=f'<path d="{path(Polygon(blob(x,y,r,8,.6)))}" fill="{mix(c,K,.12)}" opacity=".7"/>'
        if n in('Shroomland','Pistachia','Antaria'):
            for x,y in spots(g,3 if n=='Shroomland' else 1,60,34): o+=f'<path d="{path(rough(blob(x,y,15,7,.6),.1,2))}" fill="#3fb3d0" stroke="{K}" stroke-width="2.500"/>'
        o+='</g>'
        q=g.representative_point() if n not in LAB else None
        cx,cy=(g.centroid.x,g.centroid.y); av=[] if n in LAB and n not in('Pistachia','Kalimbia') else [(LAB[n][0]+k,LAB[n][1]-8) if n in LAB else (cx+k,cy) for k in(-70,-45,-20,0,20,45,70)]
        ks=IC[n].split(); big=1.25 if g.area>25000 else .95 if g.area>9000 else .72
        sp=sorted(spots(g,int(min(22,g.area/2300))+3,30*big,13*big,av+(city[n] if zoom else [])),key=lambda p:p[1])
        for j,(x,y) in enumerate(sp): o+=f'<g transform="translate({x:.1f} {y+8*big:.1f}) scale({big})">{ic(ks[j%len(ks)])}</g>'
        if zoom:
            for (x,y),nm in zip(city[n],cities[n]):
                if n==zoom:
                    k=cities[n].index(nm); left=x<g.centroid.x-6 if n!='Tofuland' else x<min((p.centroid.x for p in g.geoms if p.buffer(3).contains(Point(x,y))),default=x)
                    late.append(f'<g transform="translate({x-9:.1f} {y-10:.1f}) scale(.085)">{crest.svg(k,True).replace("<svg ","<svg width=212 height=240 ").replace("width=212","width=\'212\'").replace("height=240","height=\'240\'")}</g><text x="{x-10 if left else x+10:.1f}" y="{y+3:.1f}" text-anchor="{"end" if left else "start"}" font-size="9.500" fill="{K}" stroke="#fff" stroke-width="2.600" paint-order="stroke" stroke-linejoin="round">{nm}</text>')
        else:
            x,y,a=LAB.get(n,(cx,cy+9,'middle')); s=34 if g.area>40000 else 28
            o+=f'<text x="{x:.0f}" y="{y:.0f}" font-size="{s}" text-anchor="{a}" fill="#fff" stroke="{K}" stroke-width="7" stroke-linejoin="round" paint-order="stroke" letter-spacing="1">{n.upper()}</text>'
        o+='</g>'
    return o+''.join(late)+'</svg>'
F='<meta charset=utf8><style>'+open('fonts.css').read()+'body{margin:0;background:#125a8c}svg{display:block;width:100vw}</style>'
open('map.html','w').write(F+svg()); open('zoom.html','w').write(F+svg('1170 208 480 320','Shroomland' if 0 else 'Tofuland'))
print({n:round(g.area/1000) for n,g in G.items()})
