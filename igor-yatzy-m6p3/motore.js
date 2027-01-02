/* Yatzy con Igor · motore: dadi, punteggi, turni. Nessuna grafica e nessuna rete, così si può provare da solo.
   Lo stato S vive da chi tiene il banco (chi ha creato la stanza); gli altri mandano le mosse e ricevono S. */
const N=[1,2,3,4,5,6];
/* Un dado onesto: numeri casuali crittografici del browser. 252 è multiplo di 6: i valori da 252 a 255 si scartano,
   così ogni faccia ha esattamente 1 probabilità su 6 e ogni tiro è indipendente da tutti gli altri. */
export function dado(){const b=new Uint8Array(1);do crypto.getRandomValues(b);while(b[0]>=252);return 1+b[0]%6}
export const caso32=()=>crypto.getRandomValues(new Uint32Array(1))[0];

export const CAT=[...N.map(n=>({k:'n'+n,n:['Uno','Due','Tre','Quattro','Cinque','Sei'][n-1],h:'somma dei '+n,up:n})),
{k:'cop',n:'Coppia',h:'2 uguali'},{k:'dop',n:'Doppia coppia',h:'2 + 2'},{k:'tri',n:'Tripla coppia',h:'2 + 2 + 2'},
{k:'t3',n:'Tris',h:'3 uguali'},{k:'t4',n:'Quaterna',h:'4 uguali'},{k:'t5',n:'Cinque di un tipo',h:'5 uguali'},
{k:'ful',n:'Full',h:'3 + 2'},{k:'f24',n:'Due e quattro',h:'4 + 2'},{k:'f33',n:'Tre e tre',h:'3 + 3'},
{k:'smi',n:'Scala minima',h:'1 2 3 4 5'},{k:'sma',n:'Scala massima',h:'2 3 4 5 6'},{k:'sco',n:'Scala completa',h:'1 2 3 4 5 6'},
{k:'jol',n:'Jolly',h:'somma di tutto'},{k:'yaz',n:'Yazzi',h:'6 uguali'}];
export const catDi=k=>CAT.find(c=>c.k===k);

/* tutti i modi di segnare questi sei dadi in una casella: [{v:punti, t:descrizione}], dal migliore */
export function opzioni(k,d){
 const c=[0,0,0,0,0,0,0];for(const x of d)c[x]++;
 const G=m=>N.filter(n=>c[n]>=m).reverse(),somma=d.reduce((a,b)=>a+b,0),O=(v,t)=>[{v,t}];
 if(k[0]==='n'){const n=+k[1];return c[n]?O(n*c[n],`${c[n]} × ${n}`):[]}
 const due=(a,b)=>{let m=null;for(const x of G(a))for(const y of G(b))if(x!==y){const v=a*x+b*y;if(!m||v>m.v)m={v,t:a===b?`${x} e ${y}`:`${a} × ${x} e ${b} × ${y}`}}return m?[m]:[]};
 switch(k){
  case'cop':return G(2).map(n=>({v:2*n,t:'di '+n}));
  case't3':return G(3).map(n=>({v:3*n,t:'di '+n}));
  case't4':return G(4).map(n=>({v:4*n,t:'di '+n}));
  case't5':return G(5).map(n=>({v:5*n,t:'di '+n}));
  case'dop':return due(2,2);
  case'tri':{const g=G(2);return g.length===3?O(2*(g[0]+g[1]+g[2]),g.join(', ')):[]}
  case'ful':return due(3,2);case'f24':return due(4,2);case'f33':return due(3,3);
  case'smi':return[1,2,3,4,5].every(n=>c[n])?O(15,'1–5'):[];
  case'sma':return[2,3,4,5,6].every(n=>c[n])?O(20,'2–6'):[];
  case'sco':return N.every(n=>c[n])?O(21,'1–6'):[];
  case'jol':return O(somma,'somma');
  case'yaz':return G(6).length?O(100,'di '+G(6)[0]):[]}
 return[]}

export const sopra=p=>N.reduce((a,n)=>a+(p.s['n'+n]||0),0);
export const bonus=p=>sopra(p)>=75?50:0;
export const totale=p=>CAT.reduce((a,c)=>a+(p.s[c.k]||0),0)+bonus(p);
export const piena=p=>CAT.every(c=>c.k in p.s);

export const MAXP=10;
export const nuovaStanza=(code,me)=>({f:1,ep:1,v:1,code,host:me.id,ph:'lobby',P:[gioc(me)],o:{bank:true},t:0,n:0,left:0,d:null,h:[0,0,0,0,0,0],rl:null,st:null,ev:{i:0,k:''}});
const gioc=m=>({id:m.id,n:m.n,a:m.a,on:true,r:0,s:{}});
const ev=(S,k,o)=>{S.ev=Object.assign({i:S.ev.i+1,k,z:caso32()%9973},o)};
export function entra(S,m){
 let p=S.P.find(x=>x.id===m.id);if(p){p.on=true;if(S.ph==='lobby'){p.n=unico(S,m.n,m.id);p.a=m.a}S.v++;return''}
 if(S.ph!=='lobby')return'iniziata';if(S.P.length>=MAXP)return'piena';
 p=gioc(m);p.n=unico(S,m.n,m.id);S.P.push(p);S.v++;ev(S,'entra',{p:p.id});return''}
