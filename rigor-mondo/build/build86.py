s=open('/home/claude/v86/v83.html').read();m="/* <<<V83 */";assert s.count(m)==1
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:110]);s=s.replace(a,b)
R("s=window.RC&&RC.user&&RC.user.displayName||localStorage.getItem('rigor_coachname')||''","s=PF.nick||localStorage.getItem('rigor_coachname')||''")
R("const CUPK='rigor_cup';let CUP","let CUPK='rigor_cup';let CUP")
R("function psPack(){let cup=null;try{cup=JSON.parse(localStorage.getItem(CUPK))","function psPack(){let cup=null;try{cup=JSON.parse(localStorage.getItem('rigor_cup'))")
R("try{const old=localStorage.getItem(CUPK);if(old&&old!=='null')put(CUPK+'_prev',old)}catch(_){}CUP=o.cup;put(CUPK,JSON.stringify(CUP))}","rmUse(null);try{const old=localStorage.getItem(CUPK);if(old&&old!=='null')put(CUPK+'_prev',old)}catch(_){}CUP=o.cup;put(CUPK,JSON.stringify(CUP))}")
R("const APPVER='83'","const APPVER='86'")
s=s.replace(m,m+"\n"+open('/home/claude/v86/profilo84.js').read()+open('/home/claude/v86/stanze84.js').read()+open('/home/claude/v86/giudice85.js').read()+open('/home/claude/v86/avvio86.js').read()+open('/home/claude/v86/tut86.js').read()+open('/home/claude/v86/nav86.js').read()+open('/home/claude/v86/help86.js').read()+"/* <<<V86 */")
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
R(" softText(s,H-44);if(LAB.fade>0)"," if(LC.ex!=='tut')softText(s,H-44);if(LAB.fade>0)")
import sys;sys.path.insert(0,'/home/claude/v86')
from names import names
s=names(s)
i=s.index("/* Rigor · account di Igor Time (stesso progetto Firebase");j=s.index("</script>",i)
s=s[:i]+open('/home/claude/v86/cloud84.js').read()+s[j:]
open('/home/claude/igortime-src/rigor-prova-t3x9/index.html','w').write(s);print(len(s))
