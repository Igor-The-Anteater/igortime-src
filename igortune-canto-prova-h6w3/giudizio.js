/* I due giudizi, calcolati sulla stessa registrazione dell'altezza.
   frames: [{t: secondi dall'inizio della melodia, m: altezza MIDI o null}], win: [{s,e,m}] */
const TOL=.55;
/* A: il giudizio attuale di Igor Tune, rifatto passo per passo come in tempoTick()/judge() */
function giudizioAttuale(frames,win,soglia=7){let oct=null;const W=win.map(w=>({s:w.s,e:w.e,m:w.m,errs:[]}));
  for(const f of frames){if(f.t<0)continue;let i=W.findIndex(w=>f.t>=w.s&&f.t<w.e);const w=W[Math.max(0,i)];let e=null;
    if(f.m!=null){const e0=f.m-w.m;if(oct==null)oct=Math.round(e0/12);e=e0-12*oct;if(Math.abs(e)>7.5){oct=Math.round(e0/12);e=e0-12*oct}}
    if(i>-1){const dur=w.e-w.s;if(f.t>=w.s+dur*.15+.12&&f.t<=w.e-.06)w.errs.push(e)}}
  const q=W.map(w=>judge(w,TOL)),v=Math.round(10*q.reduce((a,x)=>a+x,0)/q.length);return{q,v,ok:v>=soglia}}
/* B: il giudizio elastico. 1) trova lo spostamento costante (latenza o cantante in ritardo) che spiega meglio tutta la melodia;
   2) lascia a ogni nota un piccolo margine in più; 3) i respiri e le consonanti non contano come errori. */
function giudizioElastico(frames,win,spb,soglia=7){const V=frames.filter(f=>f.m!=null);
  const vuoto={q:win.map(()=>0),v:0,ok:false,ritardo:null,ottava:0,cent:null,note:[]};if(V.length<8)return vuoto;
  const at=(w,d)=>{const L=w.e-w.s,a=w.s+L*.18+d,z=w.e-L*.14+d;let voc=0,inn=0,near=0,tot=0;const es=[];
    for(const f of frames){if(f.t<a)continue;if(f.t>z)break;tot++;if(f.m==null)continue;voc++;const e=f.m-w.m-12*oct;es.push(e);if(Math.abs(e)<TOL)inn++;if(Math.abs(e)<TOL*2)near++}
    return{tot,voc,inn:voc?inn/voc:0,near:voc?near/voc:0,pres:tot?voc/tot:0,es}};
  const maxD=Math.min(.45,spb*.5);let best=null,oct=0;const prove=[];
  const cand=[...new Set(V.map(f=>{const w=win.find(w=>f.t>=w.s&&f.t<w.e);return w?Math.round((f.m-w.m)/12):null}).filter(x=>x!=null))];
  for(const o of cand){oct=o;for(let k=-15;k<=Math.round(maxD/.02);k++){const d=k*.02;let sc=0;for(const w of win){const r=at(w,d);sc+=r.inn*Math.min(1,r.pres/.5)}sc=sc/win.length;prove.push({sc,d,o});if(!best||sc>best.sc)best={sc,d,o}}}
  if(!best)return vuoto;oct=best.o;
  /* molti spostamenti vicini vanno bene uguale: si prende il centro del gruppo */
  {const g=prove.filter(p=>p.o===oct&&p.sc>=best.sc-.015).map(p=>p.d);best.d=(Math.min(...g)+Math.max(...g))/2}
  const mar=Math.min(.14,spb*.16),note=[];
  const q=win.map(w=>{let b=null;for(let x=-3;x<=3;x++){const r=at(w,best.d+x*mar/3),val=r.inn*Math.min(1,r.pres/.5)-Math.abs(x)*.01;if(!b||val>b.val)b={val,r,x}}
    const r=b.r,es=r.es.slice().sort((a,b)=>a-b),med=es.length?es[es.length>>1]:null;note.push({cent:med==null?null:Math.round(med*100),spost:Math.round(b.x*mar/3*1000)});
    if(r.pres<.3)return 0;return r.inn>=.6?1:r.inn>=.35||r.near>=.75?.5:0});
  const v=Math.round(10*q.reduce((a,x)=>a+x,0)/q.length),cs=note.map(n=>n.cent).filter((c,i)=>c!=null&&q[i]>0).sort((a,b)=>a-b);
  return{q,v,ok:v>=soglia,ritardo:Math.round(best.d*1000),ottava:oct,cent:cs.length?cs[cs.length>>1]:null,note}}
