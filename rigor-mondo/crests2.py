"""Stemmi di Archipelagia: 12 composizioni diverse per nazione"""
import json,math,re,openpyxl,sys,zlib
import crest as Q
from crest import K,S,div,dk,mix,font,line,arc,bann,SVGPathPen,BoundsPen
S.update({'dia':'M100 10 L188 118 Q190 122 188 126 L100 230 L12 126 Q10 122 12 118 Z','octa':'M62 16 H138 L186 66 V160 L138 220 H62 L14 160 V66 Z','swiss':'M20 24 Q60 36 100 20 Q140 36 180 24 V126 C180 178 144 204 100 226 C56 204 20 178 20 126 Z','spade':'M100 14 C130 14 180 30 180 92 C180 150 140 190 100 226 C60 190 20 150 20 92 C20 30 70 14 100 14 Z','square':'M34 24 H166 Q180 24 180 38 V192 Q180 206 166 206 H34 Q20 206 20 192 V38 Q20 24 34 24 Z'})
IC={p:json.load(open(f'fn/node_modules/@iconify-json/{n}/icons.json')) for p,n in(('g','game-icons'),('f','fluent-emoji-high-contrast'))}
W='#F8F9FA'
lum=lambda c:sum(int(c[i:i+2],16)*w for i,w in((1,.3),(3,.59),(5,.11)))/255
def put(n,f,w,mx,c,at,sp=0,ol=0,oc=K,ref=None):
    t,gs,cm=font(f); nn=''.join(ch if ord(ch) in cm else ch.upper() if ord(ch.upper()) in cm else ch.lower() for ch in n); G=[gs[cm[ord(ch)]] for ch in nn]; adv=[g.width for g in G]; lo,hi=1e9,-1e9
    for g in G:
        b=BoundsPen(gs); g.draw(b)
        if b.bounds: lo=min(lo,b.bounds[1]); hi=max(hi,b.bounds[3])
    k=min(mx/(hi-lo),(w-sp*(len(n)-1))/sum(adv)); d=-(k*sum(adv)+sp*(len(n)-1))/2; o=''
    for g,a in zip(G,adv):
        p=SVGPathPen(gs,lambda v:f'{v:.0f}'); g.draw(p); x,y,r=at(d+a*k/2)
        st=f' stroke="{oc}" stroke-width="{ol/k:.0f}" stroke-linejoin="round" paint-order="stroke"' if ol else ''
        o+=f'<path transform="translate({x:.1f} {y:.1f}) rotate({r:.1f}) scale({k:.4f} {-k:.4f}) translate({-a/2:.0f} {-(hi+lo)/2:.0f})" d="{p.getCommands()}"{st}/>'; d+=a*k+sp
    return f'<g fill="{c}">{o}</g>'
def icon(ref,cx,cy,w,c,c2,ol=8,oc=K,rot=0,flip=1):
    p,n=ref.split(':')
    if p=='h': body=Q.sym(n,c,c2); V=100; return f'<g transform="translate({cx} {cy}) rotate({rot}) scale({flip*w/V:.4f} {w/V:.4f}) translate(-50 -50)">{body}</g>'
    D=IC[p]; e=D['icons'][n]; V=e.get('width',D.get('width',32)); s=w/V
    return f'<g transform="translate({cx} {cy}) rotate({rot}) scale({flip*s:.4f} {s:.4f}) translate({-V/2} {-V/2})" color="{c}" fill="{c}" stroke="{oc}" stroke-width="{ol/s:.2f}" stroke-linejoin="round" paint-order="stroke">{e["body"]}</g>'
