import re
s=open('v76.html').read(); C=[]
def r(a,b,n=1):
    global s
    c=s.count(a); assert c>=1 and (n==0 or c==n or c==2),(c,a[:110]);
    if c==2 and n==1: print('doppia:',a[:70])
    s=s.replace(a,b); C.append(c)
i=s.index("<script>\n'use strict';\nconst IGOR_SRC"); s=s[:i]+'<script src="mondo/mondo.js"></script>\n'+s[i:]
r("const MINOR=[];const natOf=id=>NATIONS.find(n=>n.id===id)||MINOR.find(n=>n.id===id)||NATIONS[0];",
"""/* mondo nuovo (V77): NATIONS diventa l'elenco delle 36 nazioni; le 8 di prima restano in OLDN per le carriere già iniziate */
const OLDN=NATIONS.slice(),WLD=window.WORLD||null;if(WLD){NATIONS.length=0;WLD.n.forEach(([id,n,conf,lang,theme,h,big,a,b])=>NATIONS.push({id,it:n,en:n,sym:'',big,h,conf,lang,theme,c:[a,b],w:1}))}
const NATS=()=>CAR&&CAR.club&&CAR.w!==2?OLDN:NATIONS;
const MINOR=[];const natOf=id=>NATIONS.find(n=>n.id===id)||OLDN.find(n=>n.id===id)||MINOR.find(n=>n.id===id)||NATIONS[0];""")
r("(IT()?n.it:n.en).split(' ').pop().slice(0,10)","(IT()?n.it:n.en).split(' ').pop().slice(0,n.w?12:10)")
r("function genNation(nat){if(CAR.leagues[nat])return CAR.leagues[nat];","function genNation(nat){if(CAR.leagues[nat])return CAR.leagues[nat];if(WLD&&natOf(nat).w)return wGenNation(nat);")
r("of CAR.fix[d][CAR.round])","of(CAR.fix[d][CAR.round]||[]))",2)
# calendario: 14 giornate prima, 22 nel mondo nuovo
r("const CUP_AT=[2,5,8,11,13],NT_AT=[4,9,13];","const CUP_AT=[2,5,8,11,13],NT_AT=[4,9,13];const NR=()=>CAR&&CAR.w===2?22:14,midR=()=>CAR&&CAR.w===2?11:7,cupAt=()=>CAR&&CAR.w===2?[4,8,14,20]:CUP_AT;")
r("CUP_AT.includes(","cupAt().includes(",0)
r("const CUPR=()=>[","const CUPR=()=>CAR&&CAR.w===2?[L2('Primo turno','First round'),L2('Quarti','Quarter-finals'),L2('Semifinali','Semi-finals'),L2('Finale','Final')]:[")
r("CAR.round===7","CAR.round===midR()",0); r("mid:CAR.round>=7","mid:CAR.round>=midR()")
r("CAR.round>=6&&CAR.round<14","CAR.round>=6&&CAR.round<NR()")
r("${Math.min(CAR.round+1,14)}/14","${Math.min(CAR.round+1,NR())}/${NR()}",0); r("Math.min(cur.round+1,14)","Math.min(cur.round+1,cur.w===2?22:14)",0)
r("div:T.div,season:CAR.season,round:CAR.round,fmt:CAR.fmt","div:T.div,w:CAR.w,season:CAR.season,round:CAR.round,fmt:CAR.fmt")
r(" CAR.cup={nat:CAR.nat,stage:0,alive:L.B.concat(L.C),waiting:L.A.slice(),out:false,log:[]};",
""" CAR.cup={nat:CAR.nat,stage:0,alive:L.B.concat(L.C),waiting:L.A.slice(),out:false,log:[]};
 if(CAR.w===2){const s=L.A.slice().sort((a,b)=>teamStr(a)-teamStr(b));CAR.cup.alive=s.slice(0,8);CAR.cup.waiting=s.slice(8)}""")
