/* Codice preso tale e quale da Igor Tune (igortune-prova-r4m8, commit c347f03) */
const S={lang:'it',names:'it',vol:100};
const TAU=Math.PI*2,clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),lerp=(a,b,t)=>a+(b-a)*t;
const $=id=>document.getElementById(id);
const ri=(a,b)=>a+Math.floor(Math.random()*(b-a+1)),pick=a=>a[Math.floor(Math.random()*a.length)];
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const el=(tag,cls,html)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(html!=null)e.innerHTML=html;return e};
const tt=(it,en)=>it,T2=a=>Array.isArray(a)?a[0]:a;
const NIT=['Do','Do♯','Re','Mi♭','Mi','Fa','Fa♯','Sol','La♭','La','Si♭','Si'],NEN=['C','C♯','D','E♭','E','F','F♯','G','A♭','A','B♭','B'];
const nm=m=>(S.names==='it'?NIT:NEN)[((Math.round(m)%12)+12)%12];
const NAT=[0,2,4,5,7,9,11];
const isNat=m=>NAT.includes(((m%12)+12)%12);
const nats=(lo,hi)=>{const r=[];for(let m=lo;m<=hi;m++)if(isNat(m))r.push(m);return r};
const dia=m=>{const o=Math.floor(m/12)-5,pc=((m%12)+12)%12;return o*7+(NAT.includes(pc)?NAT.indexOf(pc):NAT.indexOf(pc-1))}; // steps from C4 (a sharp sits on its natural)

/* ---------- keys: signatures, spelling and names of the notes in each key ---------- */
const LET_IT=['Do','Re','Mi','Fa','Sol','La','Si'],LET_EN=['C','D','E','F','G','A','B'],LPC=[0,2,4,5,7,9,11],SH_ORD=[3,0,4,1,5,2,6],FL_ORD=[6,2,5,1,4,0,3];
const KEYS={
 C:{id:'C',sig:0,tpc:0,mode:'M',n:['Do maggiore','C major']},G:{id:'G',sig:1,tpc:7,mode:'M',n:['Sol maggiore','G major']},F:{id:'F',sig:-1,tpc:5,mode:'M',n:['Fa maggiore','F major']},
 D:{id:'D',sig:2,tpc:2,mode:'M',n:['Re maggiore','D major']},Bb:{id:'Bb',sig:-2,tpc:10,mode:'M',n:['Si♭ maggiore','B♭ major']},
 a:{id:'a',sig:0,tpc:9,mode:'m',n:['La minore','A minor']},e:{id:'e',sig:1,tpc:4,mode:'m',n:['Mi minore','E minor']},d:{id:'d',sig:-1,tpc:2,mode:'m',n:['Re minore','D minor']},
 b:{id:'b',sig:2,tpc:11,mode:'m',n:['Si minore','B minor']},g:{id:'g',sig:-2,tpc:7,mode:'m',n:['Sol minore','G minor']}};
const REL={C:'a',G:'e',F:'d',D:'b',Bb:'g',a:'a',e:'e',d:'d',b:'b',g:'g'};
function letterAcc(k){const a=[0,0,0,0,0,0,0];for(let i=0;i<Math.abs(k.sig);i++)a[k.sig>0?SH_ORD[i]:FL_ORD[i]]=k.sig>0?1:-1;return a}
function keyPcs(k){const a=letterAcc(k);return LPC.map((p,i)=>(p+a[i]+12)%12)}
const inKey=(m,k)=>keyPcs(k).includes(((m%12)+12)%12);
/* how a note is written in a key: letter, accidental, staff step from C4, and whether the accidental must be printed */
function spellK(m,k){k=k||KEYS.C;const pc=((m%12)+12)%12,LA=letterAcc(k);let L=-1,acc=0;
 for(let i=0;i<7;i++)if((LPC[i]+LA[i]+12)%12===pc){L=i;acc=LA[i];break}
 if(L<0){const lead=k.mode==='m'&&pc===(k.tpc+11)%12,pref=lead||k.sig>=0?1:-1;
  for(let i=0;i<7;i++)if((LPC[i]+pref+12)%12===pc){L=i;acc=pref;break}
  if(L<0)for(let i=0;i<7;i++)if(LPC[i]===pc){L=i;acc=0;break}}
 const d=(Math.floor((m-acc)/12)-5)*7+L;return{L,acc,d,show:acc!==LA[L]}}