def ball(cx,cy,r,a=W,b=K):
    P=lambda R,o,n=5:[(cx+R*math.cos(o+i*2*math.pi/n),cy+R*math.sin(o+i*2*math.pi/n)) for i in range(n)]
    pt=lambda L:' '.join(f'{x:.1f},{y:.1f}' for x,y in L); o=-math.pi/2; i=f'b{abs(hash((cx,cy,r)))%99999}'
    s=f'<clipPath id="{i}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><circle cx="{cx}" cy="{cy}" r="{r}" fill="{a}"/><g clip-path="url(#{i})" fill="{b}" stroke="{b}" stroke-width="{r*.07:.1f}" stroke-linejoin="round"><polygon points="{pt(P(r*.36,o))}"/>'
    for k in range(5):
        t=o+k*2*math.pi/5; x,y=cx+r*.36*math.cos(t),cy+r*.36*math.sin(t); X,Y=cx+r*.72*math.cos(t),cy+r*.72*math.sin(t); s+=f'<path d="M{x:.1f} {y:.1f}L{X:.1f} {Y:.1f}"/>'
        q=[(cx+R*math.cos(t+d),cy+R*math.sin(t+d)) for R,d in((r*.72,0),(r*.9,.27),(r*1.2,.22),(r*1.2,-.22),(r*.9,-.27))]; s+=f'<polygon points="{pt(q)}"/>'
        u=t+math.pi/5; s+=f'<path d="M{cx+r*.9*math.cos(t+.27):.1f} {cy+r*.9*math.sin(t+.27):.1f}L{cx+r*.86*math.cos(u):.1f} {cy+r*.86*math.sin(u):.1f}L{cx+r*.9*math.cos(t+2*math.pi/5-.27):.1f} {cy+r*.9*math.sin(t+2*math.pi/5-.27):.1f}" fill="none"/>'
    return s+f'</g><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{K}" stroke-width="{max(3.5,r*.1):.1f}"/>'
def boot(cx,cy,w,a,b):  # scarpino coi tacchetti
    L=f'stroke="{K}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
    return f'<g transform="translate({cx} {cy}) scale({w/140:.3f}) translate(-70 -45)">'+''.join(f'<path d="M{x} 76 h14 l-3 14 h-8Z" fill="{b}" {L}/>' for x in(12,36,82,104))+f'<path d="M6 6 C14 14 30 14 42 4 C52 20 66 30 90 36 C116 42 134 50 134 66 C134 76 128 78 118 78 H14 C6 78 4 72 4 62Z" fill="{a}" {L}/><path d="M4 62 C40 70 90 70 134 66 C134 76 128 78 118 78 H14 C6 78 4 72 4 62Z" fill="{b}" {L}/><path d="M22 60 L46 26 L58 34 L36 62Z" fill="{b}"/><path d="M56 40 l9 -9 M67 46 l9 -10 M79 50 l8 -10" fill="none" {L}/></g>'
def base(sh,dv,c1,f2,trim,cid,inner=''):
    p=S[sh]; return f'<path d="{p}" fill="{K}" stroke="{K}" stroke-width="18" stroke-linejoin="round"/><path d="{p}" fill="{trim}" stroke="{trim}" stroke-width="10" stroke-linejoin="round"/><clipPath id="{cid}"><path d="{p}"/></clipPath><g clip-path="url(#{cid})">{div(dv,c1,f2)}{inner}</g><path d="{p}" fill="none" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>'
