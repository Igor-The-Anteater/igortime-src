
/* ============================================================
   EXTRA 81A — RETE: se i due browser non riescono a parlarsi, la partita passa dal "ponte" su Cloudflare
   Prima si prova il collegamento diretto (più veloce); dopo 6 secondi, o appena dà errore, entra il ponte.
   ============================================================ */
const PT={ws:null,tm:0,ka:0,used:false,tried:false,err:null},PTURL=()=>window.PONTESRV||'wss://igor-soccer-ponte.theigortime.workers.dev/';
const ptUp=()=>!!(NWK.slow&&NWK.slow.open&&NWK.fast&&NWK.fast.open);
function ptEnd(){clearTimeout(PT.tm);clearInterval(PT.ka);const w=PT.ws;PT.ws=null;PT.used=false;if(w)setTimeout(()=>{try{w.close(1000)}catch(_){}},200)}
function ptConn(w,label){const h={},c={label,open:false,pt:true,on(e,f){(h[e]=h[e]||[]).push(f);return c},emit(e,d){for(const f of h[e]||[])f(d)},send(d){if(w.readyState===1)w.send(d)},close(){},dataChannel:{get bufferedAmount(){return w.bufferedAmount}}};return c}
function ptUse(w){if(PT.used)return;PT.used=true;clearTimeout(NWK.to);if(!NWK.peer)NWK.peer={destroy(){}};const s=ptConn(w,'slow'),f=ptConn(w,'fast');w.S=s;w.F=f;netConn(s);netConn(f);s.open=f.open=true;NWK.way='relay';s.emit('open')}
function ptDrop(w){if(!w.S||!w.S.open)return;const s=w.S;w.S.open=w.F.open=false;s.emit('close')}
function ptOpen(side){ptEnd();let w;try{w=new WebSocket(PTURL()+'?r='+NWK.code+'&s='+side)}catch(_){return}PT.ws=w;w.binaryType='arraybuffer';
 w.onopen=()=>{if(PT.ws!==w)return;PT.ka=setInterval(()=>{try{w.send('.')}catch(_){}},20000);if(side===0&&NWK.host&&NWK.busy){NWK.busy=false;NWK.wait=true;if(!NWK.peer)NWK.peer={destroy(){}};netSay('');netPanel()}};
 w.onmessage=e=>{if(PT.ws!==w)return;const d=e.data;if(typeof d!=='string'){if(w.F)w.F.emit('data',d);return}if(d==='.')return;
  if(d[0]==='#'){if(d==='#up'){if(side===1&&!ptUp()){w.send('#use');ptUse(w)}}else if(d==='#use'){if(side===0)ptUse(w)}else if(d==='#bye'){const u=PT.used;PT.used=false;if(u)ptDrop(w)}else if(side===1&&(d==='#no'||d==='#full')){PT.ws=null;if(PT.err)ptFail();}return}
  if(w.S)w.S.emit('data',d)};
 w.onclose=()=>{if(PT.ws!==w)return;clearInterval(PT.ka);PT.ws=null;const u=PT.used;PT.used=false;if(u)ptDrop(w);else if(side===1&&PT.err)ptFail()};w.onerror=()=>{}}
let ptFail=()=>{};
{const E=netErr;ptFail=()=>{const e=PT.err;PT.err=null;if(NWK.busy&&!ptUp())E(e)};
 netErr=function(e){const ty=e&&e.type;if(ptUp())return;/* chi ospita: se il ponte è aperto la stanza c'è lo stesso */
  if(NWK.host&&ty!=='unavailable-id'&&PT.ws&&PT.ws.readyState<2)return;
  if(!NWK.host&&NWK.busy&&!(PT.ws&&PT.ws.readyState<2)&&!PT.tried){PT.tried=true;PT.err=e;ptOpen(1);return}
  if(!NWK.host&&PT.ws&&PT.ws.readyState<2){PT.err=e;return}return E.apply(this,arguments)}}
{const H=netHost;netHost=function(){const r=H.apply(this,arguments);PT.err=null;ptOpen(0);return r}}
{const J=netJoin;netJoin=function(){PT.tried=false;PT.err=null;ptEnd();const r=J.apply(this,arguments);if(NWK.busy&&!NWK.host){const c=NWK.code;PT.tm=setTimeout(()=>{if(NWK.busy&&!NWK.host&&NWK.code===c&&!ptUp()&&!PT.tried){PT.tried=true;ptOpen(1)}},6000)}return r}}
{const C=netClose;netClose=function(){const r=C.apply(this,arguments);ptEnd();return r}}
{const R=netReady;netReady=function(){clearTimeout(PT.tm);if(PT.used)NWK.way='relay';else if(!NWK.host&&PT.ws)ptEnd();return R.apply(this,arguments)}}
/* dal ponte i pacchetti veloci passano 30 volte al secondo: basta, e non si consuma il piano gratuito */
{const F=netFast;let odd=[0,0,0];netFast=function(u){if(PT.used){const k=new Uint8Array(u.buffer||u,u.byteOffset||0,1)[0];if((k===1||k===2)&&(odd[k]^=1))return;if(u.buffer)u=u.buffer.slice(u.byteOffset,u.byteOffset+u.byteLength)}return F.call(this,u)}}
