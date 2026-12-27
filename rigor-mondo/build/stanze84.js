/* ============================================================
   EXTRA 84B — STANZE: ognuna ha nome, codice e la sua partita salvata
   Prima c'era un codice solo e una coppa sola: cambiando amico ci si ritrovava la coppa di quello di prima.
   Ora la coppa giocata insieme sta dentro la stanza finché non finisce, e quella che giochi da solo non si tocca.
   La carriera della stanza è una carriera normale, legata alla stanza. Tutto entra nel profilo.
   ============================================================ */
const RMK='igs_stanze',RM={cur:null,use:null,ren:'',del:'',nw:false};
const rmAll=()=>{const L=pfJ(RMK,[]);return Array.isArray(L)?L.filter(r=>r&&/^[a-z0-9]{2,16}$/.test(r.id)&&/^[A-HJ-NP-Z2-9]{5}$/.test(r.c)):[]},rmList=()=>rmAll().filter(r=>!r.del).sort((a,b)=>(b.t||0)-(a.t||0)),rmPut=L=>pfSet(RMK,JSON.stringify(L)),rmGet=id=>rmAll().find(r=>r.id===id&&!r.del)||null;
function rmSet(id,o){const L=rmAll(),r=L.find(x=>x.id===id);if(!r)return;Object.assign(r,o,{t:Date.now()});rmPut(L);if(RM.cur&&RM.cur.id===id)Object.assign(RM.cur,r)}
const rmCupK=id=>'igs_sc_'+id;
function rmNew(name,code){const L=rmAll();const r={id:Date.now().toString(36)+Math.floor(Math.random()*1296).toString(36),c:code||netCodeNew(),n:nmClean(name,18)||L2('Stanza ','Room ')+(L.length+1),f:'',t:Date.now()};L.push(r);rmPut(L);return r}
/* la stanza che c'era prima tiene il suo codice, così il link dell'amico vale ancora */
if(localStorage.getItem(RMK)==null&&/^[A-HJ-NP-Z2-9]{5}$/.test(RCODE))rmNew('',RCODE);
netCode=()=>{if(!RM.cur)RM.cur=rmList()[0]||rmNew('');return RM.cur.c};
/* quale coppa è in uso: quella della stanza quando si gioca insieme, altrimenti la tua */
function rmUse(id){if(RM.use===id)return;RM.use=id;CUPK=id?rmCupK(id):'rigor_cup';try{CUP=JSON.parse(localStorage.getItem(CUPK))}catch(_){CUP=null}}
function rmTick(){if(coArm()&&RM.cur){if(RM.use!==RM.cur.id&&state==='menu')rmUse(RM.cur.id)}else if(RM.use&&!NWK.on&&state==='menu'&&MN.scr==='home'&&!$('car').classList.contains('on'))rmUse(null)}
setInterval(rmTick,250);
{const S=coSet;coSet=function(on){const r=S.apply(this,arguments);rmTick();return r}}
{const RH=renderHome;renderHome=function(){const r=RH.apply(this,arguments);try{rmTick()}catch(_){}return r}}
{const OM=openMode;openMode=function(id){try{rmTick();if(id==='cup'&&!coArm()&&RM.use)rmUse(null)}catch(_){}
 if(id==='car'&&coArm()&&RM.cur&&RM.cur.car&&slotsGet().some(s=>s.id===RM.cur.car)){au();if(slotLoad(RM.cur.car)){carOpen();return}}return OM.apply(this,arguments)}}
{const CO_=carOpen;carOpen=function(){const r=CO_.apply(this,arguments);try{if(coArm()&&RM.cur&&CAR&&CAR.slot&&RM.cur.car!==CAR.slot){const o=RM.cur.car&&slotsGet().some(s=>s.id===RM.cur.car);if(!o)rmSet(RM.cur.id,{car:CAR.slot})}}catch(err){console.warn(err)}return r}}
const psCupTxt=s=>{let c;try{c=JSON.parse(s||'null')}catch(_){return''}if(!psCupOn(c))return'';const T=c.teams.find(t=>t.id===c.me);if(c.stage==='done')return L2('coppa finita','cup finished')+(c.winner===c.me?' 🏆':'');return L2('coppa in corso con ','cup in progress with ')+T.name};
const rmStat=r=>{const L=[],s=psCupTxt(localStorage.getItem(rmCupK(r.id))),k=r.car&&slotsGet().find(x=>x.id===r.car);if(s)L.push(s);if(k)L.push(L2('carriera: ','career: ')+k.club);if(r.sc&&(r.sc[0]||r.sc[1]||r.sc[2]))L.push(L2('sfide: ','matches: ')+r.sc[0]+'–'+r.sc[1]+(r.sc[2]?L2(', pari ',', drawn ')+r.sc[2]:''));return L.join(' · ')||L2('ancora niente','nothing yet')};
/* coppa: se la stanza non ne ha una e tu ne hai una in corso da solo, scegli */
{const RO=renderOpt;renderOpt=function(){const r=RO.apply(this,arguments);try{if(MN.mode==='cup'&&RM.use&&RM.cur&&!$('rmN84')){const P=document.querySelector('#sOpt .opan'),so=localStorage.getItem('rigor_cup'),me=psCupTxt(localStorage.getItem(CUPK)),t=psCupTxt(so);P.insertAdjacentHTML('afterbegin',`<div class="onote" id="rmN84"><b>${netEsc(RM.cur.n)}</b><br>${me?me:L2('La coppa che cominciate resta in questa stanza finché non finisce','The cup you start stays in this room until it ends')}${!me&&t&&!/finita|finished/.test(t)?`<br><button class="ch2" id="rmMv" style="margin-top:8px">${L2('Porta qui la coppa che hai già in corso','Bring in the cup you already have')}</button>`:''}</div>`);if($('rmMv'))$('rmMv').onclick=()=>{au();if(pfSet(CUPK,so)){pfSet('rigor_cup',null);CUP=JSON.parse(so);renderOpt()}}}}catch(err){console.warn(err)}return r}}
/* in Carriera si legge quale carriera appartiene a una stanza */
{const H0=careerHome;careerHome=function(){const r=H0.apply(this,arguments);try{const L=rmList().map(x=>[x,slotsGet().find(s=>s.id===x.car)]).filter(x=>x[1]);if(L.length)$('carW').insertAdjacentHTML('beforeend',`<div class="box"><b>${L2('Carriere delle stanze','Room careers')}</b>${L.map(([x,s])=>`<div class="muted">${netEsc(s.club)} · ${L2('stanza','room')} ${netEsc(x.n)}</div>`).join('')}</div>`)}catch(err){console.warn(err)}return r}}
/* nome dell'amico, nome della stanza e conto delle sfide */
{const S=netSlow;netSlow=function(m){if(m&&m.k==='hi'&&NWK.host&&RM.cur)m.rn=RM.cur.n;return S.call(this,m)}}
{const N=netMsg;netMsg=function(m){const r=N.apply(this,arguments);if(m&&m.k==='hi'){if(NWK.host&&RM.cur){if(NWK.names[1]&&RM.cur.f!==NWK.names[1])rmSet(RM.cur.id,{f:NWK.names[1]});else rmSet(RM.cur.id,{})}else if(!NWK.host){const x=ROOMS.find(q=>q.c===NWK.code),n=nmClean(m.rn,18);if(x&&n&&x.r!==n){x.r=n;pfSet('igs_rooms',JSON.stringify(ROOMS))}NWK.rn=n}}return r}}
{const E=endMatch;endMatch=function(){try{if(netH()&&!NWK.co&&state==='3v3'&&RM.cur){const s=(RM.cur.sc||[0,0,0]).slice(),[a,b]=M.score;s[a>b?0:b>a?1:2]++;rmSet(RM.cur.id,{sc:s})}}catch(_){}return E.apply(this,arguments)}}
/* ---------- pannello ---------- */
document.head.insertAdjacentHTML('beforeend',`<style>.rm84{display:grid;gap:8px;margin:8px 0 12px;text-align:left}.rm84>div{border-radius:12px;background:#ffffff0f;padding:10px 12px}.rm84 .h{display:flex;align-items:center;gap:10px;justify-content:space-between}.rm84 .h>span{min-width:0;overflow-wrap:anywhere;font:800 16px Inter,sans-serif}.rm84 small{display:block;color:#AAB9D5;font:600 13px/1.4 Inter,sans-serif;margin-top:2px}.rm84 .op{border:0;border-radius:10px;background:#91E51C;color:#071632;font:800 15px Inter,sans-serif;padding:10px 16px;cursor:pointer;flex:none}.rm84 .op:disabled{opacity:.5}.rm84 .t{display:flex;gap:14px}.rm84 .t button{background:none;border:0;padding:6px 0 0;color:#cfe0ff;text-decoration:underline;font:600 13px Inter,sans-serif;cursor:pointer}.rm84 input{margin:0!important;text-align:left!important}</style>`);
function rmOpen(id){RM.cur=rmGet(id);if(!RM.cur)return;rmSet(id,{});netName();netHost()}
{const P=netPanel;netPanel=function(){const r=P.apply(this,arguments);try{const C=$('netC'),H=$('netH');if(!C||!$('netOv').classList.contains('on'))return r;
 if((NWK.wait||NWK.host&&coConn())&&NWK.host&&RM.cur&&!$('rmT')){const h=C.querySelector('h3');h.insertAdjacentHTML('afterend',`<div id="rmT" class="muted2"><b style="color:#fff">${netEsc(RM.cur.n)}</b><br>${netEsc(rmStat(RM.cur))}</div>`)}
 if(H&&!$('rmL')){const L=rmList();H.style.display='none';H.insertAdjacentHTML('afterend',`<label>${L2('Le tue stanze','Your rooms')}</label><div class="rm84" id="rmL">${L.map(x=>`<div>${RM.ren===x.id?`<div class="h"><input id="rmI" maxlength="18" value="${netEsc(x.n)}" aria-label="${L2('Nome della stanza','Room name')}"><button class="op" data-ro="${x.id}">${L2('Salva','Save')}</button></div>`:`<div class="h"><span>${netEsc(x.n)}<small>${x.f?L2('con ','with ')+netEsc(x.f)+' · ':''}${netEsc(rmStat(x))}</small></span><button class="op" data-rp="${x.id}" ${NWK.busy?'disabled':''}>${L2('Apri','Open')}</button></div><div class="t"><button data-rr="${x.id}">${L2('Cambia nome','Rename')}</button><button data-rd="${x.id}">${RM.del===x.id?L2('Sicuro? Si cancella anche la coppa','Sure? Its cup goes too'):L2('Elimina','Delete')}</button></div>`}</div>`).join('')}</div><button class="go" id="rmN" ${NWK.busy||L.length>=12?'disabled':''}>${L2('Nuova stanza','New room')}</button>`);
  const on=(q,f)=>C.querySelectorAll(`[data-${q}]`).forEach(b=>b.onclick=()=>{au();f(b.dataset[q])});on('rp',rmOpen);on('rr',id=>{netName();RM.ren=id;RM.del='';netPanel();$('rmI').focus()});on('ro',id=>{const n=nmClean($('rmI').value,18);if(n)rmSet(id,{n});RM.ren='';netPanel()});
  on('rd',id=>{netName();if(RM.del!==id){RM.del=id;netPanel();return}const A=rmAll(),x=A.find(q=>q.id===id);Object.assign(x,{del:1,t:Date.now()});rmPut(A);pfSet(rmCupK(id),null);if(RM.cur&&RM.cur.id===id)RM.cur=null;RM.del='';netPanel()});
  const I=$('rmI');if(I)for(const n of['keydown','keyup'])I.addEventListener(n,e=>e.stopPropagation());$('rmN').onclick=()=>{au();if(!nmAsk())return;rmOpen(rmNew('').id)}}
 /* stanze degli amici: col nome che hanno dato loro */
 C.querySelectorAll('[data-rm]').forEach(b=>{const x=ROOMS[+b.dataset.rm];if(x&&x.r&&!b.dataset.k){b.dataset.k=1;b.textContent=x.r+L2(' (di ',' (by ')+(x.n||x.c)+')'}})}catch(err){console.warn(err)}return r}}
/* ---------- nel profilo ---------- */
Object.assign(pfPart,{stanze:()=>{const h=localStorage.getItem(RMK)||'',g=localStorage.getItem('igs_rooms')||'';return h||g?JSON.stringify([h,g]):''}});
function rmMerge(a,b){const m=new Map();for(const r of[...a,...b]){const o=m.get(r.id);if(!o||(r.t||0)>(o.t||0))m.set(r.id,r)}return[...m.values()]}
{const Q=cupSave;let t=0;cupSave=function(){const r=Q.apply(this,arguments),k=RM.use?'c_'+RM.use:'coppa';clearTimeout(t);t=setTimeout(()=>{if(PF.on&&!pfSafe())pfOne(k)},1500);return r}}
