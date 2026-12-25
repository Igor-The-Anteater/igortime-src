
/* ============================================================
   EXTRA 79A — PARTITA: figurine che non si ridisegnano mai, telecamera in alto, esultanze sotto la curva
   ============================================================ */
/* ogni figurina (personaggio + colore + palpebre) si dipinge una volta sola su una tela sua: quello che è a schermo non cambia mai a metà,
   quindi non può comparire per un attimo l'Igor che sta sotto ai disegni */
const SPR79=new Map();
{const PC=paintChar;paintChar=function(ch,k0,k1){if(!imgOK||!ch)return;if(ch.spr&&ch.key&&spriteFrozen())return;const wait=ANIMSRC[ch.av]&&!ANIMOK[ch.av];if(wait&&!ch.spr&&M&&M.pl)return;
 const q=v=>Math.round((v||0)*2)/2;k0=q(k0);k1=q(k1);const h=ch.head,key=[ch.av,ch.hue,h?h.k+h.col:'',wait?0:1,ch.strav?1:0,k0,k1].join('|');if(ch.key===key&&ch.spr)return;
 let c=SPR79.get(key);if(!c){const T=Object.assign({},ch,{spr:null,sx:null,spr2:null,sx2:null,key:'',stravDone:false});PC(T,k0,k1);if(!T.spr)return;c=T.spr;if(SPR79.size>260)SPR79.clear();SPR79.set(key,c)}
 ch.spr=c;ch.sx=c.getContext('2d');ch.key=key}}
/* palla in alto sullo schermo: il campo scende quanto basta, così le scritte non la coprono */
{const L3=layout3;layout3=function(dt){const px=M&&M.cam?M.cam.x:null,py=M&&M.cam?M.cam.y:null;const r=L3.apply(this,arguments);try{const C=M&&M.celeb;
 /* chi esulta resta al centro anche quando corre sotto le tribune */
 if(C&&C.p&&px!=null&&state==='3v3'&&!M.fin&&C.t>.7){const cl=(v,h,L,m)=>h*2>L+2*m?L/2:clamp(v,h-m,L-h+m),gx=cl(C.p.x,V.hx,FL,12),gy=cl(C.p.y,V.hy,FW,9),k=Math.min(1,(dt||0)*3.2);M.cam.x=px+(gx-px)*k;M.cam.y=py+(gy-py)*k}
 if(mode==='3v3'&&M&&M.ball&&M.cam&&!M.rpOn&&V.hy*2<(V.port?FL:FW)+4){const b=C&&C.p&&C.t>.7?{x:C.p.x,y:C.p.y,z:1}:M.ball,q=ballW(b.x,b.y,b.z),tall=H>W*1.05,safe=Math.min(H*.42,tall?205:158),f=ws(b.x,b.y),y=Math.max(q.y,f.y-V.k*7),want=clamp(safe-y,0,V.k*(isTouch?7:6));
  V.dn=V.dn==null?want:V.dn+(want-V.dn)*Math.min(1,(dt||0)*4);V.cy+=V.dn}else V.dn=0}catch(_){}return r}}
