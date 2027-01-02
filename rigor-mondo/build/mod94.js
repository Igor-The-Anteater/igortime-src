/* ============================================================
   EXTRA 94 — CORREZIONI: vento, statistiche, premiazione, schermi bassi, app in secondo piano, tasto Indietro di Android
   ============================================================ */
/* al coperto il vento non c'è: prima la parte "variabile" lo riaccendeva a ogni istante */
{const U=upd3;upd3=function(){if(INDOOR&&(WIND.s0||WIND.s))WIND.s0=WIND.s=WIND.x=WIND.y=0;return U.apply(this,arguments)}}
/* un gol è sempre anche un tiro, e un tiro in porta: di testa, di prima o piano non veniva contato */
{const C=shotCheck;shotCheck=function(p){const S=M&&M.st,n=S?S.sh[0]+S.sh[1]:0,o=S?S.on[0]+S.on[1]:0,r=C.apply(this,arguments);if(S&&S.sh[0]+S.sh[1]>n)M.ball.sk94={k:M.ball.kt,tm:p.team,on:S.on[0]+S.on[1]>o};return r}}
{const G=goal3;goal3=function(team){const S=M&&M.st,b=M&&M.ball,s0=M&&M.score?M.score[team]:0,k=b&&b.kickBy,l=b&&b.last,w=k&&k.team===team?k:l&&l.team===team?l:null,q=b&&b.sk94,pk=mode==='pk'||state==='pk2'||M&&M.pk94;let x=0;try{if(S&&w)x=xgOf(w,b.z>1.1)}catch(_){}const r=G.apply(this,arguments);
 try{if(S&&!TRAIN&&!LAB.on&&!pk&&w&&M.score[team]>s0){if(!q||q.k!==b.kt||q.tm!==team){S.sh[team]++;S.on[team]++;S.xg[team]+=x}else if(!q.on)S.on[team]++}}catch(err){console.warn(err)}return r}}
/* il rigore in partita conta già il suo tiro da solo */
{const P=pkBackToMatch;pkBackToMatch=function(){M.pk94=1;try{return P.apply(this,arguments)}finally{M.pk94=0}}}
/* schermi bassi (telefono in orizzontale): i pulsanti di intervallo e fine partita restano sempre in vista */
document.head.insertAdjacentHTML('beforeend',`<style>
@media(max-height:620px){#htOv .htc{display:flex;flex-direction:column}#htOv .htb{order:2}#htOv #htGo{order:3}
#end .card>.row,#htOv .ft94{position:sticky;bottom:0;z-index:3;margin:0 -22px -22px;padding:10px 22px 14px;background:linear-gradient(#0b1d4500,#0b1d45 22%)}
#end .card>.row{flex-wrap:nowrap}#end .card>.row .go{font-size:18px;padding:10px 14px}
#htOv .ft94 .htb{margin:0 0 8px}#htOv .ft94 .go,#htOv .ft94 .bigctl{min-height:42px;padding:8px 12px}}
@media(max-height:620px) and (min-width:560px){#htOv .ft94{display:flex;gap:10px}#htOv .ft94 .htb{flex:1;margin:0}#htOv .ft94 #htGo{flex:1;width:auto;margin:0}}
#htOv .htc{box-sizing:border-box;max-width:calc(100vw - 20px)}
body.wmOn #goHome,body.wmOn #bk86,body.wmOn #q86f{display:none!important}</style>`);
{const h=document.querySelector('#htOv .htb'),g0=$('htGo');if(h&&g0){const d=document.createElement('div');d.className='ft94';h.before(d);d.append(h,g0)}}
/* ---------- app o scheda in secondo piano: la partita va in pausa e non si sente più niente ---------- */
const BG94={on:false};
function bgOff94(){if(BG94.on)return;BG94.on=true;try{P81.held[0]=P81.prs[0]=P81.rush[0]=0}catch(_){}try{if(state==='3v3'&&M&&!M.paused&&!M.over&&!M.fin&&!M.preTac&&!TRAIN&&!LAB.on&&!NWK.on&&!document.querySelector('.ov2.on'))togglePause(true)}catch(err){console.warn(err)}try{musStop()}catch(_){}try{if(AC&&AC.state==='running')AC.suspend()}catch(_){}}
function bgOn94(){if(!BG94.on)return;BG94.on=false;try{if(AC&&AC.state!=='running')AC.resume()}catch(_){}}
document.addEventListener('visibilitychange',()=>document.hidden?bgOff94():bgOn94());addEventListener('pagehide',bgOff94);addEventListener('pageshow',()=>{if(!document.hidden)bgOn94()});
/* ---------- tasto Indietro di Android: fa quello che fa Esc. Risponde "esci" solo dalla Home ---------- */
window.igorBack=function(){try{const f=document.activeElement;if(f&&/INPUT|TEXTAREA|SELECT/.test(f.tagName))f.blur();
 if(SPL.on||state==='menu'&&MN.scr==='home'&&!document.querySelector('.ov2.on')&&!WM.on)return'esci';
 if(state==='3v3'&&!LAB.on&&!TRAIN&&M&&!M.paused&&!document.querySelector('.ov2.on')&&!M.preTac&&!NWK.on){togglePause(true);return'ok'}
 document.body.dispatchEvent(new KeyboardEvent('keydown',{code:'Escape',key:'Escape',bubbles:true,cancelable:true}));document.body.dispatchEvent(new KeyboardEvent('keyup',{code:'Escape',key:'Escape',bubbles:true,cancelable:true}))}catch(err){console.warn(err)}return'ok'};
