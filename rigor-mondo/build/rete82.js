/* ============================================================
   EXTRA 82A — PARTENZA PULITA E ONLINE FLUIDO
   ============================================================ */
/* ogni partita, allenamento o tutorial parte da zero: niente scene, cartellini o attese rimaste da quella di prima */
const CLN82=['scene','scene2','reform','fin','celeb','celebWait','cwT','rp','rpOn','glt','goalT','outT','cardShow','penGo','rsWait','fkEdit','fkX','stretch','offs','offPend','sp','fs','drag','cupS','preTac','intro','coin','quitArm','quit'];
function clean82(){if(!M)return;if(M.fkEdit)try{fkEditClose()}catch(_){}for(const k of CLN82)M[k]=null;M.pause=0;M.paused=false;M.over=false;M.door=0;HK82.h=[{},{}];for(const i of['htOv','pauseOv'])$(i)&&$(i).classList.remove('on')}
{const S3=start3;start3=function(){try{clean82()}catch(err){console.warn(err)}return S3.apply(this,arguments)}}
/* ---------- chi si collega: le posizioni arrivano a scatti dalla rete, ma si disegnano a passo costante, con un piccolissimo ritardo che si adatta alla linea ---------- */
IGS.net82={min:.018,max:.15,rate:.12,pick:6};
const NB82={b:[],of:null,D:.04,RT:null,o:[],bk:'',ox:0,oy:0,oz:0,s:null};
function netPush(s){const now=performance.now()/1e3,B=NB82;if(!NWK.snap||s.tn<NWK.snap.tn-1){B.b=[];B.o=[];B.RT=null;B.bk='';B.ox=B.oy=B.oz=0}NWK.snap=s;NWK.snT=now*1e3;B.b.push(s);if(B.b.length>60)B.b.shift();B.o.push([now,now-s.tn]);while(B.o.length>8&&B.o[0][0]<now-1.6)B.o.shift();
 let m=1e9;for(const q of B.o)m=Math.min(m,q[1]);B.of=m;const j=B.o.map(q=>q[1]-m).sort((a,c)=>a-c),p=j[Math.floor(j.length*.95)]||0,w=clamp(p+.02,IGS.net82.min,IGS.net82.max);B.D+=(w-B.D)*(w>B.D?.12:.01)}
