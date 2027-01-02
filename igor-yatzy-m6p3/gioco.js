/* Yatzy con Igor · la pagina: ingresso, stanza, tavolo e pannello */
import*as M from'./motore.js?v=1';
import{banco,ospite,nuovoCodice}from'./rete.js?v=1';
import{Tavolo}from'./tavolo.js?v=1';
import{croupier,avatar,pronti}from'./disegni.js?v=1';
import{battuta,ozio}from'./battute.js?v=1';
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const leggi=(st,k)=>{try{return JSON.parse(st().getItem(k))}catch(e){return null}},scrivi=(st,k,v)=>{try{v==null?st().removeItem(k):st().setItem(k,JSON.stringify(v))}catch(e){}};
const L=()=>localStorage,Q=()=>sessionStorage;
const faccia=n=>{const P={1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]}[n]||[];return`<svg viewBox="0 0 60 60" aria-hidden="true"><rect x="1" y="1" width="58" height="58" rx="12" fill="${n?'#c3142d':'#54172a'}"/>${n?'<path d="M8 12Q9 6 16 5H44Q52 6 53 12Q30 7 8 12" fill="#fff" opacity=".22"/>':''}${P.map(i=>`<circle cx="${15+i%3*15}" cy="${15+(i/3|0)*15}" r="${n===1?7:5.2}" fill="#fff"/>`).join('')}</svg>`};
const nuovoId=()=>[...crypto.getRandomValues(new Uint8Array(9))].map(x=>'abcdefghijklmnopqrstuvwxyz012345'[x%32]).join('');

