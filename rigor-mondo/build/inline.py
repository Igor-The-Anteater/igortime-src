r("crest(CAR.teams[E.op.id],128)","crest(CAR.teams[E.op.id]||E.op.T,128)")
r("for(const e of CAR.pending){const w=cupWinner(","for(const e of CAR.pending.filter(e=>e.tie&&e.k==='cup')){const w=cupWinner(")
r("if(CAR.pending.length){for(const e of CAR.pending.filter(","if(CAR.pending.some(e=>e.k==='cup')){for(const e of CAR.pending.filter(")
r("if(k==='cup'){M.ht=true;","if(k==='cup'){M.finale=1;M.ht=true;")
r("`You finished ${pos}th in","`You finished ${pos}${['th','st','nd','rd'][pos]||'th'} in")
# mappa: il riquadro se ne va da solo; la squadra resta scelta e si conferma dalla barra
r("""else pick(i)}P.delete(e.pointerId)};v.onpointercancel""","""else if(e.pointerType==='mouse')pick(i);else{if(i>=0&&i===sel)reshow();else pick(i);hideIn()}}else if(e.pointerType!=='mouse'&&P.size===1&&sel>=0)hideIn(0);P.delete(e.pointerId)};v.onpointercancel""")
r("const i=hit(e,40);if(e.pointerType==='mouse'&&i>=0)","const i=hit(e,e.pointerType==='mouse'?40:Math.max(20,rad()*3));if(e.pointerType==='mouse'&&i>=0)")
r("if(mv<6&&P.size===1)return;","if(mv<6&&P.size===1)return;if(e.pointerType!=='mouse'&&pp.classList.contains('on'))hideIn(0);")
r(" const rad=()=>cl(Math.sqrt(z)*6.6,4.4,11);",""" const rad=()=>cl(Math.sqrt(z)*6.6,4.4,11);
 /* col dito: il riquadro resta 1,5 secondi, poi sparisce; sparisce subito trascinando o toccando dove non c'è una città */
 let ht=0;const bar=Q('.okb');function hideIn(ms){clearTimeout(ht);ht=setTimeout(()=>pp.classList.remove('on'),ms==null?1900:ms)}
 function reshow(){if(shown===sel){place();pp.classList.add('on')}}
 function setBar(i){const on=i>=0&&matchMedia('(hover:none)').matches&&!(opt.no&&opt.no(i));bar.classList.toggle('on',on);if(on){bar.querySelector('img').src=`mondo/c/${i}.svg`;bar.querySelector('b').textContent=WLD.t[i][0];bar.querySelector('span').textContent=L2('Scelgo questa','Choose this team')}}
 bar.onclick=e=>{e.stopPropagation();choose()};""")
r("function pick(i,pan){if(i===sel)return;sel=i;","function pick(i,pan){if(i===sel)return;sel=i;clearTimeout(ht);setBar(i);")
r("function close(){WM.on=false;tok++;","function close(){WM.on=false;tok++;clearTimeout(ht);setBar(-1);")
r("""<div class="p" role="status" aria-live="polite">""","""<button class="okb"><img alt=""><span></span><b></b></button><div class="p" role="status" aria-live="polite">""")
r("@media(hover:none){#wm .p button{display:block}#wm .p i{display:none}#wm .p{width:230px;padding:12px}#wm .p .cr{width:76px;height:86px}}","""#wm .okb{display:none;position:absolute;left:calc((100% - 200px)/2);transform:translateX(-50%);bottom:max(12px,env(safe-area-inset-bottom));width:auto;max-width:min(62vw,440px);padding:6px 18px;background:#ffc93c;color:#0c2b4a;align-items:center;justify-content:center;gap:9px;box-shadow:0 6px 18px #000a}#wm .okb.on{display:flex}#wm .okb img{width:28px;height:32px}#wm .okb b{font:800 17px var(--fh,Inter);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#wm .okb span{font:700 14px Inter,sans-serif;white-space:nowrap}
@media(orientation:portrait){#wm .okb{left:50%;bottom:calc(max(12px,env(safe-area-inset-bottom)) + 190px);max-width:92vw}}
@media(hover:none){#wm .p i,#wm .p button{display:none!important}#wm .p{width:178px;padding:10px}#wm .p .cr{width:60px;height:68px}#wm .p b{font-size:19px;margin-top:5px}#wm .p .nt{font-size:14px;margin-top:3px}#wm .p .st{font-size:13px;margin-top:3px}}""")