R=lambda x,y,w,h,c:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'
def ribbon(n,f,bg,tc,y=0): return f'<g transform="translate(0 {y})"><path d="M2 160 L24 154 V188 L2 196 L11 178Z M198 160 L176 154 V188 L198 196 L189 178Z" fill="{dk(bg,.3)}" stroke="{K}" stroke-width="4" stroke-linejoin="round"/><path d="M14 152 Q100 172 186 152 V186 Q100 206 14 186Z" fill="{bg}" stroke="{K}" stroke-width="4" stroke-linejoin="round"/>{put(n,f,146,24 if n.isupper() else 29,tc,bann(169))}</g>'
def make(name,code,c1,c2,ic,comp,sh,dv,f,low,cid,small=False):
    n=name if low else name.upper(); f2=dk(c1,.18) if lum(c1)>.12 else mix(c1,'#ffffff',.13)
    bg,tc=c2,c1
    if abs(lum(bg)-lum(tc))<.22: tc=W if lum(bg)<.6 else K
    a=c2; b=c1; con=abs(lum(c1)-lum(c2))<.25; a=W if con and lum(c1)<.6 else a
    two=dv.startswith('+'); dv=dv.lstrip('+'); f2=c2 if two else f2
    if two: a=W if lum(c2)<.75 and lum(c1)<.75 else K if lum(c1)>.75 or lum(c2)>.75 else W
    DK=lum(a)<.2
    I=lambda x,y,w,**k:icon(ic,x,y,w,a,b if ic[0]=='h' else a,**({**k,'ol':0} if DK and k.get('ol',8)<20 and ic[0]!='h' else k))
    OL=0 if DK else 9
    if small:
        if comp in'MLl': return base(sh if sh!='ring' else 'round',dv,c1,f2,c2,cid)+put(code if comp=='M' else name[0],f,142 if comp=='M' else 120,120,a,line(100,112),4 if DK and comp=='M' else 0,OL)
        if comp=='F': return I(100,120,176,ol=26,oc=c1 if abs(lum(c1)-lum(a))>.12 else W)+I(100,120,176,ol=10)
        if sh=='ring': return f'<circle cx="100" cy="120" r="97" fill="{K}"/><circle cx="100" cy="120" r="91" fill="{c2}"/><circle cx="100" cy="120" r="80" fill="{K}"/><clipPath id="{cid}"><circle cx="100" cy="120" r="76"/></clipPath><g clip-path="url(#{cid})">{div(dv,c1,f2)}</g>'+I(100,120,104)
        return base(sh,dv,c1,f2,c2,cid)+I(100,112 if sh!='dia' else 120,112 if sh not in('dia','spade') else 96)
    top=R(0,0,200,64,bg)+R(0,62,200,5,K); bot=R(0,152,200,36,bg)+R(0,149,200,4,K)+R(0,187,200,4,K)
    ty=44 if sh not in('pagoda','peak') else 50
    if sh=='ring':
        lb=bg; o=f'<circle cx="100" cy="120" r="97" fill="{K}"/><circle cx="100" cy="120" r="92" fill="{c1 if comp!="B" else c2}"/><circle cx="100" cy="120" r="87" fill="{lb}"/><circle cx="100" cy="120" r="60" fill="{K}"/><clipPath id="{cid}"><circle cx="100" cy="120" r="56"/></clipPath><g clip-path="url(#{cid})">{div(dv,c1,f2)}</g>'
        o+=ball(100,120,58)+I(100,120,64,ol=12) if comp=='B' else put(code,f,92,60,a,line(100,120),0,OL) if comp=='M' else I(100,120,80)
        nat=NAT[0]; return o+put(n,f,158,23,tc,arc(100,120,73.5),2.5)+put(nat if low else nat.upper(),f,104,13,tc,arc(100,120,73.5,0),2)
    B_=lambda inner='':base(sh,dv,c1,f2,c2,cid,inner)
    if comp=='I':  # simbolo e nome
        if LB[0]=='top': return B_(top)+put(n,f,136,27 if not low else 33,tc,line(100,ty))+I(100,132,98)
        if LB[0]=='bot': return B_(bot)+put(n,f,(88 if sh=='spade' else 104) if sh in('flat','hex','octa','spade','dia') else 120,23 if not low else 29,tc,line(100,170))+I(100,92,96 if sh!='dia' else 80)
        return B_()+I(100,92,104 if sh not in('spade','dia') else 90)+ribbon(n,f,bg,tc)
    if comp=='B': return B_(top)+put(n,f,136,27 if not low else 33,tc,line(100,ty))+I(100,103,62)+ball(100,176,37)
    if comp=='H': # mezzo pallone che sorge
        p=B_(f'<g>{ball(100,214,82)}</g>'); return p+I(100,82,84)+(put(n,f,132,24 if not low else 30,W,line(100,150),1,9))
    if comp=='S': return B_()+I(100,62,52)+boot(100,118,136,a,b if not two else c1)+ribbon(n,f,bg,tc)
    if comp=='M': return B_()+put(code,f,146 if sh!='dia' else 120,78,a,line(100,96),3 if DK else 1,OL)+I(100,170,48)
    if comp=='L': return B_(bot)+put(name[0],f,120,104,a,line(100,88),0,OL)+put(n,f,106 if sh in('flat','hex','octa','spade') else 122,22 if not low else 28,tc,line(100,170))
    if comp=='l': return B_()+put(name[0],f,130,140,a,line(100,116),0,OL)
    if comp=='F': return I(100,92,134,ol=38,oc=K+'')+I(100,92,134,ol=28,oc=c1 if abs(lum(c1)-lum(a))>.12 else W)+I(100,92,134,ol=10)+put(n,f,200,40 if not low else 50,c1 if lum(c1)<.8 else c2,line(100,204),1,18,oc=K)+put(n,f,200,40 if not low else 50,W if lum(c1)<.8 else c1,line(100,204),1,0)
    if comp=='R': return B_(top)+put(n,f,136,27 if not low else 33,tc,line(100,ty))+I(62,112,66,rot=-16)+I(138,112,66,rot=16,flip=-1)+ball(100,170,34)
    if comp=='W': # nome in diagonale
        ang=-28; r=math.radians(ang); at=lambda d:(100+d*math.cos(r),116+d*math.sin(r),ang)
        return B_(f'<g transform="rotate({ang} 100 116)">{R(-40,92,280,48,K)}{R(-40,96,280,40,bg)}</g>')+put(n,f,150,25 if not low else 31,tc,at)+I(66,62,58)+ball(134,172,30)