function netClock(dt){const B=NB82,now=performance.now()/1e3,T=now-B.of-B.D,L=B.b[B.b.length-1].tn;if(B.RT==null||Math.abs(T-B.RT)>.5)B.RT=T;else B.RT+=dt*(1+clamp((T-B.RT)*3,-IGS.net82.rate,IGS.net82.rate));if(B.RT>L+.09)B.RT=L+.09;return B.RT}
function netAt(R){const b=NB82.b;let i=b.length-1;while(i>0&&b[i].tn>R)i--;const a=b[i],c=b[i+1];while(b.length>4&&b[1].tn<R-.2)b.shift();if(!c)return{a,c:null,u:0,x:clamp(R-a.tn,0,.09)};return{a,c,u:clamp((R-a.tn)/Math.max(.001,c.tn-a.tn),0,1),x:0}}
netGuest=function(dt){NWK.acc+=Math.min(dt,.1)*60;const S0=NWK.snap;
 while(NWK.acc>=1){NWK.acc--;const t0=CT;CT=0;const d=labDig(),sp=(inputRaw(),SPRINT);CT=t0;const e={sq:++NWK.iq,x:d.x,y:d.y,b:NWK.btn|(sp?8:0)};NWK.hist.push(e);if(NWK.hist.length>90)NWK.hist.shift()}
 const HS=NWK.hist.slice(-8),D=new DataView(new ArrayBuffer(2+HS.length*9));D.setUint8(0,2);D.setUint8(1,HS.length);HS.forEach((e,i)=>{const o=2+i*9;D.setUint32(o,e.sq);D.setInt8(o+4,Math.round(e.x*127));D.setInt8(o+5,Math.round(e.y*127));D.setUint8(o+6,e.b)});if(HS.length&&NWK.iq!==NWK.sq){NWK.sq=NWK.iq;netFast(D.buffer)}
 if(!S0||!M.pl||!NB82.b.length)return;const B=NB82,R=netClock(dt),Q=netAt(R),A=Q.a,C=Q.c,u=Q.u,ex=Q.x,E=C||A;tNow=R;M.time=Math.max(0,E.time);M.pause=E.pause;V.flip=S0.flip;
 const me=nP(S0.c1),op=nP(S0.c0),b=M.ball,mix=(p,q)=>p+(q-p)*u;if(me)M.C[0]=me;if(op)M.C[1]=op;let lead=0;
 for(const p of M.pl){const a=A.pl.get(p.nid)||E.pl.get(p.nid);if(!a)continue;const c=C&&C.pl.get(p.nid)||null;let s=c&&u>.5?c:a,x,y,vx,vy,pr=0;const n=S0.pl.get(p.nid);
  if(n&&p===me&&!p.gk&&n.state==='run'&&!S0.sp&&!(S0.pause>0)&&!S0.lf&&S0.pass!==p.nid&&!(M.scene||M.celeb)){/* il mio risponde subito: riapplico i tasti che l'altro non ha ancora visto */
   pr=1;s=n;x=n.x;y=n.y;vx=n.vx;vy=n.vy;const vm=VMAX*.95*(1+((p.spd||1)-1)*.5)*(S0.own===p.nid?.88:1);let k=0;for(const e of NWK.hist){if(e.sq<=S0.ack)continue;k++;const q=e.b&8?1.22:1,ac=8.5/60;vx+=(e.x*vm*q-vx)*ac;vy+=(e.y*vm*q-vy)*ac;x+=vx/60;y+=vy/60}
   lead=S0.tn+k/60;x=clamp(x,n.x-3,n.x+3);y=clamp(y,n.y-3,n.y+3)}
  else if(c&&hyp(c.x-a.x,c.y-a.y)<4){x=mix(a.x,c.x);y=mix(a.y,c.y);vx=mix(a.vx,c.vx);vy=mix(a.vy,c.vy)}else{x=s.x+s.vx*ex;y=s.y+s.vy*ex;vx=s.vx;vy=s.vy}
  /* quando si passa dal calcolo mio a quello dell'altro (o viceversa) la differenza si scioglie in un attimo, senza salto */
  if(p.k82!==pr){if(p.k82!=null){p.ox=p.x+p.vx*dt-x;p.oy=p.y+p.vy*dt-y}else p.ox=p.oy=0;p.k82=pr}else if(pr){const px=p.x+p.vx*dt,py=p.y+p.vy*dt;if(hyp(px-x,py-y)<3){const k=1-Math.exp(-dt*16);x=px+(x-px)*k;y=py+(y-py)*k;p.ox=p.oy=0}}
  if(hyp(p.ox||0,p.oy||0)>4.5)p.ox=p.oy=0;const f=Math.exp(-dt*11);p.ox=(p.ox||0)*f;p.oy=(p.oy||0)*f;p.x=x+p.ox;p.y=y+p.oy;p.vx=vx;p.vy=vy;const nf=1-Math.exp(-dt*18);p.fx+=(s.fx-p.fx)*nf;p.fy+=(s.fy-p.fy)*nf;
  p.state=s.state;p.st=s.st;p.dive=s.dive;p.gkFeet=s.gkFeet;p.hurt=s.hurt;p.spr=s.spr;p.face=s.face;p.jump=c&&!pr?mix(a.jump,c.jump):s.jump;p.jh=c&&!pr?mix(a.jh,c.jh):s.jh;p.E=s.E;p.trySd=s.trySd;p.tryT=s.try?tNow+.1:0;
  if(NWK.dg&&NWK.dg.p===p&&performance.now()<NWK.dg.t){p.x=NWK.dg.x;p.y=NWK.dg.y;p.vx=p.vy=0}}
 /* palla: attaccata a chi la porta; libera, vicino a me la mostro già dove sarà quando arrivo */
 const mo=me&&me.k82===1&&S0.own===me.nid,S=mo?S0:u>.5&&C?C:A,o=nP(S.own);b.owner=o;b.passTo=nP(S.pass);b.last=nP(S.last);b.kickBy=nP(S.kb);let x,y,z,key;
 if(o){const w=q=>{const v=q.pl.get(o.nid);return v&&q.own===o.nid?[q.b[0]-v.x,q.b[1]-v.y,q.b[2]]:null},p=mo?w(S0):w(A)||w(E),q=mo?null:C&&w(C),k=q&&p?p.map((v,i)=>v+(q[i]-v)*u):p||[0,0,0];x=o.x+k[0];y=o.y+k[1];z=k[2];key='o'+o.nid}
 else{const a=A.b,c=C&&C.b;if(c&&C.own===255&&A.own===255&&hyp(c[0]-a[0],c[1]-a[1])<6){x=mix(a[0],c[0]);y=mix(a[1],c[1]);z=mix(a[2],c[2])}else{const q=S.b;x=q[0]+q[3]*ex;y=q[1]+q[4]*ex;z=q[2]}key='f';
  if(me&&me.k82===1&&S0.own===255&&lead){const q=S0.b,t=clamp(lead-S0.tn,0,.2),X=q[0]+q[3]*t,Y=q[1]+q[4]*t,Z=q[2]>.05||q[5]>0?Math.max(0,q[2]+q[5]*t-GRAV*t*t/2):q[2],w=clamp((7-hyp(X-me.x,Y-me.y))/5,0,1);x+=(X-x)*w;y+=(Y-y)*w;z+=(Z-z)*w}}
 if(B.bk!==key){if(B.bk){B.ox=b.x+(b.vx||0)*dt*.5-x;B.oy=b.y+(b.vy||0)*dt*.5-y;B.oz=b.z-z}B.bk=key;if(hyp(B.ox,B.oy)>5)B.ox=B.oy=B.oz=0}{const f=Math.exp(-dt*(o?16:12));B.ox*=f;B.oy*=f;B.oz*=f}
 b.x=x+B.ox;b.y=y+B.oy;b.z=Math.max(0,z+B.oz);b.vx=S.b[3];b.vy=S.b[4];b.vz=S.b[5];b.rot=(b.rot||0)+hyp(b.vx,b.vy)*dt*1.6;
 if(M.ref&&A.ref){const r=M.ref,q=A.ref,c=C&&C.ref;if(c&&hyp(c[0]-q[0],c[1]-q[1])<4){r.x=mix(q[0],c[0]);r.y=mix(q[1],c[1])}else{r.x=q[0]+q[2]*ex;r.y=q[1]+q[3]*ex}r.vx=q[2];r.vy=q[3];if(Math.abs(q[2])>.5)r.face=q[2]>0?1:-1}
 const kk=NWK.btn&129?'kick':NWK.btn&2?'cross':'';if(kk&&me&&b.owner===me&&playOk()){if(!LF)LF={key:kk,c:me,t:0,dir:labDir(me),body:labDir(me),mv:true,done:false};else{LF.c=me;LF.t+=dt}}else if(!kk||!me||b.owner&&b.owner!==me)LF=null;arrTick(dt)};
