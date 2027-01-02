/* ============================================================
   EXTRA 93A — GIOCO: punizioni e angoli si calciano come in azione (stessa carica, stesso effetto), un solo compagno scelto,
   portiere che esce sui palloni vicini, niente freccia del tiro al volo quando la palla è loro, computer che ci pensa su
   ============================================================ */
const SP93={lob:0};
let spC93=c=>!!(c&&M&&M.sp&&M.sp.p===c&&M.ball&&M.ball.owner===c&&(M.sp.kind==='free'||M.sp.kind==='corner')&&HUM(c.team)&&!window.BOT&&!LAB.on&&!TRAIN&&!SP93.lob);
const noSp93=(c,f)=>{const s=M.sp;M.sp=null;try{return f()}finally{M.sp=s}};
{const P=playOk;playOk=function(){if(M&&M.sp&&!SP93.in&&spC93(M.sp.p)&&!(M.fs&&M.fs.t>0)){SP93.in=1;try{return noSp93(0,P)}finally{SP93.in=0}}return P.apply(this,arguments)}}
{const U=labUse;labUse=function(c){if(M&&M.sp&&!SP93.in&&spC93(c)&&!(M.fs&&M.fs.t>0)){SP93.in=1;try{return noSp93(0,()=>U(c))}finally{SP93.in=0}}return U.apply(this,arguments)}}
{const D=labDir;labDir=function(c){return spC93(c)?norm(c.fx,c.fy):D.apply(this,arguments)}}
/* mentre carichi la freccia continua a girare, come prima */
{const S=spRotate;spRotate=function(p){if(!LF||LF.done||LF.c!==p||!spC93(p))return S.apply(this,arguments);const l=LF;LF=null;try{return S.apply(this,arguments)}finally{LF=l}}}
{const U=upd3;upd3=function(dt){if(M&&M.sp&&LF&&!LF.done&&LF.c===M.sp.p)M.sp.t=Math.min(M.sp.t,20);return U.apply(this,arguments)}}
/* a chi va la palla: a chi hai scelto o spostato; se non hai scelto nessuno, a chi sta dalla parte della freccia */
function tg93(c){const X=M.fkX;if(X&&X.tk===c&&X.q&&!X.q.off&&M.pl.includes(X.q))return X.q;const a=Math.atan2(c.fy,c.fx),G=c.team?0:FL,cor=M.sp&&M.sp.kind==='corner';let r=null,b=1e9;for(const m of mates(c)){if(m.gk||m.off||m.state!=='run')continue;const d=hyp(m.x-c.x,m.y-c.y),da=Math.abs(wrapA(Math.atan2(m.y-c.y,m.x-c.x)-a));const s=da*(cor?26:30)+d*(cor?.1:.35)+(d<4?6:0)+(cor&&Math.abs(G-m.x)>BOXD+5?12:0)-(m===(M.tg93&&M.tg93.q)?1.2:0);if(s<b){b=s;r=m}}return r}
{const U=upd3;upd3=function(){const r=U.apply(this,arguments);try{if(state==='3v3'&&M&&M.sp&&!netG()&&spC93(M.sp.p))M.tg93={tk:M.sp.p,q:tg93(M.sp.p),t:tNow,kind:M.sp.kind}}catch(_){}return r}}
function cross93(c,q){const b=M.ball,x=clamp(q.x+q.vx*.5,1.5,FL-1.5),y=clamp(q.y+q.vy*.5,1.5,FW-1.5),d=hyp(x-c.x,y-c.y);let H=clamp(2.2+d*.035,1.8,4);if(d>12){const u=9.5/d;H=Math.max(H,Math.min(6,2.7/(4*u*(1-u))))}const u=norm(x-c.x,y-c.y);c.fx=u.x;c.fy=u.y;c.bd=null;release(c);labFly(c,x,y,H);b.passTo=q;c.cd=.6;M.C[c.team]=q;M.fkX=null;M.tg93=null;LF=LA=LX=null;labLast({type:'Cross a '+q.ch.name,aim:deg(u),out:deg(norm(b.vx,b.vy)),v:hyp(b.vx,b.vy)})}
{const L=lobBall;lobBall=function(p){const T=M.tg93;if(T&&T.tk===p&&M.ball.owner===p&&tNow-T.t<.25&&T.q&&M.pl.includes(T.q)){cross93(p,T.q);return}return L.apply(this,arguments)}}
{const A=actDown;actDown=function(a){if(a!=='lob')return A.apply(this,arguments);SP93.lob=1;try{return A.apply(this,arguments)}finally{SP93.lob=0}}}
{const P=labPass;labPass=function(c,dir){if(!spC93(c))return P.apply(this,arguments);const q=tg93(c);if(!q)return P.apply(this,arguments);M.fkX=null;M.tg93=null;passTo(c,q);LA=null;labLast({type:'Passaggio a '+q.ch.name,aim:deg(dir),out:deg(M.ball.dir),v:hyp(M.ball.vx,M.ball.vy)})}}
/* anche sugli angoli si sposta un compagno, e resta dove lo metti */
fsOn=function(){return state==='3v3'&&!!M&&!M.paused&&!M.intro&&!LAB.on&&!TRAIN&&!!(M.sp&&(M.sp.kind==='free'||M.sp.kind==='corner')&&M.sp.p)};
{const F=fsMove;fsMove=function(){const r=F.apply(this,arguments);try{if(fsOn()&&!netG()){for(const s of[0,1]){const p=M.fs&&M.fs.sel[s];if(p&&p.fkPos)p.ps93={x:p.fkPos.x,y:p.fkPos.y,sp:M.sp}}for(const p of M.pl)if(p.ps93&&p.ps93.sp===M.sp&&M.sp.kind==='corner'&&p!==M.sp.p){p.pin=null;p.x=p.ps93.x;p.y=p.ps93.y;p.vx=p.vy=0;p.tx=p.x;p.ty=p.y}}}catch(_){}return r}}
/* un solo cerchio: tratteggiato se l'ha scelto la freccia, verde se l'hai scelto tu */
{const H=hud3;hud3=function(){const r=H.apply(this,arguments);try{const T=M&&M.sp&&spC93(M.sp.p)&&!M.paused&&!M.rpOn&&!(M.fkX&&M.fkX.tk===M.sp.p)&&M.tg93;if(T&&T.q&&M.pl.includes(T.q)&&(!NWK.on||NWK.co||T.tk.team===0)){const q=ws(T.q.x,T.q.y);g.save();for(const[c,w]of[['#071632',6],['#fff',3]]){g.strokeStyle=c;g.lineWidth=w;g.setLineDash([7,6]);g.beginPath();g.ellipse(q.x,q.y+V.k*.5,V.k*1.5,V.k*.65,0,0,TAU);g.stroke()}g.restore()}}catch(_){}return r}}
/* ---------- tiro al volo: la freccia si vede solo se la palla è nostra o sta diventando nostra ---------- */
function our93(c){const b=M.ball;if(!b||b.owner)return!b||b.owner===c;const P=meetPt(c);if(b.passTo&&b.passTo.team!==c.team&&!(P.t<.25))return false;let t=9;for(const o of opps(c)){if(o.gk||o.off||o.state!=='run'||o.cd>.3)continue;const d=hyp(o.x-b.x,o.y-b.y),q=meetPt(o);t=Math.min(t,q.t+(d<1.5?-.1:0))}const mine=b.passTo&&b.passTo.team===c.team||b.kickBy&&b.kickBy.team===c.team;return P.t<=t+(mine?.3:-.05)}
{const P=preOk;preOk=function(c){return P.apply(this,arguments)&&(LAB.on||our93(c))}}
{const P=preTick;preTick=function(dt){if(LF&&LF.pre&&!LAB.on&&LF.c){const ok=our93(LF.c);LF.n93=ok?0:(LF.n93||0)+dt;if(LF.n93>.12){LF=null;return}}return P.apply(this,arguments)}}
/* ---------- portiere: esce e prende i palloni alti che cadono vicino a lui; più sono vicini, più è sicuro ---------- */
IGS.cl93={dx:8.5,dy:7.5,top:2.85};
function fall93(hz){const b=M.ball;let x=b.x,y=b.y,z=b.z,vx=b.vx,vy=b.vy,vz=b.vz,t=0;const h=1/40;while(t<2.5){const f=Math.exp(-.1*h);vx*=f;vy*=f;x+=vx*h;y+=vy*h;z+=vz*h;vz-=GRAV*h;t+=h;if(vz<0&&z<=hz)return{x,y,t}}return null}
{const G=gkThink;gkThink=function(p,dt){const r=G.apply(this,arguments);try{const b=M.ball;if(TRAIN||TEST.k||M.sp||b.owner||!b.kickBy||b.kickBy===p||p.off||p.state!=='run')return r;const C=p.c93;if(!C||C.kt!==b.kt){p.c93={kt:b.kt,go:0};const hi=b.hi===b.kt||b.vz>7;if(!hi||hyp(b.vx,b.vy)<5)return r;const k=NP===11?1:.62,G0=p.team?FL:0,T=fall93(2.4);if(!T||T.t<.25)return r;const X=Math.abs(T.x-G0),Y=Math.abs(T.y-FW/2);if(X>IGS.cl93.dx*k||Y>IGS.cl93.dy*k||(T.x-G0)*(p.team?-1:1)<.2)return r;const d=hyp(T.x-p.x,T.y-p.y),q=d/(k*9);if(d>VMAX*1.05*T.t+.9)return r;const near=b.kickBy.team!==p.team;p.c93.go=Math.random()<clamp((1.12-q*.62)*(near?1:.8)*(.72+.28*(p.gks||1)),.12,.98)?1:0;p.c93.T=T;p.c93.at=tNow+T.t}
  const Q=p.c93;if(!Q.go)return r;if(tNow>Q.at+.25||b.z<.4&&tNow>Q.at-.1){Q.go=0;return r}const dx=Q.T.x-p.x,dy=Q.T.y-p.y,d=hyp(dx,dy),left=Math.max(.05,Q.at-tNow),v=Math.min(VMAX*1.1,d/left*1.25);p.dive=false;if(d>.15){p.vx=dx/d*v;p.vy=dy/d*v}else p.vx=p.vy=0;p.tx=Q.T.x;p.ty=Q.T.y;if(left<.28&&!(p.jump>0)){p.jump=.5;p.jh=.9}
  if(hyp(b.x-p.x,b.y-p.y)<1.5&&b.z<IGS.cl93.top&&b.z>.5){Q.go=0;const sg=p.team?-1:1;if(Math.random()<.93){b.owner=p;b.last=p;b.passTo=null;b.at=b.curl=0;b.vx=b.vy=b.vz=0;p.hold=0;p.safe=2;p.fx=sg;p.fy=0;for(const o of opps(p))if(!o.gk&&hyp(o.x-p.x,o.y-p.y)<8)o.cd=1;LA=LX=null;SFX.save();cheer(.2,1)}else{b.last=p;b.passTo=null;b.vx=sg*rnd(8,13);b.vy=(b.y<FW/2?-1:1)*rnd(3,9);b.vz=rnd(3,5);b.at=b.curl=0;p.cd=.5;LA=LX=null;SFX.save()}}}catch(err){console.warn(err)}return r}}