/* mappa: dopo un clic su "A caso" o su un mondo, Invio sceglie la squadra mostrata (prima ne pescava un'altra) */
{const w=$('wm');if(w)w.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('button');if(b)b.blur()})}
/* fine stagione: si salva solo quando comincia la stagione nuova. Prima, chiudendo l'app fra premio e offerte,
   alla riapertura la fine stagione si rifaceva: premio preso due volte e promozioni scambiate */
let SE94=null;
{const E=endSeasonScreen;endSeasonScreen=function(){SE94={c:CAR,s:CAR.season};return E.apply(this,arguments)};
 const S=carSave;carSave=function(){if(SE94){if(CAR===SE94.c&&CAR.season===SE94.s&&CAR.round>=NR())return;SE94=null}return S.apply(this,arguments)};
 const H=careerHome;careerHome=function(){SE94=null;return H.apply(this,arguments)}}
/* nazionali: scudetto giusto in preparazione, presentazione, sfondi e premiazione */
function nt94(s){try{const B=M&&M.car&&M.car.kit,T=B&&B[s];if(!T)return null;if(typeof wId==='function'&&wId(T.id)>=0)return null;const n=NATIONS.find(v=>v.w&&(T.id==='n'+v.id||natName(v.id)===T.name||natName(v.id)===M.tn[s]));return n?n.id:null}catch(_){return null}}
{const K=kitT93;kitT93=function(s){const n=nt94(s);return n?{id:'n94:'+n}:K.apply(this,arguments)}}
{const C=ci93;ci93=function(T){const k=T&&typeof T==='object'&&/^n94:/.test(T.id||'')?T.id:null;if(!k)return C.apply(this,arguments);if(!CI93[k]){CI93[k]=new Image();CI93[k].src='mondo/n/'+k.slice(4)+'.svg'}const i=CI93[k];return i.complete&&i.naturalWidth?i:null}}
{const L=logoH93;logoH93=function(s,h){const n=nt94(s);return n?`<img src="mondo/n/${n}.svg" alt="" style="height:${h}px;width:${h}px;object-fit:contain">`:L.apply(this,arguments)}}
/* una coppa già finita non è "in corso" */
{const T0=TX.cupCont.slice();setInterval(()=>{const f=CUP&&CUP.winner;TX.cupCont=f?['Rivedi l’ultima coppa','See your last cup']:T0;const b=$('oCupCont');if(b&&f&&b.textContent.startsWith(T0[LANG==='it'?0:1]))b.innerHTML=b.innerHTML.replace(T0[LANG==='it'?0:1],TX.cupCont[LANG==='it'?0:1])},300)}
/* tutorial, passaggio alto: se fai un cross o un tiro il consiglio parla del passaggio, non di come si tira */
{const n=T92('lan').no;T92('lan').no=e=>isX(e)||isS(e)?L2(`Qui serve il passaggio: ${pass86()}, e subito dopo tira ${ar86()} indietro.`,`You need the pass here: ${pass86()}, and right after pull ${ar86()} back.`):n.apply(this,arguments)}
/* punizioni e angoli: il compagno trascinato col mouse o col dito resta dove lo lasci ed è quello che riceve la palla,
   come già succede coi tasti. Nel tutorial "Disporre i compagni" trascinare non faceva niente, e sul telefono la lezione non si poteva finire */
{let D=null;cv.addEventListener('pointermove',e=>{const d=M&&M.drag;if(!d||d.id!==e.pointerId||NWK.on||!M.sp)return;const p=d.p;if(!D||D.p!==p)D={p,x:e.clientX,y:e.clientY,mv:0};if(hyp(e.clientX-D.x,e.clientY-D.y)>10)D.mv=1;p.vx=p.vy=0;p.fkPos={x:p.x,y:p.y};p.fkHold=true;p.ps93={x:p.x,y:p.y,sp:M.sp};if(p.h89){p.h89[0]=p.x;p.h89[1]=p.y}});
 const u=()=>{const d=D;D=null;if(d&&d.mv&&M&&M.sp&&M.sp.p&&M.pl.includes(d.p)&&!NWK.on)M.fkX={q:d.p,tk:M.sp.p}};cv.addEventListener('pointerup',u);cv.addEventListener('pointercancel',u)}
