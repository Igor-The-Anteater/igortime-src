/* ============================================================
   EXTRA 90A — PARTITA: colori, portiere, segnalini, movimenti dolci, computer che finisce le azioni, marcatori
   ============================================================ */
/* ---------- colori: bianco resta bianco, scuro resta scuro; il portiere ha la stessa tinta, più scura ---------- */
{const P0=pastelOf,PC={};pastelOf=function(col){if(PC[col])return PC[col];const c=document.createElement('canvas').getContext('2d');c.fillStyle='#888';c.fillStyle=col;const hx=c.fillStyle,gkp=/^rgba\(.*0\.99\)$/.test(String(col).replace(/\s/g,''));let r,q,b;if(hx[0]==='#'){r=parseInt(hx.slice(1,3),16)/255;q=parseInt(hx.slice(3,5),16)/255;b=parseInt(hx.slice(5,7),16)/255}else{const m=hx.match(/[\d.]+/g)||[200,200,200];r=m[0]/255;q=m[1]/255;b=m[2]/255}
  const mx=Math.max(r,q,b),mn=Math.min(r,q,b),l=(mx+mn)/2,s=mx-mn;let o;if(s<.14&&l>.7)o=[.95,.94,.9];else if(s<.14)o=l<.35?[.3,.32,.4]:[.62,.65,.7];else{o=P0(col);if(mx<.52){const k=.56;o=o.map(v=>v*k)}else if(l<.42)o=o.map(v=>v*.84)}
  {const[r1,g1,b1]=o;/* verde sull'erba: più chiaro, così si stacca */if(g1>r1*1.08&&g1>b1*1.12&&s>=.14)o=mx<.52?o.map(v=>v*.78):o.map(v=>v+(1-v)*.42)}if(gkp)o=o.map(v=>v*.62);return PC[col]=o}}
const lab90=(c=>col=>{if(c[col])return c[col];const f=v=>v>.04045?Math.pow((v+.055)/1.055,2.4):v/12.92,[r,q,b]=pastelOf(col).map(f),X=(.4124*r+.3576*q+.1805*b)/.95047,Y=.2126*r+.7152*q+.0722*b,Z=(.0193*r+.1192*q+.9505*b)/1.08883,h=t=>t>.008856?Math.cbrt(t):7.787*t+16/116;return c[col]=[116*h(Y)-16,500*(h(X)-h(Y)),200*(h(Y)-h(Z))]})({});
const kd90=(a,b)=>{const p=lab90(a),q=lab90(b);return Math.hypot(p[0]-q[0],p[1]-q[1],p[2]-q[2])};
/* in casa il primo colore; fuori la maglia più diversa fra le proprie, poi fra quelle di riserva */
kitChoose=function(me,op,home){const A=socOf(me),B=socOf(op),H=home?A:B,W=home?B:A,h=home?me.col:op.col,w0=home?op.col:me.col,ok=IGS.kit90,own=[w0,W[1],W[2]].filter(Boolean),res=['#f7f4ea','#15224f','#f2b81c','#e5383b','#1597d4','#8a4fd0'];
 const sc=c=>kd90(c,h)-(kd90(c,'#4aa03f')<24?14:0);let w=own.find(c=>sc(c)>=ok),aw=w!==w0;if(!w)w=res.concat(own).sort((x,y)=>sc(y)-sc(x))[0];
 const trim=(c,S)=>S.concat(['#ffffff','#15224f','#f2b81c']).find(x=>x&&kd90(x,c)>38)||'#ffffff';return home?{col:[h,w],trim:[trim(h,H),trim(w,W)],away:aw}:{col:[w,h],trim:[trim(w,W),trim(h,H)],away:aw}};
