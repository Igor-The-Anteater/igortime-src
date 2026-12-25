import math,glob
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
_F={}
def font(f):
    if f not in _F:
        p=glob.glob(f'fn/node_modules/@fontsource/{f}/files/{f}-latin-[0-9]*-normal.woff2'); t=TTFont(sorted(p)[-1]); _F[f]=(t,t.getGlyphSet(),t.getBestCmap())
    return _F[f]
def put(n,f,w,mx,c,at,sp=0):
    """scrive n coi contorni del font: at(d)->(x,y,angolo) lungo una linea; w larghezza massima, mx altezza massima delle lettere"""
    t,gs,cm=font(f); G=[gs[cm[ord(ch)]] for ch in n]; adv=[g.width for g in G]; lo,hi=1e9,-1e9
    for g in G:
        b=BoundsPen(gs); g.draw(b); lo=min(lo,b.bounds[1]); hi=max(hi,b.bounds[3])
    k=min(mx/(hi-lo),(w-sp*(len(n)-1))/sum(adv)); tot=k*sum(adv)+sp*(len(n)-1); d=-tot/2; o=''
    for g,a in zip(G,adv):
        p=SVGPathPen(gs,lambda v:f'{v:.0f}'); g.draw(p); x,y,r=at(d+a*k/2)
        o+=f'<path transform="translate({x:.1f} {y:.1f}) rotate({r:.1f}) scale({k:.4f} {-k:.4f}) translate({-a/2:.0f} {-(hi+lo)/2:.0f})" d="{p.getCommands()}"/>'; d+=a*k+sp
    return f'<g fill="{c}">{o}</g>'
line=lambda x,y:(lambda d:(x+d,y,0))
def arc(cx,cy,r,top=1): return lambda d:(cx+r*math.sin(d/r),cy-(r*math.cos(d/r) if top else -r*math.cos(d/r)),math.degrees(d/r)*(1 if top else -1))
bann=lambda y:(lambda d:(100+d,y+20*(1-(d/86)**2)*.5,-math.degrees(math.atan(20*d/86**2))))
K='#10131f'
S={ # contorni 200x240
'classic':'M22 26 H178 V118 C178 172 146 206 100 226 C54 206 22 172 22 118 Z',
'round':'M30 24 H170 Q180 24 180 34 V140 C180 192 142 218 100 224 C58 218 20 192 20 140 V34 Q20 24 30 24 Z',
'peak':'M100 14 C122 30 150 36 178 34 V120 C178 174 146 206 100 226 C54 206 22 174 22 120 V34 C50 36 78 30 100 14 Z',
'oval':'M100 14 C152 14 180 62 180 120 C180 178 152 226 100 226 C48 226 20 178 20 120 C20 62 48 14 100 14 Z',
'wing':'M18 40 Q42 44 56 22 H144 Q158 44 182 40 C174 74 190 112 172 154 C158 190 128 206 100 226 C72 206 42 190 28 154 C10 112 26 74 18 40 Z',
'hex':'M100 14 L180 56 V160 L100 226 L20 160 V56 Z',
'pagoda':'M100 12 C116 32 150 44 186 42 C178 52 176 60 176 70 V140 C176 186 138 210 100 226 C62 210 24 186 24 140 V70 C24 60 22 52 14 42 C50 44 84 32 100 12 Z',
'flat':'M24 24 H176 V160 L100 226 L24 160 Z',
}
def mix(a,b,t): 
    h=lambda s:[int(s[i:i+2],16) for i in (1,3,5)]
    return '#%02x%02x%02x'%tuple(round(x+(y-x)*t) for x,y in zip(h(a),h(b)))