r(":{k:'safe',pos:6}):(r<=1?{k:'promo'",":{k:'safe',pos:6}):(r<=1?{k:'promo'")
r(" CAR.trust=Math.max(CAR.trust||0,55);CAR.lineup=autoLineup(CAR.club);"," if(CAR.w===2)CAR.obj=r<=1?{k:'title',pos:1}:r<=3?{k:'top4',pos:4}:r<=7?{k:'half',pos:6}:{k:'safe9',pos:9};\n CAR.trust=Math.max(CAR.trust||0,55);CAR.lineup=autoLineup(CAR.club);")
r("safe:L2('salvezza (non ultimi 2)','avoid relegation (not bottom 2)')})","safe:L2('salvezza (non ultimi 2)','avoid relegation (not bottom 2)'),top4:L2('arrivare tra i primi 4','finish in the top 4'),half:L2('metà classifica (primi 6)','top half (top 6)'),safe9:L2('non finire tra gli ultimi 3','stay out of the bottom 3')})")
r("C:[120,90,70,55,45,35,28,22]}[div][pos-1];","C:[120,90,70,55,45,35,28,22]}[div][pos-1]||(CAR.w===2?[600,450,360,290,240,200,165,135,110,90,75,60][pos-1]:0);")
r("const prize={A:[","const prize=(CAR.w===2?null:{A:["); r("28,22]}[div][pos-1]||(CAR.w===2?","28,22]}[div][pos-1])||(CAR.w===2?")
r(" const S={};for(const d of DIVS)S[d]=sorted(d);\n"," const S={};for(const d of DIVS)S[d]=sorted(d);if(CAR.w===2){S.A=S.A||[]}\n")
r(" L.A=S.A.slice(0,6).concat(AB.up);L.B=AB.down.concat(S.B.slice(2,6)).concat(BC.up);L.C=BC.down.concat(S.C.slice(2));"," if(CAR.w===2){AB.down=[];AB.up=[];BC.down=[];BC.up=[]}else{L.A=S.A.slice(0,6).concat(AB.up);L.B=AB.down.concat(S.B.slice(2,6)).concat(BC.up);L.C=BC.down.concat(S.C.slice(2))}")
r("T.nat===CAR.nat&&T.squad.length<18)","T.nat===CAR.nat&&T.squad.length<(CAR.w===2?24:18))",0)
r("others=NATIONS.map(n=>n.id)","others=NATS().map(n=>n.id)"); r("pk(NATIONS).id;const L=genNation","pk(NATS()).id;const L=genNation"); r("const small=NATIONS.filter","const small=NATS().filter")
# classifiche
r("""<span class="muted">${div==='A'?L2('ultime 2 scendono'""","""<span class="muted">${CAR.w===2?L2('la prima è campione','the top team is champion'):div==='A'?L2('ultime 2 scendono'""")
r("${(div!=='C'&&i>=6)?' ⬇️':(div!=='A'&&i<2)?' ⬆️':''}","${CAR.w===2?(i?'':' 🏆'):(div!=='C'&&i>=6)?' ⬇️':(div!=='A'&&i<2)?' ⬆️':''}")
r("const n=Math.max(1,16>>(s+1));","const n=CAR.w===2?[4,4,2,1][s]:Math.max(1,16>>(s+1));")
r("${DIVS.map(d=>`<button data-xd=","${DIVS.filter(d=>L[d]&&L[d].length).map(d=>`<button data-xd=")
r("EXPL={nat:CAR.nat,div:div==='A'?'B':'A'}","EXPL=CAR.w===2?{nat:Object.keys(CAR.leagues).find(n=>n!==CAR.nat)||(()=>{const c=natOf(CAR.nat).conf,o=NATIONS.filter(n=>n.conf===c&&n.id!==CAR.nat);const n=pk(o).id;genNation(n);return n})(),div:'A'}:{nat:CAR.nat,div:div==='A'?'B':'A'}")
r("EXPL.nat=b.dataset.xn;carRender()","EXPL.nat=b.dataset.xn;if(!CAR.leagues[EXPL.nat][EXPL.div].length)EXPL.div='A';carRender()")
# nomi da votare: elenco di prima
r("${NATIONS.map(n=>`<button data-nv=","${OLDN.map(n=>`<button data-nv="); r("for(const n of NATIONS){const L2_=","for(const n of OLDN){const L2_=")
# amichevole
a=s.index("  const list=(k,cur,other)=>`<div class=\"tpick\">"); b=s.index("  const sel=pan.querySelector('.tp.sel')",a); s=s[:a]+"  if(WLD){wExPanel(pan,ct,D);return}\n"+s[a:b]+s[b:]
r("CFG.t0=CFG.t0||D.teams[0].id;CFG.t1=CFG.t1||D.teams[1].id;if(CFG.t0==='car'&&!ct)","if(!CFG.t0||CFG.t0!=='car'&&!exTeam(CFG.t0))CFG.t0=D.teams[0].id;if(!CFG.t1||!exTeam(CFG.t1))CFG.t1=D.teams[17].id;if(CFG.t0==='car'&&!ct)")
r("short:(T.short||T.name).slice(0,12),code:teamCode(T.short||T.name),nat:T.nat","short:(T.short||T.name).slice(0,12),code:WLD&&wId(T.id)>=0?WLD.t[wId(T.id)][3]:teamCode(T.short||T.name),nat:T.nat")
# stick del joystick: il filtro delle direzioni analogiche leggeva una variabile mai aggiornata e azzerava la levetta
r(" PADS.length=gs.length}",""" PADS.length=gs.length;
 /* in uno solo: vale il joystick che si sta usando (sul Mac un DualSense può comparire due volte) */
 if(!M.p2&&gs.length>1){const k=PADS.reduce((a,b)=>hyp(b.x,b.y)>hyp(a.x,a.y)?b:a);PADS[0].x=k.x;PADS[0].y=k.y;for(const d of['up','down','left','right'])PADS[0].dir[d]=PADS.some(p=>p.dir[d]);for(const a of PADACTS)PADS[0].on[a]=PADS.some(p=>p.on[a])}
 PAD.x=PADS[0]?PADS[0].x:0;PAD.y=PADS[0]?PADS[0].y:0}""")
