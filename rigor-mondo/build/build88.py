s=open('/home/claude/v88/v83.html').read();m="/* <<<V83 */";assert s.count(m)==1
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:110]);s=s.replace(a,b)
R("s=window.RC&&RC.user&&RC.user.displayName||localStorage.getItem('rigor_coachname')||''","s=PF.nick||localStorage.getItem('rigor_coachname')||''")
R("const CUPK='rigor_cup';let CUP","let CUPK='rigor_cup';let CUP")
R("function psPack(){let cup=null;try{cup=JSON.parse(localStorage.getItem(CUPK))","function psPack(){let cup=null;try{cup=JSON.parse(localStorage.getItem('rigor_cup'))")
R("try{const old=localStorage.getItem(CUPK);if(old&&old!=='null')put(CUPK+'_prev',old)}catch(_){}CUP=o.cup;put(CUPK,JSON.stringify(CUP))}","rmUse(null);try{const old=localStorage.getItem(CUPK);if(old&&old!=='null')put(CUPK+'_prev',old)}catch(_){}CUP=o.cup;put(CUPK,JSON.stringify(CUP))}")
R("const APPVER='83'","const APPVER='88b'")
s=s.replace(m,m+"\n"+open('/home/claude/v88/profilo84.js').read()+open('/home/claude/v88/stanze84.js').read()+open('/home/claude/v88/giudice85.js').read()+open('/home/claude/v88/avvio86.js').read()+open('/home/claude/v88/tut86.js').read()+open('/home/claude/v88/nav86.js').read()+open('/home/claude/v88/help86.js').read()+open('/home/claude/v88/partita87.js').read()+open('/home/claude/v88/carica87.js').read()+open('/home/claude/v88/partita88.js').read()+"/* <<<V87 */")
R("dx=c.x-a.x,dy=c.y-a.y,d=hyp(dx,dy),m=PR*2;","dx=c.x-a.x,dy=c.y-a.y,d=hyp(dx,dy),m=PR*2+(a.team!==c.team&&!a.gk&&!c.gk&&a.state!=='slide'&&c.state!=='slide'&&!M.sp?IGS.gap87*(NP===11?1:.7):0);")
R("d=Math.min(hyp(o.x-b.x,o.y-b.y),hyp(o.x-p.x,o.y-p.y)-PR);if(d<PR+BRr+.35+","d=Math.min(hyp(o.x-b.x,o.y-b.y),hyp(o.x-p.x,o.y-p.y)-PR);if(d<PR+BRr+.35+IGS.gap87*.9+")
R("W2.t>addS*IGS.stoppage.attackExtra+8)hold=false}}}","W2.t>addS*IGS.stoppage.attackExtra+8)hold=false}}if(!hold&&late87(A,dt))hold=true}")
R("if((off||clockOff())&&!M.fin&&M.time<t0&&t0-M.time<.2){","if((off||clockOff())&&!M.fin&&M.time<t0&&t0-M.time<.2&&!(M.ht&&t0>MATCHT/2&&M.time<=MATCHT/2)){")
R("(Math.abs(M.time-MATCHT/2)<.05||M.time<.05))?","(Math.abs(M.time-MATCHT/2)<.05||M.time<.05)||M.scene&&Math.abs(M.time-MATCHT/2)<.6)?")
R("const y=H>W*1.05?112:84;","const y=H>W*1.05?136:84;")
R("poly([[x0+.7,GM0+1],[xb+.9,GM0+1],[xb+.9,GM1+1],[x0+.7,GM1+1]]);g.fillStyle='rgba(0,0,0,.2)';g.fill();","goalSh87(x0,xb,sg);")
R("""<body>
<canvas id="c"></canvas>""","""<body>
<div id="ld87"><b>Igor Soccer Stars</b><u><i></i></u></div><style>#ld87{position:fixed;inset:0;z-index:99999;background:#071632;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;transition:opacity .3s}#ld87.go{opacity:0;pointer-events:none}#ld87 b{color:#fff;font:italic 800 clamp(26px,6vw,44px)/1 system-ui,sans-serif}#ld87 u{display:block;width:min(320px,70vw);height:12px;border-radius:8px;background:#ffffff22;overflow:hidden}#ld87 i{display:block;height:100%;width:4%;border-radius:8px;background:#91E51C;transition:width .25s}</style><script>window.LD87=performance.now();window.LDI87=setInterval(function(){var t=(performance.now()-LD87)/2000,p=window.LDP87?LDP87():0,e=document.querySelector('#ld87 i');if(e)e.style.width=Math.min(96,8+(1-Math.exp(-t*1.7))*62+p*30)+'%'},90)</script>
<canvas id="c"></canvas>""")
R("setTimeout(()=>{try{if(sndOn)au()}catch(_){}},80);","")
R(";if(two)note=t('pk2Soon')}","}")
R("""const html=`<h4>${t('humans')}</h4><div>${ch(CFG.players!=='2','pl','1',t('h1'))} ${ch(CFG.players==='2','pl','2',t('h2'))}</div>
 <h4>""","""const html=`<h4>""")
