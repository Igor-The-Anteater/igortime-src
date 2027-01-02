/* Yatzy con Igor · il tavolo verde in 3D. I dadi rotolano con una fisica vera (cannon-es): il numero però è già stato
   estratto dal motore, e qui si gira solo il disegno delle facce perché quello esca in alto. Così nessun rimbalzo può falsare le probabilità. */
import*as C from'./cannon-es.js?v=1';
import{pittura}from'./disegni.js?v=1';
const lin=c=>new window.THREE.Color(c).convertSRGBToLinear();const T=window.THREE,TAU=Math.PI*2,LD=.9,clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const ASSI={3:[1,0,0],4:[-1,0,0],1:[0,1,0],6:[0,-1,0],2:[0,0,1],5:[0,0,-1]};
const FACCE=[3,4,1,6,2,5];

/* ---- i dadi ---- */
function facciaTex(n){const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d');x.fillStyle='#c3142d';x.fillRect(0,0,256,256);
 const g=x.createRadialGradient(100,90,10,128,128,190);g.addColorStop(0,'#e0253f');g.addColorStop(1,'#a80d23');x.fillStyle=g;x.fillRect(0,0,256,256);
 const P={1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]}[n];
 for(const i of P){const a=66+i%3*62,b=66+(i/3|0)*62,r=n===1?30:23;const h=x.createRadialGradient(a-5,b-7,2,a,b,r);h.addColorStop(0,'#d9d2c4');h.addColorStop(.75,'#fffdf6');h.addColorStop(1,'#fff');x.beginPath();x.arc(a,b,r,0,TAU);x.fillStyle=h;x.fill();x.lineWidth=3;x.strokeStyle='rgba(70,0,10,.45)';x.stroke()}
 const t=new T.CanvasTexture(c);t.anisotropy=4;t.encoding=T.sRGBEncoding;return t}
function geoDado(){const S=10,g=new T.BoxGeometry(LD,LD,LD,S,S,S),p=g.attributes.position,n=g.attributes.normal,r=LD*.15,h=LD/2-r,v=new T.Vector3,c=new T.Vector3;
 for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i);c.set(clamp(v.x,-h,h),clamp(v.y,-h,h),clamp(v.z,-h,h));v.sub(c);if(v.lengthSq()<1e-9)v.fromBufferAttribute(n,i);v.normalize();n.setXYZ(i,v.x,v.y,v.z);p.setXYZ(i,c.x+v.x*r,c.y+v.y*r,c.z+v.z*r)}return g}

