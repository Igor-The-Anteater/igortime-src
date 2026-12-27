s=open('/home/claude/v87/v83.html').read();m="/* <<<V83 */";assert s.count(m)==1
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:110]);s=s.replace(a,b)
R("s=window.RC&&RC.user&&RC.user.displayName||localStorage.getItem('rigor_coachname')||''","s=PF.nick||localStorage.getItem('rigor_coachname')||''")
R("const CUPK='rigor_cup';let CUP","let CUPK='rigor_cup';let CUP")
R("function psPack(){let cup=null;try{cup=JSON.parse(localStorage.getItem(CUPK))","function psPack(){let cup=null;try{cup=JSON.parse(localStorage.getItem('rigor_cup'))")
R("try{const old=localStorage.getItem(CUPK);if(old&&old!=='null')put(CUPK+'_prev',old)}catch(_){}CUP=o.cup;put(CUPK,JSON.stringify(CUP))}","rmUse(null);try{const old=localStorage.getItem(CUPK);if(old&&old!=='null')put(CUPK+'_prev',old)}catch(_){}CUP=o.cup;put(CUPK,JSON.stringify(CUP))}")
R("const APPVER='83'","const APPVER='87'")
s=s.replace(m,m+"\n"+open('/home/claude/v87/profilo84.js').read()+open('/home/claude/v87/stanze84.js').read()+open('/home/claude/v87/giudice85.js').read()+open('/home/claude/v87/avvio86.js').read()+open('/home/claude/v87/tut86.js').read()+open('/home/claude/v87/nav86.js').read()+open('/home/claude/v87/help86.js').read()+open('/home/claude/v87/partita87.js').read()+open('/home/claude/v87/carica87.js').read()+"/* <<<V87 */")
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
R(" softText(s,H-44);if(LAB.fade>0)"," if(LC.ex!=='tut')softText(s,H-44);if(LAB.fade>0)")
import sys;sys.path.insert(0,'/home/claude/v87')
from names import names
s=names(s)
i=s.index("/* Rigor · account di Igor Time (stesso progetto Firebase");j=s.index("</script>",i)
s=s[:i]+open('/home/claude/v87/cloud84.js').read()+s[j:]
open('/home/claude/igortime-src/rigor-prova-t3x9/index.html','w').write(s);print(len(s))