/* chi ospita: il giocatore dell'altro raccoglie la palla un po' prima, quanto basta a compensare il ritardo della linea */
const far82=p=>netH()&&(NWK.co?p===coFr()&&NWK.LT===0||p===CO.o:p===M.C[1]);
{const C=contactR;contactR=function(b,p){const r=C.apply(this,arguments);if(!NWK.on||b.owner||!far82(p)||hyp(b.vx,b.vy)>17)return r;return r+clamp((NWK.ping||0)/1e3*IGS.net82.pick,.12,.85)}}
/* ---------- telecamera: passi sempre regolari, e la correzione verticale non segue i rimbalzini ---------- */
{const DR=draw3;draw3=function(){if(tNow<lastDraw)lastDraw=tNow-1/60;return DR.apply(this,arguments)}}
/* ============================================================
   CALCI DI PUNIZIONE ONLINE: il tasto tenuto non si perde, e i giocatori si trascinano col mouse o col dito
   ============================================================ */
IGS.fs81.t=9;
const HK82={h:[{},{}],on:false};
const blk82=()=>state==='3v3'&&!!(M&&M.sp)&&(M.pause>0||!!(M.fs&&M.fs.t>0)||!!M.cardShow||!!M.rsWait);
{const AD=actDown,AU=actUp;actDown=function(a,tm){if(!HK82.on&&!netG()&&(a==='kick'||a==='shoot'||a==='lob')&&state==='3v3')HK82.h[slot81(tm||0)]={a,tm:tm||0,w:blk82()};return AD.apply(this,arguments)};
 actUp=function(a,tm){if(!HK82.on&&!netG()&&(a==='kick'||a==='shoot'||a==='lob'))HK82.h[slot81(tm||0)]={};return AU.apply(this,arguments)}}
{const FD=fireDown,FU=fireUp;fireDown=function(tm){const s=slot81(tm||0);if(!HK82.on&&!netG()&&state==='3v3'&&!HK82.h[s].a)HK82.h[s]={a:'!',tm:tm||0,w:blk82()};return FD.apply(this,arguments)};fireUp=function(tm){const s=slot81(tm||0);if(!HK82.on&&!netG()&&HK82.h[s].a==='!')HK82.h[s]={};return FU.apply(this,arguments)}}
{const U=upd3;upd3=function(dt){try{if(state==='3v3'&&!netG()&&M&&M.sp&&M.sp.p&&!blk82())for(const s of[0,1]){const h=HK82.h[s];if(!h.a||!h.w)continue;h.w=false;const tk=M.sp.p,mine=NWK.co?tk===(s===NWK.LT?M.C[0]:CO.o):HUM(tk.team)&&tk.team===h.tm;if(!mine||M.F[NWK.co?0:h.tm])continue;const f=()=>{HK82.on=true;try{h.a==='!'?fireDown(h.tm):actDown(h.a,h.tm)}finally{HK82.on=false}};NWK.co&&s===1?asMate(f):f()}}catch(err){console.warn(err)}return U.apply(this,arguments)}}
/* trascinare */
const dgT=()=>netG()&&!NWK.co?1:0;
function dgOk(p,tm){const S=M&&M.sp;return!!(S&&S.p&&(S.kind==='free'||S.kind==='corner')&&p&&p.team===tm&&!p.gk&&p!==S.p&&!p.off&&!p.hurt&&M.pl.includes(p))}
function dgPut(p,x,y){const S=M.sp,b=M.ball;x=clamp(x,.8,FL-.8);y=clamp(y,.8,FW-.8);if(p.team!==S.p.team){const R=S.kind==='free'?fkDist():Math.min(9,NP===11?9:5),e=hyp(x-b.x,y-b.y);if(e<R){const u=norm(x-b.x||.1,y-b.y);x=b.x+u.x*R;y=b.y+u.y*R}}else{const e=hyp(x-S.p.x,y-S.p.y);if(e<2){const u=norm(x-S.p.x||.1,y-S.p.y);x=S.p.x+u.x*2;y=S.p.y+u.y*2}}p.x=clamp(x,.8,FL-.8);p.y=clamp(y,.8,FW-.8);p.vx=p.vy=0;p.fkPos={x:p.x,y:p.y};p.pin={x:p.x,y:p.y};p.fkHold=true}
const DG82={p:null,id:null,t:0};
cv.addEventListener('pointerdown',e=>{if(!NWK.on||state!=='3v3'||!M.sp||M.fkEdit)return;const tm=dgT(),rad=Math.max(V.k*1.5,e.pointerType==='mouse'?26:38);let q=null,bd=rad;for(const p of M.pl){if(!dgOk(p,tm))continue;const w=ws(p.x,p.y),d=hyp(w.x-e.clientX,w.y-V.k*.3-e.clientY);if(d<bd){bd=d;q=p}}if(!q)return;e.stopImmediatePropagation();e.preventDefault();au();try{cv.setPointerCapture(e.pointerId)}catch(_){}DG82.p=q;DG82.id=e.pointerId;DG82.mv=0;SFX.tap()},true);
cv.addEventListener('pointermove',e=>{const p=DG82.p;if(!p||DG82.id!==e.pointerId)return;e.stopImmediatePropagation();if(!NWK.on||!dgOk(p,dgT())){DG82.p=null;return}const w=s2world(e.clientX,e.clientY+V.k*.3);DG82.mv=1;if(!netG()){dgPut(p,w.x,w.y);return}const o=[p.fkHold,p.pin,p.fkPos];dgPut(p,w.x,w.y);[p.fkHold,p.pin,p.fkPos]=o;NWK.dg={p,x:p.x,y:p.y,t:performance.now()+450};const n=performance.now();if(n-DG82.t>33){DG82.t=n;netSlow({k:'mv',n:p.nid,x:p.x,y:p.y})}},true);
{const u=e=>{const p=DG82.p;if(!p||DG82.id!==e.pointerId)return;e.stopImmediatePropagation();if(netG()&&DG82.mv)netSlow({k:'mv',n:p.nid,x:p.x,y:p.y});else if(!DG82.mv&&!netG()&&M.sp&&p.team===M.sp.p.team)M.fkX=M.fkX&&M.fkX.q===p?null:{q:p,tk:M.sp.p};DG82.p=null};cv.addEventListener('pointerup',u,true);cv.addEventListener('pointercancel',u,true)}
{const N=netMsg;netMsg=function(m){if(m&&m.k==='mv'){if(netH()&&state==='3v3'&&Number.isFinite(m.x)&&Number.isFinite(m.y)){const p=nP(m.n);if(dgOk(p,NWK.co?0:1))dgPut(p,m.x,m.y)}return}return N.apply(this,arguments)}}
/* quando batte l'altro si legge che sta sistemando o caricando */
/* ---------- uscita: se la partita è appena cominciata si esce e basta; altrimenti nell'amichevole è uno 0-3 a tavolino ---------- */
const quit82=()=>!M||MATCHT-M.time<8&&M.score[0]===0&&M.score[1]===0;
{const CA=carAfterMatch;carAfterMatch=function(f){if(f===true&&M.car&&M.car.ex&&!NWK.on){if(!(M.score[1]-M.score[0]>=3))M.score=[0,3];M.quit=1}return CA.apply(this,arguments)}}
/* ============================================================
   COMANDI: online valgono sempre i tasti di chi gioca da solo (S D A W Q E)
   ============================================================ */
{const SK=syncKeys;syncKeys=function(){const r=SK.apply(this,arguments);if(NWK.on||NWK.peer&&NWK.slow&&NWK.slow.open){CFG.keys=Object.assign({},CFG.prof.solo);CFG.keys2={}}return r}}
{const OC=openCtl;openCtl=function(){const r=OC.apply(this,arguments);if(NWK.on&&CTAB==='p1'){CTAB='solo';ctlRender()}return r}}
try{if(!localStorage.getItem('igs_keys82')){localStorage.setItem('igs_keys82','1');const s=CFG.prof.solo,h=a=>(s[a]||[])[0];if(!h('pass')||!h('thru')||!h('switch')||['ShiftLeft','ShiftRight','Space'].includes(h('kick'))){CFG.prof.solo=JSON.parse(JSON.stringify(KDEF3));cfgSave();syncKeys()}}}catch(_){}
/* ============================================================
   CHI È CHI: anello e nome; meno scritte sul campo quando si gioca con un amico
   ============================================================ */