/* simulazione intera del lancio, calcolata prima: una posa ogni 1/60 di secondo */
function lancio(seme,quanti,dir,R){
 for(let prova=0;prova<14;prova++){const r=rng(seme+prova*7919),w=new C.World({gravity:new C.Vec3(0,-32,0)});w.allowSleep=true;w.solver.iterations=14;
  const mt=new C.Material('t'),md=new C.Material('d');w.addContactMaterial(new C.ContactMaterial(mt,md,{friction:.34,restitution:.36}));w.addContactMaterial(new C.ContactMaterial(md,md,{friction:.12,restitution:.4}));w.addContactMaterial(new C.ContactMaterial(mt,mt,{}));
  const pi=new C.Body({mass:0,material:mt,shape:new C.Plane()});pi.quaternion.setFromEuler(-Math.PI/2,0,0);w.addBody(pi);
  const L=8;for(let i=0;i<L;i++){const a=i/L*TAU,b=new C.Body({mass:0,material:mt,shape:new C.Plane()});b.position.set(Math.sin(a)*R,0,Math.cos(a)*R);b.quaternion.setFromEuler(0,a+Math.PI,0);w.addBody(b)}
  const B=[],colpi=[];let t=0;const tx=dir.z,tz=-dir.x,forza=8.5+r()*4,ang=(r()-.5)*.5;
  for(let i=0;i<quanti;i++){const b=new C.Body({mass:1,material:md,shape:new C.Box(new C.Vec3(LD/2,LD/2,LD/2)),sleepSpeedLimit:.25,sleepTimeLimit:.25,linearDamping:.06,angularDamping:.08});
   const u=(i%3-(Math.min(quanti,3)-1)/2)*1.12,q=1.5+(i/3|0)*1.15+r()*.15;b.position.set(dir.x*(R-1.1)+tx*u,q,dir.z*(R-1.1)+tz*u);
   b.quaternion.setFromEuler(r()*TAU,r()*TAU,r()*TAU);const ca=Math.cos(ang),sa=Math.sin(ang),dx=-dir.x*ca+dir.z*sa,dz=-dir.z*ca-dir.x*sa,f=forza*(.85+r()*.3);
   b.velocity.set(dx*f,1+r()*2.5,dz*f);b.angularVelocity.set((r()-.5)*34,(r()-.5)*22,(r()-.5)*34);b.addEventListener('collide',e=>{const v=Math.abs(e.contact.getImpactVelocityAlongNormal());if(v>1.1)colpi.push({t,v,d:e.body.mass>0})});w.addBody(b);B.push(b)}
  const F=[];let fermo=0,ok=false;for(let s=0;s<720;s++){w.step(1/120);t=s/120;if(s%2)F.push(B.map(b=>[b.position.x,b.position.y,b.position.z,b.quaternion.x,b.quaternion.y,b.quaternion.z,b.quaternion.w]));
   if(B.every(b=>b.velocity.lengthSquared()<.004&&b.angularVelocity.lengthSquared()<.01)){if(++fermo>14){ok=true;break}}else fermo=0}
  if(!ok)continue;const su=[];
  for(const b of B){let m=null;for(const a of Object.values(ASSI)){const v=b.quaternion.vmult(new C.Vec3(...a));if(!m||v.y>m.y)m={y:v.y,a}}if(m.y<.997||Math.abs(b.position.y-LD/2)>.04||Math.hypot(b.position.x,b.position.z)>R+.3)break;su.push(m.a)}
  if(su.length===quanti)return{F,su,colpi}}
 return null}

