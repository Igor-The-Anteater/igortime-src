/* ============================================================
   EXTRA 86C — MENU: "Indietro" sempre nello stesso punto, da pulsante, Esc e controller; nomi uguali ovunque
   ============================================================ */
document.body.insertAdjacentHTML('beforeend',`<button id="bk86"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M15 4 7 12l8 8" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg><span></span></button><style>
#bk86{display:none;position:fixed;left:calc(env(safe-area-inset-left,0px) + 80px);top:calc(env(safe-area-inset-top,0px) + 19px);z-index:70;height:44px;align-items:center;gap:6px;padding:0 16px 0 10px;border-radius:12px;border:2px solid #5f7ab5;background:#0b1d45;color:#fff;font:700 16px Inter,sans-serif;cursor:pointer}#bk86.on{display:flex}
#cBack,#cBack2,#cBackN,#cuBack,#hBack,#cuMenu,#cMenu,#lgX{display:none!important}
body.final #carW{padding-top:78px!important}body.final #sOpt .ohead .bk{left:auto;position:fixed;left:calc(env(safe-area-inset-left,0px) + 80px)!important;top:calc(env(safe-area-inset-top,0px) + 19px)!important;transform:none!important;height:44px;z-index:12}
#appVer{display:none!important}.ver86{margin:14px 0 2px;font:700 13px Inter,sans-serif;color:#fff;text-shadow:0 1px 4px #000;text-align:center}@media(max-height:480px){.ver86{margin:4px 0 0;font-size:12px}}
body.carop86 .top{z-index:12!important}
@media(max-width:900px),(max-height:560px){.ov2.on{align-items:flex-start!important;padding-top:80px!important;box-sizing:border-box}.ov2.on>.card2,.ov2.on>.card{margin-top:0!important;max-height:calc(100dvh - 92px)!important;overflow:auto}}
@media(max-height:560px) and (min-width:700px){.ov2.on{padding:10px 84px!important}.ov2.on>.card2,.ov2.on>.card{max-height:calc(100dvh - 20px)!important}}
#pauseOv.on,#jgOv.on{padding-top:14px!important}@media(max-width:699px){#pauseOv.on{padding-top:80px!important}#jgOv.on>.card2{max-height:calc(100dvh - 28px)!important}}
#carW nav{justify-content:safe center!important;scroll-padding:12px}
@media(pointer:coarse){.ch2,.chip,.ov2 .chips button,#carW .chips button,#carW .btn,.sb,.step button,.ctabs button{min-height:40px}.credL a,#credC a{display:inline-block;padding:9px 0}}
@media(pointer:coarse) and (max-height:480px){#sHome .mfoot .sb{min-height:36px!important}#sHome .mfoot{gap:5px!important}}
</style>`);
const isCarOn=()=>$('car').classList.contains('on')&&/^(car|cup|lg)$/.test(state);
/* il passo indietro di ogni schermata: restituisce la funzione, o niente se si può solo andare avanti */
function bkOf(){if(!isCarOn())return null;const q=i=>$(i)&&$('carW').contains($(i))?$(i):null,ck=i=>()=>q(i).click();
 for(const i of['xClose','cBack2','cBackN','cBack'])if(q(i))return ck(i);
 if(state==='lg')return()=>{if(q('lgX'))q('lgX').click();else lgExit();mpOpen()};
 if(q('hNew'))return()=>carClose();
 if(q('cuBack'))return ck('cuBack');
 if(state==='cup'){if(q('cuPlay')||q('cuNew')||q('cuRest')||q('cuMenu'))return()=>{$('car').classList.remove('on');const co=coArm();toMenu();if(!co)openMode('cup')};return null}
 if(state==='car'&&(document.querySelector('#carW nav')||q('spOk')))return()=>careerHome();
 return null}