/* casetta durante l'allenamento: si torna alla Home e basta. Prima diventava una "partita persa a tavolino 0–3", con il riquadro che restava sopra la Home */
{const H=homeGo;homeGo=function(){if(state==='3v3'&&M&&!LAB.on&&!NWK.on&&(M.tr93||M.drill)){HASK=0;const b=$('goHome');b.classList.remove('ask');b.querySelector('b').textContent='Home';document.querySelectorAll('.ov2.on').forEach(o=>o.classList.remove('on'));M.paused=false;M.over=true;toMenu();return}return H.apply(this,arguments)}}
{const T=toMenu;toMenu=function(){const r=T.apply(this,arguments);if(state==='menu')$('end').classList.remove('on');return r}}
/* Esc in partita apre la pausa, come P (se non l'hai dato a un altro comando) */
addEventListener('keydown',e=>{if(e.code!=='Escape'||e.repeat||e.defaultPrevented||state!=='3v3'||!M||M.paused||M.over||M.fin||M.intro||M.preTac||LAB.on||SPL.on||NWK.on||CAPT||document.querySelector('.ov2.on'))return;if(Object.values(CFG.keys||{}).some(k=>(k||[]).includes('Escape')))return;e.preventDefault();togglePause(true)});
/* ---------- dentro l'app Android: copia, file salvati e accesso passano dal telefono ---------- */
if(window.IgorAndroid){const A=window.IgorAndroid;document.body.classList.add('app94');
 try{Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async t=>{A.copy(String(t))},readText:async()=>{throw new Error('no')}}})}catch(_){}
 const C=HTMLAnchorElement.prototype.click;HTMLAnchorElement.prototype.click=function(){if(this.download&&/^(blob|data):/.test(this.href)){const n=this.download;fetch(this.href).then(r=>r.blob()).then(b=>{const f=new FileReader();f.onload=()=>A.save(n,b.type.split(';')[0]||'application/octet-stream',String(f.result).split(',')[1]||'');f.readAsDataURL(b)}).catch(err=>console.warn(err));return}return C.apply(this,arguments)};
 /* Google non permette il suo accesso dentro le pagine delle app: resta quello con email */
 document.head.insertAdjacentHTML('beforeend','<style>body.app94 #pfG,body.app94 #pfG+*:not(label):not(input){display:none!important}</style>')}
/* bordi sicuri (tacca, fotocamera): i pulsanti si spostavano, il tabellone disegnato no, e finivano uno sull'altro */
document.body.insertAdjacentHTML('beforeend','<i id="sa94" style="position:fixed;visibility:hidden;pointer-events:none;width:0;height:0;padding:env(safe-area-inset-top,0px) env(safe-area-inset-right,0px) env(safe-area-inset-bottom,0px) env(safe-area-inset-left,0px)"></i>');
function SA94(){const n=performance.now();if(!SA94.v||n-SA94.n>1000||SA94.w!==W){const c=getComputedStyle($('sa94')),f=k=>parseFloat(c[k])||0;SA94.v={t:f('paddingTop'),r:f('paddingRight'),b:f('paddingBottom'),l:f('paddingLeft')};SA94.n=n;SA94.w=W}return SA94.v}
{const R=radarBox;radarBox=function(){const o=R.apply(this,arguments),a=SA94();if(o.tall){o.x0-=a.r;o.y0+=a.t}else{o.y0-=Math.min(a.b,24);if(V.port&&!isTouch){o.x0+=a.l;o.tacX+=a.l}}return o}}
{const D=drawWind;drawWind=function(){const a=SA94(),tall=H>W*1.05;g.save();g.translate(isTouch?(tall?-a.r:a.l):-a.r,isTouch?a.t:-a.b);try{return D.apply(this,arguments)}finally{g.restore()}}}
