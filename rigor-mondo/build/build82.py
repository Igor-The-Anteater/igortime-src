import os
s=open('/home/claude/v82/v81.html').read();m="/* <<<V81 */";assert s.count(m)==1
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:110]);s=s.replace(a,b)
# rete
R("NWK.snap=netRead(D);NWK.snT=performance.now()","netPush(netRead(D))")
R("if(['ui','uiBack','charge'].includes(k)","if(['ui','uiBack','tick','charge'].includes(k)")
R("if(isC(p)&&!TRAIN){const bw=","if(isC(p)&&!TRAIN&&!(NWK.on&&p!==M.C[0])){const bw=")
# nomi sopra ai due giocatori
R("if(M.p2||NWK.co&&isK1&&!isK0){","if(M.p2||NWK.on){")
R("if(NWK.co){const nm=NWK.names[netG()?0:1]||'2';","if(NWK.on){const nm=lab82(isK0);")
R("  if(b.owner===p){g.font=`700 ${Math.max(11,k*.55)}px","  if(b.owner===p&&!(NWK.on&&(isK0||isK1))){g.font=`700 ${Math.max(11,k*.55)}px")
R("Math.round(NWK.ping||0)+' ms'}},300)","NWK.ping>130?Math.round(NWK.ping)+' ms':'';e.style.visibility=e.textContent?'':'hidden'}},300)")
# schermate condivise: la vecchia copia si spegne
i=s.index("\n if(!coArm()||NWK.on)return;const h=state==='pk2'");j=s.index("},700);",i);s=s[:i]+s[j:]
R("NWK.names[0]||L2('Il tuo amico','Your friend')","NWK.names[0]||L2('Il tuo amico','Your friend')")
# uscita
R("b.querySelector('b').textContent=M.car?L2('Perdi la partita. Esci?'","b.querySelector('b').textContent=M.car&&!quit82()&&!NWK.on?L2('Perdi la partita. Esci?'")
R("if(live&&M.car&&state==='3v3'&&M.preTac!==2){","if(live&&M.car&&state==='3v3'&&M.preTac!==2&&!NWK.on&&!(M.car.ex&&quit82())){")
R("${k('drop')} palla a terra","${k('thru')||k('drop')} palla a terra")
R("L2('Tieni ','Hold ')+keyName(","(NWK.on?L2('Trascinali, o tieni ','Drag them, or hold '):L2('Tieni ','Hold '))+keyName(")
# audio
R("AC=new C();master=","AC=new C(AC82());master=")
R("o.connect(gn);gn.connect(master);o.start(t0);o.stop(t0+dur+.05)}\nfunction mar","o.connect(gn);gn.connect(OUT82||master);o.start(t0);o.stop(t0+dur+.05)}\nfunction mar")
R("CRW.buf.babble=await renderCrowd(","CRW.buf.babble=await snd82('brusio')||await renderCrowd(")
R("CRW.buf.roar=await renderCrowd(","CRW.buf.roar=await snd82('boato')||await renderCrowd(")
R("CRW.buf.protest=await renderCrowd(","CRW.buf.protest=await snd82('protesta')||await renderCrowd(")
R("CRW.buf.chants=[];for(const notes of CHANTS2)","CRW.buf.chants=[];if(!SND82.ok&&!LITE82)for(const notes of CHANTS2)")
R("cv.buffer=makeIR();dry.connect(out)","if(!LITE82)cv.buffer=makeIR();dry.connect(out)")
R("mix.connect(dry);mix.connect(cv);","mix.connect(dry);if(!LITE82)mix.connect(cv);")
# menu
R("if(b&&b!==lastH){lastH=b;SFX.tick()}","if(b&&b!==lastH){lastH=b;tick82(e)}")
R("PAD.id=gs[0]?gs[0].id:null;cfgRefresh()}","PAD.id=gs[0]?gs[0].id:null;padSeen82()}")
R("if(!m3still){const mv=new Image();mv.onload=()=>{if(im.isConnected)im.src=mv.src};mv.src=m3src(k)}","if(!m3still)m3hov(card,k)")
R("im.src=m3src(k,1);c.replaceWith(im)","im.src=m3src(k,1);c.replaceWith(im)")
R("mod(i.w-uT*.55+9.4248,6.2832)","mod(i.w-uT*1.15+9.4248,6.2832)")
R("up=d<.34?(1.-d/.34)*1.5:0.","up=d<.5?(1.-d/.5)*2.6:0.")
R("max(0.,sin(uT*5.+c.a*40.))*.16","max(0.,sin(uT*(5.+c.a*2.)+c.a*40.))*step(.45,fract(c.a*7.+uT*.07))*.55")
R("('Finale con la coppa (dall’85°)','Final with the cup (from 85’)')]]","('Finale con la coppa (dall’85°)','Final with the cup (from 85’)')],['gkk',L2('DEV · Rinvii del portiere','DEV · Keeper kicks')]]")
R("if(!o.cup&&!o.cars.length){psSay(","if(!o.cup&&!o.cars.length&&!o.nomi){psSay(")
i=s.index("${L2('Crediti','Credits')}: ${L2('molti simboli degli stemmi vengono da'");j=s.index("</p>`)",i)
s=s[:i]+"<button class=\"chip\" id=\"cfCred\">${L2('Crediti e licenze','Credits and licences')}</button>"+s[j:]
R("C.insertAdjacentHTML('beforeend',`<p class=\"credW muted2\"","{C.insertAdjacentHTML('beforeend',`<p class=\"credW muted2\"")
R("</button></p>`)}catch(_){}return r}}","</button></p>`);$('cfCred').onclick=()=>{au();credOpen()}}}catch(_){}return r}}") if s.count("</button></p>`)}catch(_){}return r}}") else None
R("const APPVER='81'","const APPVER='82'")
B="\n".join(open('/home/claude/v82/'+f).read() for f in('rete82.js','menu82.js'))
s=s.replace(m,m+"\n"+B+"/* <<<V82 */")
open('/home/claude/igortime-src/rigor-prova-t3x9/index.html','w').write(s)
import glob,shutil
d='/home/claude/igortime-src/rigor-prova-t3x9/snd';os.makedirs(d,exist_ok=True)
for f in glob.glob('/home/claude/v82/snd/*.mp3')+glob.glob('/home/claude/v82/snd/*.flac'):shutil.copy(f,d)
print(len(s))
