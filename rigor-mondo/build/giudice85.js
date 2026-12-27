/* ============================================================
   EXTRA 85 — GIUDICE SPORTIVO: la stessa partita giocata su due dispositivi
   Vale la prima giocata. La carriera resta una: prosegue quella più avanti, e il Maestro Stravigor corregge i risultati doppi.
   Campionato: si cambia il risultato in classifica. Partite a eliminazione: si riparte dalla prima giocata.
   Stagione già chiusa: punti di penalizzazione. L'ora è quella del server, non quella del dispositivo.
   ============================================================ */
/* ---------- l'ora giusta: quella del sito; dopo, il contatore del browser, che non si può spostare ---------- */
const ORA={s:0,p:0,ok:null,bad:0};{const o=pfJ('igs_tk',null);if(o&&Date.now()<(+o.d||0)-60000)ORA.bad=1}
async function tkPing(){try{const c=new AbortController(),t=setTimeout(()=>c.abort(),6000),p0=performance.now(),r=await fetch(location.pathname+'?ora='+Date.now().toString(36),{method:'HEAD',cache:'no-store',signal:c.signal});clearTimeout(t);const s=Date.parse(r.headers.get('date')||'');if(!r.ok)throw 0;ORA.ok=true;if(s){ORA.s=s+500+(performance.now()-p0)/2;ORA.p=performance.now()}}catch(_){ORA.ok=false}return ORA.ok}
const tkNow=()=>ORA.s?Math.round(ORA.s+performance.now()-ORA.p):Date.now();
/* l'orologio del dispositivo può solo andare avanti: se torna indietro si nota */
function tkMark(){const o=pfJ('igs_tk',{}),d=Date.now();if(d<(+o.d||0)-60000){ORA.bad=1;return}pfSet('igs_tk',JSON.stringify({d}))}
setInterval(tkMark,30000);tkMark();tkPing();
const jgStamp=()=>{tkMark();return ORA.s?{t:tkNow(),v:1}:{t:Date.now(),v:0,c:ORA.bad?1:0}};
/* appena c'è rete: le partite segnate senza l'ora del server vengono messe in regola */
function jgFix(L){if(!ORA.s||!Array.isArray(L))return;const n=tkNow(),off=n-Date.now();let p=0;for(const e of L){if(!e.v){e.t=e.c?n:Math.min(n,e.t+off);if(e.t<p)e.t=n;e.v=1;delete e.c}p=Math.max(p,e.t)}}
/* ---------- registro delle partite ---------- */
function jgAdd(o,k,x,y,more){const L=o.jg=Array.isArray(o.jg)?o.jg:[],b=k+'|';L.push(Object.assign({k:b+L.filter(e=>e.k.startsWith(b)).length,x,y},jgStamp(),more||{}));if(L.length>90)L.splice(0,L.length-90)}
{const C=carAfterMatch;carAfterMatch=function(f){try{if(CAR&&CAR.teams&&M&&M.car&&!M.car.ex&&!M.car.cup&&!LG.cur){const ev=M.car.ev||{k:'league'},[a,b]=f?[0,3]:M.score;let op='';try{op=ev.k==='league'?CAR.teams[ev.fx[0]===CAR.club?ev.fx[1]:ev.fx[0]].name:M.car.names&&M.car.names[1]||''}catch(_){}jgAdd(CAR,CAR.season+'|'+CAR.round+'|'+ev.k,a,b,{s:CAR.season,r:CAR.round,g:ev.k,op})}}catch(err){console.warn(err)}tkPing();return C.apply(this,arguments)}}
{const F=cupFinish;cupFinish=function(m,sc){try{const h=m.h===CUP.me;jgAdd(CUP,'c',h?sc[0]:sc[1],h?sc[1]:sc[0],{g:CUP.stage,r:CUP.lg&&CUP.stage==='league'?CUP.lg.md:CUP.md||0,op:cupT(h?m.a:m.h).name})}catch(err){console.warn(err)}tkPing();return F.apply(this,arguments)}}
{const D=cupDraw;cupDraw=function(){const r=D.apply(this,arguments);if(CUP){CUP.cid=Date.now().toString(36)+Math.random().toString(36).slice(2,6);CUP.jg=[];delete CUP.jud}return r}}
const jgCid=c=>c.cid||'v'+pfHash(c.me+(c.teams||[]).map(t=>t.id).join());
/* la data di un salvataggio va solo avanti, anche se l'orologio torna indietro */
{const S=carSave;carSave=function(){const id=CAR&&CAR.slot,o=id&&slotsGet().find(s=>s.id===id),r=S.apply(this,arguments);if(o){const L=slotsGet(),n=L.find(s=>s.id===id);if(n&&n.t<=o.t){n.t=o.t+1;slotsSet(L)}}return r}}
/* ---------- il confronto ---------- */
const jgP=(x,y)=>x>y?3:x===y?1:0,jgCl=e=>Math.sign(e.x-e.y),jgIt=L=>L==='it';
function jgDisp(A,B){const m=new Map((B.jg||[]).map(e=>[e.k,e])),L=[];for(const a of A.jg||[]){const b=m.get(a.k);if(b&&b.t!==a.t)L.push({k:a.k,a,b,t:Math.min(a.t,b.t),f:a.t<b.t?'a':'b'})}return L.sort((p,q)=>p.t-q.t)}
function jgSay(o,e,x,y,ad,late){o.jud=(o.jud||[]).filter(j=>j.k!==e.k||j.t!==e.t).concat({id:e.k+e.t+late,k:e.k,t:e.t,g:e.g,s:e.s||0,r:e.r||0,op:e.op||'',v:[e.x,e.y],n:[x,y],ad:ad||''}).slice(-12)}
/* cambia un risultato di campionato in classifica: toglie il vecchio, mette il nuovo */
function jgTab(H,A,x,y,q){H.p+=q;A.p+=q;H.gf+=q*x;H.ga+=q*y;A.gf+=q*y;A.ga+=q*x;const d=x-y;if(d>0){H.w+=q;A.l+=q;H.pts+=3*q}else if(d<0){A.w+=q;H.l+=q;A.pts+=3*q}else{H.d+=q;A.d+=q;H.pts+=q;A.pts+=q}}
function jgPut(o,e,f){Object.assign(e,{x:f.x,y:f.y,t:f.t,j:1})}
/* due versioni della stessa carriera → una sola */
function jgCar(a,b,ta,tb){jgFix(a.jg);const D=jgDisp(a,b),far=(a.season-b.season)||(a.round-b.round)||((a.jg||[]).length-(b.jg||[]).length);let w=far>0?'a':far<0?'b':D.length?D[0].f:ta>=tb?'a':'b';
 const pick=()=>w==='a'?a:b;let back='';
 /* coppe e nazionale: chi passa cambia tutto il tabellone, quindi si riparte dalla prima giocata */
 for(const d of D){if(d.a.g==='league')continue;const o=pick(),mine=d[w];if(d.f!==w&&a.season===b.season&&d.a.s===o.season&&(jgCl(d.a)!==jgCl(d.b)||!jgCl(d.a))){w=d.f;back=d.k;break}}
 const o=JSON.parse(JSON.stringify(pick()));if(!D.length)return{o,w,D};
 for(const d of D){const e=(o.jg||[]).find(q=>q.k===d.k);if(!e)continue;const f=d[d.f],g=d[d.f==='a'?'b':'a'],same=f.x===g.x&&f.y===g.y;let ad='';
  if(d.f!==w){
   if(e.g==='league'&&e.s===o.season){try{const div=o.teams[o.club].div,fx=(o.fix[div][e.r]||[]).find(q=>q.includes(o.club)),T=o.table[div],h=fx[0]===o.club,H=T[fx[0]],A=T[fx[1]];jgTab(H,A,h?e.x:e.y,h?e.y:e.x,-1);jgTab(H,A,h?f.x:f.y,h?f.y:f.x,1);const q=(o.results||[]).find(z=>/^[GR]\d+$/.test(z.r)&&+z.r.slice(1)===e.r+1&&z.gf===e.x&&z.ga===e.y);if(q){q.gf=f.x;q.ga=f.y;q.res=f.x>f.y?'W':f.x<f.y?'L':'D'}ad='tab'}catch(err){console.warn('giudice',err);continue}}
   else if(e.s!==o.season){const p=e.g==='league'?jgP(f.x,f.y)-jgP(g.x,g.y):jgCl(f)<jgCl(g)?-3:0;if(p<0){try{o.table[o.teams[o.club].div][o.club].pts+=p;ad='pen'+-p}catch(err){console.warn('giudice',err)}}else ad='old'}
   jgPut(o,e,f)}
  else if(d.k===back)ad='back';
  if(!same||ad==='back')jgSay(o,Object.assign({},e,{x:f.x,y:f.y,t:f.t}),g.x,g.y,ad,g.t)}
 return{o,w,D}}