const nameK=(m,k)=>{const s=spellK(m,k);return(S.names==='it'?LET_IT:LET_EN)[s.L]+(s.acc>0?'♯':s.acc<0?'♭':'')};
const keyName=k=>T2(k.n);
function tonicMidi(k,lo=57){let t=k.tpc;while(t<lo)t+=12;return t}

let AC=null,OUT=null,PLAYEND=0;
function setVol(){if(OUT)OUT.gain.value=.95*((S.vol==null?100:S.vol)/100)}
function audio(){if(AC){if(AC.state==='suspended')AC.resume();return AC}try{AC=new(window.AudioContext||window.webkitAudioContext)();OUT=AC.createGain();OUT.gain.value=.95*((S.vol==null?100:S.vol)/100);
 const comp=AC.createDynamicsCompressor();OUT.connect(comp);comp.connect(AC.destination)}catch(e){}return AC}
const hz=m=>440*Math.pow(2,(m-69)/12);
function mark(t){if(AC)PLAYEND=Math.max(PLAYEND,AC.currentTime+t)}
/* a different timbre for every exercise: pitch is heard through timbre, so the ear has to learn it in many voices */
const TIMBRES=[
 {n:'piano',h:[1,.55,.3,.18,.1,.06,.03],env:'pluck',dec:1.1},
 {n:'flauto',h:[1,.42,.22,.1,.05],env:'sus',vib:1,att:.06},
 {n:'violino',h:[1,.5,.32,.22,.16,.11,.08,.06],env:'sus',att:.09,vib:1},
 {n:'clarinetto',h:[1,.05,.4,.03,.22,0,.12,0,.06],env:'sus',att:.04}];
/* every timbre at the same loudness: the harmonics are scaled to the same energy */
TIMBRES.forEach(T=>{T.g=1.15/Math.sqrt(T.h.reduce((a,x)=>a+x*x,0))*(T.env==='pluck'?1.08:1)});
let TIM=TIMBRES[0];const PW={};
function pickTimbre(sus){const c=TIMBRES.filter(t=>t!==TIM&&(!sus||t.env==='sus'));TIM=pick(c);return TIM}
function wave(T){if(!PW[T.n]){const n=T.h.length+1,re=new Float32Array(n),im=new Float32Array(n);T.h.forEach((a,i)=>im[i+1]=a);PW[T.n]=AC.createPeriodicWave(re,im)}return PW[T.n]}
function note(m,t=0,dur=1.1,vol=.42,T=TIM){if(window.__AUDLOG)__AUDLOG.push(['n',T.n,m,t,dur,vol*T.g]);if(!AC)return;vol*=T.g;const t0=AC.currentTime+t,o=AC.createOscillator(),g=AC.createGain();o.setPeriodicWave(wave(T));o.frequency.value=hz(m);o.connect(g);g.connect(OUT);
 if(T.env==='pluck'){const d=Math.max(.25,Math.min(dur+.08,T.dec+.3));g.gain.setValueAtTime(0,t0);g.gain.linearRampToValueAtTime(vol,t0+.006);g.gain.exponentialRampToValueAtTime(vol*.35,t0+d*.3);g.gain.exponentialRampToValueAtTime(.0008,t0+d);o.start(t0);o.stop(t0+d+.05);mark(t+dur*.7)}
 else{const a=T.att||.05;g.gain.setValueAtTime(0,t0);g.gain.linearRampToValueAtTime(vol*.85,t0+a);g.gain.setValueAtTime(vol*.85,t0+Math.max(a,dur-.09));g.gain.linearRampToValueAtTime(0,t0+dur);
  if(T.vib){const l=AC.createOscillator(),lg=AC.createGain();l.frequency.value=5.3;lg.gain.setValueAtTime(0,t0);lg.gain.linearRampToValueAtTime(hz(m)*.005,t0+.3);l.connect(lg);lg.connect(o.frequency);l.start(t0);l.stop(t0+dur+.05)}
  o.start(t0);o.stop(t0+dur+.05);mark(t+dur)}}
