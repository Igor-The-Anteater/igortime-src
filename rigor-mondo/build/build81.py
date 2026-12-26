import re
s=open('v80.html').read();m="/* <<<V80 */";assert s.count(m)==1
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)
# 1 cambio giocatore: chi scelgo io resta scelto
R("else if(!(M.fire&&!M.fire.used)&&mine.length){const LP=landing(),n=nearestTo(mine,LP.x,LP.y)","else if(!(M.fire&&!M.fire.used)&&mine.length&&!swHold(tm)){const LP=landing(),n=nearestTo(mine,LP.x,LP.y)")
R("busy=s=>{const f=s?CO.f:M.F[0];return!!(f&&!f.used)}","busy=s=>{const f=s?CO.f:M.F[0];return!!(f&&!f.used)||swHold(s)}")
# 2 punizioni di allenamento anche da lontano
R("else{x=FL-rnd(18,26)*(big_?1:.75);y=FW/2+rnd(-1,1)*(big_?13:7);","else{x=FL-(D.n%3===1?rnd(18,24):D.n%3===2?rnd(25,31):rnd(31,40))*(big_?1:.75);y=FW/2+rnd(-1,1)*(big_?17:8);")
# 3 ventaglio del tiro
R("const w=clamp(gauss(),-1.7,1.7)/1.7*fanA(c,pw),a=Math.atan2(dir.y,dir.x)+w","const w=!vol&&!LAB.on&&!isLong(c,pw)?aim81(c,pw):clamp(gauss(),-1.7,1.7)/1.7*fanA(c,pw),a=Math.atan2(dir.y,dir.x)+w")
R("labLong(c,d,pw);return}return LS.call(this,c,d,pw,vol)}}","labLong(c,d,pw);return}const r=LS.call(this,c,d,pw,vol);if(!vol&&!LAB.on)over81(c,pw);return r}}")
R("fanDraw(q,y0,ag,fanA(c,pw)+.02,len+16,col)}","LAB.on||isLong(c,pw)?fanDraw(q,y0,ag,fanA(c,pw)+.02,len+16,col):fan81(q,y0,ag,c,pw,len+16,col)}")
# 4 barriera
R("IGS.defl.w={small:.04,up:.22,side:.3,back:.44}","IGS.defl.w={small:.1,up:0,side:.22,back:.68}")
R("p.cd=.2;b.defl={t:tNow,kind}","p.cd=.3;b.defl={t:tNow,kind}")
# 5 passaggio preparato prima che arrivi la palla
R("if(LF.rw>LC.relW)","if(LF.rw>(LF.ps?1.2:LC.relW))")
# 6 chi si collega vede la carica anche col tasto nuovo
R("const kk=NWK.btn&1?'kick'","const kk=NWK.btn&129?'kick'")
# 7 Q, E, R, F non toccano più la tattica
R("const k=uiOpen()?'':e.key.toLowerCase();if(k&&'qerf'","const k='';if(k&&'qerf'")
R("ev.code==='KeyQ'&&INJ.e","ev.code==='KeyI'&&INJ.e");R("${L2('Cambia','Sub')} (Q)</button>","${L2('Cambia','Sub')} (${inputMode()==='pad'?'Create':'I'})</button>")
# 8 suoni del piede e dei colpi
R(" kick(p){tone(150,.18,'sine',.5,0,45);noise(.07,.3+.2*(p||.5),1400)},"," kick(p){p=p||.5;tone(165,.16,'sine',.62+.25*p,0,42);tone(420,.045,'triangle',.22+.16*p,0,150);noise(.03,.5+.35*p,2100);noise(.09,.3+.22*p,650)},\n thud(p){p=p||.5;tone(118,.15,'sine',.6*p+.22,0,48);tone(230,.06,'triangle',.3*p+.08,0,95);noise(.075,.55*p+.15,520);noise(.025,.3*p,1700)},")
R(" pass(){tone(420,.07,'sine',.18,0,300);noise(.04,.1,1500)},"," pass(){tone(190,.1,'sine',.42,0,70);noise(.028,.34,1900);noise(.06,.2,700)},")
# 9 cross di sponda: il cerchio dopo il rimbalzo
R("if(cross&&LC.cross!=='assist'){const P=crossPoint(c,dir,tap?.5:pw,LF.mk)","if(cross&&LC.cross!=='assist'){const BK=!LF.mk&&bank81(c,dir,tap?.5:pw),P=BK||crossPoint(c,dir,tap?.5:pw,LF.mk)")
R("g.setLineDash([5,6]);g.lineWidth=2;g.globalAlpha=.7;g.beginPath();g.moveTo(q.x,y0);g.quadraticCurveTo((q.x+w.x)/2,(y0+w.y)/2-V.k*5,w.x,w.y);g.stroke()}","if(BK)bankDraw(BK);else{g.setLineDash([5,6]);g.lineWidth=2;g.globalAlpha=.7;g.beginPath();g.moveTo(q.x,y0);g.quadraticCurveTo((q.x+w.x)/2,(y0+w.y)/2-V.k*5,w.x,w.y);g.stroke()}}")
R("&&cupCfg().wx||(CAR&&CAR.wx)||'auto';try","&&cupCfg().wx||((car.ex||car.ev&&car.ev.k==='ex')&&!LG.cur?w:CAR&&CAR.wx)||'auto';try")
# 10 indoor, voci
R("IGS.indoor={rev:.6,crowd:.6,chantGap:0,irLen:1.5,","IGS.indoor={rev:.6,crowd:.6,chantGap:0,irLen:2,")
R("s.buffer=pick(CALLS.b);s.playbackRate.value=rnd(.85,1.2)","s.buffer=pick(CALLS.b);s.playbackRate.value=rnd(.86,1.02)")
R("&&!window.BOT&&(M.sp.p.team?M.ball.x<FL/2:M.ball.x>FL/2);","&&!window.BOT&&(!NWK.on||NWK.co||M.sp.p.team===(NWK.host?0:1))&&(M.sp.p.team?M.ball.x<FL/2:M.ball.x>FL/2);")
R("`Frecce corri · ${k('sprint')} scatto · ${k('kick')} tocco passaggio, tenuto tiro · ${k('lob')} ${LC.kick==='swos'||LC.cross==='none'?'come '+k('kick'):'cross'} · dopo il tiro: indietro alza, lati effetto`","L2(`${k('pass')?k('pass')+' passa · '+k('kick')+' tira':k('kick')+' tocco passa, tenuto tira'} · ${k('lob')} cross · dopo il tiro: indietro alza, lati effetto`,`${k('pass')?k('pass')+' pass · '+k('kick')+' shoot':k('kick')+' tap to pass, hold to shoot'} · ${k('lob')} cross · after the shot: back lifts, sides bend`)")
R("softText(s,H-22);if(LAB.fade>0)","softText(s,H-44);if(LAB.fade>0)")
# 11 testi
i=s.index("function legTxt()");j=s.index("\n",i)
s=s[:i]+"""function legTxt(){try{const k=a=>keyName((CFG.keys[a]||[])[0]||''),n=!!(CFG.keys.pass&&CFG.keys.pass.length);return n?L2(`Frecce corri · ${k('sprint')} scatto · ${k('pass')} passa · ${k('kick')} tira · ${k('lob')} cross · ${k('thru')} filtrante / portiere · ${k('switch')} cambia giocatore${NWK.on?'':` · ${k('pause')} pausa`}`,`Arrows run · ${k('sprint')} sprint · ${k('pass')} pass · ${k('kick')} shoot · ${k('lob')} cross · ${k('thru')} through / keeper · ${k('switch')} switch player${NWK.on?'':` · ${k('pause')} pause`}`):L2(`Frecce corri · ${k('sprint')} scatto · ${k('kick')} tocco = passaggio, tenuto = tiro · ${k('lob')} cross`,`Arrows run · ${k('sprint')} sprint · ${k('kick')} tap = pass, hold = shot · ${k('lob')} cross`)}catch(_){return t('legend')}}"""+s[j:]
R("L2('Vuoi crossare? Clicca un compagno, poi il tasto del cross','Want to cross? Click a teammate, then the cross button')+lobKey()","(inputMode()==='pad'?L2('L1 tenuto + levetta: sposta un compagno. ○ crossa verso di lui','Hold L1 + stick: move a teammate. ○ crosses to him'):inputMode()==='touch'?L2('Tocca un compagno o usa «Sposta», poi il cross','Tap a teammate or use “Move”, then cross'):L2('Clicca un compagno (o tieni '+keyName((CFG.keys.switch||[])[0]||'')+' e le frecce), poi il cross','Click a teammate (or hold '+keyName((CFG.keys.switch||[])[0]||'')+' with the arrows), then cross')+lobKey())")
s=s.replace(m,m+''.join(open(f+'81.js').read() for f in('rete','comandi','gioco','audio','grafica'))+"/* <<<V81 */")
v=re.search(r"APPVER\s*=\s*'80'",s);s=s.replace(v.group(0),v.group(0).replace('80','81'))
open('/home/claude/igortime-src/rigor-prova-t3x9/index.html','w').write(s);print('ok',len(s))