/* due versioni della stessa coppa → una sola; se sono due coppe diverse resta l'ultima */
function jgCup(as,bs){let a,b;try{a=JSON.parse(as);b=JSON.parse(bs)}catch(_){return bs||as}if(!psCupOn(a))return bs;if(!psCupOn(b))return as;if(jgCid(a)!==jgCid(b))return(+a.ts||0)>(+b.ts||0)?as:bs;
 jgFix(a.jg);const D=jgDisp(a,b),far=(a.jg||[]).length-(b.jg||[]).length;let w=far>0?'a':far<0?'b':D.length?D[0].f:(+a.ts||0)>=(+b.ts||0)?'a':'b',back='';
 const swap=o=>e=>e.g==='league'&&o.stage==='league'||e.g==='groups'&&o.stage==='groups';
 for(const d of D){const o=w==='a'?a:b;if(d.f!==w&&!(swap(o)(d[w])&&d.a.g===d.b.g)&&(d.a.x!==d.b.x||d.a.y!==d.b.y)){w=d.f;back=d.k;break}}
 const o=w==='a'?a:b;for(const d of D){const e=o.jg.find(q=>q.k===d.k);if(!e)continue;const f=Object.assign({},d[d.f]),g=Object.assign({},d[d.f==='a'?'b':'a']);let ad=d.k===back?'back':'';
  if(d.f!==w){if((f.x!==g.x||f.y!==g.y)&&swap(o)(e)){try{if(e.g==='league'){const m=o.lg.days[e.r].find(q=>q[0]===o.me||q[1]===o.me);m[2]=m[0]===o.me?[f.x,f.y]:[f.y,f.x]}else{const G=o.groups.findIndex(q=>q.includes(o.me)),P=RR4[e.r].find(p=>p.some(i=>o.groups[G][i]===o.me)),h=o.groups[G][P[0]],v=o.groups[G][P[1]],H=o.gtab[G][h],A=o.gtab[G][v],m=h===o.me;jgTab(H,A,m?e.x:e.y,m?e.y:e.x,-1);jgTab(H,A,m?f.x:f.y,m?f.y:f.x,1)}
     const T=o.teams.find(t=>t.name===e.op),q=T&&(o.res||[]).find(z=>z.includes(T.id)&&z.includes(o.me));if(q)q[2]=q[0]===o.me?[f.x,f.y]:[f.y,f.x];ad='tab'}catch(err){console.warn('giudice',err);continue}}jgPut(o,e,f)}
  if(f.x!==g.x||f.y!==g.y)jgSay(o,Object.assign({},e,{x:f.x,y:f.y,t:f.t}),g.x,g.y,ad,g.t)}
 o.ts=Math.max(+a.ts||0,+b.ts||0,Date.now());return JSON.stringify(o)}