SER='playfair-display cinzel pirata-one limelight uncial-antiqua alfa-slab-one metamorphous abril-fatface germania-one stardos-stencil rye'.split()
FUN='luckiest-guy chewy shrikhand titan-one bangers lilita-one boogaloo knewave sigmar-one rammetto-one carter-one bowlby-one'.split()
NOR='graduate righteous fredoka lobster anton bebas-neue black-ops-one audiowide staatliches russo-one racing-sans-one pacifico ultra concert-one kaushan-script bungee'.split()
LOWF={'shrikhand','lobster','pirata-one','pacifico','kaushan-script','abril-fatface','boogaloo','uncial-antiqua','germania-one'}
SPEC={
'Tofuland':'h:tofu|I h:silk|I h:shiso|I h:mochi|F h:ladle|M h:nori|I h:yuzu|I h:beans|H h:soy|W h:jar|L h:bowl|S h:bell|I',
'Antaria':'g:ant|F g:dripping-honey|M g:bread-slice|S g:nest-eggs|H g:bee|I g:honeycomb|B f:cricket|W g:cube|L g:plant-seed|I g:mountain-cave|I g:queen-crown|I g:scarab-beetle|R',
'Kalimbia':'g:musical-keyboard|M f:long-drum|R g:xylophone|I g:toy-mallet|W g:gong|I g:djembe|F g:harp|I f:maracas|S g:toy-mallet|H g:drum|I g:jug|L g:maracas|B',
'Tubaland':'g:trumpet|R g:french-horn|B g:tuba|I f:drum|H g:ballerina-shoes|I g:boots|S g:tuba|M g:flying-flag|W g:musical-notes|l g:trumpet-flag|I g:pipe-organ|I f:musical-score|L',
'Shroomland':'g:mushroom-gills|I f:brown-mushroom|M g:grass|H f:wind-face|I g:fern|I g:mushrooms-cluster|B g:mushroom|S g:acorn|W g:spotted-mushroom|F g:stone-pile|L g:snail|I g:pine-tree|R',
'Fireflia':'f:glowing-star|W g:moon|I g:primitive-torch|R g:owl|F g:candle-flame|L g:big-wave|H f:red-paper-lantern|I f:butterfly|I g:small-fire|S g:palm-tree|B g:lotus|I f:high-voltage|M',
'Frostland':'g:snowflake-2|B f:castle|I g:mountains|H f:sled|S g:winter-gloves|I g:coffee-cup|M g:coffee-mug|L g:deer-head|I g:paw-print|F g:igloo|I g:berries-bowl|W g:ice-cream-cone|R',
'Radishia':'f:tomato|I g:corn|R g:cactus|F g:coffee-beans|M f:blossom|B g:potato|H f:pear|I g:pestle-mortar|I g:beet|W g:flower-twirl|l g:chili-pepper|S g:pie-slice|L',
'Gingera':'f:ginger-root|M g:flower-emblem|I f:package|L g:vanilla-flower|B f:hot-pepper|F g:peas|H f:teapot|I f:herb|I g:three-leaves|W f:cookie|I g:divided-spiral|R g:linden-leaf|S',
'Pistachia':'g:hexagonal-nut|L g:almond|B g:butter|I g:cubes|M g:cupcake|F f:teapot|I f:diamond-with-a-dot|W g:chestnut-leaf|I g:gingerbread-man|S g:crystal-growth|I f:pancakes|H f:chestnut|R',
'Lemonia':'g:cut-lemon|B g:shiny-apple|I f:kiwi-fruit|I g:grapes|H g:orange-slice|W g:cherry|R f:beans|L g:pineapple|F f:avocado|I g:coconuts|S f:strawberry|I f:eye|M',
'Riceland':'g:bowl-of-rice|I f:sheaf-of-rice|R g:stairs|H f:rice-ball|M g:monstera-leaf|I f:dango|W g:noodles|S f:burrito|L g:brick-pile|l g:pestle-mortar|I g:high-grass|B g:shrimp|F'}