function piano(m,t=0,dur=1.2,vol=.42){note(m,t,dur,vol)}
/* quiet little sounds for the interface (much softer than the notes of the exercises) */
/* a snare drum: a burst of filtered noise with a short body, bright enough for a phone speaker */
let NOISE=null;function snare(t=0,vol=.5){if(window.__AUDLOG)__AUDLOG.push(['s','tamburo',0,t,.2,vol]);if(!AC)return;if(!NOISE){const n=AC.sampleRate*.4;NOISE=AC.createBuffer(1,n,AC.sampleRate);const d=NOISE.getChannelData(0);for(let i=0;i<n;i++)d[i]=Math.random()*2-1}
 const t0=AC.currentTime+t,src=AC.createBufferSource(),hp=AC.createBiquadFilter(),bp=AC.createBiquadFilter(),g=AC.createGain();src.buffer=NOISE;hp.type='highpass';hp.frequency.value=1400;bp.type='peaking';bp.frequency.value=4200;bp.gain.value=6;
 g.gain.setValueAtTime(0,t0);g.gain.linearRampToValueAtTime(vol,t0+.003);g.gain.exponentialRampToValueAtTime(.001,t0+.17);src.connect(hp);hp.connect(bp);bp.connect(g);g.connect(OUT);src.start(t0);src.stop(t0+.2);
 const o=AC.createOscillator(),og=AC.createGain();o.type='triangle';o.frequency.setValueAtTime(240,t0);o.frequency.exponentialRampToValueAtTime(150,t0+.08);og.gain.setValueAtTime(vol*.5,t0);og.gain.exponentialRampToValueAtTime(.001,t0+.09);o.connect(og);og.connect(OUT);o.start(t0);o.stop(t0+.1);mark(t+.2)}
function blip(f,t=0,dur=.18,vol=.04,type='sine'){if(!AC)return;const t0=AC.currentTime+t,o=AC.createOscillator(),g=AC.createGain();o.type=type;o.frequency.value=f;g.gain.setValueAtTime(0,t0);g.gain.linearRampToValueAtTime(vol,t0+.01);g.gain.exponentialRampToValueAtTime(.0005,t0+dur);o.connect(g);g.connect(OUT);o.start(t0);o.stop(t0+dur+.03)}
function voice(m,t=0,dur=1.1,vol=.3){if(window.__AUDLOG)__AUDLOG.push(['v','voce',m,t,dur,vol]);if(!AC)return;const t0=AC.currentTime+t,f=hz(m),g=AC.createGain();g.gain.setValueAtTime(0,t0);g.gain.linearRampToValueAtTime(vol,t0+.06);g.gain.setValueAtTime(vol,t0+dur-.12);g.gain.linearRampToValueAtTime(0,t0+dur);g.connect(OUT);
 const lfo=AC.createOscillator(),lg=AC.createGain();lfo.frequency.value=5.2;lg.gain.setValueAtTime(0,t0);lg.gain.linearRampToValueAtTime(f*.006,t0+.35);lfo.connect(lg);lfo.start(t0);lfo.stop(t0+dur+.05);
 for(const[k,a]of[[1,1],[2,.62],[3,.5],[4,.34],[5,.26],[6,.17],[7,.11],[8,.08]]){if(f*k>9000)break;const o=AC.createOscillator(),ga=AC.createGain();o.type='sine';o.frequency.value=f*k;lg.connect(o.frequency);ga.gain.value=a*.42;o.connect(ga);ga.connect(g);o.start(t0);o.stop(t0+dur+.05)}mark(t+dur)}
/* the tofu ant's tone (as in Pitch Stairs): a soft, steady tone, and a live one that follows Igor on the ladder */
function tone(m,t=0,dur=1.2){note(m,t,dur,.42)}
let LT=null;
function liveTone(m){if(!AC)return;if(!LT){const g=AC.createGain(),o=AC.createOscillator();o.setPeriodicWave(wave(TIM));o.frequency.value=hz(m);g.gain.value=0;o.connect(g);g.connect(OUT);o.start();g.gain.setTargetAtTime(.36*(TIM.g||1),AC.currentTime,.02);LT={o,g}}
 else LT.o.frequency.setTargetAtTime(hz(m),AC.currentTime,.015)}