IGS.kit90=46;
/* ---------- portiere: tinta scura della squadra, cappellino e guanti del secondo colore ---------- */
const rgb90=c=>pastelOf(c).map(v=>Math.round(v*255));
function gk90(){if(!M||!M.pl||!M.tc)return;if(M.bench)for(const s of[0,1])for(const b of M.bench[s]||[]){const h=b&&b.ch&&b.ch.head;if(h&&!b.ch.g90&&h.col!==M.tc[s]&&!TRAIN){b.ch.head=Object.assign({},h,{col:M.tc[s]});b.ch.key=''}}for(const p of M.pl){const h=p.ch&&p.ch.head;if(!h)continue;if(p.gk){const T=M.tc[p.team],k=T+'|'+(M.trim&&M.trim[p.team]||'');if(p.ch.g90===k)continue;p.ch.g90=k;if(!p.ch.h90)p.ch.h90=h;p.ch.head=Object.assign({},p.ch.h90,{k:'cap',col:`rgba(${rgb90(T).join(',')},0.99)`,cap:M.trim&&M.trim[p.team]||(kd90(T,'#ffffff')>30?'#ffffff':'#15224f')});p.ch.key=''}else if(p.ch.g90){p.ch.head=p.ch.h90;p.ch.g90=p.ch.h90=null;p.ch.key=''}}}
const glc90=p=>p.ch&&p.ch.head&&p.ch.head.cap||(p.team?'#7fe3ef':'#9be38a');
/* ---------- a terra: anello solo sotto chi comandi, rosso sotto chi è infortunato ---------- */
const me90=p=>p===M.C[0]||!NWK.on&&!!M.p2&&p===M.C[1];
/* ---------- posizioni disegnate: niente scatti e niente tremolii ---------- */
const SM90={w:new WeakMap(),m:null,t:0,fear:null};
{const D=draw3;draw3=function(){const sv=[];const n=performance.now();try{gk90();if(M&&M.pl&&(state==='3v3'||state==='3v3End')&&!M.rpOn&&!M.rp){const dt=clamp((n-SM90.t)/1000,0,.1),sp=M.sp&&state==='3v3'?M.sp:null,free=!sp&&!M.reform&&!M.ent88;SM90.t=n;if(SM90.m!==M.pl0&&SM90.m!==M){SM90.w=new WeakMap();SM90.m=M}
   for(const p of M.pl){let S=SM90.w.get(p);if(!S){SM90.w.set(p,{lx:p.x,ly:p.y,ox:0,oy:0,x:p.x,y:p.y,vx:0,vy:0,fx:p.fx,fy:p.fy,ft:0});continue}
    const jx=p.x-S.lx,jy=p.y-S.ly,j=hyp(jx,jy);if(!M.paused&&!M.fkEdit&&!M.drag&&j>1+34*dt&&!M.scene&&!M.ent88&&M.preTac!==2){S.ox-=jx;S.oy-=jy;const o=hyp(S.ox,S.oy);if(o>75)S.ox=S.oy=0}else if(M.fkEdit||M.drag||M.scene||M.ent88||M.preTac===2)S.ox=S.oy=0;S.lx=p.x;S.ly=p.y;
    const o=hyp(S.ox,S.oy);if(o>0&&!M.paused){const s=Math.min(o,Math.max(12,o*2.4)*dt);S.ox-=S.ox/o*s;S.oy-=S.oy/o*s}
    const tx=p.x+S.ox,ty=p.y+S.oy,px=S.x,py=S.y,tk=sp&&sp.p===p;if(sp&&!tk&&!M.fkEdit&&!M.drag){const d=hyp(tx-S.x,ty-S.y);if(d>.28||S.mv){S.mv=d>.06;const k=1-Math.exp(-14*dt);S.x+=(tx-S.x)*k;S.y+=(ty-S.y)*k}}else{S.x=tx;S.y=ty;S.mv=false}
    const gl=hyp(S.ox,S.oy)>.25;if(dt>0){const k=1-Math.exp(-16*dt);S.vx+=((S.x-px)/dt-S.vx)*k;S.vy+=((S.y-py)/dt-S.vy)*k}
    let vx=p.vx,vy=p.vy,fx=p.fx,fy=p.fy;if(sp&&!tk||gl){const v=hyp(S.vx,S.vy);if(v<1){vx=vy=0;/* gira la testa solo se serve davvero */if(fx*S.fx+fy*S.fy<.75){S.ft+=dt;if(S.ft>.22){S.fx=fx;S.fy=fy;S.ft=0}}else S.ft=0;fx=S.fx;fy=S.fy}else{vx=S.vx;vy=S.vy;if(v>2.2){fx=S.fx=vx/v;fy=S.fy=vy/v}}}else{S.fx=fx;S.fy=fy}
    let ex=0;if(SM90.fear&&SM90.fear.sp===sp&&SM90.fear.L.has(p)&&!gl)ex=Math.sin(n*.052+p.i*2)*.075;
    sv.push([p,p.x,p.y,p.vx,p.vy,p.fx,p.fy]);p.x=S.x+ex;p.y=S.y;p.vx=vx;p.vy=vy;p.fx=fx;p.fy=fy}}}catch(err){console.warn(err)}
  try{const r=D.apply(this,arguments);try{fearDraw(n)}catch(_){}return r}finally{for(const[p,x,y,vx,vy,fx,fy]of sv){p.x=x;p.y=y;p.vx=vx;p.vy=vy;p.fx=fx;p.fy=fy}}}}
