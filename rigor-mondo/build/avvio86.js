/* ============================================================
   EXTRA 86 — AVVIO, MULTIPLAYER, PARTITE LASCIATE A METÀ
   ============================================================ */
/* ---------- avvio: stadio quasi in bianco e nero, si preme e arrivano i colori e la musica ---------- */
const SPL={on:false,t:0};
document.body.insertAdjacentHTML('beforeend',`<div id="spl86" role="button" tabindex="0"><div class="lg"></div><div class="pr"></div></div><style>
#st62{transition:filter 1.6s ease}body.spl86 #st62{filter:saturate(.05) brightness(1.22) contrast(.8)}
body.spl86 #menu .mnw,body.spl86 #goHome,body.spl86 .top,body.spl86 #testLaunch{visibility:hidden!important}
#spl86{position:fixed;inset:0;z-index:200;display:none;flex-direction:column;align-items:center;justify-content:center;gap:clamp(18px,6vh,64px);cursor:pointer;outline:0;padding:20px;text-align:center;user-select:none;-webkit-user-select:none;touch-action:manipulation}
body.spl86 #spl86{display:flex}#spl86 .logo2{width:min(700px,86vw);height:auto;max-height:56vh}
#spl86 .pr{font:italic 800 clamp(28px,4.8vw,50px)/1.1 "Barlow Condensed",Inter,sans-serif;color:#ffd21f;-webkit-text-stroke:clamp(5px,.9vw,9px) #6b2a00;paint-order:stroke fill;filter:drop-shadow(0 0 10px #ffb52e) drop-shadow(0 0 28px #ff9a1f);animation:sun86 1.5s ease-in-out infinite}
@keyframes sun86{0%,100%{color:#ffd21f;filter:drop-shadow(0 0 6px #ffb52e) drop-shadow(0 0 14px #ff9a1f)}50%{color:#fff3b0;filter:drop-shadow(0 0 14px #ffd84a) drop-shadow(0 0 44px #ff8a1f)}}
#spl86.go{animation:splo86 .5s ease forwards;pointer-events:none}@keyframes splo86{to{opacity:0;transform:scale(1.12)}}
@media(prefers-reduced-motion:reduce){#spl86 .pr{animation:none}#st62{transition:none}}
.mp86{display:flex;justify-content:center;margin:16px 0 0}.mp86 button{display:inline-flex;align-items:center;gap:10px;border:0;border-radius:16px;background:linear-gradient(#a8f03a,#7cc80f);color:#071632;font:italic 800 26px/1 "Barlow Condensed",Inter,sans-serif;padding:13px 34px;cursor:pointer;box-shadow:0 5px 0 #4d8206,0 12px 24px #0006}.mp86 button:active{transform:translateY(3px);box-shadow:0 2px 0 #4d8206}
#sHome .seg,#hNet,#hLg{display:none!important}
#mpC{max-width:500px;text-align:center}#mpC h3{margin:0 0 4px}#mpC h4{margin:16px 0 8px;color:#AAB9D5;font:700 15px Inter,sans-serif}#mpC .op{display:block;width:100%;margin:0 0 8px;border:2px solid #2c4a8c;border-radius:14px;background:#0f2a5c;color:#fff;padding:13px 16px;cursor:pointer;font:800 18px/1.25 Inter,sans-serif;text-align:center}#mpC .op small{display:block;font:600 14px/1.4 Inter,sans-serif;color:#c3d2ee;margin-top:2px}@media(hover:hover){#mpC .op:hover{border-color:#91E51C}}
@media(max-height:520px){.mp86{margin-top:8px}.mp86 button{font-size:19px;padding:8px 24px}#spl86{gap:12px}}
@media(max-width:1100px){body.final #sOpt .ohead .bk{left:76px}body.final #sOpt .ohead{padding-left:200px;padding-right:96px;min-height:66px}}@media(max-width:560px){body.final #sOpt .ohead{padding:70px 0 0;min-height:0}body.final #sOpt .ohead .bk{top:28px;left:76px}}
</style>`);
const splT=()=>isTouch?L2('Tocca per iniziare','Tap to start'):L2('Premi un tasto per iniziare','Press any key to start');
function splLogo(){const l=document.querySelector('#sHome .logo2'),b=document.querySelector('#spl86 .lg');if(l&&b&&!b.firstChild){const q=l.cloneNode(true);b.append(q)}document.querySelector('#spl86 .pr').textContent=splT()}
function splOpen(){SPL.on=true;document.body.classList.add('spl86');splLogo();$('spl86').setAttribute('aria-label',splT())}
SFX.ok86=()=>{if(AC&&sndOn){tone(523,.09,'triangle',.22);tone(784,.1,'triangle',.2,.07);tone(1047,.24,'triangle',.22,.14);tone(2093,.16,'sine',.05,.14)}};
function splGo(e){if(!SPL.on)return;if(e){if(e.type==='keydown'&&(e.repeat||/^(Shift|Control|Alt|Meta|Tab|F\d+|OS|Audio)/.test(e.key||'')||e.ctrlKey||e.metaKey||e.altKey))return;e.preventDefault();e.stopImmediatePropagation()}SPL.on=false;SPL.t=performance.now();au();
 try{if(AC&&AC.state==='suspended')AC.resume().then(()=>SFX.ok86());else SFX.ok86()}catch(_){}
 const s=$('spl86');s.classList.add('go');document.body.classList.remove('spl86');s.style.display='flex';setTimeout(()=>{s.style.display='';s.classList.remove('go')},520);NV.eat=true}