function liveStop(){if(!LT)return;const{o,g}=LT;LT=null;g.gain.setTargetAtTime(0,AC.currentTime,.03);o.stop(AC.currentTime+.25)}
function lift(ms){let k=0;while(Math.min(...ms)+k<57&&Math.max(...ms)+k+12<=91)k+=12;return k}
function seq(ms,gap=.78,dur=.55,fn=piano){const k=fn===voice?0:lift(ms);ms=ms.map(m=>m+k);dur=Math.min(dur,gap-.16);ms.forEach((m,i)=>fn(m,i*gap,dur));return (ms.length-1)*gap+dur}
function block(ms,dur=1.6,vol=.3,t=0){const k=lift(ms),v=vol*Math.sqrt(2/Math.max(2,ms.length));ms.forEach(m=>note(m+k,t,dur,v));return t+dur}
/* ---------- a little score in 4/4 (for singing at first sight) ---------- */
function sharpAt(g,x,y,s,col){g.save();g.strokeStyle=col;g.lineCap='round';g.lineWidth=Math.max(1.2,s*.09);g.beginPath();g.moveTo(x-s*.18,y-s*.95);g.lineTo(x-s*.18,y+s*1.05);g.moveTo(x+s*.18,y-s*1.05);g.lineTo(x+s*.18,y+s*.95);g.stroke();
 g.lineWidth=Math.max(2,s*.2);g.beginPath();g.moveTo(x-s*.42,y-s*.25);g.lineTo(x+s*.42,y-s*.45);g.moveTo(x-s*.42,y+s*.45);g.lineTo(x+s*.42,y+s*.25);g.stroke();g.restore()}
function flatAt(g,x,y,s,col){g.save();g.strokeStyle=col;g.lineCap='round';g.lineWidth=Math.max(1.2,s*.11);g.beginPath();g.moveTo(x-s*.25,y-s*1.7);g.lineTo(x-s*.25,y+s*.42);
 g.bezierCurveTo(x+s*.55,y+s*.05,x+s*.55,y-s*.7,x-s*.25,y-s*.25);g.stroke();g.restore()}
function naturalAt(g,x,y,s,col){g.save();g.strokeStyle=col;g.lineCap='round';g.lineWidth=Math.max(1.1,s*.09);g.beginPath();g.moveTo(x-s*.2,y-s*1.2);g.lineTo(x-s*.2,y+s*.45);g.moveTo(x+s*.2,y+s*1.2);g.lineTo(x+s*.2,y-s*.45);g.stroke();
 g.lineWidth=Math.max(1.8,s*.2);g.beginPath();g.moveTo(x-s*.2,y+s*.4);g.lineTo(x+s*.2,y+s*.25);g.moveTo(x-s*.2,y-s*.25);g.lineTo(x+s*.2,y-s*.4);g.stroke();g.restore()}
function accAt(g,acc,x,y,s,col){if(acc>0)sharpAt(g,x,y,s,col);else if(acc<0)flatAt(g,x,y,s,col);else naturalAt(g,x,y,s,col)}
/* the key signature after the clef; returns its width */
const SIG_T={sh:[10,7,11,8,5,9,6],fl:[6,9,5,8,4,7,3]};
function keySig(g,k,clef,x,y0,s,col){if(!k||!k.sig)return 0;const n=Math.abs(k.sig),pos=(k.sig>0?SIG_T.sh:SIG_T.fl).slice(0,n),off=clef==='b'?-14:0,bottom=clef==='b'?-10:2;
 pos.forEach((d,i)=>{const y=y0-((d+off)-bottom)*s/2;accAt(g,k.sig>0?1:-1,x+s*(.55+i*.85),y,s,col)});return s*(.6+n*.85)}