/* ---------- paura: solo vicino all'area e contro una squadra molto più forte ---------- */
function str90(tm){const L=M.pl.filter(p=>p.team===tm&&!p.gk);return L.reduce((s,p)=>s+(p.sht||1)*.5+(p.spd||1)*.2+(p.ctl||1)*.3,0)/(L.length||1)}
IGS.fear90=.13;
{const RS=restart;restart=function(kind,team){const s0=say;let r;try{if(state==='3v3'&&!TRAIN&&!LAB.on&&!M.drill&&!(M.car&&M.car.tut))say=function(){};r=RS.apply(this,arguments)}finally{say=s0}SM90.fear=null;try{if(kind==='free'&&M.sp&&M.sp.p&&!M.sp.p.gk&&!TRAIN){const b=M.ball,G=team?0:FL;if(Math.abs(G-b.x)<BOXD+(NP===11?9:4)&&Math.abs(b.y-FW/2)<BOXW+4&&str90(team)-str90(1-team)>IGS.fear90)SM90.fear={sp:M.sp,G,team,L:new Set(),t:0}}}catch(_){}return r}}
function fearDraw(n){const F=SM90.fear;if(!F||!M.sp||F.sp!==M.sp||state!=='3v3'||M.paused&&!M.fkEdit)return;const b=M.ball;F.L.clear();for(const p of M.pl)if(p.team!==F.team&&!p.gk&&(F.G-b.x)*(p.x-b.x)>0&&hyp(p.x-b.x,p.y-b.y)<13&&Math.abs(p.x-b.x)<Math.abs(F.G-b.x)+.5)F.L.add(p);
 const S=Math.max(V.k*2.5,18);g.save();for(const p of F.L){const z=SM90.w.get(p)||p,q=ws(z.x,z.y);/* goccioline e denti che battono */for(let i=0;i<3;i++){const u=(n*.0011+i/3+p.i*.17)%1,sd=i%2?1:-1,x=q.x+sd*S*(.3+.22*u),y=q.y-S*(.42+.2*Math.sin(u*Math.PI))+S*.25*u*u;g.globalAlpha=.95*(1-u);g.fillStyle='#7fd8ff';g.strokeStyle='#17386f';g.lineWidth=1.2;const r=S*.07;g.beginPath();g.moveTo(x,y-r*1.7);g.quadraticCurveTo(x+r*1.3,y,x,y+r);g.quadraticCurveTo(x-r*1.3,y,x,y-r*1.7);g.fill();g.stroke()}
  g.globalAlpha=.8;g.strokeStyle='#ffffff';g.lineWidth=1.6;for(const sd of[-1,1]){const x=q.x+sd*S*.52,a=Math.sin(n*.05+p.i)*S*.03;g.beginPath();g.moveTo(x+a,q.y-S*.12);g.lineTo(x+sd*S*.06+a,q.y);g.lineTo(x+a,q.y+S*.12);g.stroke()}}g.restore()}