R("<b>${L2('Salvataggi','Saves')}</b> <span class=\"muted\">${L2('ogni carriera si salva da sola dopo ogni partita','each career saves itself after every match')}</span>","<b>${L2('Le tue carriere','Your careers')} · ${S.length}/${CARMAX}</b> <span class=\"muted\">${S.length>=CARMAX?carFullT():L2('scegli quale caricare; ognuna si salva da sola dopo ogni partita','pick one to load; each saves itself after every match')}</span>")
R("${L2('stagione','season')} ${s.season} · ${fmtName(s.fmt)}","${L2('stagione','season')} ${s.season}, ${L2('giornata','round')} ${Math.min(s.round+1,s.w===2?22:14)} · ${fmtName(s.fmt)}")
R("kept++;continue}put('rigor_car_'+c.i.id","kept++;continue}if(j<0&&L.length>=CARMAX){full=1;continue}put('rigor_car_'+c.i.id")
R("const L=slotsGet();let kept=0;for(const c of o.cars)","const L=slotsGet();let kept=0,full=0;for(const c of o.cars)")
R("psSay(ok?kept?","psSay(ok?full?carFullT():kept?")
R("&&!M.scene&&!LAB.on;e.classList","&&!M.scene&&(!LAB.on||LC.ex==='tut');e.classList")
R("LC.chipOn&&pw<.2)","LC.chipOn&&pw<.26)")
R("' · '+(left>0?left+' '+t('subsLeft'):t('noSubs'))}</div>","(left>0?'':' · '+t('noSubs'))}</div>")
R(" softText(s,H-44);if(LAB.fade>0)"," if(LC.ex!=='tut'&&!LAB.gk82)softText(s,H-44);if(LAB.fade>0)")

