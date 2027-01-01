/* ============================================================
   EXTRA 92A — PARTITA: una palla fuori si conta una volta sola
   ============================================================ */
/* mentre si aspetta di battere, la palla è ancora oltre la linea: non va contata di nuovo (era il rinvio da battere due volte nel 3 contro 3 all'aperto) */
{const B=ballOutDelayed;ballOutDelayed=function(){if(M.rsWait)return;return B.apply(this,arguments)}}
{const R=restart;restart=function(kind,team){const r=R.apply(this,arguments);if(!M.rsWait){M.outT=null;if(M.gk92&&M.sp){M.sp.gk92=1}M.gk92=0}else if(kind==='gkick')M.gk92=1;return r}}
/* rinvio dal fondo nel 3 contro 3: mai all'indietro, verso la propria porta */
{const S=spRotate;spRotate=function(p,dt){const r=S.apply(this,arguments),s=M.sp;if(s&&s.p===p&&s.gk92){const a0=p.team?Math.PI:0,a=a0+clamp(wrapA(Math.atan2(p.fy,p.fx)-a0),-1.3,1.3);p.fx=Math.cos(a);p.fy=Math.sin(a)}return r}}