const near82=()=>{const a=M.C[0],c=NWK.co?(netG()?M.C[1]:CO.o):M.C[1];if(!a||!c)return false;const p=ws(a.x,a.y),q=ws(c.x,c.y);return Math.abs(p.x-q.x)<80&&Math.abs(p.y-q.y)<46};
const lab82=own=>own?L2('TU','YOU'):near82()?'':NWK.names[netG()?0:1]||L2('Amico','Friend');
{const DH=drawHead;let S0=null;drawHead=function(ch,x,y,S){if(NWK.on&&state==='3v3'&&M&&M.C&&!M.rp){const c=M.C[0],o=NWK.co?(netG()?M.C[1]:CO.o):M.C[1],who=c&&c.ch===ch?1:o&&o.ch===ch?2:0;if(who){const q=ws((who===1?c:o).x,(who===1?c:o).y);g.save();g.lineWidth=Math.max(3,V.k*.16);g.strokeStyle='#071632';g.beginPath();g.ellipse(q.x,q.y+S*.46,S*.6,S*.26,0,0,TAU);g.stroke();g.lineWidth*=.62;g.strokeStyle=who===1?'#ffd84a':'#7fe3ef';g.stroke();g.restore()}}return DH.apply(this,arguments)}}
{const S=softText;softText=function(s,y){if(NWK.on&&M&&M.fs&&M.fs.t>0)return;return S.apply(this,arguments)}}
{const L=legTxt;legTxt=function(){if(NWK.on&&MATCHT-M.time>12)return'';return L.apply(this,arguments)}}
{const S=say;say=function(s){if(NWK.on&&state==='3v3'&&[t('c3Pass'),t('c3Conc')].includes(s))return;return S.apply(this,arguments)}}
/* fine amichevole: il titolo dice chi ha vinto davvero */
{const E=endMatch;endMatch=function(){const live=state==='3v3',q=M&&M.quit,r=E.apply(this,arguments);if(live&&!TRAIN&&!LAB.on&&M&&M.tn&&state==='3v3End'){const[a,b]=M.score,n=M.tn[a>b?0:1];M.quit=0;if(a!==b&&n)$('eT').textContent=q?L2('Partita persa a tavolino','Match forfeited'):L2('Vince ','')+n+L2('!',' win!')}return r}}