function bk86(){if(document.querySelector('.ov2.on'))return false;const f=bkOf();if(!f)return false;au();f();return true}
$('bk86').onclick=e=>{e.stopPropagation();$('bk86').blur();bk86()};for(const n of['pointerdown','pointerup'])$('bk86').addEventListener(n,e=>e.stopPropagation());
setInterval(()=>{const b=$('bk86'),c=isCarOn(),on=c&&!document.querySelector('.ov2.on')&&!!bkOf();if(b.classList.contains('on')!==on)b.classList.toggle('on',on);if(on){const s=L2('Indietro','Back'),e=b.querySelector('span');if(e.textContent!==s)e.textContent=s}document.body.classList.toggle('carop86',c)},120);
/* le schermate che vanno solo avanti (risultato, fine stagione): Esc e B premono "Continua" */
const fwd86=()=>{if(!isCarOn())return null;const L=[...document.querySelectorAll('#cNext,#cGo,#cuNext,#cuGo')].filter(e=>e.offsetParent);return L[0]||null};
const endB86=()=>state==='3v3End'&&$('end').classList.contains('on')?$('bMenu'):null;
function step86(){if(bk86())return true;const f=fwd86()||endB86();if(f){f.click();return true}if(state==='pk2'){homeGo();return true}return false}
addEventListener('keydown',e=>{if(e.code==='Escape'&&!SPL.on&&[...document.querySelectorAll('.ov2.on')].pop()===$('netOv')&&$('netX')){e.preventDefault();e.stopImmediatePropagation();$('netX').click();return}if(e.code==='Escape'&&!SPL.on&&!e.repeat&&[...document.querySelectorAll('.ov2.on')].pop()===$('pauseOv')){e.preventDefault();e.stopImmediatePropagation();$(M&&M.preTac===2?'pQuit':'pRes').click();return}if(e.code!=='Escape'||e.defaultPrevented||SPL.on||CAPT||document.querySelector('.ov2.on')||WM.on)return;if(/INPUT|TEXTAREA|SELECT/.test((document.activeElement||{}).tagName)){document.activeElement.blur();return}if(step86()){e.preventDefault();e.stopImmediatePropagation()}},true);
{const B=nvBack;nvBack=function(top){if(top.id==='pauseOv'&&M&&M.preTac===2){$('pQuit').click();return}if(top.id==='car'||top.id==='end'||isCarOn()&&!top.classList.contains('ov2')){if(step86())return}return B.apply(this,arguments)}}
/* col controller si arriva anche a Home e Indietro */
{const N=nvList;nvList=function(top){const L=N.apply(this,arguments);for(const id of['goHome','bk86']){const e=$(id);if(!e||top.contains(e)||getComputedStyle(e).display==='none')continue;const r=e.getBoundingClientRect();L.push({e,r,x:r.left+r.width/2,y:r.top+r.height/2})}return L}
 const F=nvFix;nvFix=function(top){if(NV.el&&(NV.el.id==='goHome'||NV.el.id==='bk86')&&NV.el.isConnected&&getComputedStyle(NV.el).display!=='none'&&NV.top===top.id)return nvList(top);return F.apply(this,arguments)}}
