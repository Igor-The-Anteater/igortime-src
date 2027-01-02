/* ============================================================
   EXTRA 93G — DIFFICOLTÀ: normale un po' più morbida, e fra squadre forti e deboli il divario ha un tetto
   ============================================================ */
IGS.diff.cpuSpeed=[.83,.865,.89,1.02,1.08];IGS.diff.teamSteal=[1.4,1.32,1.28,.92,.8];IGS.diff.cpuErr=[.22,.17,.135,.07,.04];
/* quanto può essere più forte di te la squadra del computer, per livello (1,03 = 3%) */
IGS.gap93=[1,1.02,1.035,1.1,1.3];
function gap93(){if(!M||!M.pl||TRAIN||LAB.on||window.BOT||M.p2||NWK.on&&!NWK.co)return;const k=DV(IGS.gap93),A=t=>M.pl.filter(p=>p.team===t),B=t=>M.bench&&M.bench[t]||[];for(const a of['spd','sht','ctl','gks']){const av=L=>L.reduce((s,p)=>s+(p[a]||1),0)/Math.max(1,L.length),m=av(A(0)),o=av(A(1)),q=m*k/o;if(q<1)for(const p of A(1).concat(B(1)))if(p[a])p[a]*=q}}
{const S=start3;start3=function(){const r=S.apply(this,arguments);try{gap93()}catch(err){console.warn(err)}return r}}
/* filtrante nell'11: chi riceve scatta prima, chi difende ci mette un attimo a girarsi. Così può superare la difesa */
IGS.th93b={stun:.55,slow:.5,run:.12,t:1.8};
{const U=upd3;upd3=function(dt){const r=U.apply(this,arguments);try{const b=M&&M.ball,T=b&&b.th87,K=IGS.th93b;if(state==='3v3'&&NP===11&&!LAB.on&&!netG()&&T&&T.kt===b.kt&&!b.owner&&!M.paused&&T.q&&b.kickBy&&HUM(b.kickBy.team)){const t=tNow-b.kt;if(t<K.stun)for(const o of opps(T.q))if(!o.gk&&!o.off&&o.state==='run'){o.x-=o.vx*dt*K.slow;o.y-=o.vy*dt*K.slow}if(t<K.t&&T.q.state==='run'){T.q.x=clamp(T.q.x+T.q.vx*dt*K.run,1,FL-1);T.q.y=clamp(T.q.y+T.q.vy*dt*K.run,1,FW-1)}}}catch(_){}return r}}