R("gk:4,save:'auto'","gk:0,save:'auto'",s.count("gk:4,save:'auto'"))
R("rB:.55,rK:.95,rR:.7,sB:.5,sK:.68,sR:1.5","rB:.5,rK:.74,rR:1.6,sB:.5,sK:.68,sR:1.9",s.count("rB:.55,rK:.95,rR:.7,sB:.5,sK:.68,sR:1.5"))
R("if(master)master.gain.value=sndOn?.7:0;texts()","if(typeof vol88==='function'&&MX88.out)vol88();else if(master)master.gain.value=sndOn?.7:0;texts()")
R("master.connect(s);s.connect(cv)","(MX88.out||master).connect(s);s.connect(cv)")
R("if(w)master.connect(CRX.send);else master.disconnect(CRX.send)","if(w)(MX88.out||master).connect(CRX.send);else (MX88.out||master).disconnect(CRX.send)")
R("out.gain.value=1;out.connect(master);","out.gain.value=1;out.connect(MX88.crw||master);")
R("!!M.sp&&M.sp.kind!=='ko'||M.stretch","!!M.sp||M.stretch")
R("if(G){M.C[0]=G;if(h","if(G){if(b.owner===G||!b.owner&&!b.passTo&&b.kickBy!==G)M.C[0]=G;if(h")
R("LAB.oppT+=dt;if(LAB.oppT>4)labAgain0()","LAB.oppT+=dt;if(LAB.oppT>6)labAgain0()")
R("p.face=face;\n","p.face=face;\n") if False else None
R("const face=Math.abs(sv.x)>.15?Math.sign(sv.x):(p.face||1);p.face=face;","const face=face88(p,sv.x);p.face=face;")
R("items.sort((a,c)=>a.y-c.y);drawBenches(S);","ord88(items,S);items.sort((a,c)=>a.y-c.y);drawBenches(S);")
R("p.ch.name+(p.hurt?' '+(typeof redCross","fn88(p.ch)+(sel&&p!==sel&&!p.gk&&!sel.gk&&p.pos&&p.pos===want&&p.role!==sel.role?` <button class=\"x88\" type=\"button\" data-sw=\"${M.pl.indexOf(p)}\">⇄ ${L2('Scambia','Swap')}</button>`:'')+(p.hurt?' '+(typeof redCross")
R("q.pos||'',q.ch.name,q,q.pos==='POR',q.en)","q.pos||'',fn88(q.ch),q,q.pos==='POR',q.en)")
R("if(sel&&p!==sel&&!p.gk&&!sel.gk){try{moveToSlot(sel,p.i)}catch(_){}SUBSEL=null}else SUBSEL=sel===p?null:p;subRender()","SUBSEL=sel===p?null:p;subRender()")
R("Le righe gialle con ★ sono adatte al suo posto: tocca un compagno in campo per scambiarli di posto, o uno in panchina per farlo entrare.","Le righe gialle con ★ sono adatte al suo posto. Tocca uno in panchina per farlo entrare, un altro in campo per scegliere lui, o ⇄ per scambiarli di posto.")
R("Yellow rows with ★ suit his position: tap a teammate on the pitch to swap places, or a substitute to bring him on.","Yellow rows with ★ suit his position. Tap a substitute to bring him on, another player to pick him instead, or ⇄ to swap places.")
R("tocchi un compagno per scambiarli di posto o un panchinaro per farlo entrare","tocchi un panchinaro per farlo entrare, o ⇄ su un compagno per scambiarli di posto")
R("tap a teammate to swap places or a substitute to bring him on","tap a substitute to bring him on, or ⇄ on a teammate to swap places")
R("(M.celeb&&HUM(M.celeb.team)?L2('Esulta quanto vuoi, muoviti con le frecce. ','Celebrate as long as you like, move with the arrows. '):'')+L2('Tasto del tiro','Kick button')+kickKey()+L2(' per riprendere',' to resume')","kn88('kick')+L2(' per riprendere',' to resume')")
R("else if(fkMine()){softText(","else if(fkMine()){if(M.fkX||fkH88())softText(")
R("prs[s]=1;return}PS81=true","prs[s]=1;if(!P81.pad)switch81(tm);return}PS81=true")
R("Come sul DualSense: S passa, D tira, A cross, W filtrante, Q cambia, E scatta","S passa e cambia giocatore, D tira, A cross, W scatta, E filtrante")
R("Like the DualSense: S pass, D shoot, A cross, W through, Q switch, E sprint","S pass and switch player, D shoot, A cross, W sprint, E through")
R("function drawKickArrow(S){for(const tm of[0,1])","""const F88=new Map();function face88(p,x){const c=p.face||1,n=Math.abs(x)>.15?Math.sign(x):c;if(n===c){p.fc88=0;return c}if(Math.abs(x)>.85&&hyp(p.vx,p.vy)>4)return p.fc88=0,n;if(!p.fc88){p.fc88=tNow;return c}if(tNow-p.fc88>.16||tNow<p.fc88){p.fc88=0;return n}return c}
function ord88(L,S){for(const i of L){const o=i.p||(i.ref?M.ref:null);if(!o)continue;if(o.zy88==null||Math.abs(i.y-o.zy88)>S*.38)o.zy88=i.y;i.y=o.zy88+(i.p?(i.p.team*20+i.p.i)*1e-4:0)}}
function drawKickArrow(S){for(const tm of[0,1])""")

R("if(LC.kjump>0&&T.z>1.75&&T.t<.27","if(LC.kjump>0&&T.z>1.5&&T.t<.31")
R("p.jh=clamp(T.z-1.5,.25","p.jh=clamp(T.z-1.3,.25")
R("(1.12-(v-18)*.011-.45*el*el)*(.62+.38*g),.15,.97)","(1.24-(v-18)*.009-.38*el*el)*(.62+.38*g),.18,.98)")
R("if(SPR79.size>260)SPR79.clear();","if(SPR79.size>(isTouch?120:260)){let n=60;for(const k of SPR79.keys()){if(!n--)break;SPR79.delete(k)}}")
R("const q=v=>Math.round((v||0)*2)/2;k0=q(k0);k1=q(k1);","const q=v=>isTouch?Math.round(v||0):Math.round((v||0)*2)/2;k0=q(k0);k1=q(k1);")
import sys;sys.path.insert(0,'/home/claude/v88')
from names import names
s=names(s)
i=s.index("/* Rigor · account di Igor Time (stesso progetto Firebase");j=s.index("</script>",i)
s=s[:i]+open('/home/claude/v88/cloud84.js').read()+s[j:]
open('/home/claude/igortime-src/rigor-prova-t3x9/index.html','w').write(s);print(len(s))
