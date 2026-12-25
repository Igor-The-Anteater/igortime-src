
/* ============================================================
   EXTRA 79B — MENU: le cinque carte sono scene 3D vere (modellate e illuminate in Blender), in movimento
   ============================================================ */
const M3={shoe:1,hat:1,cup:1,bell:1,gloves:1},m3still=matchMedia('(prefers-reduced-motion:reduce)').matches,m3src=(k,s)=>`mondo/menu/${k}${s||m3still?'_f':''}.webp`;
{const D0=drawIcon;drawIcon=function(cv,ic){if(M3[ic])return;return D0.apply(this,arguments)}}
function m3put(root){root.querySelectorAll('canvas[data-ic]').forEach(c=>{const k=c.dataset.ic;if(!M3[k])return;const card=c.closest('.mc'),im=new Image();im.alt='';im.className=card?'m3':'m3h';im.decoding='async';im.src=m3src(k,1);c.replaceWith(im);if(card){card.classList.add('m3c');if(!m3still){const mv=new Image();mv.onload=()=>{if(im.isConnected)im.src=mv.src};mv.src=m3src(k)}}})}
{const RH=renderHome;renderHome=function(){const r=RH.apply(this,arguments);m3put($('sHome'));return r}}
{const RO=renderOpt;renderOpt=function(){const r=RO.apply(this,arguments);m3put($('sOpt'));return r}}
document.head.insertAdjacentHTML('beforeend',`<style>
.mc.m3c{padding:0 8px 12px!important;justify-content:flex-end!important;isolation:isolate;min-height:196px;overflow:hidden}
.mc.m3c .m3{position:absolute;inset:-2px;width:calc(100% + 4px);height:calc(100% + 4px);object-fit:cover;object-position:50% 52%;z-index:-2;transform:skewX(5deg) translateY(-3%) scale(1.13);transition:transform .35s cubic-bezier(.2,.8,.3,1)}
.mc.m3c:hover .m3,.mc.m3c:focus-visible .m3{transform:skewX(5deg) translateY(-3%) scale(1.22)}
.mc.m3c::before{content:'';position:absolute;inset:50% 0 0;z-index:-1;background:linear-gradient(transparent,var(--m3,#0b1440) 66%);opacity:.93;pointer-events:none}
.mc.m3c.ex{--m3:#c2430b}.mc.m3c.car{--m3:#1c2ea0}.mc.m3c.cup{--m3:#a56a00}.mc.m3c.tr{--m3:#07776f}.mc.m3c.pk{--m3:#2c7d12}
.mc.m3c b{text-shadow:0 2px 0 #0006,0 3px 10px #000a}.mc.m3c small{color:#fff!important;text-shadow:0 1px 4px #000c}
.ohead .m3h{width:74px;height:62px;object-fit:cover;object-position:50% 42%;border-radius:14px;border:2px solid #ffffff55;flex:none}
@media(max-width:760px) and (orientation:portrait){.mc.m3c{min-height:150px}.mc.m3c .m3{object-position:50% 36%}}
@media(max-height:520px){.mc.m3c{min-height:0;height:min(39vh,150px);padding-bottom:7px!important}}
</style>`);