/* ---------- computer con la palla: ogni tanto si ferma, guarda, cambia direzione. Più spesso ai livelli facili ---------- */
IGS.th93={every:[2.4,3,3.8,7,12],stop:[.75,.6,.5,.35,.25],turn:[.9,.75,.6,.45,.35]};
{const A=aiWithBall;aiWithBall=function(p,dt){try{if(!TRAIN&&!p.gk&&!HUM(p.team)&&!window.BOT&&!M.sp&&!p.wind&&!LAB.on){const T=IGS.th93,sg=p.team?-1:1,adv=(p.x-(p.team?FL:0))*sg/FL,near=Math.min(99,...opps(p).filter(o=>!o.gk).map(o=>hyp(o.x-p.x,o.y-p.y)));let h=p.th93;if(!h||h.o!==M.ball.kt){h=p.th93={o:M.ball.kt,n:DV(T.every)*rnd(.35,1.1),t:0,m:0}}
  if(h.m){h.t-=dt;if(h.t>0&&near>1.5){if(h.m===1){p.tx=p.x+h.dx*.35;p.ty=p.y+h.dy*.35;p.fx=lerp(p.fx,h.fx,.12);p.fy=lerp(p.fy,h.fy,.12);const l=hyp(p.fx,p.fy)||1;p.fx/=l;p.fy/=l}else{p.tx=clamp(p.x+h.dx*6,3,FL-3);p.ty=clamp(p.y+h.dy*6,3,FW-3)}return}if(h.m===1&&near>1.5){h.m=2;h.t=DV(T.turn)*rnd(.7,1.2);return}h.m=0;h.n=DV(T.every)*rnd(.8,1.4)}
  else if((h.n-=dt)<=0){if(near>2.2&&adv<.8&&adv>.1){h.m=1;h.t=DV(T.stop)*rnd(.7,1.2);const s=p.y<FW*.22?1:p.y>FW*.78?-1:Math.random()<.5?-1:1,a=rnd(.7,1.45)*s;h.dx=Math.cos(a)*sg;h.dy=Math.sin(a);const c=rnd(-1.2,1.2);h.fx=Math.cos(c)*sg;h.fy=Math.sin(c);return}h.n=.6}}}catch(err){console.warn(err)}return A.apply(this,arguments)}}
