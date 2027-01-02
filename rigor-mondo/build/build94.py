# v94 = v93 pubblicata (ramo soccer-stars-v93-congelata, rigor-prova-t3x9/index.html) + correzioni
# uso: python3 build94.py <index v93> <mod94.js> <index v94 da scrivere>
import sys,re
src,mod,out=sys.argv[1:4];s=open(src,encoding='utf-8').read();assert "APPVER='93'" in s
def R(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:120]);s=s.replace(a,b)
R("const APPVER='93'","const APPVER='94'")
# nel gioco non si cita nessun altro gioco
R("vsD:['Partita alla Sensible Soccer','A Sensible Soccer style match']","vsD:['Partita veloce a tutto campo','A quick full-pitch match']")
R("['swos','Sensible Soccer','Otto direzioni","['swos','Un tasto solo','Otto direzioni")
R("['swos','Alla Sensible','']","['swos','Un tasto solo','']")
s=re.sub(r'Fonti: manuale di Sensible World of Soccer[^\n]*','',s)
# premiazione
R("const me90=p=>p===M.C[0]","const me90=p=>!(M.ft93&&state==='3v3End')&&p===M.C[0]")
R("const bar89=p=>netG()","const bar89=p=>M.ft93&&state==='3v3End'?false:netG()")
R("b.textContent=ex?'Menu':''","b.textContent=ex?'Home':''")
# Pugcini dice il nome dell'allenatore una volta sola; e un nome con parentesi o + non rompe più i messaggi
R("return BB(`${coachN()}, ${text.charAt(0).toLowerCase()+text.slice(1)}`,title)","return BB(String(text).includes(coachN())?text:`${coachN()}, ${text.charAt(0).toLowerCase()+text.slice(1)}`,title)")
R("new RegExp('^'+coachN()+',","new RegExp('^'+coachN().replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&')+',",s.count("new RegExp('^'+coachN()+',"))
# nazionali: il loro scudetto anche nella presentazione (prima un cerchio colorato, e nella preparazione uno stemma di club a caso)
R("B[s].id):-1,im=crI(k),sg=s?1:-1","B[s].id):-1,im=crI(k)||nt94(s)&&ci93({id:'n94:'+nt94(s)}),sg=s?1:-1")
# il +N del primo tempo sparisce quando si riparte
# telefoni con tacca: il tabellone, i rigori e i suggerimenti disegnati seguono i bordi sicuri come i pulsanti
R("x0=FINAL?82:12,y0=(W<560?54:10);","x0=(FINAL?82:12)+SA94().l,y0=(W<560?54:10)+SA94().t;")
R("x=FINAL?92:14,y=16;g.save();","x=(FINAL?92:14)+SA94().l,y=16+SA94().t;g.save();")
R("M.paused||M.intro)return;const y=H>W*1.05?136:84;","M.paused||M.intro)return;const y=(H>W*1.05?136:84)+SA94().t;")
R("if(A&&A.min>0&&A.half===hf&&!TRAIN){","if(A&&A.min>0&&A.half===hf&&!TRAIN&&!(M.ht&&hf===1&&!M.scene&&M.sp)){")
for a,b in(("calcio di Sensible","calcio"),(", come in Sensible",""),("Come in Sensible: se","Se")):s=s.replace(a,b)
i=s.index('<script type="module">');j=s.rindex('requestAnimationFrame(frame);\n</script>',0,i)
s=s[:j]+open(mod,encoding='utf-8').read()+s[j:]
for w in ('Sensible','Soccer Stars','SOCCER STARS'):
    if w in s: print('RESTA',w,s.count(w),[s[m.start()-40:m.end()+40] for m in re.finditer(w,s)][:5])
open(out,'w',encoding='utf-8').write(s);print(len(s))
