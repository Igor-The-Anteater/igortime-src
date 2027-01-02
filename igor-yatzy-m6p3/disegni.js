/* Yatzy con Igor · disegni: Igor in frac e i personaggi che giocano.
   Le teste arrivano dai disegni del sito (/igor.webp con gli accessori di /house/kit.js, e /chars.js). */
const H=window.IgorHouse,Ch=window.IgorChars,T=window.THREE,INK='#141414';
const tela=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
/* la testa di Igor nelle sue coordinate (663×730, più lo spazio per i cappelli in alto) */
function testa(o,k,w=663){const h=Math.round(w*730*1.24/663),c=tela(w,h);H.paintAvatar(c.getContext('2d'),o,k,k,w,h);return c}

/* Igor croupier: 900×1330 */
export function croupier(c,k){c.clearRect(0,0,900,1330);c.save();c.lineJoin=c.lineCap='round';c.strokeStyle=INK;c.lineWidth=8;
 const f=(col,p)=>{c.fillStyle=col;c.fill(new Path2D(p));c.stroke(new Path2D(p))},l=(p,w,col)=>{c.save();c.lineWidth=w||5;c.strokeStyle=col||INK;c.stroke(new Path2D(p));c.restore()};
 const nero='#22222c',luce='#3b3b4a',verde='#a8d621';
 /* rastrello del croupier */
 c.save();c.translate(172,905);c.rotate(-.07);f('#c98b3f','M-9,-560 L9,-560 L9,400 L-9,400 Z');f('#7a3f1c','M-88,-600 Q0,-632 88,-600 L88,-560 Q0,-580 -88,-560 Z');c.restore();
 /* code del frac */
 f('#191920','M300,850 C250,980 235,1080 262,1170 L338,1120 L372,900 Z');f('#191920','M540,850 C590,980 605,1080 578,1170 L502,1120 L468,900 Z');
 /* gambe e scarpe */
 f(nero,'M318,900 L410,900 L402,1235 L326,1235 Z');f(nero,'M430,900 L522,900 L514,1235 L438,1235 Z');l('M334,930 L340,1225',5,luce);l('M506,930 L500,1225',5,luce);
 f('#0e0e12','M404,1228 L404,1290 L262,1290 C258,1248 300,1246 326,1228 Z');f('#0e0e12','M436,1228 L436,1290 L578,1290 C582,1248 540,1246 514,1228 Z');l('M285,1268 Q300,1256 320,1254',7,'#fff8');l('M520,1254 Q540,1256 555,1268',7,'#fff8');
 /* collo */
 f(verde,'M355,430 L485,430 L478,590 L362,590 Z');
 /* camicia, panciotto */
 f('#fffdf6','M330,540 L510,540 L520,940 L320,940 Z');f('#f4efe2','M322,800 L420,880 L518,800 L522,940 L420,985 L318,940 Z');for(const y of[660,715,770]){c.fillStyle='#d9a441';c.beginPath();c.arc(420,y,8,0,7);c.fill();c.lineWidth=3;c.stroke();c.lineWidth=8}
 /* giacca */
 f(nero,'M350,535 C270,552 232,590 226,660 L246,900 C262,930 300,945 330,930 L392,800 L332,560 Z');f(nero,'M490,535 C570,552 608,590 614,660 L594,900 C578,930 540,945 510,930 L448,800 L508,560 Z');
 f('#4b4b5e','M345,548 L300,640 L338,668 L322,692 L392,800 L340,620 Z');f('#4b4b5e','M495,548 L540,640 L502,668 L518,692 L448,800 L500,620 Z');
 /* fiore all'occhiello */
 c.fillStyle='#e0263f';for(let i=0;i<6;i++){c.beginPath();c.arc(560+Math.cos(i*1.047)*13,668+Math.sin(i*1.047)*13,12,0,7);c.fill()}c.fillStyle='#ffd35c';c.beginPath();c.arc(560,668,8,0,7);c.fill();
 /* papillon */
 f('#c3142d','M420,578 L340,540 C330,572 330,596 340,626 Z');f('#c3142d','M420,578 L500,540 C510,572 510,596 500,626 Z');f('#e0263f','M400,560 L440,560 L440,600 L400,600 Z');
 /* braccia e guanti */
 f(nero,'M250,590 C190,640 130,730 112,838 L172,866 C200,790 240,740 268,720 Z');f('#fff','M108,832 L178,864 L168,888 L100,858 Z');f('#fffdf6','M96,866 C76,892 84,934 116,946 C150,956 180,930 176,896 L164,880 Z');l('M100,905 L140,915');l('M104,884 L146,893');
 f(nero,'M590,590 C650,640 700,700 728,786 L668,820 C640,770 600,740 572,722 Z');f('#fff','M732,780 L664,818 L676,842 L744,804 Z');f('#fffdf6','M680,838 C664,866 674,900 708,908 L786,900 C806,896 804,876 784,874 L812,862 C828,852 816,836 800,838 L806,822 C806,806 788,806 776,818 L746,806 Z');
 /* un dado che salta sul guanto */
 c.save();c.translate(800,742);c.rotate(.3);c.fillStyle='#c3142d';c.beginPath();H.rr(c,-44,-44,88,88,16);c.fill();c.stroke();c.fillStyle='#fff';for(const[x,y]of[[-20,-20],[20,-20],[0,0],[-20,20],[20,20]]){c.beginPath();c.arc(x,y,8.5,0,7);c.fill()}c.restore();
 /* testa: senza la lingua, che coprirebbe il papillon */
 const t=testa({avatar:'igor',head:''},k),x=t.getContext('2d');x.globalCompositeOperation='destination-out';x.beginPath();const y0=730*.24;x.moveTo(0,y0+520);x.lineTo(534,y0+520);x.lineTo(540,y0+668);x.lineTo(573,y0+686);x.lineTo(573,y0+740);x.lineTo(0,y0+740);x.closePath();x.fill();
 c.drawImage(t,92,-62,663*.98,663*.98*t.height/t.width);
 c.restore()}