/* ---------- alzare la palla: il primo colpetto conta, poi sale piano. Così si supera la barriera senza mandarla in tribuna ---------- */
IGS.lift93={t:.13,k:.42};
{const T=touchTick;touchTick=function(dt){const b=M.ball,L=LA,z0=b.vz,kt=b.kt,r=T.apply(this,arguments);if(L&&L===LA&&b.kt===kt&&b.vz>z0&&!L.far){L.b93=(L.b93||0)+dt;if(L.b93>IGS.lift93.t)b.vz=z0+(b.vz-z0)*IGS.lift93.k}return r}}
/* in allenamento e sulle punizioni calciate da te nessun gol viene "negato" dal calcolo dei gol della partita */
{const S=labShot;labShot=function(c){const f=spC93(c),r=S.apply(this,arguments);if(f)M.ball.fk93=M.ball.kt;return r}}
{const D=denyShot;denyShot=function(){if(M.drill||M.tr93||M.ball.fk93!=null&&M.ball.fk93===M.ball.kt)return false;return D.apply(this,arguments)}}
/* ---------- barriera: chi è in barriera non colpisce più di testa tutte le palle che gli passano sopra. Se è bassa la ferma, se è alta passa ---------- */
{const H=header;header=function(p){const b=M.ball;if(p.wallK==null||p.wallK!==b.kt||p.gk)return H.apply(this,arguments);if(b.z<1.3){const dx=b.x-p.x,dy=b.y-p.y;deflectBall(b,p,dx,dy,hyp(dx,dy)||1)}}}
/* sulle punizioni il portiere vede la palla in ritardo: gliela copre la barriera */
IGS.see93=[.1,.24];
{const G=gkThink;gkThink=function(p){const r=G.apply(this,arguments),b=M.ball;if(b.fk93!=null&&b.fk93===b.kt&&p.kK===b.kt&&p.k93!==b.kt){p.k93=b.kt;p.kR=(p.kR||.2)+rnd(IGS.see93[0],IGS.see93[1]);p.vx*=.3;p.vy*=.3;p.dive=false}return r}}