function scoreRows(o,W){const bars=o.bars,bpr=W<520?2:4;return{bpr,rows:Math.ceil(bars/bpr)}}
function drawScore(cv,o){cv._so=o;const dpr=Math.min(devicePixelRatio||1,2),r=cv.getBoundingClientRect();if(!r.width)return;cv.width=r.width*dpr;cv.height=r.height*dpr;
 const g=cv.getContext('2d');g.setTransform(dpr,0,0,dpr,0,0);const W=r.width,H=r.height,INK='#1d1636',{bpr,rows}=scoreRows(o,W);
 const rowH=H/rows,s=Math.min(rowH/8.2,W/44,13);
 let beat=0;const pos=o.notes.map(n=>{const p={bar:Math.floor(beat/4),b:beat%4,n};beat+=n.d;return p});
 for(let row=0;row<rows;row++){const y0=row*rowH+rowH*.62,x0=W*.03,x1=W*.97;g.strokeStyle=INK;g.lineWidth=Math.max(1,s*.08);
  for(let i=0;i<5;i++){g.beginPath();g.moveTo(x0,y0-i*s);g.lineTo(x1,y0-i*s);g.stroke()}
  IgorNadia.treble(g,x0+s*.1,y0,s,INK);let xs=x0+s*3.2;xs+=keySig(g,o.key,'t',x0+s*3.0,y0,s,INK);
  if(row===0&&!o.free){g.fillStyle=INK;g.font=`700 ${Math.round(s*2.1)}px Georgia,serif`;g.textAlign='center';g.textBaseline='middle';g.fillText('4',xs+s*.6,y0-s*3);g.fillText('4',xs+s*.6,y0-s);g.textBaseline='alphabetic';xs+=s*2}
  const bw=(x1-xs)/bpr;
  for(let k=1;k<=bpr;k++){const bar=row*bpr+k-1;if(bar>=o.bars)break;const x=xs+bw*k;if(!o.free||bar===o.bars-1){g.lineWidth=Math.max(1,s*.1);g.beginPath();g.moveTo(x,y0);g.lineTo(x,y0-4*s);g.stroke()}
   if(bar===o.bars-1){g.lineWidth=s*.35;g.beginPath();g.moveTo(x-s*.15,y0);g.lineTo(x-s*.15,y0-4*s);g.stroke();g.lineWidth=1;g.beginPath();g.moveTo(x-s*.6,y0);g.lineTo(x-s*.6,y0-4*s);g.stroke()}}
  pos.forEach((p,i)=>{if(Math.floor(p.bar/bpr)!==row)return;const bx=xs+bw*(p.bar%bpr),x=bx+bw*(p.b+.55)/4.3,sp=spellK(p.n.m,o.key),d=sp.d,y=y0-(d-2)*s/2;
   const qq=o.q&&o.q[i]!=null?o.q[i]:1,col=i<o.done?(qq>=.75?'#3f8a12':qq>=.4?'#b98000':'#d2452c'):i===o.cur?'#d97a00':INK;
   if(i===o.cur){g.fillStyle='rgba(255,207,74,.45)';g.beginPath();g.ellipse(x,y,s*1.3,s*1.05,0,0,TAU);g.fill()}
   g.strokeStyle=INK;g.lineWidth=Math.max(1,s*.08);for(let e=0;e>=d;e-=2){g.beginPath();g.moveTo(x-s*.9,y0-(e-2)*s/2);g.lineTo(x+s*.9,y0-(e-2)*s/2);g.stroke()}
   for(let e=12;e<=d;e+=2){g.beginPath();g.moveTo(x-s*.9,y0-(e-2)*s/2);g.lineTo(x+s*.9,y0-(e-2)*s/2);g.stroke()}
   if(sp.show)accAt(g,sp.acc,x-s*1.35,y,s,col);
   g.fillStyle=col;g.strokeStyle=col;g.lineWidth=Math.max(1.3,s*.16);g.beginPath();g.ellipse(x,y,s*.6,s*.44,-.35,0,TAU);if(p.n.d>=2)g.stroke();else g.fill();
   if(o.names){g.fillStyle=col;g.font=`600 ${Math.round(s*1.15)}px Fredoka,system-ui`;g.textAlign='center';g.fillText(nameK(p.n.m,o.key),x,y0+s*2.9)}
   if(p.n.d<4&&!o.free){const up=d<6;g.lineWidth=Math.max(1.2,s*.1);g.beginPath();if(up){g.moveTo(x+s*.55,y-s*.1);g.lineTo(x+s*.55,y-s*3.3)}else{g.moveTo(x-s*.55,y+s*.1);g.lineTo(x-s*.55,y+s*3.3)}g.stroke()}})}}

