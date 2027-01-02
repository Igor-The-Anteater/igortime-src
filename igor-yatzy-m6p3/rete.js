/* Yatzy con Igor · rete. Passa dal "ponte" di Igor su Cloudflare (rigor-ponte-server, già acceso per il calcio): due persone per canale.
   Chi tiene il banco apre un canale per ogni ospite: Y + codice (5) + lettera del posto (A, B, C…). Ne tiene sempre uno libero in più.
   Il calcio usa stanze di 5 caratteri, qui sono 7: non si incontrano mai. */
const URLP=()=>window.PONTESRV||'wss://igor-soccer-ponte.theigortime.workers.dev/',LET='ABCDEFGHJKLMNPQRSTUVWXYZ',MAXS=20;
const AB='ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
export const nuovoCodice=()=>[...crypto.getRandomValues(new Uint8Array(5))].map(x=>AB[x%32]).join('');
function presa(code,i,lato,h){let ws,ka,att,fin=false;
 try{ws=new WebSocket(URLP()+'?r=Y'+code+LET[i]+'&s='+lato)}catch(e){setTimeout(()=>h.close(0),500);return{send(){},close(){},vivo:()=>{}}}
 const via=c=>{if(fin)return;fin=true;clearInterval(ka);clearTimeout(att);h.close(c)};
 const t0=setTimeout(()=>{if(ws.readyState===0){try{ws.close()}catch(e){}via(0)}},9000);
 const vivo=()=>{if(ws.readyState!==1||att)return;try{ws.send('.')}catch(e){}att=setTimeout(()=>{att=0;try{ws.close()}catch(e){}via(0)},7000)};
 ws.onopen=()=>{clearTimeout(t0);ka=setInterval(vivo,20000);h.open&&h.open()};
 ws.onmessage=e=>{if(fin||typeof e.data!=='string')return;const d=e.data;if(d==='.'){clearTimeout(att);att=0;return}
  if(d[0]==='#'){h.segno(d);return}let m;try{m=JSON.parse(d)}catch(_){return}if(m&&typeof m==='object')h.msg(m)};
 ws.onclose=e=>{clearTimeout(t0);via(e.code)};ws.onerror=()=>{};
 return{send(o){if(ws.readyState===1)ws.send(JSON.stringify(o))},vivo,close(){fin=true;clearInterval(ka);clearTimeout(att);clearTimeout(t0);try{ws.close(1000)}catch(e){}}}}

/* il banco. h: {msg(posto,m), su(posto), giu(posto), pronto(), scalzato(), rete(ok)} */
export function banco(code,posti,h){const P=[];let chiuso=false,pronto=false;
 const apri=i=>{if(chiuso)return;const p=P[i]=P[i]||{su:false,ok:false,n:0};
  p.w=presa(code,i,0,{open(){p.ok=true;p.n=0;h.rete(true);if(!pronto){pronto=true;h.pronto()}},
   segno(d){if(d==='#up'){p.su=true;h.su(i);libero()}else if(d==='#bye'){p.su=false;h.giu(i)}},
   msg(m){h.msg(i,m)},
   close(c){if(chiuso)return;p.ok=false;if(p.su){p.su=false;h.giu(i)}if(c===4001){fine();h.scalzato();return}if(!P.some(x=>x.ok))h.rete(false);setTimeout(()=>apri(i),Math.min(8000,600*2**p.n++))}})};
 const libero=()=>{if(P.every(p=>p.su)&&P.length<MAXS)apri(P.length)};
 const fine=()=>{chiuso=true;document.removeEventListener('visibilitychange',vis);for(const p of P)p.w.close()};
 const vis=()=>{if(document.visibilityState==='visible')for(const p of P)p.w.vivo()};document.addEventListener('visibilitychange',vis);
 for(let i=0;i<Math.max(1,Math.min(MAXS,posti));i++)apri(i);
 return{a:(i,m)=>P[i]&&P[i].w.send(m),tutti:m=>{for(const p of P)if(p.su)p.w.send(m)},chiudi:fine}}

/* un ospite. h: {su(), giu(), msg(m), niente(), rete(ok)}; cerca un posto libero partendo dall'ultimo usato */
export function ospite(code,h){let w,i=0,giri=0,pieni=0,dentro=false,mai=true,chiuso=false,t;
 const poi=ms=>{clearTimeout(t);t=setTimeout(prova,ms)};
 function prova(){if(chiuso)return;let esito='';
  w=presa(code,i,1,{segno(d){
    if(d==='#up'){dentro=true;mai=false;giri=pieni=0;h.rete(true);h.su()}
    else if(d==='#bye'){dentro=false;h.giu()}else esito=d},
   msg:m=>h.msg(m),
   close(){if(chiuso)return;const era=dentro;dentro=false;if(era){h.giu();poi(500);return}
    if(esito==='#full'){h.rete(true);if(!mai&&pieni<2&&i>=0){pieni++;poi(900);return}i++;if(i>=MAXS){i=0;poi(1500)}else poi(30);return}
    if(esito==='#no'){h.rete(true);giri++;i=0;if(mai&&giri>=4){chiuso=true;h.niente();return}poi(mai?900:2000);return}
    h.rete(false);giri++;if(mai&&giri>=5){chiuso=true;h.niente(true);return}poi(Math.min(6000,700*giri))}})}
 const vis=()=>{if(document.visibilityState==='visible'&&w)w.vivo()};document.addEventListener('visibilitychange',vis);
 prova();return{invia:m=>w&&w.send(m),chiudi(){chiuso=true;clearTimeout(t);document.removeEventListener('visibilitychange',vis);w&&w.close()}}}