/* ---------- ingresso ---------- */
const KT=window.IgorHouse,mio=KT.ME||{},DEF={igor:{k:'igor',head:'cap',hcol:'#e0463c'},she:{k:'she',head:'bow',hcol:'#ff8ab6'},queer:{k:'queer',head:'star',hcol:'nb'},carla:{k:'carla'},dingo:{k:'dingo'},sofia:{k:'sofia'}};
const NAV={igor:'Igor',she:'Shigor',queer:'Queegor',carla:'Carla',dingo:'Dingo',sofia:'Sofia'},CAMPI=['head','hcol','glasses','gcol','ears','ecol'];
const vest=o=>{const r={};for(const k of CAMPI)if(typeof o[k]==='string')r[k]=o[k];return r};
if(mio.avatar&&DEF[mio.avatar]&&mio.head!==undefined)DEF[mio.avatar]=Object.assign({k:mio.avatar},vest(mio));
const pulito=a=>{const r={k:a&&NAV[a.k]?a.k:'igor'};for(const k of CAMPI)if(a&&typeof a[k]==='string'&&/^(#[0-9a-fA-F]{6}|[a-z]{0,8})$/.test(a[k]))r[k]=a[k];return r};
const nomeP=s=>String(s||'').replace(/[\u0000-\u001f\u200b-\u200f\u202a-\u202e\u2066-\u2069]/g,'').trim().slice(0,16);
DEF.igor.hcol=DEF.igor.hcol==='#e0463c'?['#e0463c','#f6d34a','#2f6fd6','#ff8ab6','#7fe3ef','#ffffff'][M.caso32()%6]:DEF.igor.hcol;let io={n:'',a:Object.keys(DEF)[M.caso32()%6]};{const v=leggi(L,'igy_io');if(v&&DEF[v.a])io={n:nomeP(v.n),a:v.a}}
const salvaIo=()=>scrivi(L,'igy_io',io);
$('nome').value=io.n;$('nome').oninput=e=>{io.n=nomeP(e.target.value);io.mano=1;salvaIo()};
function avs(){$('avs').innerHTML=Object.keys(DEF).map(k=>`<button type="button" data-k="${k}" aria-pressed="${io.a===k}"><canvas width="116" height="155"></canvas>${NAV[k]}</button>`).join('');for(const b of $('avs').children){avatar(b.firstChild,DEF[b.dataset.k],0);b.onclick=()=>{io.a=b.dataset.k;salvaIo();avs()}}}
$('dd').innerHTML=[6,3,5,1,4].map(faccia).join('');
const errore=s=>{$('err').textContent=s||''};
$('bCrea').onclick=()=>{suonoOk();if(!nomeOk())return;errore('');crea()};
$('fEntra').onsubmit=e=>{e.preventDefault();suonoOk();const c=$('cod').value.toUpperCase().replace(/[^A-Z0-9]/g,'');if(!nomeOk())return;if(c.length!==5){errore('Il codice ha 5 lettere o numeri.');$('cod').focus();return}errore('');vai(c)};
function nomeOk(){if(io.n)return true;errore('Prima scrivi il tuo nome.');$('nome').focus();return false}
{const c=(location.hash||'').slice(1).toUpperCase();if(/^[A-Z0-9]{5}$/.test(c))$('cod').value=c}

/* account: facoltativo, si entra anche da ospite */
let conto=null,cu=null;
function acc(stato){const A=$('acc');if(cu){A.innerHTML=`<p>Accesso fatto come <b>${esc(cu.nome||'giocatore')}</b></p><button id="aE">Esci dall’account</button>`;$('aE').onclick=()=>conto.esci();return}
 A.innerHTML=`<p>${stato||'Puoi giocare come ospite, oppure usare il tuo account di Igor Time.'}</p><button class="chiaro" id="aG" ${conto?'':'disabled'}>Accedi con Google</button><details><summary>Accedi con email e password</summary><form id="aF"><input id="aM" type="email" autocomplete="username" placeholder="Email" aria-label="Email" required><input id="aP" type="password" autocomplete="current-password" placeholder="Password" aria-label="Password" required><button>Accedi</button></form></details>`;
 const no=e=>{if(/popup-closed|cancelled/.test(e.code||''))return;acc(/credential|password|user-not/.test(e.code||'')?'Email o password non corrette.':'Accesso non riuscito: puoi giocare come ospite.')};
 $('aG').onclick=()=>conto.google().catch(no);$('aF').onsubmit=e=>{e.preventDefault();if(conto)conto.entra($('aM').value.trim(),$('aP').value).catch(no)}}
acc();import('./conto.js?v=1').then(c=>{conto=c;acc();c.ascolta(u=>{cu=u;if(u){if(u.nome&&!io.mano){io.n=nomeP(u.nome);$('nome').value=io.n}const d=u.dati;if(DEF[d.avatar]){DEF[d.avatar]=Object.assign({k:d.avatar},vest(d));if(!leggi(L,'igy_io'))io.a=d.avatar;avs()}salvaIo()}acc()})}).catch(()=>acc('L’account non è raggiungibile: puoi giocare come ospite.'));

/* ---------- partita ---------- */
let S=null,me=null,net=null,capo=false,mostrato=0,evVisto=0,inCorso=false,sel=null,mieiH=null,bancoVia=0,reteOk=true,tav=null,tm=0;
const dentro=()=>!!net,ioP=()=>S.P.find(p=>p.id===me),nome=id=>(S.P.find(p=>p.id===id)||{n:'?'}).n;
const ricorda=()=>{const r={code:S.code,me,capo,at:Date.now(),S};scrivi(Q,'igy_ora',{code:S.code,me});scrivi(L,'igy_st',r)};
function entraTavolo(){$('casa').hidden=true;$('gioco').hidden=false;if(!tav){try{tav=new Tavolo($('tav'),{dado:toccaDado,colpo,etich:etichette})}catch(e){console.warn(e);avviso('Il tavolo 3D non parte su questo dispositivo: si gioca lo stesso dal pannello.');tav={siedi(){},tira:()=>new Promise(r=>setTimeout(r,600)),tieni(){},via(){},vai(){}}}window.__tav=tav}}
function azzera(){if(net)net.chiudi();net=null;S=null;capo=false;mostrato=evVisto=0;inCorso=false;sel=mieiH=null;bancoVia=0;clearTimeout(tm);fumo('');avviso('')}
function casa(msg){azzera();scrivi(Q,'igy_ora',null);if(tav)tav.via();$('gioco').hidden=true;$('casa').hidden=false;$('pan').innerHTML='';errore(msg);riprendi();if(location.hash)history.replaceState(null,'',location.pathname)}
function crea(){azzera();me=nuovoId();S=M.nuovaStanza(nuovoCodice(),{id:me,n:io.n,a:pulito(DEF[io.a])});apriBanco(1)}
function apriBanco(posti){capo=true;S.host=me;history.replaceState(null,'','#'+S.code);entraTavolo();const posto=new Map;
 const manda=()=>net.tutti({t:'st',S});
 net=banco(S.code,posti,{pronto(){},rete(ok){reteOk=ok;stato()},su(){},
  giu(i){for(const[id,j]of posto)if(j===i){posto.delete(id);const p=S.P.find(x=>x.id===id);if(p&&p.on){p.on=false;S.v++;cambia()}}},
  scalzato(){/* qualcun altro tiene il banco adesso: si torna ospiti */const c=S.code;net=null;capo=false;vai(c,me,S)},
  msg(i,m){if(m.t==='ciao'&&/^[a-z0-5]{9}$/.test(m.id||'')){
    if(S.P.some(p=>p.id===m.id)&&m.c===S.code&&(m.ep|0)>S.ep){net.a(i,{t:'dammi'});return}
    if(S.P.some(p=>p.id===m.id)&&m.id===me)return;
    const r=M.entra(S,{id:m.id,n:nomeP(m.n)||'Ospite',a:pulito(m.a)});if(r){net.a(i,{t:'no',r});return}posto.set(m.id,i);cambia();return}
   const id=[...posto].find(x=>x[1]===i)?.[0];
   if(m.t==='tieni'&&m.S&&m.S.code===S.code&&(m.S.ep|0)>S.ep&&m.S.P.some(p=>p.id===me)){S=m.S;S.host=me;S.ep++;for(const p of S.P)p.on=p.id===me;cambia();net.tutti({t:'chi'});return}
   if(!id)return;if(m.t==='mossa'&&m.m&&['tira','tieni','segna'].includes(m.m.k)){if(M.mossa(S,id,m.m))cambia();else net.a(i,{t:'st',S})}
   else if(m.t==='addio'){posto.delete(id);M.togli(S,id);cambia()}}});
 apriBanco.manda=manda;apriBanco.fuori=id=>{const i=posto.get(id);posto.delete(id);if(i!=null)net.a(i,{t:'fuori'})};cambia()}
function cambia(){ricorda();apriBanco.manda();clearTimeout(tm);if(S.ph==='start'&&S.st.win)tm=setTimeout(()=>{if(capo&&M.comincia(S))cambia()},5600);aggiorna()}
function vai(code,id,S0){if(!S0)azzera();me=id||nuovoId();capo=false;S=S0||null;entraTavolo();stato('Cerco la stanza '+code+'…');if(!S)$('pan').innerHTML='<h2>Un momento…</h2><p class="nota">Igor sta preparando la sedia.</p>';
 const ciao=()=>net.invia({t:'ciao',id:me,n:io.n||(S&&ioP()?ioP().n:''),a:pulito(DEF[io.a]),c:code,ep:S?S.ep:0});
 net=ospite(code,{rete(ok){reteOk=ok;stato()},su(){bancoVia=0;ciao();stato()},giu(){if(!bancoVia)bancoVia=Date.now();stato()},
  niente(r){casa(r?'La rete non risponde: controlla la connessione e riprova.':'Nessuna stanza aperta con il codice '+code+'.')},
  msg(m){if(m.t==='st'&&m.S&&Array.isArray(m.S.P)){if(S&&m.S.ep<S.ep)return;S=m.S;if(!ioP()){casa('Non fai più parte di questa stanza.');return}history.replaceState(null,'','#'+code);ricorda();aggiorna()}
   else if(m.t==='dammi'&&S)net.invia({t:'tieni',S});else if(m.t==='chi')ciao();
   else if(m.t==='no')casa(m.r==='piena'?'La stanza è piena.':'In quella stanza la partita è già cominciata.');
   else if(m.t==='fuori')casa('Chi tiene il banco ha liberato la tua sedia.')}})}
function gioca(m){if(!S)return;if(capo){if(M.mossa(S,me,m))cambia()}else net.invia({t:'mossa',m})}
/* se chi tiene il banco sparisce, chiunque al tavolo può continuare con lo stato che ha già */
function prendiBanco(){const old=S.host;net.chiudi();net=null;S.ep++;S.host=me;for(const p of S.P)p.on=p.id===me;bancoVia=0;apriBanco(S.P.length+1);avviso('')}
function avviso(h){if(avviso.h===h)return;avviso.h=h;$('avv').innerHTML=h?`<span>${h}</span>`:''}
function stato(t){if(!dentro()&&!t)return;if(t)return avviso(esc(t));if(!reteOk)return avviso('Connessione persa, riprovo…');if(!capo&&bancoVia&&S){const s=(Date.now()-bancoVia)/1000;avviso(`Aspetto che torni ${esc(nome(S.host))}…${s>10?'<button class="oro" id="bBan">Continua senza</button>':''}`);if($('bBan'))$('bBan').onclick=()=>prendiBanco();return}avviso('')}
setInterval(()=>{if(dentro()&&bancoVia)stato()},2000);
function riprendi(){const r=leggi(L,'igy_st'),ok=r&&r.S&&r.S.ph!=='end'&&Date.now()-r.at<864e5&&r.S.P.length>1;$('ripr').hidden=!ok;if(ok){$('ripr').firstElementChild.textContent='Hai una partita aperta nella stanza '+r.code+'.';$('bRip').onclick=()=>{suonoOk();torna(r)}}}
function torna(r){me=r.me;S=r.S;if(r.capo){for(const p of S.P)p.on=p.id===me;apriBanco(S.P.length+1)}else vai(r.code,r.me,r.S)}

/* ---------- mostrare lo stato ---------- */
async function aggiorna(){if(!S)return;$('stz').textContent=S.code;const i=Math.max(0,S.P.findIndex(p=>p.id===me));tav.siedi(S.P,i);
 const turno=S.ph==='play'?S.P[S.t].id:S.ph==='start'?S.st.win||S.st.todo[0]:null;if(aggiorna.t!==turno){aggiorna.t=turno;sel=null;mieiH=null}
 if(inCorso){pannello();return}
 if(S.rl&&S.rl.id!==mostrato){const primo=mostrato===0&&S.rl.id>1,rl=S.rl;mostrato=rl.id;sel=null;mieiH=null;if(!primo){inCorso=true;tav.vai(rl.p);pannello()}const s0=S;await tav.tira(rl,S.h,primo);if(!S||S.code!==s0.code)return;inCorso=false;if(S.ph==='play'&&S.n===0&&S.rl.id===rl.id)setTimeout(()=>{if(S&&!inCorso&&S.ph==='play'&&S.n===0)tav.via()},500);aggiorna();return}
 if(!S.rl||S.ph==='lobby')mostrato=S.rl?S.rl.id:0;
 if(S.ph==='play'&&S.n)tav.tieni(S.P[S.t].id===me&&mieiH?mieiH:S.h);else if(S.ph==='play'&&aggiorna.v!==S.t+'|'+S.rl?.id){const k=aggiorna.v=S.t+'|'+S.rl?.id;setTimeout(()=>{if(S&&!inCorso&&S.ph==='play'&&S.n===0&&aggiorna.v===k)tav.via()},900)}else if(S.ph==='lobby')tav.via();
 tav.vai(turno);if(S.ev&&S.ev.i!==evVisto){const nuovo=evVisto!==0||S.ev.i<3;evVisto=S.ev.i;if(nuovo){fumo(battuta(S,S.ev));jingle(S.ev)}}
 if(turno===me&&aggiorna.b!==S.v&&S.n===0&&S.ph==='play'){if(aggiorna.tm!==S.v){aggiorna.tm=S.v;if(navigator.vibrate)try{navigator.vibrate(60)}catch(e){}}}
 pannello()}

let eti={};
function etichette(Ln,ig){if(!S)return;const N=$('nomi'),turno=aggiorna.t,ch=S.P.map(p=>[p.id,p.n,p.on,M.totale(p),p.id===turno,S.ph,S.st&&(S.st.res[p.id]||S.st.old[p.id]),p.r].join()).join('|');
 if(ch!==eti.ch&&!inCorso||!eti.ch){eti={ch};N.innerHTML=S.P.map(p=>{const v=S.ph==='start'?(S.st.res[p.id]?'dado: '+S.st.res[p.id]:'…'):S.ph==='lobby'?'':M.totale(p)+' punti';return`<div data-id="${esc(p.id)}" class="${p.id===turno?'ora ':''}${p.on||p.id===S.host?'':'off'}"><b>${esc(p.n)}</b>${v||!p.on?`<small>${p.on||p.id===S.host?v:'non collegato'}</small>`:''}</div>`}).join('')}
 const W=$('scena').clientWidth,H=$('scena').clientHeight;for(const d of N.children){const q=Ln[d.dataset.id];if(!q)continue;const w=d.offsetWidth,h=d.offsetHeight,x=Math.max(6,Math.min(W-w-6,q[0]-w/2)),y=Math.max(54,Math.min(H-h-6,q[1]-(d.dataset.id===me?0:h*.35)));d.style.transform=`translate(${x|0}px,${y|0}px)`}
 const f=$('fum');if(f.classList.contains('on')){const w=f.offsetWidth,h=f.offsetHeight;const dx=ig[0]>W/2?-w-14:34;f.style.transform=`translate(${Math.max(8,Math.min(W-w-8,ig[0]+dx))|0}px,${Math.max(54,Math.min(H*.45,ig[1]-h/2+10))|0}px)`}}
let ft=0;function fumo(t){clearTimeout(ft);const f=$('fum');if(!t){f.classList.remove('on');return}f.textContent=t;f.classList.add('on');ft=setTimeout(()=>f.classList.remove('on'),2200+t.length*65)}
setInterval(()=>{if(S&&dentro()&&!inCorso&&S.ph!=='end'&&!$('fum').classList.contains('on')&&Math.random()<.5)fumo(ozio())},19000);

function toccaDado(i){if(!S||inCorso||S.ph!=='play'||!S.n||S.P[S.t].id!==me||S.left<1)return;mieiH=(mieiH||S.h).slice();mieiH[i]=mieiH[i]?0:1;tav.tieni(mieiH);tic();clearTimeout(toccaDado.t);const h=mieiH;toccaDado.t=setTimeout(()=>gioca({k:'tieni',h}),250);pannello()}
const dadi=(d,h,att)=>`<div class="dadi">${[0,1,2,3,4,5].map(i=>`<button data-d="${i}" class="${h&&h[i]?'t':''}" ${att?'':'disabled'} aria-pressed="${!!(h&&h[i])}" aria-label="Dado ${i+1}: ${d?d[i]:'non tirato'}${h&&h[i]?', tenuto':''}">${faccia(d?d[i]:0)}</button>`).join('')}</div>`;
function tabella(){const e=S.ev||{},R=(c,t,f)=>`<tr class="${c}"><th scope="row">${t}</th>${S.P.map(p=>`<td>${f(p)}</td>`).join('')}</tr>`,r=c=>`<tr><th scope="row">${c.up?'Tutti i '+c.up:c.n}</th>${S.P.map(p=>`<td class="${p.id===me?'me ':''}${e.c===c.k&&e.p===p.id?'ult':''}">${c.k in p.s?p.s[c.k]:''}</td>`).join('')}</tr>`;
 return`<div class="scr"><table class="seg"><thead><tr><th>Punti</th>${S.P.map(p=>`<th>${esc(p.n)}</th>`).join('')}</tr></thead><tbody>${M.CAT.slice(0,6).map(r).join('')}${R('som','Somma 1–6',p=>M.sopra(p))}${R('som','Bonus (da 75)',p=>M.bonus(p)||'−'+(75-M.sopra(p)))}${M.CAT.slice(6).map(r).join('')}${R('tot','Totale',M.totale)}</tbody></table></div>`}
const ritratti=()=>{for(const c of $('pan').querySelectorAll('canvas[data-p]')){const p=S.P.find(x=>x.id===c.dataset.p);if(p)avatar(c,p.a,0)}};
const via=p=>capo&&p.id!==me?`<button class="va" data-via="${esc(p.id)}">Togli</button>`:'';

function pannello(){const P=$('pan');if(!S)return;const su=P.scrollTop;let h='';const p=ioP();
 if(S.ph==='lobby'){h=`<h2>La stanza è pronta</h2><div class="codice" aria-label="Codice ${S.code.split('').join(' ')}">${esc(S.code)}</div><div class="riga"><button class="chiaro" data-a="copia">Copia il link</button>${navigator.share?'<button data-a="manda">Condividi</button>':''}</div>
  <h3>Al tavolo: ${S.P.length}</h3><ul class="gen">${S.P.map(q=>`<li><canvas width="84" height="112" data-p="${esc(q.id)}"></canvas><span>${esc(q.n)}${q.id===me?' (tu)':''}<small>${q.id===S.host?'tiene il banco':q.on?'':'non collegato'}</small></span>${via(q)}</li>`).join('')}</ul>
  ${capo?`<label class="chk"><input type="checkbox" id="oB" ${S.o.bank?'checked':''}><span>Tiri risparmiati<small>I tiri che non usi si sommano al turno dopo</small></span></label><div class="azi"><button class="oro" data-a="avvia">${S.P.length>1?`Avvia la partita in ${S.P.length}`:'Gioca in solitario'}</button></div>`:`<p class="nota" style="margin-top:16px">${S.o.bank?'Si gioca con i tiri risparmiati. ':''}Aspetta che ${esc(nome(S.host))} avvii la partita.</p>`}`}
 else if(S.ph==='start'){const t=S.st,mio=t.todo[0]===me&&!inCorso;h=`<h2>${t.spareggio?'Spareggio!':'Chi comincia?'}</h2><p class="nota" style="text-align:left">Un dado a testa: il numero più alto comincia, poi si va in senso orario.</p>
  <ul class="gen">${S.P.map(q=>`<li><canvas width="84" height="112" data-p="${esc(q.id)}"></canvas><span>${esc(q.n)}<small>${inCorso&&S.rl.p===q.id?'sta tirando…':t.win===q.id?'comincia!':t.todo[0]===q.id?q.id===me?'tocca a te':'è il suo momento':t.el.includes(q.id)?'':'aspetta'}</small></span><b>${inCorso&&S.rl.p===q.id?'':t.res[q.id]||t.old[q.id]||''}</b>${via(q)}</li>`).join('')}</ul>${mio?'<div class="azi"><button class="oro" data-a="tira">Tira il dado</button></div>':''}`}
 else if(S.ph==='play'){const q=S.P[S.t],mio=q.id===me,d=inCorso?null:S.d,H=mio&&mieiH?mieiH:S.h,resto=S.n?S.left:3+(S.o.bank?q.r:0);
  h=`<div class="testa"><h2>${mio?'Tocca a te':'Tocca a '+esc(q.n)}</h2><div class="tiri"><b>${inCorso?'…':resto}</b>${!inCorso&&resto===1?'tiro':'tiri'}</div></div>${dadi(d,d?H:null,mio&&d&&S.left>0)}`;
  if(inCorso)h+='<p class="nota">I dadi rotolano…</p>';
  else if(!mio){h+=`<p class="nota">${S.n?S.left?esc(q.n)+' sta scegliendo i dadi da tenere':esc(q.n)+' sta scegliendo la casella':'Primo tiro in arrivo'}</p>`;if(!q.on&&q.id!==S.host)h+=`<p class="nota">${esc(q.n)} non è più collegato. Può rientrare con lo stesso telefono. ${via(q)}</p>`}
  else if(!S.n)h+=`<p class="nota">Il primo tiro è con tutti e sei i dadi${S.o.bank&&q.r?`, e hai ${q.r} ${q.r===1?'tiro risparmiato':'tiri risparmiati'}`:''}.</p><div class="azi"><button class="oro" data-a="tira">Tira i 6 dadi</button></div>`;
  else{const rit=6-H.reduce((a,b)=>a+(b?1:0),0);h+=`<p class="nota">${S.left?'Tocca i dadi da tenere, poi ritira gli altri.':'Tiri finiti: scegli dove segnare.'}</p>`;
   const lib=M.CAT.filter(c=>!(c.k in q.s)),si=lib.flatMap(c=>M.opzioni(c.k,S.d).map(o=>({c,o}))).sort((a,b)=>(a.c.k==='jol')-(b.c.k==='jol')||b.o.v-a.o.v),no=lib.filter(c=>!M.opzioni(c.k,S.d).length),B=(c,v,t)=>{const on=sel&&sel.c===c.k&&sel.v===v;return`<button data-c="${c.k}" data-v="${v}" class="${on?'s':''}" aria-pressed="${!!on}"><span>${c.up?'I '+c.up+(v?' (bonus)':''):c.n}<small>${esc(t)}</small></span><b>${v}</b></button>`};
   if(si.length)h+=`<h3>Puoi segnare</h3><div class="ops">${si.map(({c,o})=>B(c,o.v,o.t)).join('')}</div>`;
   h+=si.length?`<details ${sel&&sel.v===0||pannello.z?'open':''} id="dz"><summary>Oppure barra una casella con 0</summary><div class="ops z">${lib.map(c=>B(c,0,c.h)).join('')}</div></details>`:`<h3>Con questi dadi non entra niente: barra una casella</h3><div class="ops z">${no.map(c=>B(c,0,c.h)).join('')}</div>`;
   const cs=sel&&M.catDi(sel.c),nm=cs&&(cs.up?'nei '+cs.up:'in '+cs.n);
   h+=`<div class="azi">${sel?`<button class="oro" data-a="segna">${sel.v?`Segna ${sel.v} ${nm}`:`Barra ${cs.up?'i '+cs.up:cs.n}`}</button>`:''}${S.left?`<button class="${sel?'':'oro'}" data-a="tira" ${rit?'':'disabled'}>${rit?rit===1?'Ritira 1 dado':`Ritira ${rit} dadi`:'Libera un dado per ritirare'}</button>`:sel?'':'<button disabled>Scegli una casella</button>'}</div>`}
  h+=`<h3>La scheda</h3>${tabella()}`}
 else{const r=S.P.slice().sort((a,b)=>M.totale(b)-M.totale(a)),m=M.totale(r[0]),w=r.filter(x=>M.totale(x)===m);h=`<h2>${inCorso?'Ultimo tiro…':w.length>1?'Pareggio: '+esc(w.map(x=>x.n).join(' e ')):S.P.length>1?(w[0].id===me?'Hai vinto!':'Vince '+esc(w[0].n)+'!'):'Partita finita!'}</h2><ul class="gen" style="margin:12px 0">${r.map(q=>`<li><canvas width="84" height="112" data-p="${esc(q.id)}"></canvas><span>${esc(q.n)}</span><b>${M.totale(q)}</b></li>`).join('')}</ul>${capo?'<div class="azi"><button class="oro" data-a="avvia">Rivincita</button><button data-a="lobby">Cambia giocatori</button></div>':`<p class="nota">${esc(nome(S.host))} può far partire la rivincita.</p>`}${tabella()}`}
 const gi=S.ph+S.t+S.n;if(h!==pannello.h){const f=document.activeElement&&P.contains(document.activeElement)?[...document.activeElement.attributes].filter(a=>a.name.startsWith('data-')).map(a=>`[${a.name}="${CSS.escape(a.value)}"]`).join(''):'';P.innerHTML=h;pannello.h=h;ritratti();P.scrollTop=pannello.g===gi?su:0;pannello.g=gi;if(f){const e=P.querySelector(f);if(e)e.focus({preventScroll:true})}const z=$('dz');if(z)z.ontoggle=()=>{pannello.z=z.open};const o=$('oB');if(o)o.onchange=()=>gioca({k:'opz',bank:o.checked})}}
const link=()=>location.origin+location.pathname+'#'+S.code;
$('pan').addEventListener('click',e=>{const b=e.target.closest('button');if(!b||b.disabled)return;suonoOk();const D=b.dataset;
 if(D.d!=null)toccaDado(+D.d);else if(D.c){const v=+D.v;sel=sel&&sel.c===D.c&&sel.v===v?null:{c:D.c,v};tic();pannello()}
 else if(D.via){const q=S.P.find(x=>x.id===D.via);if(!q)return;finestra(`<h2>Togliere ${esc(q.n)}?</h2><p>${S.ph==='lobby'?'Potrà rientrare con il codice.':'La sua sedia e i suoi punti spariscono da questa partita.'}</p><div class="riga"><button data-x>No</button><button class="oro" id="dS">Togli</button></div>`);$('dS').onclick=()=>{$('dlg').close();apriBanco.fuori(q.id);gioca({k:'via',id:q.id})}}
 else if(D.a==='tira'){const h=mieiH||S.h;clearTimeout(toccaDado.t);b.disabled=true;gioca({k:'tira',h})}
 else if(D.a==='segna'&&sel){const s=sel;b.disabled=true;sel=null;gioca({k:'segna',c:s.c,v:s.v})}
 else if(D.a==='avvia')gioca({k:'avvia'});else if(D.a==='lobby')gioca({k:'lobby'});
 else if(D.a==='copia')navigator.clipboard.writeText(link()).then(()=>{b.textContent='Link copiato'},()=>{b.textContent=link()});
 else if(D.a==='manda')navigator.share({title:'Yatzy con Igor',text:'Vieni a giocare a Yatzy con Igor! Codice: '+S.code,url:link()}).catch(()=>{})});

/* ---------- finestre ---------- */
function finestra(h){$('dC').innerHTML=h;for(const x of $('dC').querySelectorAll('[data-x]'))x.onclick=()=>$('dlg').close();if(!$('dlg').open)$('dlg').showModal()}
$('dlg').addEventListener('click',e=>{if(e.target===$('dlg'))$('dlg').close()});
$('bEsci').onclick=()=>{if(!S){casa('');return}const g=S.ph==='play'||S.ph==='start',al=S.P.length>1;finestra(`<h2>Uscire dalla stanza?</h2><p>${capo&&al?'Tieni tu il banco: gli altri potranno continuare senza di te.':g&&al?'La tua sedia si libera e i tuoi punti spariscono. Se vuoi solo fare una pausa, chiudi la pagina: potrai rientrare.':'Potrai rientrare con il codice.'}</p><div class="riga"><button data-x>Resto</button><button class="oro" id="dS">Esci</button></div>`);$('dS').onclick=()=>{$('dlg').close();if(!capo&&net)net.invia({t:'addio'});scrivi(L,'igy_st',null);const n=net;net=null;setTimeout(()=>n&&n.chiudi(),150);casa('')}};
$('bReg').onclick=()=>finestra(`<h2>Come si gioca</h2><ul><li>A ogni turno si tirano 6 dadi, fino a 3 volte. Il primo tiro è con tutti i dadi, poi scegli quali tenere.</li><li>Alla fine del turno riempi sempre una casella. Se non entra niente, ne barri una con 0.</li><li>Ogni casella si usa una volta sola.</li><li>Tiri risparmiati: quelli che non usi si sommano al turno dopo (chi crea la stanza può toglierli).</li><li>Con almeno 75 punti nelle caselle da 1 a 6 prendi 50 punti di bonus.</li></ul><p><b>Caselle.</b> Coppia, doppia coppia, tripla coppia, tris, quaterna, cinque uguali, full (3+2), 4+2 e 3+3 valgono la somma dei dadi usati. Scala minima 15, massima 20, completa 21. Jolly: la somma di tutti i dadi. Yazzi: 100.</p><p><b>I dadi sono onesti.</b> Ogni numero è estratto dal generatore crittografico del browser: 1 possibilità su 6 per faccia, ogni tiro indipendente dagli altri.</p><button class="oro gr" data-x>Ho capito</button>`);

/* ---------- suoni ---------- */
let ac=null,muto=!!leggi(L,'igy_muto'),rum=null;const bA=$('bAudio');const mu=()=>bA.setAttribute('aria-pressed',String(!muto));mu();bA.onclick=()=>{muto=!muto;scrivi(L,'igy_muto',muto?1:null);mu();suonoOk()};
function suonoOk(){if(muto)return null;try{ac=ac||new(window.AudioContext||window.webkitAudioContext);if(ac.state==='suspended')ac.resume()}catch(e){ac=null}return ac}
document.addEventListener('pointerdown',suonoOk,{passive:true});
function colpo(v,dado){if(muto||!ac||ac.state!=='running')return;if(!rum){rum=ac.createBuffer(1,ac.sampleRate*.12,ac.sampleRate);const d=rum.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=(Math.random()*2-1)*Math.exp(-i/d.length*9)}
 const t=ac.currentTime,s=ac.createBufferSource(),f=ac.createBiquadFilter(),g=ac.createGain();s.buffer=rum;s.playbackRate.value=.8+Math.random()*.5;f.type='bandpass';f.frequency.value=dado?3100+Math.random()*900:620+Math.random()*260;f.Q.value=dado?3.2:1.1;g.gain.value=Math.min(.75,v*.055)*(dado?1.1:1.5);s.connect(f).connect(g).connect(ac.destination);s.start(t)}
function nota(fr,t,d,v){const o=ac.createOscillator(),g=ac.createGain();o.type='triangle';o.frequency.value=fr;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.01);g.gain.exponentialRampToValueAtTime(.0008,t+d);o.connect(g).connect(ac.destination);o.start(t);o.stop(t+d)}
const tic=()=>{if(!muto&&ac&&ac.state==='running')nota(880,ac.currentTime,.07,.06)};
function jingle(e){if(muto||!ac||ac.state!=='running')return;const t=ac.currentTime+.02,F=(L,p=.09,v=.1)=>L.forEach((f,i)=>nota(f,t+i*p,.35,v));if(e.k==='segna')F(e.b||e.v>=100?[523,659,784,1047,1319,1568]:e.v>=24?[523,659,784,1047]:[659,784]);else if(e.k==='barra')F([392,349],.12,.07);else if(e.k==='fine')F([523,523,659,784,659,784,1047],.14);else if(e.k==='comincia')F([440,554,659],.1);else if(e.k==='entra')F([784,988],.1,.07)}

/* ---------- si parte ---------- */
avs();const R0=leggi(Q,'igy_ora'),Rs=leggi(L,'igy_st');
pronti().then(()=>{avs();const c=$('cIgor').getContext('2d');croupier(c,0);setInterval(()=>{if($('casa').hidden)return;croupier(c,1);setTimeout(()=>croupier(c,0),130)},3900);
 if(R0&&Rs&&Rs.code===R0.code&&Rs.me===R0.me)torna(Rs);else if(R0)vai(R0.code,R0.me);else{$('casa').hidden=false;riprendi()}});
window.__igy={get S(){return S},get capo(){return capo},get me(){return me},get fermo(){return!inCorso}};