dk=lambda c,t=.22:mix(c,'#000000',t)
def div(k,a,b):
    R=lambda x,y,w,h,c:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'
    o=R(0,0,200,240,a)
    if k=='stripes': o+=''.join(R(x,0,20,240,b) for x in range(10,200,40))
    if k=='pale': o+=R(62,0,76,240,b)
    if k=='half': o+=R(100,0,100,240,b)
    if k=='hoops': o+=''.join(R(0,y,200,22,b) for y in range(28,240,44))
    if k=='sash': o+=f'<path d="M-10 60 L60 -10 L230 190 L160 260Z" fill="{b}"/>'
    if k=='chev': o+=f'<path d="M0 190 L100 110 L200 190 V240 L100 160 L0 240Z" fill="{b}"/>'
    if k=='rays': o+=''.join(f'<path d="M100 118 L{100+260*math.cos(t):.1f} {118+260*math.sin(t):.1f} L{100+260*math.cos(t+.196):.1f} {118+260*math.sin(t+.196):.1f}Z" fill="{b}"/>' for t in [i*math.pi/8 for i in range(16)])
    if k=='waves': o+=''.join(f'<path d="M-20 {y} q15 -14 30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0" fill="none" stroke="{b}" stroke-width="9"/>' for y in range(150,250,20))
    return o
def fit(n,w,mx): return min(mx,w/(len(n)*.50))
def text(n,x,y,w,mx,c,ex=''): 
    s=fit(n,w,mx); return f'<text x="{x}" y="{y+s*.35:.1f}" font-size="{s:.1f}" text-anchor="middle" fill="{c}" {ex}>{n}</text>'