/* ---------- il comunicato ---------- */
document.body.insertAdjacentHTML('beforeend',`<div class="ov2" id="jgOv"><div class="card2" id="jgC" role="dialog"></div></div><style>#jgOv{z-index:99}#jgC{max-width:480px;text-align:center}#jgC h3{margin:4px 0 2px}#jgC .who{color:#AAB9D5;font:600 14px Inter,sans-serif}#jgC img{width:96px;height:96px;object-fit:contain}#jgC p{margin:10px 0;line-height:1.45}#jgC .j{background:#ffffff0f;border-radius:12px;padding:12px;margin:10px 0}#jgC .j b.s{display:block;font:800 26px/1.2 Inter,sans-serif;font-variant-numeric:tabular-nums;margin:4px 0}#jgC .j small{display:block;color:#AAB9D5;font:600 14px/1.45 Inter,sans-serif}#jgC .go{margin-top:8px}</style>`);
function jgBox(title,body,btn,f){$('jgC').setAttribute('aria-label',title);$('jgC').innerHTML=`<img src="${faceOf('ref')}" alt=""><h3>${title}</h3><div class="who">${L2('Maestro Igor Stravigor','Maestro Igor Stravigor')}</div>${body}<button class="go" id="jgK">${L2('Ho capito','Got it')}</button>`;$('jgOv').classList.add('on');$('jgK').onclick=()=>{au();$('jgOv').classList.remove('on');f&&f()};$('jgK').focus()}
function jgTxt(j,cup){const what=j.g==='league'?L2('Giornata ','Round ')+(j.r+1):j.g==='groups'?L2('Girone, giornata ','Group, matchday ')+(j.r+1):j.g==='nt'?L2('Nazionale','National team'):j.g==='ko'?L2('Eliminazione diretta','Knockout'):L2('Coppa','Cup'),sc=q=>q[0]+'–'+q[1],ad=j.ad==='tab'?L2('La classifica è corretta.','The table has been corrected.'):j.ad==='back'?L2('Si riparte da quella partita: le successive sono annullate.','You restart from that match: later ones are void.'):/^pen/.test(j.ad)?L2(`Quella stagione è chiusa: ${j.ad.slice(3)} punti in meno in questa.`,`That season is over: ${j.ad.slice(3)} points off this one.`):'';
 return`<div class="j">${what}${j.op?' · '+netEsc(j.op):''}<b class="s">${sc(j.v)}</b><small>${L2(`L’altro risultato, ${sc(j.n)}, è annullato.`,`The other result, ${sc(j.n)}, is void.`)} ${ad}</small></div>`}
