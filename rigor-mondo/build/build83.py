s=open('/home/claude/v83/v82.html').read();m="/* <<<V82 */";assert s.count(m)==1
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:110]);s=s.replace(a,b)
R("g.fillStyle=p2m?'#7fe3ef':'#ffd84a';g.strokeStyle=INK;g.lineWidth=2.5;const mk=","const sc=seg83(p2m);g.fillStyle=sc;g.strokeStyle=segInk(p2m);g.lineWidth=2.5;const mk=")
R("GL.addColorStop(0,p2m?'rgba(127,227,239,.85)':'rgba(255,226,90,.85)');GL.addColorStop(1,'rgba(255,226,90,0)');{const f0","GL.addColorStop(0,sc+'d9');GL.addColorStop(1,sc+'00');if(!(NWK.on&&p2m)){const f0")
R("if(M.p2||NWK.on){g.font='900 11px","if(M.p2&&!NWK.on){g.font='900 11px")
i=s.index("if(NWK.on){const nm=lab82(isK0);");j=s.index("else g.fillText(p2m?'2':'1',q.x,ay-16)",i);s=s[:i]+s[j+5:]
R("if(b.owner===p&&!(NWK.on&&(isK0||isK1))){","if((b.owner===p||NWK.on&&isK0)&&!(NWK.on&&isK1&&!isK0)){")
R("by=q.y+S*(b.owner===p?.95:.6)","by=q.y+S*(b.owner===p||NWK.on?.95:.6)")
i=s.index("const near82=()=>");j=s.index("{const S=softText;softText=function(s,y){if(NWK.on&&M&&M.fs",i);s=s[:i]+s[j:]
i=s.index("/* il tuo giocatore è fuori dallo schermo");j=s.index("g.fillStyle='#ffd84a';g.strokeStyle='#071632'",i);s=s[:j]+"g.fillStyle=seg83(0);g.strokeStyle='#071632'"+s[j+len("g.fillStyle='#ffd84a';g.strokeStyle='#071632'"):]
R("oAway:['Ospite','Away']","oAway:['Trasferta','Away']")
R("return NWK.nm||L2('Ospite','Guest')}","return NWK.nm||L2('Giocatore','Player')}")
R("(NWK.way==='relay'?L2(' (con ripetitore)'","(PT.used?L2(' (dal ponte)',' (bridge)'):NWK.way==='relay'?L2(' (con ripetitore)'")
R("else if(side===1&&PT.err)ptFail()};w.onerror","else if(side===1&&PT.err)ptFail();else if(side===0&&NWK.br&&NWK.host&&NWK.wait)setTimeout(()=>{if(NWK.host&&NWK.wait&&!PT.ws&&!ptUp())ptOpen(0)},1500)};w.onerror")
R("w=clamp(p+.02,IGS.net82.min,IGS.net82.max)","n=B.b.length,iv=n>5?(s.tn-B.b[Math.max(0,n-20)].tn)/Math.min(n-1,19):.017,w=clamp(p+Math.max(.02,iv*1.1),IGS.net82.min,IGS.net82.max)")
R("if(!CFG.prof||CFG.profV!==1){CFG.prof=","if(!CFG.prof||!(CFG.profV>=1)){CFG.prof=")
R("if(!localStorage.getItem('igs_keys82')){localStorage.setItem('igs_keys82','1');const s=CFG.prof.solo","{const s=CFG.prof.solo")
R("['ShiftLeft','ShiftRight','Space'].includes(h('kick'))","false")
R("const APPVER='82'","const APPVER='83'")
s=s.replace(m,m+"\n"+open('/home/claude/v83/segni83.js').read()+"/* <<<V83 */")
open('/home/claude/igortime-src/rigor-prova-t3x9/index.html','w').write(s);print(len(s))