SPEC.update({
'Corallia':'g:coral|I f:rock|M g:coral|L g:tropical-fish|F f:fish|H g:fish-monster|I g:pipes|W f:fish|R g:sea-urchin|I f:coral|I g:fishbone|S g:ring|B',
'Kelpia':'g:algae|I g:vine-leaf|R g:monstera-leaf|W g:lotus|I f:herb|H g:drop|M g:fern|F g:solid-leaf|L g:oak-leaf|S f:four-leaf-clover|I g:snowflake-1|B g:raft|I',
'Pearlia':'g:oyster-pearl|I g:scallop|F f:oyster|S g:mussel|W g:gold-shell|I g:sewed-shell|M g:spiral-shell|L f:spiral-shell|H g:twin-shell|R g:spiked-shell|I g:nautilus-shell|B g:mineral-pearls|l',
'Lanternia':'g:angler-fish|F g:sea-dragon|I g:needle-jaws|H g:diving-helmet|I g:sea-serpent|W g:eyeball|L f:fish|M g:candle-light|R g:submarine|I g:radar-sweep|B f:fish|S f:eye|l',
'Medusia':'g:jellyfish|I f:jellyfish|M g:small-fishing-sailboat|W g:flower-emblem|B f:jellyfish|F g:hydra|I g:linked-rings|S f:rainbow|H g:spark-spirit|L g:jelly|I g:spinning-ribbons|I g:floating-tentacles|R',
'Tentacula':'g:octopus|I g:squid|R f:squid|S g:spiral-tentacle|I g:paper-boat|W g:divided-spiral|L g:kraken-tentacle|H g:ammonite|I g:giant-squid|F g:quill-ink|M g:squid-head|B g:knot|I',
'Whalia':'g:whale-tail|F g:sperm-whale|I f:whale|M f:dolphin|R g:unicorn|W f:whale|L g:walrus-head|I g:juggling-seal|I g:sound-waves|H f:shrimp|S g:walrus-head|I f:spouting-whale|I',
'Sharkonia':'g:hammer-drop|L f:shark|S g:manta-ray|I g:serrated-slash|M g:shark-jaws|F f:shark|R f:diamond-suit|H g:tiger-head|I g:sperm-whale|W g:shark-fin|I g:fishing-hook|I g:manta-ray|B',
'Crabia':'f:lobster|I g:crab|S g:lamellar|L g:beetle-shell|M f:shrimp|R g:sad-crab|F f:fried-shrimp|H g:crab-claw|I g:volcano|W g:crab|B f:violin|I g:zigzag-leaf|l',
'Ventia':'g:wave-surfer|L g:flame|B g:anvil|I g:gold-bar|S g:nested-hexagons|M g:crystal-growth|I g:smoking-volcano|H g:volcano|W f:crab|R g:floating-crystal|I g:stone-tower|I g:boiling-bubbles|F',
'Anchovia':'f:fish|I g:double-fish|R g:circling-fish|B g:fish-scales|M f:fishing-pole|L g:fish-escape|H g:eel|I f:fish|W f:fishing-pole|I g:flying-trout|l g:canned-fish|S g:school-of-fish|F',
'Seahorsia':'g:seahorse|F g:sea-star|B g:grass|H g:snake-spiral|W g:sea-urchin|I g:sea-dragon|I g:leaf-swirl|S g:snail|I g:trident|R g:mermaid|I g:caterpillar|M g:bubbles|L',
'Photonia':'g:prism|I g:sunbeams|H f:light-bulb|S g:striped-sun|M g:magnifying-glass|W g:mirror-mirror|I g:laser-blast|R g:wave-crest|L g:return-arrow|l f:rainbow|F g:convergence-target|B g:light-sabers|I',
'Quarkia':'g:orbital|B g:molecule|I g:orbital-rays|H g:atom-core|M g:atom|F f:comet|W g:transportation-rings|L f:heart-with-arrow|I g:spinning-top|R g:coinflip|I g:divergence|S g:schrodingers-cat-alive|I',
'Gravitonia':'g:mesh-ball|I g:pendulum-swing|W f:ringed-planet|H f:water-wave|M g:perpendicular-rings|I f:hourglass-not-done|R g:weight-scale|L g:shiny-apple|F g:sound-waves|S g:spinning-top|I g:clockwise-rotation|B f:balance-scale|I',
'Cometia':'f:comet|F g:fireball|B f:high-voltage|S g:asteroid|I g:flame|H g:rock|M f:sparkles|R g:falling-star|I g:comet-spark|W f:backpack|I g:falling-rocks|L g:meteor-impact|l',
'Nebulia':'f:cloud|I g:ancient-columns|I g:rose|B f:star|M g:gooey-molecule|W f:balloon|S g:fog|H g:caterpillar|L f:butterfly|F g:concentric-crescents|I g:spinning-ribbons|R g:drop|l',
'Pulsaria':'g:heart-beats|I f:satellite-antenna|R f:magnet|F g:galaxy|B g:radar-dish|I g:static-waves|M g:spinning-blades|H g:gears|S g:sound-waves|L g:lightning-trio|W g:lighthouse|I g:round-knob|l',
'Stellaria':'g:polar-star|M f:horse|R f:star|H g:bow-arrow|I g:eagle-emblem|I g:lion|F g:lyre|I g:barbed-star|B g:sea-star|L g:bull|S g:stars-stack|W g:flat-star|l',
'Eclipsia':'f:sun|B f:crescent-moon|I g:star-altar|L g:polar-star|W g:sun|F f:full-moon|M g:eclipse-flare|I g:sunrise|H g:hills|I f:rainbow|S f:cloud|l g:sun|R',
'Auroria':'g:theater-curtains|I g:elven-castle|I f:wind-face|W g:arch-bridge|H f:mountain|M g:vortex|B g:ballerina-shoes|S g:waterfall|I g:focused-lightning|R g:sun-cloud|L g:north-star-shuriken|F g:windy-stripes|l',
'Ringia':'g:ringed-planet|F g:jupiter|I f:full-moon|L g:planet-core|W g:moon-orbit|H g:linked-rings|R f:growing-heart|S g:winged-arrow|M f:trident-emblem|I g:trophy-cup|B f:spiral-shell|I g:moon|l',
'Singularia':'f:new-moon|I g:divided-spiral|B g:vortex|H g:magic-portal|F f:red-question-mark|I f:infinity|W g:ring|l g:noodles|M g:planet-core|I g:galaxy|R g:stairs|S g:silence|I',
'Ideonia':'g:cube|I g:crystal-ball|H g:triangle-target|L g:great-pyramid|W g:spiral-shell|I f:snowflake|B g:moebius-triangle|M f:compass|R g:flat-star|I g:cave-entrance|S f:triangular-ruler|I f:doughnut|F',
})
CONF={'Archipelagia':list(SPEC)[:12],'Abyssia':list(SPEC)[12:24],'Hyperurania':list(SPEC)[24:]}
SHP='classic round ring peak oval swiss wing flat octa hex pagoda spade square'.split(); DV='stripes plain rays half hoops sash chev waves pale +half +stripes +sash'.split()
NAT=['']; LB=['']
def rows():
    T=list(openpyxl.load_workbook('squadre_e_nazioni.xlsx')['Teams'].values)[1:]; by={}
    for r in T: by.setdefault(r[1],[]).append(r)
    return by
