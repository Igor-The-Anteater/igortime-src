/* 1 Dec 2026: the drawn characters that are no longer made from Igor's picture.
   Carla (the blue whale, the barista of The Whale Tempered Harpsichord), Dingo Star (the drum teacher, a dingo with sunglasses)
   and Sofia Gubaidolfina (the pink dolphin who teaches the intervals with Amadigor).
   IgorChars.draw(ctx, key, W, H, {blink 0..1, fit, flip}) draws the picture contained in W×H, standing on the bottom edge.
   Carla and Sofia can blink: a lid of their own colour comes down over each eye. */
(function(){
const SRC={carla:'/chars/carla.webp',dingo:'/chars/dingo.webp',sofia:'/chars/sofia.webp'};
// eyes in the picture's own pixels: [x, y, rx, ry], and the colour of the lid
const EY={carla:{c:'#94b3c7',e:[[63.5,116.5,33,36],[129,126.5,34,37]]},sofia:{c:'#f2cbfa',e:[[485.5,76.5,18,21],[458.5,99.5,22,24]]}};
const IM={},OK={},CB={};
function load(k,cb){if(OK[k]){cb&&cb();return IM[k]}(CB[k]=CB[k]||[]).push(cb);if(IM[k])return IM[k];
 const im=new Image();IM[k]=im;im.decoding='async';im.onload=()=>{OK[k]=true;const L=CB[k]||[];CB[k]=[];L.forEach(f=>{try{f&&f()}catch(e){}})};im.src=SRC[k];return im}
function draw(c,k,W,H,o){o=o||{};const im=IM[k]||load(k);if(!OK[k])return false;
 const s=Math.min(W/im.width,H/im.height)*(o.fit||1),w=im.width*s,h=im.height*s;
 c.save();c.translate((W-w)/2,H-h);c.scale(s,s);if(o.flip){c.translate(im.width,0);c.scale(-1,1)}c.drawImage(im,0,0);
 const b=Math.max(0,Math.min(1,o.blink||0)),E=EY[k];
 if(b>.02&&E)for(const[x,y,rx,ry]of E.e){c.save();c.beginPath();c.ellipse(x,y,rx,ry,0,0,Math.PI*2);c.clip();
  const ly=y-ry+2*ry*b;c.fillStyle=E.c;c.fillRect(x-rx-2,y-ry-2,rx*2+4,ly-(y-ry-2));
  c.strokeStyle='#111';c.lineWidth=Math.max(4,rx*.18);c.lineCap='round';c.beginPath();c.moveTo(x-rx,ly);c.quadraticCurveTo(x,ly+ry*.25*(1-Math.abs(b-.5)),x+rx,ly);c.stroke();c.restore()}
 c.restore();return true}
// a natural blink: k(t) goes 0 → 1 → 0 in about a quarter of a second, every 2.5–6 s (sometimes twice)
function blinker(){const B={next:1+Math.random()*2,start:-9};return t=>{if(t>B.next){B.start=t;B.next=t+(Math.random()<.2?.45:2.4+Math.random()*3.8)}const u=t-B.start;return u<0||u>.26?0:u<.07?u/.07:u<.12?1:1-(u-.12)/.14}}
for(const k in SRC)load(k);
window.IgorChars={load,draw,blinker,ready:k=>!!OK[k],SRC};
})();
