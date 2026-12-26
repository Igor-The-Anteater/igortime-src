
/* ============================================================
   EXTRA 81B — COMANDI: passaggio, tiro, cross e filtrante su tasti separati (DualSense e tastiera),
   cambio giocatore, uscita del portiere, menu col controller, Android col tasto speciale
   ============================================================ */
const P81={prs:[0,0],rush:[0,0],sw:[0,0],held:[0,0],seen:[[],[]],pad:0};
const slot81=tm=>NWK.co?NWK.LT:(tm==null?CT||0:tm);
const swHold=s=>P81.sw[s]>tNow&&!!M.C[NWK.co?0:s];
const KDEF3={up:['ArrowUp'],down:['ArrowDown'],left:['ArrowLeft'],right:['ArrowRight'],pass:['KeyS'],kick:['KeyD'],lob:['KeyA'],thru:['KeyW'],switch:['KeyQ'],sprint:['KeyE','ShiftLeft'],pause:['KeyP'],replay:['KeyR'],tacUp:['KeyT'],tacDown:['KeyG'],tacNarrow:['KeyZ'],tacWide:['KeyX']};
const PDEF3={pass:[0],kick:[2],lob:[1],thru:[3],switch:[4],sprint:[5,7],pause:[9],replay:[8]};
Object.assign(TX,{a_pass:['Passaggio','Pass'],a_kick:['Tiro (senza palla: scivolata)','Shoot (off the ball: slide)'],a_thru:['Speciale: filtrante, uscita del portiere, palla a terra','Special: through ball, keeper rush, keeper ball down'],a_switch:['Cambia giocatore','Switch player'],a_lob:['Cross','Cross']});
PROF_ACTS.p1=ACTS.slice();
ACTS.splice(0,ACTS.length,'up','down','left','right','pass','kick','lob','thru','switch','sprint','pause','replay','tacUp','tacDown','tacNarrow','tacWide');
PADACTS.splice(0,PADACTS.length,'pass','kick','lob','thru','switch','sprint','pause','replay');
NETK.push('_sp','pass','thru','switch','shoot');
try{if(!localStorage.getItem('igs_keys81')){localStorage.setItem('igs_keys81','1');CFG.prof.solo=JSON.parse(JSON.stringify(KDEF3));CFG.pad=JSON.parse(JSON.stringify(PDEF3));cfgSave();syncKeys()}}catch(_){}
delete CFG.pad.drop;
labKeys=function(){CFG.keys=Object.assign({},CFG.prof.solo)};
const split81=tm=>P81.pad?!!(CFG.pad.pass&&CFG.pad.pass.length):!tm&&!!(CFG.keys.pass&&CFG.keys.pass.length);
let PS81=false;
{const N=nearTap;nearTap=function(){return PS81?false:N.apply(this,arguments)}}
{const PT_=preTick;preTick=function(){const o=PS81;PS81=!!(LF&&LF.ps);try{return PT_.apply(this,arguments)}finally{PS81=o}}}
/* chi si può scegliere col cambio: il compagno più utile vicino alla palla, poi il prossimo */
function switch81(tm){const s=slot81(tm),k=NWK.co?0:tm,b=M.ball,c=M.C[k];if(!c||b.owner&&b.owner.team===tm||M.sp)return;const L=landing(),no=NWK.co?CO.o:null;if(!(P81.sw[s]>tNow-1))P81.seen[s]=[];
 const A=M.pl.filter(p=>p.team===tm&&!p.gk&&p!==c&&p!==no&&p.state==='run');if(!A.length)return;let F=A.filter(p=>!P81.seen[s].includes(p.i));if(!F.length||P81.seen[s].length>=3){P81.seen[s]=[];F=A}
 const G0=tm?FL:0,sc=p=>hyp(p.x-L.x,p.y-L.y)+(Math.abs(p.x-G0)>Math.abs(L.x-G0)+2?5:0),q=F.sort((x,y)=>sc(x)-sc(y))[0];P81.seen[s].push(c.i);M.C[k]=q;if(NWK.co)(NWK.LT?CO.p1=q:CO.p0=q);M.F[k]=null;LF=null;P81.sw[s]=tNow+1.6;SFX.ui&&s===0&&SFX.ui()}