def sym(n,a,b,k=K):  # disegno 100x100: a chiaro, b secondo tono
    L=f'stroke="{k}" stroke-width="4.500" stroke-linejoin="round" stroke-linecap="round"'
    P=lambda d,f='none',e='':f'<path d="{d}" fill="{f}" {L} {e}/>'
    l=lambda d,c=k,w=4.5:f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    st='q-7 -7 0 -14 t0 -14'
    return {
'tofu':''.join(l(f'M{x} 33 {st}',k,10)+l(f'M{x} 33 {st}',a,5) for x in(32,50,68))+P('M50 38 L88 54 L50 70 L12 54Z',a)+P('M12 54 L50 70 V98 L12 81Z',mix(a,k,.14))+P('M88 54 L50 70 V98 L88 81Z',mix(a,k,.3))+l('M23 72 v5 M39 79 v5',k,5)+l('M27 82 q4 5 9 3.500',k,3.5),
'silk':P('M4 34 C26 4 48 12 54 34 C60 56 78 62 96 38 V64 C78 92 50 88 42 60 C36 40 22 40 4 62Z',a)+l('M10 46 C24 26 40 28 47 46 C54 68 72 76 90 56',mix(a,k,.25),4)+P('M4 34 L-6 50 L4 62Z',b)+P('M96 38 L106 50 L96 64Z',b),
'shiso':P('M50 2 L57 13 L68 12 L69 23 L81 26 L78 37 L89 44 L82 53 L87 64 L76 67 L73 78 L61 77 L50 86 L39 77 L27 78 L24 67 L13 64 L18 53 L11 44 L22 37 L19 26 L31 23 L32 12 L43 13Z',a)+l('M50 16 V100',b,5)+l('M50 34 L33 24 M50 34 L67 24 M50 50 L27 41 M50 50 L73 41 M50 66 L32 60 M50 66 L68 60',b,4),
'mochi':P('M10 76 C10 56 28 50 50 50 C72 50 90 56 90 76 C90 92 72 96 50 96 C28 96 10 92 10 76Z',a)+P('M22 44 C22 28 34 22 50 22 C66 22 78 28 78 44 C78 56 66 60 50 60 C34 60 22 56 22 44Z',a)+l('M32 38 q4 -7 12 -8',mix(a,k,.18),4)+P('M50 22 C44 8 30 6 24 8 C28 20 40 24 50 22Z',b)+P('M50 22 C56 8 70 6 76 8 C72 20 60 24 50 22Z',b),
'ladle':P('M92 2 L98 8 L56 58 L46 50Z',b)+P('M6 58 H72 C72 82 58 94 39 94 C20 94 6 82 6 58Z',a)+P('M4 52 H74 V62 H4Z',mix(a,k,.15))+l('M16 72 q3 10 12 13','#ffffff',4),
'nori':f'<circle cx="50" cy="50" r="46" fill="{b}" {L}/><circle cx="50" cy="50" r="35" fill="#fffaf0" {L}/>'+''.join(f'<circle cx="{50+26*math.cos(t):.1f}" cy="{50+26*math.sin(t):.1f}" r="2.600" fill="#d9cfb8"/>' for t in [i*.52 for i in range(12)])+P('M50 34 L64 42 V58 L50 66 L36 58 V42Z',a)+l('M50 34 V50 L64 58 M50 50 L36 58',k,3.5),
'yuzu':f'<path d="M50 24 C78 22 94 40 92 62 C90 86 72 97 50 97 C28 97 10 86 8 62 C6 40 22 22 50 24Z" fill="{a}" {L}/>'+P('M52 22 C56 2 80 -4 94 4 C90 22 70 30 52 22Z',b)+l('M60 17 Q72 12 82 8',k,3)+l('M50 26 q-2 -9 -8 -13')+'<!--p-->'+''.join(f'<circle cx="{x}" cy="{y}" r="2.600" fill="{mix(a,k,.3)}"/>' for x,y in((28,60),(38,76),(60,82),(74,66),(52,58),(64,48)))+'<!--p-->'+l('M22 52 q4 -11 13 -14','#ffffff',4),
'beans':''.join(f'<g transform="translate({x} {y}) rotate({r})">'+P('M-21 0 C-21 -14 -10 -18 0 -12 C10 -18 21 -14 21 0 C21 12 12 17 0 17 C-12 17 -21 12 -21 0Z',a)+''+f'<circle cx="-7" cy="1" r="2.600" fill="{b}"/><circle cx="7" cy="1" r="2.600" fill="{b}"/>'+l('M-4 6 q4 4 8 0',b,3)+'</g>' for x,y,r in((50,22,-8),(24,66,-28),(76,66,28))),
'soy':P('M50 0 C62 24 80 40 80 60 C80 78 67 88 50 88 C33 88 20 78 20 60 C20 40 38 24 50 0Z',a)+l('M33 60 q1 13 12 16',b,5.5)+P('M8 92 Q20 82 30 92 Q40 102 50 92 Q60 82 70 92 Q80 102 92 92 V102 H8Z',a),
'jar':P('M26 22 H74 V34 C84 40 88 50 88 62 C88 84 76 97 50 97 C24 97 12 84 12 62 C12 50 16 40 26 34Z',a)+P('M20 10 H80 V24 H20Z',b)+P('M42 2 H58 V10 H42Z',b)+''.join(f'<path d="M{x} {y} q4 -7 8 0 q-4 7 -8 0Z" fill="{b}" stroke="{k}" stroke-width="2"/>' for x,y in((30,58),(46,50),(62,58),(38,72),(54,72),(46,86))),
'bowl':l('M92 0 L44 46',k,10)+l('M92 0 L44 46',b,5)+l('M100 14 L56 46',k,10)+l('M100 14 L56 46',b,5)+l('M18 50 q0 -18 12 -18 t12 18 q0 -14 11 -14 t11 14',k,10)+l('M18 50 q0 -18 12 -18 t12 18 q0 -14 11 -14 t11 14','#ffe08a',5.5)+P('M4 48 H96 C96 74 80 88 66 90 V98 H34 V90 C20 88 4 74 4 48Z',a)+l('M14 62 q8 -8 16 0 t16 0 t16 0 t16 0 t9 0',b,5),
'bell':P('M50 2 a9 9 0 1 1 -.1 0Z',b)+P('M22 84 C24 60 18 20 50 18 C82 20 76 60 78 84Z',a)+P('M14 80 H86 V94 H14Z',mix(a,k,.18))+l('M27 48 H73 M50 20 V48',mix(a,k,.4),4)+f'<circle cx="50" cy="63" r="8" fill="{b}" {L}/>'+l('M32 40 q1 -8 6 -12','#ffffff',4),
}[n]
def fc(x,y,s=1,m=1): return f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{K}" stroke-width="4" stroke-linecap="round"><circle cx="-9" cy="0" r="3.200" fill="{K}" stroke="none"/><circle cx="9" cy="0" r="3.200" fill="{K}" stroke="none"/><path d="{"M-5 7 q5 6 10 0" if m==1 else "M-6 6 h12 a6 7 0 0 1 -12 0Z" if m==2 else "M-4 9 h8"}" {"fill=%r"%"#d62839" if m==2 else ""} /></g>'
FACE={'mochi':fc(50,40,.95,3)+fc(50,74,1.15,1),'yuzu':fc(50,62,1.5,2),'tofu':'','beans':''}
def crest(i,name,sh,dv,c1,c2,sy,sa,sb,trim,lab,box,small=False,field2=None,labc=None,lbg=None,f='graduate',up=1,face=0,flat=0):
    SY=sym(sy,sa,sb)+(FACE.get(sy,'') if face else ''); SY=SY.replace('#ffffff','none') if flat else SY; SY=''.join(q for q in SY.split('<!--p-->')[::2]) if face else SY; cid=f'c{i}{"s" if small else ""}'; p=S.get(sh)
    f2=field2 or dk(c1,.18); x,y,w=box; g=lambda x,y,w:f'<g transform="translate({x} {y}) scale({w/100:.3f})">{SY}</g>'
    if sh=='ring':
        lab_=lbg or c2; tc=labc or c1; nm=name.upper() if up else name
        o=f'<circle cx="100" cy="120" r="97" fill="{K}"/><circle cx="100" cy="120" r="92" fill="{trim}"/><circle cx="100" cy="120" r="87" fill="{lab_}"/><circle cx="100" cy="120" r="{60 if not small else 78}" fill="{K}"/><clipPath id="{cid}"><circle cx="100" cy="120" r="{56 if not small else 74}"/></clipPath><g clip-path="url(#{cid})">{div(dv,c1,f2)}</g>'
        if small: return o+g(100-48,120-48,96)
        o+=g(x,y,w)+f''+put(nm,f,150,23,tc,arc(100,120,73.5),2.5)+put('TOFULAND',f,96,13,tc,arc(100,120,73.5,0),2)
        return o+''.join(f'<circle cx="{a}" cy="124" r="4.500" fill="{tc}"/>' for a in(27,173))
    o=f'<path d="{p}" fill="{K}" stroke="{K}" stroke-width="18" stroke-linejoin="round"/><path d="{p}" fill="{trim}" stroke="{trim}" stroke-width="10" stroke-linejoin="round"/><clipPath id="{cid}"><path d="{p}"/></clipPath><g clip-path="url(#{cid})">{div(dv,c1,f2)}'
    n=name.upper() if up else name; bg=lbg or c2; tc=labc or c1
    if not small:
        if lab=='top': o+=f'<rect x="0" y="0" width="200" height="66" fill="{bg}"/><rect x="0" y="64" width="200" height="5" fill="{K}"/>'+put(n,f,138,27 if up else 34,tc,line(100,46))
        if lab=='bottom': o+=f'<rect x="0" y="152" width="200" height="34" fill="{bg}"/><rect x="0" y="149" width="200" height="4" fill="{K}"/><rect x="0" y="185" width="200" height="4" fill="{K}"/>'+put(n,f,104 if sh in('flat','hex') else 120,22 if up else 29,tc,line(100,169))
    o+=f'</g><path d="{p}" fill="none" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>'
    if lab=='banner' and not small:
        o+=f'<path d="M2 160 L24 154 V188 L2 196 L11 178Z M198 160 L176 154 V188 L198 196 L189 178Z" fill="{dk(bg,.3)}" stroke="{K}" stroke-width="4" stroke-linejoin="round"/><path d="M14 152 Q100 172 186 152 V186 Q100 206 14 186Z" fill="{bg}" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>'
        o+=put(n,f,146,23 if up else 30,tc,bann(169))
    if small: x,y,w=100-52,58,104
    return o+g(x,y,w)