/* ---------- scritte grandi: solo gol, ammonizioni ed espulsioni ---------- */
{const B=bigText,OKC=['#ffd84a','#ff6b5a','#ff9a3c'];bigText=function(s,c){if(state==='3v3'&&!LAB.on&&!TRAIN&&!(M&&M.drill)&&!tuts()&&s!==t('goal')&&!OKC.includes(c))return;return B.apply(this,arguments)}}
/* ---------- due pali di fila: dopo il primo, il tiro dopo va dentro lo specchio ---------- */
{const P=SFX.post;SFX.post=function(){try{if(M&&M.pl&&state==='3v3'){const k=M.ball&&(M.ball.kickBy||M.ball.last);M.po90={t:tNow,team:k?k.team:-1};if(k&&!HUM(k.team))for(const p of M.pl)if(p.team===k.team&&!p.gk)p.cd=Math.max(p.cd,.75)}}catch(_){}return P.apply(this,arguments)}}
const post90=p=>M.po90&&M.po90.team===p.team&&tNow-M.po90.t<4;
{const C=cpuShotY;cpuShotY=function(p){const y=C.apply(this,arguments);if(!post90(p))return y;const h=GM1-FW/2,m=Math.min(.9,h*.45);return clamp(y,FW/2-h+m,FW/2+h-m)}}
/* ---------- tiro calcolato: punto della porta, altezza, effetto ---------- */
function shot90(p,ty,tz,v,curl,land){const b=M.ball,G=p.team?0:FL,X=land!=null?land:G,u0=norm(X-p.x,ty-p.y);BOXS++;try{p.fx=u0.x;p.fy=u0.y;kickBall(p,u0,clamp((v-18)/26,.15,1),false)}finally{BOXS--}if(b.owner)return false;const D=hyp(X-b.x,ty-b.y),T=Math.max(.12,D/v),c=curl||0,s=c*(T<.7?.5*T*T:.245+.7*(T-.7)),e=norm(X-b.x,ty-b.y),u=norm(X+e.y*s-b.x,ty-e.x*s-b.y);b.vx=u.x*v;b.vy=u.y*v;b.vz=clamp((tz-b.z+.5*GRAV*T*T)/T,land!=null?2:.2,16);b.dir=u;b.at=0;b.curl=c;b.passTo=null;b.sure90=b.kt;M.k81=b.kt;p.ai=.4;p.wind=null;return true}
const cl90=(p,ty,w,X)=>{const G=X!=null?X:p.team?0:FL,e=norm(G-p.x,ty-p.y),D=hyp(G-p.x,ty-p.y);return!opps(p).some(o=>{if(o.gk||o.off)return false;const s=(o.x-p.x)*e.x+(o.y-p.y)*e.y;return s>.3&&s<D+.5&&Math.abs((o.x-p.x)*e.y-(o.y-p.y)*e.x)<w})};
IGS.ai90={err:[.7,.44,.43,.38,.27],alone:[.35,.55,.7,.85,.95],lob:[.03,.09,.05,.05,.075],far:[.1,.17,.26,.36,.46],vol:[.12,.22,.34,.45,.55],ground:[.3,.9,.42,.4,.55]};
/* ritorna vero se ha deciso lui */
function fin90(p,dt){const k0=M.ball.sure90,r=fin90x(p,dt);return r}
function fin90x(p,dt){if(!cpuCar(p)||p.wind||M.drill||LAB.on||M.goalT!=null||M.outT!=null)return false;const A=IGS.ai90,b=M.ball,tm=p.team,sg=tm?-1:1,G=tm?0:FL,v3=!!M.v3,dG=hyp(G-p.x,FW/2-p.y),dx=(G-p.x)*sg,h=GM1-FW/2,k=M.pl.find(q=>q.gk&&q.team!==tm&&!q.off),near=Math.min(99,...opps(p).filter(o=>!o.gk).map(o=>hyp(o.x-p.x,o.y-p.y)));if(dx<1)return false;p.h90=p.h90o===b.kt?(p.h90||0)+dt:0;p.h90o=b.kt;
 const kd=k?(G-k.x)*sg:99,mid=Math.abs(p.y-FW/2)<h+2+dx*.95,R=NP===11?15:v3?12:11,E=DV(A.err)*(v3?.6:1),sd=()=>gauss()*E*(.25+dG/22);if(p.h90<.12)return false;const rl=relaxK(tm);if(rl&&Math.random()<rl*.5)return false;
 const open=!k||kd>4.5&&(k.x-p.x)*sg<0||kd>1&&Math.abs(k.y-FW/2)>h+1.2;
 const ys=[0,.45,-.45,.72,-.72].map(q=>FW/2+q*h),best=()=>ys.filter(y=>cl90(p,y,v3?.95:.8)).sort((a,c)=>k?Math.abs(c-k.y)-Math.abs(a-k.y):Math.abs(a-p.y)-Math.abs(c-p.y))[0];
 /* porta libera: si segna */
 if(open&&mid&&dG<R){const y=best();if(y!=null)return shot90(p,clamp(y+sd()*.6,FW/2-h*(v3?1.15:1.1),FW/2+h*(v3?1.15:1.1)),Math.min(.35,GH3*.4),rnd(20,25),0)}
 /* solo davanti al portiere: angolo giusto */
 if(k&&!open&&mid&&dG<R&&near>1.6&&cl90(p,FW/2,.9)){if(p.al90!==b.kt){p.al90=b.kt;p.ok90=Math.random()<DV(A.alone)}if(p.ok90){if(dG>9)return false;const s=k.y>FW/2?-1:1,y=FW/2+s*h*.78;return shot90(p,y+sd()*.7,Math.random()<.4?rnd(1.1,1.9):.3,rnd(25,31),0)}}
 /* rasoterra da lontano nel 3 contro 3: la porta non ha portiere */
 if(v3&&dG<(DK()>2?24:19)&&dG>=R&&near>1.1&&Math.random()<dt*DV(A.ground)){const y=best();if(y!=null)return shot90(p,y+sd(),.2,rnd(23,28),0)}
 /* pallonetto: porta senza portiere, o portiere fuori */
 const out=k&&kd>(NP===11?9:6)&&(k.x-p.x)*sg>2;if((v3||out)&&dx>(v3?9:13)&&dx<(v3?41:52)&&near>1.15&&Math.random()<dt*DV(A.lob)*(out?2.2:cl90(p,FW/2,1.4)?.5:1)){const gd=opps(p).some(o=>Math.abs(o.x-G)<2.4&&Math.abs(o.y-FW/2)<h+.9);if(!gd||Math.random()<.15){const D=dx,v=clamp(9+D*.42,12,25),bh=p.x-sg*0;
   if(v3)return shot90(p,FW/2+clamp(sd()*1.1,-3,3),0,v,0,G-sg*rnd(1.2,2.6));return shot90(p,FW/2+clamp(sd()*1.5,-6,6),clamp(1.1+gauss()*E*1.1,.2,GH3*1.5),v,0)}}
 /* da fuori, a giro */
 if(!v3){const a=NP===11?17:11.5,c=NP===11?32:19.5;if(dG>a&&dG<c&&Math.abs(p.y-FW/2)<FW*.3&&near>1.5&&cl90(p,FW/2,.7,p.x+sg*7)&&Math.random()<dt*DV(A.far)*(NP===11?1:.8)*(dG<(a+c)/2?1.3:.8)){const s=Math.random()<.5?-1:1,cu=(Math.random()<.75?1:0)*-s*sg*rnd(5,12);return shot90(p,FW/2+s*h*.8+gauss()*E*(.5+dG/14),clamp(rnd(.5,GH3*.95)+gauss()*E*.8,.2,GH3*1.7),rnd(27,34)*(NP===11?1:.92),cu)}}
 return false}
{const AW=aiWithBall;aiWithBall=function(p,dt){try{if(!TRAIN&&fin90(p,dt))return}catch(err){console.warn(err)}return AW.apply(this,arguments)}}
/* ---------- al volo da fuori area ---------- */
{const U=upd3;upd3=function(dt){const r=U.apply(this,arguments);try{const b=M&&M.ball;if(state!=='3v3'||!M.pl||netG()||TRAIN||LAB.on||M.drill||M.v3||M.paused||M.sp||b.owner||!(b.z>.35&&b.z<1.75)||M.goalT!=null||M.outT!=null||M.pause>0)return r;for(const p of M.pl){if(p.gk||p.off||p.state!=='run'||p.cd>0||isC(p)&&!window.BOT||HUM(p.team)&&!window.BOT||b.kickBy===p||p.v90===b.kt||hyp(p.x-b.x,p.y-b.y)>1.25)continue;const G=p.team?0:FL,dG=hyp(G-p.x,FW/2-p.y),a=NP===11?13:7,c=NP===11?27:16;if(dG<a||dG>c||Math.abs(p.y-FW/2)>FW*.27)continue;p.v90=b.kt;if(Math.random()>DV(IGS.ai90.vol))continue;const z=b.z,s=Math.random()<.5?-1:1,h=GM1-FW/2,E=DV(IGS.ai90.err);b.owner=p;b.last=p;if(shot90(p,FW/2+s*h*.7+gauss()*E*(.8+dG/11),clamp(rnd(.4,GH3)+gauss()*E,.2,GH3*1.8),rnd(27,33),s*rnd(-6,6))){b.z=Math.max(b.z,z*.8);p.jump=.3;(M.vl90=(M.vl90||0)+1)}break}}catch(err){console.warn(err)}return r}}
/* ---------- contrasti: se vai addosso con la palla davanti, te la tolgono ---------- */
IGS.st90={face:[2.2,4.4,4.1,4.7,6],mine:{'3':.6,'in':.72,'5':.9}};
const mine90=()=>{const s=!M||TRAIN||NP===11?1:IGS.st90.mine[M.v3?'3':INDOOR?'in':'5'];return s};
{const SR=stealRate;stealRate=function(o,p,dt){const r=SR.apply(this,arguments);if(r||HUM(o.team)||M.drill||LAB.on||window.BOT)return r;const u=norm(o.x-p.x,o.y-p.y),v=hyp(p.vx,p.vy);if(u.x*p.fx+u.y*p.fy>.45&&(p.vx*u.x+p.vy*u.y)>v*.4&&v>2)return DV(IGS.st90.face);return r}}
/* ---------- 3 contro 3: uno resta sempre fra la palla e la porta ---------- */
{const A=aiThink;aiThink=function(p,dt){const r=A.apply(this,arguments);try{if(!M.v3||M.sp||TRAIN||M.drill||HUM(p.team)&&!window.BOT||isC(p))return r;const b=M.ball,o=b.owner;if(o&&o.team===p.team||b.passTo===p)return r;const G=p.team?FL:0,L=M.pl.filter(q=>q.team===p.team&&!q.off);if(L.length<2)return r;const near=nearestTo(L,b.x,b.y),W=L.filter(q=>q!==near).sort((x,y)=>Math.abs(x.x-G)-Math.abs(y.x-G))[0];if(p!==W)return r;const u=norm(b.x-G,b.y-FW/2),d=hyp(b.x-G,b.y-FW/2),e=clamp(d*DV([.4,.32,.33,.31,.28]),1.5,DV([8.5,6.2,5.5,4.8,4.4]));p.tx=G+u.x*e;p.ty=FW/2+u.y*e;p.gd90=1}catch(_){}return r}}
Object.assign(IGS.small['3'],{spd:1,k90:[1.08,1.1,1,.93,.93],react:.85,win:1.05,slide:.9,jock:1.9,wait:.5});Object.assign(IGS.small['in'],{spd:.96,k90:[1.04,1.04,1,1,1],react:1.3,win:.92,slide:.8,jock:2.2,wait:.8});
/* ---------- marcatori: dopo il gol e nel tabellino ---------- */
const min90=()=>{const e=MATCHT-M.time;return Math.max(1,Math.min(90,Math.ceil(e/MATCHT*90)))};
{const G3=goal3;goal3=function(team){const b=M.ball,k=b.last&&b.kickBy&&b.last.team!==team&&b.kickBy.team===team?b.kickBy:b.last,s0=M.score?M.score[team]:0,r=G3.apply(this,arguments);try{if(!TRAIN&&state==='3v3'&&M.score[team]>s0&&k&&k.ch)(M.sc90=(M.sc90||[]).concat([{tm:team,n:String(k.ch.name).slice(0,24),m:min90(),o:k.team!==team?1:0,t:M.score.join(' – ')}]))}catch(_){}return r}}
{const S3=start3;start3=function(){if(M){M.sc90=null;M.po90=null}SM90.fear=null;const r=S3.apply(this,arguments);if(M)M.sc90=[];return r}}
{const H=hud3;hud3=function(){const r=H.apply(this,arguments);try{const L=M.sc90;if(state==='3v3'&&!M.rpOn&&!M.rp&&!M.paused&&L&&L.length&&(M.goalT!=null||M.celeb||M.celebWait)){const e=L[L.length-1],s=e.n+(e.o?L2(' (autogol)',' (own goal)'):'')+'  '+e.m+'’',fs=Math.round(clamp(Math.min(W,H_90())*.036,15,24));g.save();g.font=`800 ${fs}px Inter,sans-serif`;const w=g.measureText(s).width+fs*2.2,x=W/2-w/2,y=H_90()*(H_90()>W?.36:.4),hh=fs*1.9;g.globalAlpha=.94;g.fillStyle='#0b1d45';rr(x,y,w,hh,hh*.3);g.fill();g.fillStyle=TC(e.tm);rr(x,y,fs*.45,hh,fs*.2);g.fill();g.fillStyle='#fff';g.textAlign='left';g.textBaseline='middle';g.fillText(s,x+fs*1.2,y+hh/2+1);g.restore()}}catch(_){}return r}}
function H_90(){return cv.clientHeight||innerHeight}
function scr90(L,S){if(!L||!L.length)return'';const c=k=>L.filter(e=>e.tm===k).map(e=>`<span>${netEsc(e.n)}${e.o?L2(' (aut.)',' (o.g.)'):''} ${e.m}’</span>`).join('');return`<div class="sc90"><div>${c(0)}</div><b>⚽</b><div>${c(1)}</div></div>`}
document.head.insertAdjacentHTML('beforeend','<style>.sc90{display:grid;grid-template-columns:1fr auto 1fr;gap:10px;margin:-2px 0 12px;font:700 14px/1.45 Inter,sans-serif;color:#fff}.sc90 span{display:block}.sc90 div:first-child{text-align:right}.sc90 div:last-child{text-align:left}.sc90 b{font-size:13px}</style>');
{const ST=statsTable;statsTable=function(S){let h=ST.apply(this,arguments);try{const L=S&&S.sc90;if(L&&L.length)h=h.replace(/(<div class="sth">[\s\S]*?<\/div>)/,(m)=>m+scr90(L,S))}catch(_){}return h}}
/* ---------- infortunio: la telecamera segue chi esce ---------- */
{const L=layout3;layout3=function(){const S=M&&M.stretch,b=M&&M.ball;if(!S||S.out||!S.p||!M.cam||state!=='3v3'||M.scene||M.rpOn)return L.apply(this,arguments);M.ball=Object.assign({},b,{x:S.p.x,y:clamp(S.p.y,0,FW),z:0,vx:0,vy:0,vz:0,owner:null});try{return L.apply(this,arguments)}finally{M.ball=b}}}
/* ---------- online: al rientro si passa dalla porta, non dal vetro ---------- */
{const U=upd3;upd3=function(){const R=M&&M.reform;if(R&&!R.k88&&!R.g90&&R.from&&R.from.length){R.g90=1;const T=TUN();R.from=R.from.map((f,i)=>f&&f[1]<1?[T.x+((i%3)-1)*.7,1.3]:f)}return U.apply(this,arguments)}}
/* ---------- replay: parte da solo dopo l'esultanza e non si salta per sbaglio col tocco di prima ---------- */
{const U=upd3;upd3=function(){if(M&&M.celebWait&&!M.paused&&state==='3v3'&&M.cwT>4.6&&!NWK.on){M.celebWait=0;M.pause=Math.min(M.pause,.01)}return U.apply(this,arguments)}}
const RP90={r:null,t:0};setInterval(()=>{const r=M&&M.rp||null;if(r!==RP90.r){RP90.r=r;RP90.t=performance.now()}},40);
{const E=endReplay;endReplay=function(){if(M&&M.rp&&!NWK.on&&(RP90.r!==M.rp||performance.now()-RP90.t<650)&&state==='3v3')return;return E.apply(this,arguments)}}