r("P.dir={up:B(12),down:B(13),left:B(14),right:B(15)};\n  if(CAPT&&CAPT.pad&&!CAPT.k2)","P.dir={up:B(12),down:B(13),left:B(14),right:B(15)};if(gp.mapping!=='standard'&&gp.axes.length>9){const h=gp.axes[9];if(h>=-1.01&&h<=1.01){const k=Math.round((h+1)*3.5);P.dir={up:k===0||k===1||k===7,right:k>=1&&k<=3,down:k>=3&&k<=5,left:k>=5&&k<=7}}}\n  if(CAPT&&CAPT.pad&&!CAPT.k2)")
# coppa delle nazioni: 36 nazioni nel mondo nuovo, 32 isole nelle carriere di prima
r("const ISLES=()=>NATIONS.concat(MINOR);","""const ISLES=()=>CAR&&CAR.club&&CAR.w!==2?OLDN.concat(MINOR):NATIONS;
const ICN=()=>CAR&&CAR.club&&CAR.w!==2&&state!=='cup'?L2('Coppa delle Isole','Islands Cup'):L2('Mondiale','World Cup');
/* da quanti gironi si voglia ne escono n: prima le prime, poi le migliori seconde */
function icQual(G,n){const R=G.g.map((_,i)=>icTab(G,i)),o=[];for(let p=0;p<4&&o.length<n;p++)o.push(...R.map(t=>t[p]).sort((a,b)=>b.pts-a.pts||(b.gf-b.ga)-(a.gf-a.ga)||b.gf-a.gf||b.w-a.w).slice(0,n-o.length).map(r=>r.id));return o}""")
r("L2('Coppa delle Isole','Islands Cup')+' · '","ICN()+' · '",0); r("${L2('Coppa delle Isole','Islands Cup')}","${ICN()}",0)
r("L2('Coppa delle Isole ','Islands Cup ')","(ICN()+' ')",0); r("L2('Coppa delle Isole: ','Islands Cup: ')","(ICN()+': ')",0); r("L2('Coppa delle Isole vinta con','Islands Cup won with')","(ICN()+': '+L2('vinto con','won with'))")
r("say1('Coppa delle Isole vinta!','Islands Cup won!')","say1(ICN()+': vittoria!',ICN()+' won!')"); r("say1(`Coppa delle Isole: vince ${natName(w[0])}`,`Islands Cup: ${natName(w[0])} win`)","say1(`${ICN()}: vince ${natName(w[0])}`,`${ICN()}: ${natName(w[0])} win`)")
r("'Qualificati alla fase finale della Coppa delle Isole!'","'Qualificati alla fase finale: '+ICN()+'!'"); r("'Qualified for the Islands Cup finals!'","'Qualified for the finals: '+ICN()+'!'")
r("'Passato il girone della Coppa delle Isole!':'Fuori nel girone della Coppa delle Isole.'","'Passato il girone: '+ICN()+'!':'Fuori nel girone: '+ICN()+'.'"); r("'Through the Islands Cup group!':'Out in the Islands Cup group stage.'","'Through the group: '+ICN()+'!':'Out in the group stage: '+ICN()+'.'")
r("cupWC:['Coppa delle Isole','Islands Cup']","cupWC:WLD?['Mondiale','World Cup']:['Coppa delle Isole','Islands Cup']")
r("'ABCDEFGH'[gi]","'ABCDEFGHI'[gi]"); r("${L2('Isola','Island')}</th>","${L2('Nazione','Nation')}</th>")
r("${k===1?L2('passa la prima','the top team goes through')","${G.g.length===9?(k===1?L2('passano le 8 migliori prime','the 8 best group winners go through'):L2('passano le prime e le 7 migliori seconde','group winners and the 7 best runners-up go through')):k===1?L2('passa la prima','the top team goes through')")
r("Eliminatorie: 32 isole, 8 gironi da 4, 3 partite. ${w.n===8?'Passa solo la prima.':'Passano le prime 2.'}","Eliminatorie: 36 nazioni, 9 gironi da 4, 3 partite. ${w.n===8?'Passano le 8 migliori prime.':'Passano le prime e le 7 migliori seconde.'}")
r("Qualifiers: 32 islands, 8 groups of 4, 3 matches. ${w.n===8?'Only the top team goes through.':'The top 2 go through.'}","Qualifiers: 36 nations, 9 groups of 4, 3 matches. ${w.n===8?'The 8 best group winners go through.':'Group winners and the 7 best runners-up go through.'}")
r("Fase finale: ${w.n} isole,","Fase finale: ${w.n} nazioni,"); r("Finals: ${w.n} islands,","Finals: ${w.n} nations,"); r("L2('Isole alla fase finale','Islands in the finals')","L2('Nazioni alla fase finale','Nations in the finals')")
r("L2('Ci sono tutte: niente eliminatorie.','Everyone is in: no qualifiers.')","L2('Niente eliminatorie: restano fuori solo 4 nazioni.','No qualifiers: only 4 nations are left out.')")
r("CUP.ic=icDraw(icSort(all),8);return}","CUP.ic=icDraw(icSort(all),all.length/4);return}"); r("const q=icPass(G,CUP.w.n/8).flat();","const q=icQual(G,CUP.w.n);")
r("G:icDraw(icBest(ISLES().map(n=>n.id)),8)","G:icDraw(icBest(ISLES().map(n=>n.id)),ISLES().length/4)")
r("const P=icPass(N.G,2),f=P.flat(),inn=f.includes(me);","const P=icPass(N.G,2),f=N.stage==='q'?icQual(N.G,16):P.flat(),inn=f.includes(me);")
r("Siete fra le isole della fase finale.","Siete nella fase finale."); r("You are among the islands in the finals.","You are in the finals.")
r("L2('Allena un club dell’isola, vinci campionati e coppe, chiama la tua nazionale.','Coach an island club, win leagues and cups, lead your national team.')","L2('Allena uno dei 432 club dei tre mondi, vinci campionati e coppe, guida la tua nazionale.','Coach one of the 432 clubs of the three worlds, win leagues and cups, lead your national team.')")
r("Le prime 2 vanno alla fase finale.'","${''}Passano le migliori 16.'") if False else None
r("'/* <<<V75 */'","") if False else None
r("const nameOk=n=>{","const nameOk=n=>{if(window.WOKS&&WOKS.has(n))return true;")
r("WLD=window.WORLD||null;if(WLD){","WLD=window.WORLD||null;if(WLD){/* nomi già controllati a mano: Onigiri, Midnight, Radio… non sono parolacce */window.WOKS=new Set(WLD.t.flatMap(t=>[t[0],t[2],...t[8].split('|')]));")
r('<b style="background:${M.tc[0]}">','<b style="background:${M.tc[0]};color:${lumC(M.tc[0])>.42?"#10131f":"#fff"}">');r('<b style="background:${M.tc[1]}">','<b style="background:${M.tc[1]};color:${lumC(M.tc[1])>.42?"#10131f":"#fff"}">')
r("cupMode=()=>CUP.f==='cl'","cupMode=()=>WLD&&CUP.f!=='wc'&&CUP.conf>=0?L2('Coppa ','')+['CONARCH','CONFSA','CONFFHU'][CUP.conf]+L2('',' Cup'):CUP.f==='cl'")
r("${CUP.f==='wc'?'':t('cupT')+' · '}","${CUP.f==='wc'||CUP.conf>=0?'':t('cupT')+' · '}")
j=s.index("/* <<<V75 */")+len("/* <<<V75 */"); s=s[:j]+"\n"+open('stadio.js').read()+open('mondo.src.js').read()+"/* <<<V77 */"+s[j:]
v=re.search(r"APPVER\s*=\s*'76'",s); assert v; s=s.replace(v.group(0),v.group(0).replace('76','77'))
open('/home/claude/igortime-src/rigor-prova-t3x9/index.html','w').write(s); print('ok',len(C),len(s))