/* filtrante: rasoterra nello spazio davanti al compagno */
function thru81(c){const b=M.ball,sg=lcAttack(c),k=NP===11?1:.6,D=M.sp?spDir(c)||{x:c.fx,y:c.fy}:tapDir(c,labDir(c)),X=opps(c).map(o=>o.x*sg).sort((x,y)=>y-x)[1];let q=null,T=null,bs=-1e9;
 for(const m of mates(c)){if(m.gk||m.state!=='run')continue;const d0=hyp(m.x-c.x,m.y-c.y),l=(5+d0*.26)*k,tx=clamp(m.x+sg*l+m.vx*.25,3,FL-3),ty=clamp(m.y+m.vy*.4+(FW/2-m.y)*.07,3,FW-3),dx=tx-c.x,dy=ty-c.y,d=hyp(dx,dy)||1,co=(dx*D.x+dy*D.y)/d;if(co<.4||d<4)continue;
  const s=co*4+(tx-c.x)*sg*.03-d*.02+(lane(c,tx,ty,1.2)?.8:0)-(CFG.offside&&NP===11&&X!=null&&m.x*sg>X&&m.x*sg>b.x*sg?2.5:0);if(s>bs){bs=s;q=m;T={x:tx,y:ty,d}}}
 if(!q){labPass(c,D);return}const u=norm(T.x-c.x,T.y-c.y);c.fx=u.x;c.fy=u.y;c.bd=null;release(c);const v=clamp(wxRoll()*T.d+7,14,42);b.vx=u.x*v;b.vy=u.y*v;b.vz=1;b.dir=u;b.at=0;b.curl=0;b.passTo=q;b.kickBy=c;b.last=c;b.thru=b.kt;c.cd=.6;M.C[c.team]=q;SFX.pass();LA=null;labLast({type:'Filtrante a '+q.ch.name,aim:deg(D),out:deg(u),v})}
{const R=recvAssist;recvAssist=function(p){const b=M.ball;if(b.passTo===p&&!b.owner&&b.thru===b.kt&&b.z<1.2){const v=hyp(b.vx,b.vy);if(v>2){let x=b.x,y=b.y,vx=b.vx,vy=b.vy,t=0;const kr=Math.exp(-wxRoll()/30);while(t<2.6&&hyp(x-p.x,y-p.y)>1+VMAX*.98*t){x+=vx/30;y+=vy/30;vx*=kr;vy*=kr;t+=1/30}x=clamp(x,1,FL-1);y=clamp(y,1,FW-1);const u=norm(x-p.x,y-p.y);return hyp(x-p.x,y-p.y)<.4?{x:0,y:0}:u}}return R.apply(this,arguments)}}
function go81(a,tm,AD,AU){const o=CT;CT=tm;try{const c=kicker(),b=M.ball,s=slot81(tm),mine=!!c&&b.owner===c;
 if(a==='switch'){P81.held[s]=1;if(fsOn())fsNext(s,tm);else switch81(tm);return}
 if(a==='thru'){if(b.owner&&b.owner.gk&&b.owner.team===tm&&!b.owner.gkFeet&&!M.sp){AD('drop',tm);return}if(mine&&!c.gk&&!(M.pause>0)&&(!LF||LF.done||LF.key)&&(labUse(c)||M.sp&&M.sp.p===c&&M.sp.kind!=='ko')){LF=null;M.F[NWK.co?0:tm]=null;if(koOn(c)){labPass(c,labDir(c));return}thru81(c);return}if(!b.owner||b.owner.team!==tm)P81.rush[s]=1;return}
 if(a==='pass'){if(!mine&&!(b.owner&&b.owner.team===tm)&&!preOk(M.ctrl)&&!(!b.owner&&b.z>.9)){P81.prs[s]=1;return}PS81=true;try{AD('kick',tm);if(LF&&!LF.done&&LF.key==='kick')LF.ps=1;if(!(LF&&LF.pre))AU('kick',tm)}finally{PS81=false}return}
 if(a==='shoot'){AD('kick',tm);if(LF&&!LF.done&&LF.key==='kick'){LF.t=Math.max(LF.t,LC.tapT+.005);LF.sh=1}const f=M.fire;if(f&&!f.used)f.t=Math.max(f.t,.172)}}finally{CT=o}}