/* ---------- filtrante: si vede dove cade e chi ci corre, e va più veloce di un passaggio ---------- */
{const T=thru81;thru81=function(c){const k0=M.ball.kt,r=T.apply(this,arguments),b=M.ball;try{if(NP===11&&b.th87&&b.th87.kt===b.kt&&b.kt!==k0&&!b.owner){const q=b.th87.q;q.ru90=tNow+2.2;b.th87.v=1}}catch(_){}return r}}
{const U=upd3;upd3=function(dt){const sv=[];if(M&&M.pl&&!netG()&&state==='3v3'&&NP===11)for(const p of M.pl)if(p.ru90>tNow&&M.ball.passTo===p&&!M.ball.owner){sv.push([p,p.spd]);p.spd*=1.1}try{return U.apply(this,arguments)}finally{for(const[p,s]of sv)p.spd=s}}}
{const K=drawKickArrow;drawKickArrow=function(S){const r=K.apply(this,arguments);try{const b=M.ball,T=b&&b.th87,my=netG()&&!NWK.co?1:0;if(state==='3v3'&&!M.rpOn&&T&&T.v&&T.kt===b.kt&&!b.owner&&b.kickBy&&b.kickBy.team===my&&HUM(my)){const e=ws(T.x,T.y),q=ws(T.q.x,T.q.y),k=V.k,u=(tNow*1.6)%1;g.save();g.strokeStyle='#91E51C';g.lineWidth=3;g.setLineDash([9,8]);g.lineDashOffset=-tNow*40;g.globalAlpha=.85;g.beginPath();g.moveTo(q.x,q.y+k*.6);g.lineTo(e.x,e.y);g.stroke();g.setLineDash([]);g.beginPath();g.ellipse(e.x,e.y,k*1.5,k*.75,0,0,TAU);g.stroke();g.globalAlpha=.8*(1-u);g.beginPath();g.ellipse(e.x,e.y,k*(1.5+u*1.6),k*(.75+u*.8),0,0,TAU);g.stroke();g.restore()}}catch(_){}return r}}