export class Tavolo{
 constructor(cv,h){this.h=h;this.cv=cv;this.sedie=[];this.io=0;this.anim=null;this.zoom=1;this.zoomA=1;this.t0=performance.now();
  const r=this.r=new T.WebGLRenderer({canvas:cv,antialias:true,alpha:false,powerPreference:'high-performance'});r.outputEncoding=T.sRGBEncoding;r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=1.15;r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;
  const s=this.s=new T.Scene;s.background=lin('#1d060d');s.fog=new T.Fog(lin('#1d060d'),22,48);this.cam=new T.PerspectiveCamera(34,1,1,80);
  /* riflessi: una stanza finta con qualche lampada */
  {const e=new T.Scene;e.background=new T.Color('#33121a');const l=(x,y,z,a,b,k)=>{const m=new T.Mesh(new T.PlaneGeometry(a,b),new T.MeshBasicMaterial({color:new T.Color(k,k*.93,k*.8),side:2}));m.position.set(x,y,z);m.lookAt(0,0,0);e.add(m)};l(0,9,0,7,7,7);l(9,5,3,2,5,3);l(-9,5,-3,2,5,3);l(0,4,10,7,1.5,2);const p=new T.PMREMGenerator(r);this.env=p.fromScene(e,.03).texture;p.dispose()}
  s.add(new T.HemisphereLight('#ffe9cf','#3a1420',.55));const k=this.luce=new T.SpotLight('#fff1d6',1.5,0,.62,.55,1);k.position.set(3.2,17,4.5);k.castShadow=true;k.shadow.mapSize.set(1024,1024);k.shadow.bias=-.0006;k.shadow.radius=5;k.shadow.camera.near=6;k.shadow.camera.far=30;s.add(k,k.target);
  const fl=new T.Mesh(new T.CircleGeometry(30,48),new T.MeshStandardMaterial({map:this.moquette(),roughness:1}));fl.rotation.x=-Math.PI/2;fl.position.y=-3;s.add(fl);
  const g=geoDado(),mt=FACCE.map(n=>new T.MeshStandardMaterial({map:facciaTex(n),roughness:.16,metalness:0,envMap:this.env,envMapIntensity:.75}));
  this.D=[0,1,2,3,4,5].map(i=>{const m=new T.Mesh(g,mt);m.castShadow=true;m.visible=false;m.userData.i=i;s.add(m);return{m,terra:null,v:1,tw:null,tenuto:false}});
  const an=new T.Mesh(new T.RingGeometry(.62,.72,4,1),new T.MeshBasicMaterial({color:'#ffd35c',transparent:true,opacity:.9}));this.anelli=this.D.map(()=>{const a=an.clone();a.rotation.set(-Math.PI/2,0,Math.PI/4);a.position.y=.015;a.visible=false;s.add(a);return a});
  this.P=[];this.igor=this.sprite(1);this.igor.f=pittura.croupier();this.igor.a=Math.PI;this.igor.meta=Math.PI-.55;
  this.ombra=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),q=x.createRadialGradient(32,32,2,32,32,31);q.addColorStop(0,'rgba(0,0,0,.55)');q.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=q;x.fillRect(0,0,64,64);return new T.CanvasTexture(c)})();
  this.faro=new T.PointLight('#ffcf70',0,7,1.6);s.add(this.faro);
  cv.addEventListener('pointerdown',e=>this.tocca(e));this.ridim=this.ridim.bind(this);new ResizeObserver(this.ridim).observe(cv.parentElement);this.fai(1);this.ridim();
  const giro=()=>{requestAnimationFrame(giro);if(cv.offsetParent!==null&&document.visibilityState==='visible')this.passo()};giro()}
 moquette(){const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d');x.fillStyle='#4a0f1e';x.fillRect(0,0,256,256);x.strokeStyle='#7c2a2c';x.lineWidth=5;for(const[a,b]of[[0,0],[256,0],[0,256],[256,256],[128,128]]){for(const q of[28,50]){x.beginPath();x.moveTo(a,b-q);x.quadraticCurveTo(a+q*.3,b-q*.3,a+q,b);x.quadraticCurveTo(a+q*.3,b+q*.3,a,b+q);x.quadraticCurveTo(a-q*.3,b+q*.3,a-q,b);x.quadraticCurveTo(a-q*.3,b-q*.3,a,b-q);x.stroke()}x.fillStyle='#b47a3a';x.beginPath();x.arc(a,b,7,0,TAU);x.fill()}
  const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(16,16);t.encoding=T.sRGBEncoding;return t}
 sprite(k){const m=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({transparent:true,alphaTest:.02,depthWrite:false,toneMapped:false,fog:false}));m.renderOrder=3;this.s.add(m);return{m,k}}
 /* il tavolo: quadrato fino a 4 persone, rotondo da 5 in su */
 fai(n){const tondo=n>4;if(this.tondo===tondo)return;this.tondo=tondo;if(this.tav){this.s.remove(this.tav);this.tav.traverse(o=>{o.geometry&&o.geometry.dispose()})}
  const g=this.tav=new T.Group,R=tondo?5.6:5.1,forma=(r,rr)=>{const s=new T.Shape;if(tondo){return new T.Shape(Array.from({length:96},(_,i)=>new T.Vector2(Math.cos(i/96*TAU)*r,Math.sin(i/96*TAU)*r)))}s.moveTo(-r+rr,-r);s.lineTo(r-rr,-r);s.absarc(r-rr,-r+rr,rr,-Math.PI/2,0);s.lineTo(r,r-rr);s.absarc(r-rr,r-rr,rr,0,Math.PI/2);s.lineTo(-r+rr,r);s.absarc(-r+rr,r-rr,rr,Math.PI/2,Math.PI);s.lineTo(-r,-r+rr);s.absarc(-r+rr,-r+rr,rr,Math.PI,Math.PI*1.5);return s};
  const c=document.createElement('canvas');c.width=c.height=1024;const x=c.getContext('2d'),gr=x.createRadialGradient(512,512,60,512,512,720);gr.addColorStop(0,'#14905c');gr.addColorStop(1,'#07553a');x.fillStyle=gr;x.fillRect(0,0,1024,1024);
  const d=x.getImageData(0,0,1024,1024),a=d.data;for(let i=0;i<a.length;i+=4){const q=(Math.random()-.5)*17;a[i]+=q;a[i+1]+=q;a[i+2]+=q}x.putImageData(d,0,0);
  x.strokeStyle='#e9c46acc';x.lineWidth=5;const cerchio=(q,w)=>{x.lineWidth=w;x.beginPath();x.arc(512,512,q,0,TAU);x.stroke()};cerchio(330,6);cerchio(316,2);
  x.fillStyle='#e9c46acc';x.textAlign='center';x.textBaseline='middle';x.font='74px Limelight, Georgia, serif';const arco=(s,r,c0,inv)=>{const W=[...s].map(q=>x.measureText(q).width+5),tot=W.reduce((p,q)=>p+q,0)/r;let an=c0-(inv?-1:1)*tot/2;[...s].forEach((q,i)=>{const k=W[i]/r;an+=(inv?-1:1)*k/2;x.save();x.translate(512+Math.cos(an)*r,512+Math.sin(an)*r);x.rotate(an+(inv?-1:1)*Math.PI/2);x.fillText(q,0,0);x.restore();an+=(inv?-1:1)*k/2})};
  arco('IGOR TIME',262,-Math.PI/2);arco('YATZY',262,Math.PI/2,true);for(const q of[0,Math.PI]){x.save();x.translate(512+Math.cos(q)*262,512+Math.sin(q)*262);x.rotate(Math.PI/4);x.fillRect(-15,-15,30,30);x.restore()}
  const tx=new T.CanvasTexture(c);tx.encoding=T.sRGBEncoding;tx.anisotropy=8;const fg=new T.ShapeGeometry(forma(R,1.5),48),p=fg.attributes.position,uv=fg.attributes.uv;for(let i=0;i<p.count;i++)uv.setXY(i,p.getX(i)/(2*R)+.5,p.getY(i)/(2*R)+.5);
  const fe=new T.Mesh(fg,new T.MeshStandardMaterial({map:tx,roughness:.95}));fe.rotation.x=-Math.PI/2;fe.receiveShadow=true;g.add(fe);
  const bordo=(r1,r0,h,y,col,ro)=>{const s=forma(r1,1.5+(r1-R));s.holes.push(new T.Path(forma(r0,1.5+(r0-R)).getPoints(20)));const e=new T.ExtrudeGeometry(s,{depth:h,bevelEnabled:true,bevelSize:.08,bevelThickness:.08,bevelSegments:4,curveSegments:40}),m=new T.Mesh(e,new T.MeshStandardMaterial({color:lin(col),roughness:ro,envMap:this.env,envMapIntensity:.35}));m.rotation.x=-Math.PI/2;m.position.y=y;m.castShadow=m.receiveShadow=true;g.add(m)};
  bordo(R+.62,R+.06,.22,-.02,'#5a2413',.35);bordo(R+.12,R+.02,.3,-.02,'#d9a441',.3);
  const sotto=new T.Mesh(new T.CylinderGeometry(R*.9,R*.7,2.6,40),new T.MeshStandardMaterial({color:lin('#2c0d12'),roughness:.8}));sotto.position.y=-1.6;g.add(sotto);
  this.R=R;this.arena=tondo?3.5:3.35;this.vass=tondo?4.45:4.3;this.s.add(g);this.ridim()}
 /* chi siede dove: io sempre in basso, gli altri in senso orario visto dall'alto */
 siedi(L,io){const ch=JSON.stringify([L.map(p=>[p.id,p.a]),io]);if(ch===this.chi)return;this.chi=ch;this.fai(L.length);for(const s of this.P){this.s.remove(s.m);s.m.geometry.dispose();s.m.material.dispose()}
  const n=L.length;this.P=L.map((p,i)=>{const j=((i-io)%n+n)%n,quarti=n===2?[0,2]:n===3?[0,1,3]:[0,1,2,3],a=n<=4?quarti[j]*Math.PI/2:j/n*TAU,s=this.sprite(1);s.id=p.id;s.a=a;s.j=j;s.f=pittura.persona(p.a);s.fase=i*1.7;return s});this.ridim()}
 dir(a){return{x:-Math.sin(a),z:Math.cos(a)}}
 posto(id){return this.P.find(p=>p.id===id)||{a:0,j:0}}
 ridim(){const e=this.cv.parentElement;if(!e||!this.R)return;const w=e.clientWidth,h=e.clientHeight;if(!w||!h)return;this.r.setPixelRatio(Math.min(devicePixelRatio||1,w*h>700000?1.5:2));this.r.setSize(w,h,false);this.w=w;this.hh=h;this.cam.aspect=w/h;
  const R=this.R+.7,su=1-2*50/h,pt=[[0,4.1,-R-1],[0,0,R+.45]];const lati=this.P.length>2||!this.P.length;for(const s of this.P)if(s.j){const d=this.dir(s.a),q=R+.9;pt.push([d.x*q+Math.sign(d.x)*(w<560?.75:1.15),2.5,d.z*q])}pt.push([-R-(lati?0:.1),0,1],[R,0,1]);
  this.stretto=w<560;let a=8,b=70;const v=new T.Vector3;this.cam.far=90;for(let k=0;k<22;k++){const d=(a+b)/2;this.punta(d);this.cam.updateMatrixWorld();this.cam.updateProjectionMatrix();const ok=pt.every(p=>{v.set(...p).project(this.cam);return Math.abs(v.x)<.985&&v.y<su&&v.y>-.95});ok?b=d:a=d}this.dist=b;this.s.fog.near=b*1.05;this.s.fog.far=b*2.3}
 punta(d){const el=this.stretto?1.03:.94;this.cam.position.set(0,Math.sin(el)*d,Math.cos(el)*d+.1);this.cam.lookAt(0,.45,.1)}
 tocca(e){const r=this.cv.getBoundingClientRect(),v=new T.Vector2((e.clientX-r.left)/r.width*2-1,1-(e.clientY-r.top)/r.height*2),c=new T.Raycaster;c.setFromCamera(v,this.cam);const o=c.intersectObjects(this.D.map(d=>d.m).filter(m=>m.visible))[0];if(o)this.h.dado(o.object.userData.i)}

 /* orientamento con la faccia v in alto e girato di yaw */
 qv(v,asse){return new T.Quaternion().setFromUnitVectors(new T.Vector3(...ASSI[v]),new T.Vector3(...(asse||[0,1,0])))}
 vassoio(i,a){const d=this.dir(a),u=(i-2.5)*1.04;return{p:new T.Vector3(d.x*this.vass+d.z*u,LD/2,d.z*this.vass-d.x*u),q:new T.Quaternion().setFromAxisAngle(new T.Vector3(0,1,0),-a)}}
 posaT(D,i,a){const t=this.vassoio(i,a);return{p:t.p,q:t.q.multiply(this.qv(D.v))}}
 verso(D,p,q,ms,poi){D.tw={p0:D.m.position.clone(),q0:D.m.quaternion.clone(),p,q,t:performance.now(),ms,poi}}
 /* lancia i dadi con m[i]=1. subito=true: mette solo il risultato (chi rientra a partita in corso) */
 tira(rl,tenuti,subito){const a=this.posto(rl.p).a;this.seme=rl.z;this.chiTira=a;const K=rl.uno?[0]:rl.m.map((x,i)=>x?i:-1).filter(i=>i>=0),d=this.dir(a),L=lancio(rl.z,K.length,d,this.arena);
  this.D.forEach((D,i)=>{const c=K.includes(i);if(rl.uno&&i){D.m.visible=false;return}D.v=rl.d[i]||1;D.m.visible=true;if(!c){D.tenuto=true;const q=this.posaT(D,i,a);if(subito){D.m.position.copy(q.p);D.m.quaternion.copy(q.q)}else this.verso(D,q.p,q.q,250)}else D.tenuto=false});
  return new Promise(ok=>{
   const fine=()=>{this.zoom=1;K.forEach((i,j)=>{const D=this.D[i];D.terra={p:D.m.position.clone(),q:D.m.quaternion.clone()}});this.anim=null;ok()};
   if(!L){K.forEach((i,j)=>{const D=this.D[i];D.m.position.set((j%3-1)*1.4,LD/2,(j/3|0)*1.4-.7);D.m.quaternion.copy(this.qv(D.v))});fine();return}
   const q=new T.Quaternion,R=K.map((i,j)=>this.qv(this.D[i].v,L.su[j])),posa=(f,j)=>{const x=L.F[f][j],D=this.D[K[j]];D.m.position.set(x[0],x[1],x[2]);D.m.quaternion.set(x[3],x[4],x[5],x[6]).multiply(R[j])};
   if(subito){K.forEach((_,j)=>posa(L.F.length-1,j));fine();return}
   const t0=performance.now()+(this.D[K[0]].m.visible?330:0);K.forEach((i,j)=>{const D=this.D[i],x=L.F[0][j];this.verso(D,new T.Vector3(x[0],x[1],x[2]),new T.Quaternion(x[3],x[4],x[5],x[6]).multiply(R[j]),320)});
   this.zoom=.86;let ic=0;this.anim=now=>{const t=(now-t0)/1000;if(t<0)return;const f=t*60,i=Math.floor(f);while(ic<L.colpi.length&&L.colpi[ic].t<=t){this.h.colpo(L.colpi[ic].v,L.colpi[ic].d);ic++}
    K.forEach((k,j)=>{this.D[k].tw=null;if(i>=L.F.length-1){posa(L.F.length-1,j);return}posa(i+1,j);const D=this.D[k],p=D.m.position.clone(),b=D.m.quaternion.clone(),u=f-i;posa(i,j);D.m.position.lerp(p,u);D.m.quaternion.slerp(b,u)});
    if(i>=L.F.length-1)fine()}})}
 tieni(h){if(this.anim)return;const a=this.chiTira||0;this.D.forEach((D,i)=>{if(!D.m.visible)return;const s=!!h[i];if(s===D.tenuto)return;D.tenuto=s;if(s){const t=this.posaT(D,i,a);this.verso(D,t.p,t.q,280)}else{
   let m=D.terra;if(!m||this.D.some((E,j)=>j!==i&&!E.tenuto&&E.m.visible&&E.m.position.distanceTo(m.p)<LD))m={p:new T.Vector3((i-2.5)*1.1,LD/2,0),q:this.qv(D.v)};D.terra=m;this.verso(D,m.p,m.q,280)}})}
 via(){if(this.anim)return;for(const D of this.D){D.m.visible=false;D.tenuto=false;D.tw=null}}
 vai(id){this.segui=id;const s=this.P.find(p=>p.id===id);this.prox=0;this.igor.meta=s?s.j===0?Math.PI-.5:s.a+(s.a<Math.PI?.66:-.66):Math.PI-.55}
 /* un disegno in piedi, sempre rivolto verso chi guarda */
 piedi(s,x,y,z,H,k,tilt){const t=s.f.tex(k);if(s.m.material.map!==t){s.m.material.map=t;s.m.material.needsUpdate=true}s.m.scale.set(H*s.f.r,H,1);s.m.position.set(x,y+H/2*.93,z);s.m.quaternion.copy(this.cam.quaternion);s.m.rotateX(-.38);s.m.rotateZ(tilt||0)}
 passo(){const now=performance.now(),t=(now-this.t0)/1000,dt=Math.min(.05,t-(this.pt||t));this.pt=t;this.zoomA+=(this.zoom-this.zoomA)*Math.min(1,dt*3.2);this.punta(this.dist*this.zoomA);this.cam.updateMatrixWorld();
  if(this.anim)this.anim(now);
  this.D.forEach((D,i)=>{const w=D.tw;if(w){const u=clamp((now-w.t)/w.ms,0,1),e=u*u*(3-2*u);D.m.position.lerpVectors(w.p0,w.p,e);D.m.position.y+=Math.sin(u*Math.PI)*.7;T.Quaternion.slerp(w.q0,w.q,D.m.quaternion,e);if(u===1)D.tw=null}const A=this.anelli[i];A.visible=D.m.visible&&D.tenuto&&!D.tw;if(A.visible){A.position.x=D.m.position.x;A.position.z=D.m.position.z;A.rotation.z=Math.PI/4-(this.chiTira||0)}});
  /* le persone sedute intorno */
  const chi=this.segui;for(const s of this.P){const q=this.R+(s.j===0?1.15:1.35),d=this.dir(s.a),att=s.id===chi,y=att?Math.abs(Math.sin(t*4))*.16:Math.sin(t*1.6+s.fase)*.04;s.m.visible=s.j!==0;if(s.j)this.piedi(s,d.x*q,-.55+y,d.z*q,this.stretto?3.7:3,Math.sin(t*1.3+s.fase*3)>.985,Math.sin(t*1.2+s.fase)*.03)}
  const fa=this.P.find(p=>p.id===chi);if(fa){const d=this.dir(fa.a);this.faro.position.set(d.x*(this.R-.6),2.2,d.z*(this.R-.6));this.faro.intensity=1.1+Math.sin(t*3)*.25}else this.faro.intensity=0;
  /* Igor gira intorno al tavolo: va da chi è di turno e ogni tanto fa due passi */
  const I=this.igor;if(!this.prox||t>this.prox){if(this.prox)I.meta=Math.PI+(Math.random()-.5)*3.3;this.prox=t+6+Math.random()*7}
  const lim=this.w>this.hh*1.25?2.1:1.75,meta=clamp(I.meta,Math.PI-lim,Math.PI+lim),dv=clamp(meta-I.a,-1,1),pas=Math.sign(dv)*Math.min(Math.abs(dv),dt*.75);I.a+=pas;const mv=Math.abs(pas)>dt*.1;I.cam=(I.cam||0)+(mv?dt*9:0);const d=this.dir(I.a),q=this.R+2.05;
  this.piedi(I,d.x*q,-.9+(mv?Math.abs(Math.sin(I.cam))*.17:Math.sin(t*2)*.03),d.z*q,4.9,t%4.1<.13||t%9.7<.12,mv?Math.sin(I.cam)*.06:Math.sin(t*1.1)*.015);
  this.r.render(this.s,this.cam);this.etich()}
 etich(){const v=new T.Vector3,o=(x,y,z)=>{v.set(x,y,z).project(this.cam);return[(v.x+1)/2*this.w,(1-v.y)/2*this.hh]},L={};for(const s of this.P){const d=this.dir(s.a),q=this.R+(s.j?1.2:.3);L[s.id]=o(d.x*q,s.j?-1:0,d.z*q)}const d=this.dir(this.igor.a),q=this.R+2.05;this.h.etich(L,o(d.x*q,3.9,d.z*q))}
}