function up81(a,tm,AU){const s=slot81(tm);if(a==='switch'){P81.held[s]=0;return}if(a==='thru'){P81.rush[s]=0;return}if(a==='pass'){P81.prs[s]=0;if(LF&&LF.ps&&LF.pre){const o=CT;CT=tm;PS81=true;try{AU('kick',tm)}finally{PS81=false;CT=o}}return}if(a==='shoot')AU('kick',tm)}
const N81=new Set(['pass','thru','switch','shoot']);
{const AD=actDown,AU=actUp;
 actDown=function(a,tm){tm=tm||0;if(a==='_sp'||CAPT)return;if(P81.pad&&NV.eat&&a!=='pause')return;if(a==='kick'&&split81(tm))a='shoot';else if(a==='drop'&&!M.p2)a='thru';
  if(a==='replay'&&typeof INJ!=='undefined'&&INJ.e&&INJ.can&&state==='3v3'&&!M.paused&&P81.pad&&!NWK.on){injOpen();return}
  if(netG()||!N81.has(a)){if(a==='kick'||a==='lob')if(state==='3v3'&&!netG()&&fsReady(slot81(tm)))return;return AD.call(this,a,tm)}
  if(state!=='3v3'){if(a==='shoot')AD.call(this,'kick',tm);return}if(uiOpen()||M.paused)return;
  if(M.intro||M.rp||M.glt||M.celebWait||M.fkEdit&&a!=='switch'){if(a!=='switch')AD.call(this,'kick',tm);return}
  if(a!=='switch'&&fsReady(slot81(tm)))return;
  const f=()=>go81(a,tm,AD,AU);return netH()&&!NWK.co&&tm===1?withT(1,f):f()};
 actUp=function(a,tm){tm=tm||0;if(a==='_sp')return;if(a==='kick'&&split81(tm))a='shoot';else if(a==='drop'&&!M.p2)a='thru';if(netG()||!N81.has(a))return AU.call(this,a,tm);const f=()=>up81(a,tm,AU);return netH()&&!NWK.co&&tm===1?withT(1,f):f()}}
{const F=fireDown;fireDown=function(tm){if(state==='3v3'&&!netG()&&M&&!M.paused&&fsReady(slot81(tm||0)))return;return F.apply(this,arguments)}}
{const P=pollPad;pollPad=function(){P81.pad=1;if(state==='menu')for(const p of PADS)if(p)p.menuK=1;try{return P.apply(this,arguments)}finally{P81.pad=0}}}
/* tastiera: il rilascio conta anche per i tasti nuovi */
addEventListener('keyup',e=>{if(state!=='3v3'||netG())return;for(const a of['pass','thru','switch'])if((CFG.keys[a]||[]).includes(e.code))actUp(a,0)},true);
addEventListener('keyup',e=>{if(netG()&&state==='3v3'&&(CFG.keys.kick||[]).includes(e.code))netBtn(NETK.indexOf('shoot'),0)},true);
addEventListener('blur',()=>{P81.held[0]=P81.prs[0]=P81.rush[0]=0});
/* X senza palla: il tuo giocatore va da solo sulla palla. L1 su una punizione: la levetta sposta chi hai scelto, non la mira */
{const I=inputDir;inputDir=function(){const s=slot81();if(fsOn()&&P81.held[s])return{x:0,y:0};const d=I.apply(this,arguments);try{if(P81.prs[s]&&hyp(d.x,d.y)<.25&&!M.sp&&!(M.pause>0)){const c=M.ctrl,b=M.ball;if(c&&b.owner!==c&&!(b.owner&&b.owner.team===c.team)){const q=b.owner?{x:b.x+b.vx*.22,y:b.y+b.vy*.22}:interceptPt(c),D=hyp(q.x-c.x,q.y-c.y);if(D>.3)return norm(q.x-c.x,q.y-c.y)}}}catch(_){}return d}}
/* triangolo tenuto senza palla: il portiere esce sul pallone, fin poco oltre l'area */
{const G=gkThink;gkThink=function(p,dt){const r=G.apply(this,arguments);try{const b=M.ball,on=NWK.co?p.team===0&&(P81.rush[0]||P81.rush[1]):P81.rush[p.team];if(on&&HUM(p.team)&&!M.sp&&b.owner!==p&&!(b.owner&&b.owner.team===p.team)){const G0=p.team?FL:0,mx=BOXD+(NP===11?9:4);p.dive=false;const x=b.x+b.vx*.2,y=b.y+b.vy*.2;p.tx=G0+Math.sign(FL/2-G0)*clamp(Math.abs(x-G0),.8,mx);p.ty=clamp(y,FW/2-BOXW-3,FW/2+BOXW+3);const d=hyp(p.tx-p.x,p.ty-p.y);if(d>1.2){const u=norm(p.tx-p.x,p.ty-p.y),v=VMAX*1.02,k=Math.min(1,dt*7);p.vx+=(u.x*v-p.vx)*k;p.vy+=(u.y*v-p.vy)*k;p.tx=p.x+u.x*4;p.ty=p.y+u.y*4}}}catch(_){}return r}}
{const S3=start3;start3=function(){for(const k of['prs','rush','sw','held'])P81[k]=[0,0];P81.seen=[[],[]];if(M)M.fs=null;return S3.apply(this,arguments)}}
/* ---------- Android: tasto speciale sopra il tiro; un tocco sulla levetta cambia giocatore ---------- */
document.body.insertAdjacentHTML('beforeend','<style>#bDrop{display:none!important}#bSpec{width:66px;height:66px;background:#91E51C33;border-color:#91E51Ccc;touch-action:none}#bSpec span{font-size:11px}body.noSpec #bSpec{display:none!important}</style><div class="padb" id="bSpec" role="button"><b></b><span></span></div>');
const SP81={mode:'',dn:''};
{const e=$('bSpec');e.addEventListener('pointerdown',v=>{v.preventDefault();v.stopPropagation();try{e.setPointerCapture(v.pointerId)}catch(_){}au();e.classList.add('dn');SP81.dn=SP81.mode==='move'?'switch':'thru';actDown(SP81.dn,0)});const u=()=>{if(!SP81.dn)return;e.classList.remove('dn');actUp(SP81.dn,0);SP81.dn=''};e.addEventListener('pointerup',u);e.addEventListener('pointercancel',u)}
{const P=padExtra;padExtra=function(){P.apply(this,arguments);const e=$('bSpec'),ing=state==='3v3'&&isTouch&&M&&!M.rp&&!M.paused&&!M.intro&&!M.scene&&!LAB.on;e.classList.toggle('on',!!ing);if(!ing)return;const b=M.ball,o=b&&b.owner,my=netG()&&!NWK.co?1:0,me=M.C&&M.C[0],m=fsOn()?'move':o&&o.gk&&o.team===my&&!o.gkFeet?'drop':o&&o===me?'thru':'gk';
  if(m!==SP81.mode){SP81.mode=m;e.querySelector('b').textContent={move:'✥',drop:'⤓',thru:'⇗',gk:'▲'}[m];e.querySelector('span').textContent={move:L2('Sposta','Move'),drop:L2('A terra','Down'),thru:L2('Filtrante','Through'),gk:L2('Portiere','Keeper')}[m]}
  const r=$('bShoot').getBoundingClientRect();if(r.width>10){const S=Math.min(66,r.width*.8);e.style.width=e.style.height=S+'px';e.style.right=(innerWidth-r.right+(r.width-S)/2)+'px';e.style.bottom=(innerHeight-r.top+12)+'px'}}}
{let j=null;cv.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse'&&state==='3v3'&&e.clientX<W*.55)j={id:e.pointerId,t:performance.now(),x:e.clientX,y:e.clientY}});cv.addEventListener('pointerup',e=>{const q=j;if(!q||q.id!==e.pointerId)return;j=null;if(performance.now()-q.t>230||hyp(e.clientX-q.x,e.clientY-q.y)>14||state!=='3v3'||M.sp||M.celebWait||M.fkEdit)return;const o=M.ball&&M.ball.owner,my=netG()&&!NWK.co?1:0;if(o&&o.team===my)return;actDown('switch',0);if(netG())setTimeout(()=>actUp('switch',0),90);else actUp('switch',0)})}
/* ---------- scheda Comandi: terza scelta pronta ---------- */
{const CR=ctlRender;ctlRender=function(){const r=CR.apply(this,arguments);try{const C=$('ctlC');if(CTAB==='solo'){const d=C.querySelector('[data-kp]');if(d){const on=['pass','kick','lob','thru'].every(a=>(CFG.prof.solo[a]||[])[0]===KDEF3[a][0]);d.parentNode.insertAdjacentHTML('afterbegin',`<button class="chip ${on?'sel':''}" data-kq>${L2('Come sul DualSense: S passa, D tira, A cross, W filtrante, Q cambia, E scatta','Like the DualSense: S pass, D shoot, A cross, W through, Q switch, E sprint')}</button> `);d.parentNode.querySelector('[data-kq]').onclick=()=>{CFG.prof.solo=JSON.parse(JSON.stringify(KDEF3));cfgSave();ctlRender()}}}else if(CTAB==='pad'){C.querySelector('.ctabs').insertAdjacentHTML('afterend',`<div style="margin:8px 0"><button class="chip" data-pq>${L2('Rimetti i tasti di partenza','Back to the default buttons')}</button></div>`);C.querySelector('[data-pq]').onclick=()=>{CFG.pad=JSON.parse(JSON.stringify(PDEF3));cfgSave();ctlRender()}}}catch(err){console.warn(err)}return r}}
/* ============================================================
   MENU COL CONTROLLER: levetta o croce per spostarsi, ✕ sceglie, ○ torna indietro, L1/R1 cambiano scheda, levetta destra scorre
   ============================================================ */
const NV={b:{},t:0,el:null,eat:false,x:0,y:0,on:false,tx:''};
document.head.insertAdjacentHTML('beforeend','<style>.nvF{outline:4px solid #ffe27a!important;outline-offset:3px!important;box-shadow:0 0 0 3px #071632,0 0 22px #ffe27acc!important;position:relative;z-index:5}tr.nvF{position:static}</style>');
function nvTop(){if(WM.on||state==='mot')return null;if(state==='3v3'&&!uiOpen())return null;const ov=[...document.querySelectorAll('.ov2.on')].filter(e=>e.offsetParent!==null||getComputedStyle(e).display!=='none');if(ov.length)return ov.sort((a,b)=>(+getComputedStyle(a).zIndex||0)-(+getComputedStyle(b).zIndex||0)).pop();
 if(state==='pk2'||state==='pkWait')return null;const n={};let best=null;for(const[x,y]of[[.5,.5],[.5,.25],[.5,.8],[.25,.5],[.75,.5]]){let e=document.elementFromPoint(innerWidth*x,innerHeight*y),r=null;while(e&&e!==document.body){if(getComputedStyle(e).position==='fixed'){const q=e.getBoundingClientRect();if(q.width>innerWidth*.45&&q.height>innerHeight*.4)r=e}e=e.parentElement}if(r&&r!==cv){const k=r.id||'_';n[k]=(n[k]||0)+1;if(!best||n[k]>n[best.id||'_'])best=r}}return best}
const NVS='button,a[href],input:not([type=hidden]),select,textarea,summary,[role=button],.click,[data-m]';
function nvList(top){const L=[],S=new Set();for(const e of top.querySelectorAll('*')){if(!(e.matches(NVS)||e.onclick)||e.disabled||S.has(e.parentElement)&&!e.matches('button,input,select'))continue;const r=e.getBoundingClientRect();if(r.width<8||r.height<8||r.width>innerWidth*.98&&r.height>innerHeight*.9)continue;const s=getComputedStyle(e);if(s.visibility==='hidden'||s.pointerEvents==='none'||+s.opacity<.05)continue;S.add(e);L.push({e,r,x:r.left+r.width/2,y:r.top+r.height/2})}return L}
function nvSet(e){if(NV.el&&NV.el!==e)NV.el.classList.remove('nvF');NV.el=e;if(!e)return;e.classList.add('nvF');e.scrollIntoView({block:'nearest',inline:'nearest'});const r=e.getBoundingClientRect();NV.x=r.left+r.width/2;NV.y=r.top+r.height/2;NV.tx=(e.textContent||'').trim().slice(0,30)}
function nvFix(top){const L=nvList(top);if(NV.el&&NV.el.isConnected&&top.contains(NV.el)&&L.some(q=>q.e===NV.el))return L;if(NV.el)NV.el.classList.remove('nvF');NV.el=null;if(!L.length)return L;
 const same=NV.top===top.id&&NV.tx&&L.filter(q=>(q.e.textContent||'').trim().slice(0,30)===NV.tx).sort((a,b)=>hyp(a.x-NV.x,a.y-NV.y)-hyp(b.x-NV.x,b.y-NV.y))[0];let q=same||L.find(z=>z.e.matches('#oPlay,#cPlay,#netGoB,#lgPlay'));
 if(!q){const V_=L.filter(z=>z.y>0&&z.y<innerHeight);q=V_.find(z=>z.e.matches('.mc'))||V_.find(z=>z.e.matches('.go,.play,#oPlay,#cPlay,.btn')&&!z.e.matches('.ghost'))||V_[0]||L[0]}NV.top=top.id;nvSet(q.e);return L}
function nvMove(d,L,top){const c=L.find(q=>q.e===NV.el);if(!c)return;if(c.e.matches('input[type=range]')&&d<2){const s=+c.e.step||(c.e.max-c.e.min)/20||1;c.e.value=+c.e.value+(d?-s:s);for(const n of['input','change'])c.e.dispatchEvent(new Event(n,{bubbles:true}));return}
 let b=null,bs=1e9;for(const q of L){if(q===c||c.e.contains(q.e)||q.e.contains(c.e))continue;const a=c.r,z=q.r,h=d<2,s=d===0||d===2?1:-1,pr=h?(s>0?z.left-a.right:a.left-z.right):(s>0?z.top-a.bottom:a.top-z.bottom),cd=(h?q.x-c.x:q.y-c.y)*s;if(cd<=2||pr<-Math.min(h?a.width:a.height,h?z.width:z.height)*.5)continue;const o1=h?Math.max(a.top,z.top):Math.max(a.left,z.left),o2=h?Math.min(a.bottom,z.bottom):Math.min(a.right,z.right),gap=Math.max(0,o1-o2),off=Math.abs(h?q.y-c.y:q.x-c.x),sc=Math.max(0,pr)+gap*(h?5:2)+off*(h?.6:.25);if(sc<bs){bs=sc;b=q}}
 if(b){nvSet(b.e);SFX.ui&&SFX.ui()}else if(d>1)nvScroll(top,d===2?160:-160)}
function nvScroll(top,v){let e=NV.el||top;while(e&&e!==document.body){if(e.scrollHeight>e.clientHeight+4&&/auto|scroll/.test(getComputedStyle(e).overflowY)){e.scrollTop+=v;return}e=e.parentElement}top.scrollTop+=v}
function nvTabs(top,s){const T=[...top.querySelectorAll('nav,.ctabs')].find(n=>n.offsetParent&&n.querySelectorAll('button').length>1);if(!T)return;const B=[...T.querySelectorAll('button')].filter(b=>b.offsetParent),i=B.findIndex(b=>b.classList.contains('sel'));const b=B[(Math.max(0,i)+s+B.length)%B.length];if(b){b.click();NV.el=null;NV.tx=(b.textContent||'').trim().slice(0,30);const t=nvTop();if(t){const q=nvList(t).find(z=>(z.e.textContent||'').trim().slice(0,30)===NV.tx);if(q)nvSet(q.e)}}}
function nvBack(top){if(top.id==='pauseOv'){$('pRes').click();return}if(top.id==='netOv'&&$('netX')){$('netX').click();return}if(top.id==='htOv')return;
 const R=/^\W*(indietro|chiudi|annulla|torna|menu|back|close|cancel|×|✕|✖|←|‹)/i,L=nvList(top),q=L.find(z=>/back|close|chiudi|Close$|cx$/i.test(z.e.id+' '+z.e.className)&&!/go /.test(z.e.className))||L.find(z=>R.test((z.e.textContent||'').trim())||R.test(z.e.getAttribute('aria-label')||''));if(q){q.e.click();return}dispatchEvent(new KeyboardEvent('keydown',{code:'Escape',key:'Escape',bubbles:true}))}
function nvTick(now){let gp=null;for(const x of navigator.getGamepads?navigator.getGamepads():[])if(x&&x.connected&&(!gp||x.buttons.some(b=>b.pressed)||hyp(x.axes[0]||0,x.axes[1]||0)>.5))gp=x;if(!gp){if(NV.on){NV.on=false;nvSet(null)}return}
 const p=i=>!!(gp.buttons[i]&&gp.buttons[i].pressed),e=i=>p(i)&&!NV.b[i],any=gp.buttons.some(b=>b.pressed);if(!any)NV.eat=false;const ax=gp.axes[0]||0,ay=gp.axes[1]||0,ry=gp.axes[3]||0,d=p(15)||ax>.55?0:p(14)||ax<-.55?1:p(13)||ay>.55?2:p(12)||ay<-.55?3:-1,fin=()=>{NV.b={};gp.buttons.forEach((b,i)=>NV.b[i]=b.pressed)};
 if(CAPT||!(any||d>=0||Math.abs(ry)>.3||NV.on)){fin();return}const top=nvTop();if(!top){if(NV.el)nvSet(null);NV.on=false;fin();return}
 if(any||d>=0||Math.abs(ry)>.3)NV.on=true;if(any)NV.eat=true;let L=null;
 if(d<0)NV.t=0;else if(now>NV.t){const had=NV.el&&NV.el.isConnected;L=nvFix(top);if(had)nvMove(d,L,top);NV.t=now+(NV.t?130:340)}
 if(Math.abs(ry)>.3)nvScroll(top,ry*16);
 if(e(0)){const had=NV.el&&NV.el.isConnected&&NV.el.classList.contains('nvF');L=nvFix(top);if(had&&NV.el){au();const q=NV.el;if(q.matches('select')){q.selectedIndex=(q.selectedIndex+1)%q.options.length;q.dispatchEvent(new Event('change',{bubbles:true}))}else if(q.matches('input:not([type=range]):not([type=checkbox]):not([type=radio]),textarea'))q.focus();else q.click()}}
 else if(e(1)){au();nvBack(top)}else if(e(4))nvTabs(top,-1);else if(e(5))nvTabs(top,1);
 if(!L&&(!NV.k||now-NV.k>160)){NV.k=now;nvFix(top)}fin()}
(function nvLoop(t){requestAnimationFrame(nvLoop);try{nvTick(t||0)}catch(err){console.warn('controller',err)}})();
addEventListener('pointermove',e=>{if(e.pointerType==='mouse'&&(Math.abs(e.movementX)+Math.abs(e.movementY))>3&&NV.on){NV.on=false;nvSet(null)}},{passive:true});