W='#F8F9FA'
D=[('Misoyama','classic','stripes','#D62839',W,'tofu',W,W,W,'top',(50,78,100),dict(f='luckiest-guy')),
('Kinuzawa','round','rays','#7B2CBF','#FFC93C','silk','#FFC93C','#c98f12','#FFC93C','banner',(38,36,124),dict(f='playfair-display',flat=1)),
('Shisoka','ring','plain','#FFC93C','#2A9D4B','shiso','#2A9D4B','#FFC93C','#FFC93C','',(47,65,106),dict(f='graduate')),
('Mochiura','peak','chev','#1B1B1E','#F77F00','mochi',W,'#F77F00','#F77F00','bottom',(48,40,104),dict(field2='#F77F00',f='chewy',face=1)),
('Dashiko','oval','hoops','#12B5A6','#1B1B1E','ladle',W,'#1B1B1E','#1B1B1E','banner',(44,36,112),dict(labc='#12B5A6',f='limelight',flat=1)),
('Norimura','ring','plain','#FFC93C','#14213D','nori','#FFC93C','#14213D','#FFC93C','',(38,58,124),dict(f='cinzel',flat=1)),
('Yuzuhama','wing','stripes','#F77F00',W,'yuzu','#FFC93C','#2A9D4B',W,'banner',(48,38,104),dict(field2=W,f='shrikhand',up=0,face=1)),
('Azukita','round','plain',W,'#7B2CBF','beans','#7B2CBF',W,'#7B2CBF','top',(40,78,120),dict(labc=W,f='fredoka')),
('Tamariki','flat','half','#48BFE3','#14213D','soy',W,'#48BFE3',W,'bottom',(51,32,98),dict(field2='#2f7fae',labc=W,f='righteous')),
('Gomazaki','hex','sash','#FF7EB6','#14213D','jar','#14213D','#FFFFFF','#14213D','bottom',(51,38,98),dict(field2='#ffc4dd',labc=W,f='lobster',up=0)),
('Udonoka','classic','waves','#2A9D4B',W,'bowl',W,'#D62839',W,'top',(43,76,110),dict(f='bangers')),
('Sobamori','pagoda','pale','#7A1631','#48BFE3','bell','#48BFE3','#FFC93C','#48BFE3','banner',(49,40,102),dict(field2='#4d0b1d',labc='#4d0b1d',f='pirata-one',up=0,flat=1))]
def svg(i,small=False):
    n,sh,dv,c1,c2,sy,sa,sb,tr,lab,box,kw=D[i]
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 0 212 240" font-family="Barlow Condensed" font-weight="800">{crest(i,n,sh,dv,c1,c2,sy,sa,sb,tr,lab,box,small,**kw)}</svg>'
if __name__=='__main__':
    H='<style>'+open('fonts.css').read()+'body{margin:0;width:1500px;background:#e9edf2;font-family:Inter;color:#10131f}h1{font:800 44px "Barlow Condensed";margin:0;padding:26px 40px 0}.g{display:grid;grid-template-columns:repeat(6,1fr);gap:18px 14px;padding:20px 34px}.g svg{width:100%}.s{display:flex;gap:16px;align-items:center;padding:6px 40px 30px}</style><h1>Tofuland</h1><div class="g">'+''.join(svg(i) for i in range(12))+'</div><div class="s">'+''.join(f'<div style="width:72px">{svg(i,True)}</div>' for i in range(12))+'</div><div class="s">'+''.join(f'<div style="width:32px">{svg(i,True)}</div>' for i in range(12))+'</div>'
    open('crest.html','w',encoding='utf8').write('<meta charset=utf8>'+H)