addEventListener('keydown',splGo,true);for(const k of['pointerdown','mousedown','touchstart'])addEventListener(k,e=>{if(SPL.on){e.preventDefault();e.stopImmediatePropagation()}},{capture:true,passive:false});
/* si parte al rilascio: è il gesto che i browser accettano per far partire l'audio */
addEventListener('pointerup',splGo,true);addEventListener('click',e=>{if(SPL.on)splGo(e);else if(performance.now()-SPL.t<450){e.preventDefault();e.stopImmediatePropagation()}},true);
(function splPad(){if(!SPL.on&&SPL.t)return;requestAnimationFrame(splPad);if(!SPL.on)return;for(const g of navigator.getGamepads?navigator.getGamepads():[])if(g&&g.connected&&g.buttons.some(b=>b.pressed)){splGo();return}})();
{const N=nvTick;nvTick=function(){if(SPL.on)return;return N.apply(this,arguments)}}
{const T=texts;texts=function(){const r=T.apply(this,arguments);if(SPL.on)splLogo();return r}}
/* ---------- Multiplayer: un pulsante sotto le modalità; "in due" non sta più in cima ---------- */
const MP={loc:false};
document.body.insertAdjacentHTML('beforeend','<div class="ov2" id="mpOv"><div class="card2" id="mpC" role="dialog"></div></div>');
function mpShut(){$('mpOv').classList.remove('on')}
function mpOpen(){const o=(id,a,b)=>`<button class="op" id="${id}">${a}<small>${b}</small></button>`;$('mpC').setAttribute('aria-label','Multiplayer');
 $('mpC').innerHTML=`<h3>Multiplayer</h3><h4>${L2('Online','Online')}</h4>${o('mpNet',L2('Gioca con un amico','Play with a friend'),L2('Una stanza per giocare contro o in squadra','A room to play against each other or as a team'))}${o('mpLg',L2('Leghe online','Online leagues'),L2('Campionati e coppe fra più persone','Leagues and cups with more people'))}<h4>${L2('Sullo stesso dispositivo','On the same device')}</h4>${o('mpEx',L2('Amichevole in due','Two-player exhibition'),isTouch?L2('Servono due controller, o un controller e una tastiera','You need two controllers, or a controller and a keyboard'):L2('Tastiera divisa in due, o controller','Shared keyboard, or controllers'))}${o('mpPk',L2('Rigori in due','Two-player penalties'),L2('Uno tira, l’altro para','One shoots, the other saves'))}<button class="chip" id="mpX">${L2('Indietro','Back')}</button>`;
 $('mpOv').classList.add('on');const on=(i,f)=>$(i).onclick=()=>{au();mpShut();f()};on('mpNet',netOpen);on('mpLg',lgOpen);on('mpEx',()=>mpLoc('ex'));on('mpPk',()=>mpLoc('pk'));on('mpX',()=>{})}