function unico(S,n,id){let x=n,i=2;while(S.P.some(p=>p.id!==id&&p.n.toLowerCase()===x.toLowerCase()))x=n.slice(0,13)+' '+i++;return x}
const turno=(S,i)=>{S.t=i;S.n=0;S.d=null;S.h=[0,0,0,0,0,0];S.left=0};

export function togli(S,id){const i=S.P.findIndex(p=>p.id===id);if(i<0)return false;
 S.P.splice(i,1);S.v++;if(!S.P.length)return true;
 if(S.ph==='start'&&S.st){S.st.todo=S.st.todo.filter(x=>x!==id);S.st.el=S.st.el.filter(x=>x!==id);delete S.st.res[id];if(S.st.win===id)S.st.win=null;if(!S.st.todo.length&&!S.st.win)esito(S)}
 else if(S.ph==='play'){if(i<S.t)S.t--;else if(i===S.t){turno(S,i%S.P.length);avanti(S,S.t)}if(S.P.every(piena))S.ph='end'}
 ev(S,'via',{});return true}
function avanti(S,da){for(let k=0;k<S.P.length;k++){const j=(da+k)%S.P.length;if(!piena(S.P[j])){turno(S,j);return}}S.ph='end'}
function esito(S){const t=S.st;if(!t.el.length){t.el=S.P.map(p=>p.id);t.todo=t.el.slice();t.res={};return}
 const m=Math.max(...t.el.map(x=>t.res[x])),w=t.el.filter(x=>t.res[x]===m);
 if(w.length===1){t.win=w[0];ev(S,'comincia',{p:w[0],v:m})}else{t.old=Object.assign({},t.old,t.res);t.el=w;t.todo=w.slice();t.res={};t.spareggio=true;ev(S,'pari',{v:m})}}

/* una mossa. Torna true se è valida */
export function mossa(S,id,m){
 const i=S.P.findIndex(p=>p.id===id);if(i<0)return false;const p=S.P[i],capo=id===S.host;let ok=false;
 if(m.k==='avvia'&&capo&&(S.ph==='lobby'||S.ph==='end')){
  for(const q of S.P){q.s={};q.r=0}turno(S,0);S.rl=null;const ids=S.P.map(q=>q.id);
  if(ids.length===1){S.ph='play';S.st=null}else{S.ph='start';S.st={el:ids,todo:ids.slice(),res:{},old:{},win:null,spareggio:false}}ev(S,'avvia',{});ok=true}
 else if(m.k==='opz'&&capo&&S.ph==='lobby'){S.o.bank=!!m.bank;ok=true}
 else if(m.k==='via'&&capo&&m.id!==id)return togli(S,m.id);
 else if(m.k==='lobby'&&capo&&S.ph==='end'){S.ph='lobby';ok=true}
 else if(m.k==='tira'&&S.ph==='start'&&S.st.todo[0]===id){const v=dado();S.st.todo.shift();S.st.res[id]=v;
  S.rl={id:(S.rl?S.rl.id:0)+1,z:caso32(),p:id,m:[1],d:[v],uno:true};ev(S,'uno',{p:id,v});if(!S.st.todo.length)esito(S);ok=true}
 else if(S.ph==='play'&&S.t===i){
  if(m.k==='tira'){const M=S.n?N.map((_,j)=>m.h&&m.h[j]?0:1):[1,1,1,1,1,1];
   if(S.n&&(S.left<1||!M.some(x=>x)))return false;
   if(S.n)S.left--;else S.left=2+(S.o.bank?p.r:0);
   S.d=M.map((x,j)=>x?dado():S.d[j]);S.h=M.map(x=>x?0:1);S.n++;
   S.rl={id:(S.rl?S.rl.id:0)+1,z:caso32(),p:id,m:M,d:S.d.slice()};ev(S,'tiro',{p:id,n:S.n,l:S.left});ok=true}
  else if(m.k==='tieni'&&S.n&&Array.isArray(m.h)){S.h=N.map((_,j)=>m.h[j]?1:0);ok=true}
  else if(m.k==='segna'&&S.n&&catDi(m.c)&&!(m.c in p.s)){const v=+m.v;
   if(v!==0&&!opzioni(m.c,S.d).some(o=>o.v===v))return false;
   const b0=bonus(p);p.s[m.c]=v;p.r=S.o.bank?S.left:0;ev(S,v?'segna':'barra',{p:id,c:m.c,v,b:bonus(p)>b0?1:0});avanti(S,i+1);if(S.ph==='end')ev(S,'fine',{p:id,c:m.c,v,b:bonus(p)>b0?1:0});ok=true}}
 if(ok)S.v++;return ok}
/* dopo il dado d'inizio: comincia chi ha fatto di più, poi in senso orario */
export function comincia(S){if(S.ph!=='start'||!S.st.win)return false;const i=S.P.findIndex(p=>p.id===S.st.win);S.ph='play';S.st=null;turno(S,Math.max(0,i));S.v++;return true}