def nation(n,small=False,by=None):
    by=by or rows(); z=list(SPEC).index(n); NAT[0]=n; out=[]; sr=SER[z%11:]+SER[:z%11]; fn=FUN[(z*5)%12:]+FUN[:(z*5)%12]; nr=NOR[(z*5)%16:]+NOR[:(z*5)%16]; used=[]
    for i,(r,sp) in enumerate(zip(by[n],SPEC[n].split())):
        if n=='Tofuland' and i in(0,1,2,3,5,6,11): out.append(Q.svg(i,small).replace('viewBox="-6 0 212 240"','viewBox="-8 -2 216 244"')); continue
        ic,co=sp.split('|'); c1,c2=[x.rsplit(' ',1)[1] for x in r[6:8]]
        pool=fn if co in'SF' or (co in'HI' and i%2==0) else sr if co in'Ll' or (co=='I') else nr
        if co in 'BM' : pool=nr
        f=next(x for x in pool+nr+sr+fn if x not in used and not(co in'MW' and x in LOWF) and not(co=='l' and x in('germania-one','uncial-antiqua','pirata-one'))); used.append(f)
        k=(i*5+z*3)%13; sh=SHP[k]
        if co in 'HRSWL' and sh in('ring','spade','hex','dia'): sh=['classic','round','swiss','square'][(i+z)%4]
        if co=='B' and sh not in('classic','round','swiss','ring','peak'): sh=['ring','classic','round'][z%3]
        if co=='M' and sh in('pagoda','wing'): sh='octa'
        if co in'RHWS' and sh in('oval','octa','flat'): sh='classic' if i%2 else 'round'
        LB[0]={'classic':'top','round':'ban','peak':'bot','oval':'ban','swiss':'ban','wing':'ban','flat':'top','octa':'bot','hex':'bot','pagoda':'ban','spade':'bot','square':'bot'}.get(sh,'')
        if co in'BR' and sh=='swiss': sh='classic'
        dv=DV[(i*7+z*5)%12]
        if co in'HWS' and dv in('sash','+sash','chev','+half'): dv='stripes' if i%2 else 'rays'
        if co in'MLl' and dv[0]=='+' : dv=['sash','half','hoops'][i%3]
        if dv=='+stripes' and co!='I': dv='stripes'
        out.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-8 -2 216 244">{make(r[3],r[4],c1,c2,ic,co,sh,dv,f,f in LOWF,f"{n[:4]}{i}{"s" if small else ""}",small)}</svg>')
    return out
if __name__=='__main__':
    by=rows(); css='<meta charset=utf8><style>'+open('fonts.css').read()+'body{margin:0;background:#e9edf2;color:#10131f}h2{font:800 30px "Barlow Condensed";margin:0;padding:16px 26px 0}.g{display:grid;grid-template-columns:repeat(12,1fr);gap:10px;padding:8px 20px}.g svg{width:100%}</style>'
    for c,L in CONF.items():
        for k in(0,1): open(f'st_{c}_{k+1}.html','w').write(css+''.join(f'<h2>{n}</h2><div class="g">{"".join(nation(n,False,by))}</div>' for n in L[k*6:k*6+6]))