function mpLoc(id){CFG.players='2';MP.loc=true;syncKeys();cfgSave();openMode(id)}
function mpSolo(){MP.loc=false;if(CFG.players!=='1'){CFG.players='1';cfgSave()}syncKeys()}
mpSolo();
{const T=toMenu;toMenu=function(){mpSolo();return T.apply(this,arguments)}}
{const B=backHome;backHome=function(){const l=MP.loc&&MN.scr!=='home';if(MN.scr!=='home')mpSolo();const r=B.apply(this,arguments);if(l)mpOpen();return r}}
{const RH=renderHome;renderHome=function(){const r=RH.apply(this,arguments);try{const g=document.querySelector('#sHome .mgrid');if(g&&!$('hMp')){g.insertAdjacentHTML('afterend',`<div class="mp86"><button id="hMp">${svgI('duo',26)}Multiplayer</button></div>`);$('hMp').onclick=()=>{au();SFX.ui&&SFX.ui();mpOpen()}}}catch(err){console.warn(err)}return r}}
/* ---------- partita lasciata a metà chiudendo il gioco: la prima volta si rigioca con un avviso, poi è persa 0–3 ----------
   Carriera: una volta a stagione. Coppa: una volta per coppa. I primi secondi sullo 0–0 non contano. */
const LV86={t:0};
const lvKey=(o,cup)=>{if(cup)return'c|'+(o.jg||[]).length;const e=o.pending&&o.pending.length?o.pending[0]:{k:'league'},b=o.season+'|'+o.round+'|'+e.k+'|';return b+(o.jg||[]).filter(q=>q.k.startsWith(b)).length};
setInterval(()=>{try{if(state!=='3v3'||!M||!M.car||M.car.ex||M.over||LG.cur||NWK.on&&!netH()||quit82())return;const cup=!!M.car.cup,o=cup?CUP:CAR;if(!o||o.live&&o.live.k===M.lv86)return;const k=lvKey(o,cup);o.live={k,x:M.score[0],y:M.score[1]};M.lv86=k;cup?cupSave():carSave()}catch(err){console.warn(err)}},1500);
{const C=carAfterMatch;carAfterMatch=function(){if(M&&M.car){if(M.car.cup){if(CUP)delete CUP.live}else if(CAR&&!LG.cur)delete CAR.live}return C.apply(this,arguments)}}
{const F=cupFinish;cupFinish=function(){if(CUP)delete CUP.live;return F.apply(this,arguments)}}
function lvBox(first,cup){jgBox(first?L2('Partita interrotta','Match interrupted'):L2('Partita persa 0–3','Match lost 0–3'),first?`<p>${L2('L’ultima partita si è chiusa a metà. Per questa volta la rigiochi.','Your last match was closed halfway. This time you can replay it.')}</p><p>${cup?L2('Se in questa coppa succede ancora, la perdi 0–3.','If it happens again in this cup, you lose it 0–3.'):L2('Se succede ancora in questa stagione, la perdi 0–3.','If it happens again this season, you lose it 0–3.')}</p>`:`<p>${L2('Hai chiuso di nuovo il gioco a metà partita: sconfitta a tavolino.','You closed the game halfway through a match again: it is a forfeit.')}</p>`)}
/* restituisce true se la partita è stata chiusa a tavolino */
function lvCheck(cup){const o=cup?CUP:CAR,l=o&&o.live;if(!l||state==='3v3')return false;delete o.live;const save=()=>cup?cupSave():carSave();if(l.k!==lvKey(o,cup)||cup&&!cupMyMatch()){save();return false}
 const s=cup?0:o.season,a=o.ab86&&o.ab86.s===s?o.ab86.n:0;o.ab86={s,n:a+1};save();if(!a){setTimeout(()=>lvBox(true,cup),80);return false}
 if(cup){const m=cupMyMatch();cupFinish(m,m.h===CUP.me?[0,3]:[3,0],false)}else{const ev=nextEvent();if(ev.k!=='nt'){ensureSquad();if(!validLineup())CAR.lineup=autoLineup(CAR.club)}const E=evTeams(ev),mine=ev.k==='nt'?bestFive(E.mine):validLineup()||bestFive(CAR.teams[CAR.club].squad.map(i=>CAR.players[i]));M.car={ev,evRef:ev,home:mine.map(p=>({id:p.id}))};M.goalsBy={};M.cards={};M.hurt={};M.score=[0,3];carAfterMatch(true);M.car=null}
 setTimeout(()=>lvBox(false,cup),80);return true}
{const C=carOpen;carOpen=function(){const r=C.apply(this,arguments);try{lvCheck(false)}catch(err){console.warn(err)}return r}}
{const H=cupHub;cupHub=function(){try{if(CUP&&CUP.live&&lvCheck(true))return}catch(err){console.warn(err)}return H.apply(this,arguments)}}
/* dopo un ricaricamento voluto dal gioco (profilo) non si torna alla schermata d'avvio */
{let s=null;try{s=sessionStorage.getItem('igs_rl86');sessionStorage.removeItem('igs_rl86')}catch(_){}if(!s&&!/[?&]subito\b/.test(location.search))splOpen()}
