
/* ============================================================
   EXTRA 80 — LEGHE ONLINE CON LE SQUADRE NUOVE
   Il gioco manda al server nome, stemma, colori e giocatori; la forza resta uguale per tutti, come deciso.
   Le leghe create prima restano com'erano.
   ============================================================ */
const lgHex=c=>/^#[0-9a-f]{6}$/i.test(c)?c:'#3A5BD9',lgTid=k=>{const T=wTeam(k),t=WLD.t[k];return[T.name,T.short,T.nat,lgHex(T.col),Math.round(T.hue+75),t[8].split('|').slice(0,16)]},lgPick=()=>{const k=wId(CFG.t0);return k>=0&&k<432?k:0};
{const C=lgCall;lgCall=function(op,o){if(WLD&&op==='create'&&o&&o.o){const me=lgPick(),K=new Set([me]),n=o.o.size;while(K.size<=n)K.add(Math.floor(Math.random()*432));o=Object.assign({},o,{tn:'',tm:lgTid(me),o:Object.assign({},o.o,{tms:[...K].slice(1).map(lgTid)})})}else if(WLD&&op==='join'&&o)o=Object.assign({},o,{tm:lgTid(lgPick())});return C.call(this,op,o)}}
{const H=lgHome;lgHome=function(){const r=H.apply(this,arguments);try{if(WLD)for(const id of['lgT1','lgT2']){const i=$(id);if(!i)continue;const k=lgPick(),l=document.querySelector(`label[for="${id}"]`);i.value='';i.style.display='none';if(l)l.textContent=L2('La tua squadra','Your team');i.insertAdjacentHTML('afterend',`<button class="btn sm alt lgTm" type="button"><img src="mondo/c/${k}.svg" width="26" height="30" alt=""><span>${WLD.t[k][0]}</span><small>${L2('cambia','change')}</small></button>`);
  i.nextElementSibling.onclick=()=>{au();const nm=$('lgNm');if(LG.form&&nm)LG.form.name=nm.value;LG.pre=$('lgC').value;WM.open({title:L2('La tua squadra','Your team'),sel:lgPick(),onPick:n=>{CFG.t0='w'+n;cfgSave();lgHome()}})}}}catch(err){console.warn(err)}return r}}
document.head.insertAdjacentHTML('beforeend',`<style>.lgTm{display:flex!important;align-items:center;justify-content:center;gap:9px;margin:4px auto 12px;max-width:100%}.lgTm span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.lgTm small{opacity:.8;font-weight:700}</style>`);
document.head.insertAdjacentHTML('beforeend',`<style>#carW header:has(#lgX),#carW header:has(#lgB){display:grid!important;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);align-items:center}
#carW header:has(#lgX)>*,#carW header:has(#lgB)>*{position:static!important;transform:none!important;margin:0!important;max-width:none!important;width:auto!important}
#carW header:has(#lgX)>div:not(.money),#carW header:has(#lgB)>div:not(.money){grid-column:2;grid-row:1;text-align:center}#carW header:has(#lgX)>.money,#carW header:has(#lgB)>.money{grid-column:3;grid-row:1;justify-self:end}#carW header:has(#lgB)>:first-child:not(div){grid-column:1;grid-row:1;justify-self:start}
#lgL>.muted,#lgL>p,#lgL>div:only-child{grid-column:1/-1;text-align:center}</style>`);