/* da Multiplayer si torna a Multiplayer */
let FM86=false;{const O=mpOpen;mpOpen=function(){FM86=false;const r=O.apply(this,arguments);for(const i of['mpNet','mpLg']){const b=$(i),f=b.onclick;b.onclick=()=>{f();FM86=i==='mpNet'}}return r}
 new MutationObserver(()=>{if(!FM86||$('netOv').classList.contains('on'))return;setTimeout(()=>{if(FM86&&state==='menu'&&MN.scr==='home'&&!coArm()&&!NWK.on&&!NWK.busy&&!WM.on&&!document.querySelector('.ov2.on')){FM86=false;mpOpen()}},60)}).observe($('netOv'),{attributes:true,attributeFilter:['class']})}
{const H=homeGo;homeGo=function(){FM86=false;if(WM.on&&WM.close)try{WM.close()}catch(_){}return H.apply(this,arguments)}}
/* dalla preparazione della partita si torna alle opzioni */
{const q=$('pQuit'),f=q.onclick;q.onclick=function(){const pre=M&&M.preTac===2&&state==='3v3',ex=pre&&(!M.car||M.car.ex),cup=pre&&M.car&&M.car.cup,two=MP.loc,net=NWK.on||coArm(),r=f.apply(this,arguments);if(net)return r;if(ex&&state==='menu'&&MN.scr==='home'){if(two)mpLoc('ex');else openMode('ex')}else if(cup&&state==='menu'&&CUP)cupHub();return r}}
/* "Esplora" non resta aperto quando si esce dalla carriera */
{const C=carOpen;carOpen=function(){EXPL=null;return C.apply(this,arguments)};const H=careerHome;careerHome=function(){EXPL=null;return H.apply(this,arguments)};const T=toMenu;toMenu=function(){EXPL=null;return T.apply(this,arguments)}}
{const R=carRender;carRender=function(){if(EXPL&&!(CAR.leagues&&CAR.leagues[EXPL.nat]))EXPL=null;const r=R.apply(this,arguments);const s=document.querySelector('#carW nav .sel');if(s){const n=s.closest('nav');n.scrollLeft=s.offsetLeft-n.offsetLeft-(n.clientWidth-s.offsetWidth)/2}return r}}
/* cambiare lingua ridisegna anche carriera, coppa e leghe */
{const b=$('bLang'),f=b.onclick;b.onclick=function(){const r=f.apply(this,arguments);try{if(isCarOn()){if($('hNew'))careerHome();else if(state==='car'&&document.querySelector('#carW nav'))carRender();else if(state==='cup'&&($('cuPlay')||$('cuRest')||$('cuNew')))cupHub();else if(state==='lg')LG.v?lgHub():lgOpen()}else if($('mpOv').classList.contains('on'))mpOpen()}catch(err){console.warn(err)}return r}}
/* un tasto del controller fa una cosa sola: chi lo aveva prima prende quello liberato */
function padSwap(prev){const now=CFG.pad;for(const a in now){const o=(prev[a]||[]).join();if(o===(now[a]||[]).join())continue;for(const x in now)if(x!==a&&(now[x]||[]).some(i=>now[a].includes(i)&&!(prev[a]||[]).includes(i))){now[x]=now[x].filter(i=>!now[a].includes(i));if(!now[x].length)now[x]=(prev[a]||[]).filter(i=>!now[a].includes(i)).slice(0,1);cfgSave();return true}}return false}
{let P=JSON.stringify(CFG.pad||{});setInterval(()=>{const n=JSON.stringify(CFG.pad||{});if(n===P)return;try{if($('ctlOv').classList.contains('on')&&padSwap(JSON.parse(P)))ctlRender()}catch(_){}P=JSON.stringify(CFG.pad||{})},200)}
/* squadre dal colore scuro: il nome si legge lo stesso */
const lum86=c=>{const x=document.createElement('canvas').getContext('2d');x.fillStyle='#000';x.fillStyle=c;const h=x.fillStyle;if(h[0]!=='#')return 1;const[r,g,b]=[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255);return .3*r+.59*g+.11*b};
setInterval(()=>{const e=$('end');if(!e.classList.contains('on'))return;for(const q of e.querySelectorAll('[style*="color"]'))if(!q.dataset.l86){q.dataset.l86=1;const c=getComputedStyle(q).color.match(/\d+/g);if(c&&(.3*c[0]+.59*c[1]+.11*c[2])/255<.38&&q.textContent.trim()&&getComputedStyle(q).backgroundColor==='rgba(0, 0, 0, 0)')q.style.color='#F5F7FA'}},300);
/* parole uguali dappertutto */
Object.assign(TX,{menu:['Home','Home'],padT:['Controller (PlayStation, Xbox…)','Controller (PlayStation, Xbox…)'],padNone:['Nessun controller: collegalo (USB o Bluetooth) e premi un tasto.','No controller: connect it (USB or Bluetooth) and press a button.'],pressBtn:['premi un tasto del controller…','press a controller button…'],padTab:['Controller','Controller'],ctlB:['Comandi','Controls']});
for(const k of['p2note','btNote','kbNote'])if(TX[k])TX[k]=[TX[k][0].replace(/joystick/g,'controller'),TX[k][1].replace(/gamepad/g,'controller')];
for(const k in TX)if(Array.isArray(TX[k])&&TX[k].length===2&&k!=='helpTxt'&&/gamepad/i.test(TX[k][1])&&typeof TX[k][0]==='string')TX[k]=[TX[k][0].replace(/joystick/g,'controller').replace(/Joystick/g,'Controller'),TX[k][1].replace(/gamepad/g,'controller').replace(/Gamepad/g,'Controller')];
for(const k of['st_bal','st_wings','st_tiki','st_counter','st_long','subsB','tacT','quit','rpBtn','cfgB','helpB'])if(TX[k])TX[k]=TX[k].map(noEmo);
Object.assign(TX,{fIn:['5 contro 5 indoor','5-a-side indoor'],subsB:['Formazione e cambi','Line-up and subs']});
{const RH=renderHome;renderHome=function(){const r=RH.apply(this,arguments);const S=$('sHome');if(S&&!S.querySelector('.ver86'))S.insertAdjacentHTML('beforeend',`<div class="ver86">Igor Soccer Stars · v${APPVER}</div>`);return r}}
setInterval(()=>{if(state!=='3v3')$('bSpec').classList.remove('on')},300);
/* pannello di prova dei rigori: parte chiuso */
{const P=startPK;startPK=function(){document.body.classList.add('penmin');return P.apply(this,arguments)}}
{const C=cfgRender;cfgRender=function(){const r=C.apply(this,arguments);const c=$('cfgC'),b=[...c.children].find(e=>e.matches('.go')&&e.textContent.trim()===t('close'));if(b)c.append(b);return r}}
document.head.insertAdjacentHTML('beforeend','<style>@media(max-width:400px){#subOv td,#subOv th{padding-left:2px!important;padding-right:2px!important}#subOv table{font-size:12px}}</style>');
texts();