const txt=c=>{const t=new T.CanvasTexture(c);t.encoding=T.LinearEncoding;t.minFilter=T.LinearFilter;t.generateMipmaps=false;return t};
const chi=new Map;
/* avatar: {k:'igor'|'she'|'queer'|'carla'|'dingo'|'sofia', …accessori} */
export function avatar(cv,a,k){const c=cv.getContext('2d');if(['carla','dingo','sofia'].includes(a.k)){c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,cv.width,cv.height);Ch.draw(c,a.k,cv.width,cv.height,{blink:k?1:0,fit:.94})}else H.paintAvatar(c,Object.assign({},a,{avatar:a.k}),k,k,cv.width,cv.height)}
export const pittura={
 croupier(){const C=[0,1].map(k=>{const c=tela(900,1330);croupier(c.getContext('2d'),k);const s=tela(450,665);s.getContext('2d').drawImage(c,0,0,450,665);return txt(s)});return{r:900/1330,tex:k=>C[k?1:0]}},
 persona(a){const ch=JSON.stringify(a);if(!chi.has(ch)){const C=[0,1].map(k=>{const c=tela(300,400);avatar(c,a,k);return txt(c)});chi.set(ch,{r:.75,tex:k=>C[k?1:0]})}return chi.get(ch)}};
export const pronti=()=>Promise.all([new Promise(ok=>{H.loadIgor&&H.loadIgor();const f=()=>H.igorReady()?ok():setTimeout(f,40);f();setTimeout(ok,8000)}),...['carla','dingo','sofia'].map(k=>new Promise(ok=>{Ch.load(k,ok);if(Ch.ready(k))ok();setTimeout(ok,8000)}))]);