/* ---------- esultanza ---------- */
IGS.celeb.run=14.5;IGS.celeb.curva=1;
/* salti: ogni giocatore ha il suo ritmo; uno su tre è un megasalto, uno su tre un salto mortale. Dipende solo dall'orologio, così online si vede uguale */
function cJump(p){const C=M&&M.celeb;if(!C||p.team!==C.team||p.gk||p.off||C.mode==='dance')return null;const P=1.55+(p.i*7%5)*.21,t=tNow+p.i*1.37,n=Math.floor(t/P),u=(t-n*P),kind=((n*2654435761+p.i*97)>>>0)%3,D=kind?.78:.34;if(u>D)return null;const s=u/D;return{h:Math.sin(s*Math.PI)*(kind===0?.35:kind===1?1.7:1.35),r:kind===2?TAU*(s<.5?2*s*s:1-Math.pow(-2*s+2,2)/2):0}}
/* giro sotto le tribune: un rettangolo con gli angoli tondi, appena fuori dalle linee */
const cPath=(()=>{const o=1.15,R=7;return function(s){const x0=-o,y0=-o,x1=FL+o,y1=FW+o,a=x1-x0-2*R,b=y1-y0-2*R,q=Math.PI*R/2,L=2*a+2*b+4*q;s=((s%L)+L)%L;const seg=[[a,s=>[x0+R+s,y0]],[q,s=>[x1-R+R*Math.sin(s/R),y0+R-R*Math.cos(s/R)]],[b,s=>[x1,y0+R+s]],[q,s=>[x1-R+R*Math.cos(s/R),y1-R+R*Math.sin(s/R)]],[a,s=>[x1-R-s,y1]],[q,s=>[x0+R-R*Math.sin(s/R),y1-R+R*Math.cos(s/R)]],[b,s=>[x0,y1-R-s]],[q,s=>[x0+R-R*Math.cos(s/R),y0+R-R*Math.sin(s/R)]]];for(const[l,f]of seg){if(s<=l)return f(s);s-=l}return[x0+R,y0]}})();
const cLen=()=>{const o=1.15,R=7;return 2*(FL+2*o-2*R)+2*(FW+2*o-2*R)+Math.PI*2*R};
{const CU=celebUpd;celebUpd=function(dt){const C=M.celeb;if(!C)return CU.apply(this,arguments);
 const go=(q,tx,ty,sp)=>{const dx=tx-q.x,dy=ty-q.y,d=hyp(dx,dy);if(d>.25){const s=Math.min(sp,d/Math.max(dt,.001));q.vx=dx/d*s;q.vy=dy/d*s;q.x+=q.vx*dt;q.y+=q.vy*dt;q.fx=dx/d;q.fy=dy/d;q.state='run'}else{q.vx=q.vy=0}};
 /* chi ha preso il gol torna piano verso il centro, a testa bassa */
 if(C.t>.5)for(const q of M.pl){if(q.team===C.team||q.off||q.hurt||q.state==='down')continue;const sg=q.team?1:-1;if(q.gk){go(q,q.team?FL-1.5:1.5,FW/2,1.3);continue}const n=NP===11?11:NP;q.cw=q.cw&&q.cw.C===C?q.cw:{C,x:FL/2+sg*(3+(q.i*3.7%9)*(NP===11?1.5:.8)),y:clamp(FW/2+((q.i*2.3)%n/n-.5)*FW*.62,3,FW-3),v:2+(q.i%4)*.35};go(q,q.cw.x,q.cw.y,q.cw.v)}
 const mine=HUM(C.team)&&!window.BOT;if(!C.mode)C.mode=TRAIN?'corner':Math.random()<.16?'dance':'curva';if(C.mode!=='curva')return CU.apply(this,arguments);
 if(mine&&!C.free){CT=C.team;const j=inputDir();CT=0;if(hyp(j.x,j.y)>.3)C.free=true}if(C.free&&mine)return CU.apply(this,arguments);
 if(!C.ext){C.ext=1;M.pause=Math.max(M.pause,6.2)}C.t+=dt;const p=C.p,L=cLen();
 if(!C.cv){/* si va dritti alla tribuna più vicina, dalla parte della porta, e poi la si percorre tutta */const top=p.y<FW/2,gx=C.team?0:FL,R=7,o=1.15,a=FL+2*o-2*R,b=FW+2*o-2*R,q=Math.PI*R/2,X=gx?FL-13:13;C.cv={s:top?X+o-R:a+b+2*q+(FL+o-R-X),d:top===!!gx?-1:1,on:0}}
 const V0=C.cv,sp=IGS.celeb.run*(NP===11?1:.82);if(!V0.on){const a=cPath(V0.s);go(p,a[0],a[1],sp);if(hyp(a[0]-p.x,a[1]-p.y)<1.2)V0.on=1}else{V0.s+=V0.d*sp*dt;const a=cPath(V0.s);go(p,a[0],a[1],sp*1.25)}
 M.pl.filter(q=>q.team===C.team&&q!==p&&!q.gk&&!q.off&&!q.hurt).sort((a,b)=>hyp(a.x-p.x,a.y-p.y)-hyp(b.x-p.x,b.y-p.y)).forEach((q,k)=>{const lim=NP===11?5:9;if(k>=lim){go(q,p.x>FL/2?FL*.72:FL*.28,FW*(.2+.6*((q.i*.37)%1)),6);return}
  const a=cPath(V0.s-V0.d*(k+1)*3.1),w=k%2?1.4:0;go(q,a[0]+(a[0]<0?w:a[0]>FL?-w:0),a[1]+(a[1]<0?w:a[1]>FW?-w:0),sp*1.12)});
 if(Math.random()<dt*3)M.notes.push({x:p.x,y:p.y,t:0,s:'♪♫♬'[Math.floor(Math.random()*3)]})}}
/* le curve dietro alle porte: tre file di tifosi, si vedono quando la telecamera ci arriva */
{const DC=drawCrowd;drawCrowd=function(jumpy){const r=DC.apply(this,arguments);if(!imgOK||INDOOR)return r;try{const F=fanChars(),S=Math.max(V.k*1.35,7);for(const e of[0,1]){const xb=e?FL+7.6:-7.6,sg=e?1:-1,A=ws(xb,FW/2);const far=V.port?(A.y<-V.k*5||A.y>H+V.k*5):(A.x<-V.k*5||A.x>W+V.k*5);if(far)continue;
  poly([[xb-sg*.9,-9],[xb+sg*3.2,-9],[xb+sg*3.2,FW+9],[xb-sg*.9,FW+9]]);g.fillStyle='#232a4a';g.fill();
  for(let r=0;r<3;r++)for(let i=0;i<Math.ceil((FW+12)/1.5);i++){const y=-6+i*1.5+(r%2)*.75,q=ws(xb+sg*r*1.15,y);if(q.x<-20||q.x>W+20||q.y<-20||q.y>H+20)continue;const h=(i*29+r*13+e*5)%20,tm=h<2?2:(e?1:0)^(h%7===0?1:0),j=jumpy?Math.max(0,Math.sin(tNow*11+i*.7+r))*S*.35:Math.abs(Math.sin(tNow*1.3+i))*S*.04;drawHead(F[tm][(i+r*2)%F[tm].length],q.x,q.y-j,S,(i+r)%2?1:-1,0)}}}catch(_){}return r}}