/* ---------- the microphone (YIN, same detector as Kodigor's singing course) ---------- */
let MIC=null,AN=null,DEC=2,YB=null,MICSTATE=null;const YH=new Float32Array(1100),YD=new Float32Array(800);let NF=.001;
async function micOn(){if(MIC)return true;audio();try{if(!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia)throw 0;
 const st=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:false,noiseSuppression:false,autoGainControl:true}});
 const src=AC.createMediaStreamSource(st);DEC=AC.sampleRate>70000?4:AC.sampleRate>30000?2:1;AN=AC.createAnalyser();AN.fftSize=1024*DEC;YB=new Float32Array(AN.fftSize);src.connect(AN);MIC=st;MICSTATE='ok';return true}
 catch(e){MICSTATE='no';return false}}
function micOff(){if(MIC){MIC.getTracks().forEach(t=>t.stop());MIC=null;AN=null}}
function detect(){if(!AN)return{m:null,rms:0};AN.getFloatTimeDomainData(YB);const sr=AC.sampleRate/DEC,N=1024;let rms=0;
 for(let i=0;i<N;i++){let x=0;for(let k=0;k<DEC;k++)x+=YB[i*DEC+k];x/=DEC;YH[i]=x;rms+=x*x}rms=Math.sqrt(rms/N);
 const thr=Math.max(.003,NF*2.5);if(rms<thr){NF=NF*.97+rms*.03;return{m:null,rms}}
 const W=512,tmin=Math.max(2,Math.floor(sr/1050)),tmax=Math.min(N-W-2,Math.ceil(sr/68));let sum=0,best=-1;YD[0]=1;
 for(let t=1;t<=tmax;t++){let s=0;for(let i=0;i<W;i++){const x=YH[i]-YH[i+t];s+=x*x}sum+=s;YD[t]=sum?s*t/sum:1}
 for(let t=tmin;t<=tmax;t++)if(YD[t]<.2){while(t+1<=tmax&&YD[t+1]<YD[t])t++;best=t;break}
 if(best<0){let mn=9;for(let t=tmin;t<=tmax;t++)if(YD[t]<mn){mn=YD[t];best=t}if(mn>.4)return{m:null,rms}}
 const a=YD[best-1],b=YD[best],c=best+1<=tmax?YD[best+1]:b,den=a-2*b+c,sh=den?clamp(.5*(a-c)/den,-1,1):0,f=sr/(best+sh);
 if(f<65||f>1100)return{m:null,rms};return{m:69+12*Math.log2(f/440),rms}}

const keyNotes=(k,lo,hi)=>{const r=[];for(let m=lo;m<=hi;m++)if(inKey(m,k))r.push(m);return r};
/* a melody to sing at first sight: 4/4, quarters, halves and wholes, by steps and small leaps, never the same note twice in a row,
   in the key of the lesson (major), or its relative minor: natural ('m') or harmonic ('h', with the raised seventh) */