function jgShow(o,cup){if(!o||!o.jud||!o.jud.length||$('jgOv').classList.contains('on'))return;const seen=pfJ('igs_jud',[]),L=o.jud.filter(j=>!seen.includes(j.id));if(!L.length)return;
 jgBox(L2('Giudice sportivo','Disciplinary judge'),`<p>${L.length>1?L2('Hai giocato le stesse partite su due dispositivi. Vale sempre la prima giocata.','You played the same matches on two devices. The first one played always counts.'):L2('Hai giocato la stessa partita su due dispositivi. Vale la prima giocata.','You played the same match on two devices. The first one played counts.')}</p>${L.map(j=>jgTxt(j,cup)).join('')}`,'',()=>pfSet('igs_jud',JSON.stringify(seen.concat(L.map(j=>j.id)).slice(-60))))}
/* ---------- avviso quando si gioca senza rete ---------- */
let JGW=0;async function jgNet(){if(!pfOwner()||NWK.on)return;if(await tkPing()||Date.now()-JGW<900000||!(state==='car'||state==='cup')||$('jgOv').classList.contains('on'))return;JGW=Date.now();
 jgBox(L2('Attenzione: sei offline','Careful: you are offline'),`<p>${L2('Puoi giocare lo stesso: le partite restano su questo dispositivo.','You can still play: your matches stay on this device.')}</p><p>${L2('Appena torna la rete, riapri il gioco qui <b>prima</b> di continuare su un altro dispositivo.','As soon as you are back online, open the game here <b>before</b> playing on another device.')}</p><p>${L2('Se la stessa partita viene giocata due volte, vale la prima e prendo provvedimenti.','If the same match is played twice, the first one counts and I will take action.')}</p>`)}
addEventListener('offline',()=>{ORA.ok=false;jgNet()});addEventListener('online',()=>{JGW=0;tkPing()});
{const C=carOpen;carOpen=function(){const r=C.apply(this,arguments);setTimeout(()=>{if(state==='car'){jgShow(CAR);jgNet()}},60);return r}}
{const C=cupHub;cupHub=function(){const r=C.apply(this,arguments);setTimeout(()=>{if(state==='cup'){jgShow(CUP,1);jgNet()}},60);return r}}
/* ---------- fino a 10 carriere, da scegliere e caricare ---------- */
const CARMAX=10,carFull=()=>slotsGet().length>=CARMAX,carFullT=()=>L2(`Hai già ${CARMAX} carriere: eliminane una per cominciarne un’altra.`,`You already have ${CARMAX} careers: delete one to start another.`);
{const N=newCareer;newCareer=function(step){if(!step&&carFull()){careerHome();return}return N.apply(this,arguments)}}
{const N=loadScreen;loadScreen=function(){if(carFull()){careerHome();return}return N.apply(this,arguments)}}
{const H=careerHome;careerHome=function(){const r=H.apply(this,arguments);if(carFull())for(const i of['hNew','hImp']){const b=$(i);if(b){b.disabled=true;b.style.opacity=.45;b.title=carFullT()}}return r}}