function sightEx(bars,mode,lv,key){key=key||KEYS.C;if(key.mode==='m'&&mode==='M')mode='m';const minor=mode!=='M';if(minor)key=KEYS[REL[key.id]]||KEYS.a;
 /* the tune sits on the staff: tonic between A3 and G4, nothing much below B3 (any octave of the voice is fine) */
 let tonic=tonicMidi(key,60);if(tonic>67)tonic-=12;const sc=keyNotes(key,Math.min(tonic,Math.max(tonic-5,59)),tonic+12);
 const fix=m=>mode==='h'&&((m%12)+12)%12===(key.tpc+10)%12?m+1:m;
 const PAT=[[1,1,1,1],[2,1,1],[1,1,2],[2,2],[1,2,1],[2,2]],END=[[2,2],[1,1,2],[4]];
 const durs=[];for(let b=0;b<bars;b++)durs.push(...pick(b===bars-1?END:PAT));
 const ti=sc.indexOf(tonic);let idx,tries=0;
 do{idx=line()}while(idx.some((x,k)=>k&&x===idx[k-1])&&tries++<60);
 function line(){let i=ti+pick([0,2,4].filter(x=>ti+x<sc.length));const idx=[i];
  for(let k=1;k<durs.length;k++){let st;do{const r=Math.random();st=r<.62?pick([-1,1]):r<.92?pick([-2,2]):pick([-3,3,-4,4].slice(0,lv>3?4:2))}while(i+st<0||i+st>=sc.length||st===0);i+=st;idx.push(i)}
  /* the last note is the tonic (low or high), reached by a step from above or below */
  const n=idx.length,tops=[ti,sc.indexOf(tonic+12)].filter(x=>x>=0),last=tops.reduce((a,b)=>Math.abs(b-idx[n-2])<Math.abs(a-idx[n-2])?b:a);idx[n-1]=last;
  if(n>1){const cand=[last-1,last+1].filter(x=>x>=0&&x<sc.length&&(n<3||x!==idx[n-3]));if(cand.length)idx[n-2]=cand.reduce((a,b)=>Math.abs(b-idx[n-2])<Math.abs(a-idx[n-2])?b:a)}
  return idx}
 const notes=idx.map((x,k)=>({m:fix(sc[x]),d:durs[k]})),triad=minor?[tonic,tonic+3,tonic+7]:[tonic,tonic+4,tonic+7],kn=keyName(key),tn=nameK(tonic,key);
 const plain=key.id==='C';
 return{kind:'sing',say:[plain?'Canta questa melodia':`Canta in ${kn}`,plain?'Sing this tune':`Sing in ${kn}`],sub:[`${bars} battute · senti l’accordo di ${tn}`,`${bars} bars · hear the ${tn} chord`],
  score:{bars,notes,key},seq:notes.map(n=>n.m),pre:()=>{block(triad,1.1,.3);voice(tonic,1.3,1);return 2.4},preDur:2.4,tol:55,hold:.5,hide1:.35,hideN:.25}}

function tempoEx(bars,mode,bpm,lv,key){const e=sightEx(bars,mode,lv,key);e.kind='tempo';e.bpm=bpm;
 const kn=keyName(e.score.key);e.say=[`Canta a tempo, in ${kn}!`,`Sing in time, in ${kn}!`];e.sub=[`${bars} battute · ♩ = ${bpm} · 4 colpi e si parte`,`${bars} bars · ♩ = ${bpm} · 4 clicks and go`];return e}
function judge(w,tol){const n=w.errs.length;if(n<3)return 0;const inT=w.errs.filter(e=>e!=null&&Math.abs(e)<tol).length/n,near=w.errs.filter(e=>e!=null&&Math.abs(e)<tol*2.2).length/n;return inT>=.8?1:near>=.8||inT>=.55?.5:0}
const IgorNadia={treble:function treble(g,x,y0,s,col){const yG=y0-s,P=(a,b)=>[x+a*s+s*.9,yG+b*s];g.save();g.strokeStyle=col;g.fillStyle=col;g.lineCap='round';g.lineJoin='round';g.lineWidth=Math.max(2,s*.2);
 g.beginPath();const m=(a,b)=>g.moveTo(...P(a,b)),bz=(a,b,c,d,e,f)=>g.bezierCurveTo(...P(a,b),...P(c,d),...P(e,f));
 m(.3,.12);bz(-.12,.15,-.12,-.5,.3,-.58);bz(1.0,-.64,1.06,.78,.18,.86);bz(-.95,.96,-1.05,-.42,-.25,-1.22);bz(.45,-1.92,.85,-2.6,.6,-3.4);bz(.45,-4.05,-.08,-3.95,-.06,-3.1);
 bz(.0,-1.6,.42,1.2,.34,2.25);bz(.28,2.95,-.62,2.92,-.56,2.3);g.stroke();
 g.beginPath();g.arc(...P(-.36,2.28),s*.3,0,TAU);g.fill();g.restore()}};
