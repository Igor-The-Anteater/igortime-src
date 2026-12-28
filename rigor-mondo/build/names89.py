import re
def names(s):
    n=[]
    def A(a,b):
        nonlocal s
        c=s.count(a);n.append((c,a[:60]));s=s.replace(a,b)
    A("'Impostazioni base della squadra','Team base settings'","'Tattica di base','Base tactics'")
    A("'Passa i salvataggi','Move saves'","'Passa i salvataggi','Move saves'")
    A("L2('Continua su un altro dispositivo','Continue on another device')","L2('Passa i salvataggi','Move saves')")
    A("L2('Da un altro dispositivo','From another device')","L2('Passa i salvataggi','Move saves')")
    A("L2('Coppa iniziata su un altro dispositivo','Cup started on another device')","L2('Passa i salvataggi','Move saves')")
    A("L2('Tutti i salvataggi','All saves')","L2('Le tue carriere','Your careers')")
    A("la trovi in Tutti i salvataggi.','Copy saved: find it in All saves.'","la trovi in Le tue carriere.','Copy saved: find it in Your careers.'")
    A("L2('Crediti e licenze','Credits and licences')","L2('Crediti','Credits')")
    A("L2('Torna indietro','Go back')","L2('Indietro','Back')")
    A("L2('Torna alla mia classifica','Back to my table')","L2('Indietro','Back')")
    A("L2('Controlli in partita','Match controls')","L2('Comandi in partita','Match controls')")
    A("L2('👥 Formazione e cambi','👥 Line-up and subs')","L2('Formazione e cambi','Line-up and subs')")
    A("L2('Rimetti come all\\'inizio','Reset')","L2('Ripristina','Reset')")
    A("L2('Rimetti i tasti di partenza','Back to the default buttons')","L2('Ripristina','Reset')")
    A("L2('Rimetti i nomi originali','Restore the original names')","L2('Ripristina i nomi','Reset names')")
    A("L2('Come capita','Any')","L2('Come capita','Random')")
    A("L2('Formato (cambia solo se","L2('Giocatori (cambia solo se")
    A("'Format (changes only","'Players (changes only")
    A("<b>${L2('Formato','Format')}</b>: ${fmtName(CAR.fmt)}","<b>${L2('Giocatori','Players')}</b>: ${fmtName(CAR.fmt)}")
    A("<label>${L2('Formato','Format')}</label>","<label>${L2('Giocatori','Players')}</label>")
    A("14px 0 6px\">${L2('Formato','Format')}</div>","14px 0 6px\">${L2('Giocatori','Players')}</div>")
    A("L2('5 contro 5 sul prato','5-a-side on grass')","L2('5 contro 5 sul prato','5-a-side on grass')")
    A("L2('Indoor con le sponde','Indoor with walls')","L2('5 contro 5 indoor','5-a-side indoor')")
    A("<button class=\"btn\" id=\"cGo\">→</button>","<button class=\"btn\" id=\"cGo\">${L2('Continua','Continue')} →</button>")
    A("${ch(CFG.players!=='2'","${ch(CFG.players!=='2'")
    A("tornano le impostazioni base della squadra.","torna la tattica di base.")
    A("C.innerHTML=`<h3>🔁 ${t('subsT')}","C.innerHTML=`<h3>${t('subsT')}")
    A(">ℹ️ ${t('kb')}",">${t('kb')}")
    A(">💾 ${L2('Salva'",">${L2('Salva'")
    A("(two?t('duoS')+' ('+t('duoD')+')':t('soloS')):''}</small>","(two?t('duoS')+' ('+t('duoD')+')':''):''}</small>")
    A("${id==='ex'?' · '+(two","${id==='ex'&&two?' · '+(two")
    A("<h3>🔁 ${pre?","<h3>${pre?")
    A("f==='in'?'Indoor 5':f==='5'?L2('5 contro 5','5 vs 5')","f==='in'?L2('5 contro 5 indoor','5-a-side indoor'):f==='5'?L2('5 contro 5','5-a-side')")
    a="const keyName=c=>!c?'—':c."
    A(a,"const KN86={Period:'.',Comma:',',Slash:'/',ArrowLeft:'←',ArrowRight:'→',ArrowUp:'↑',ArrowDown:'↓'},keyName=c=>!c?'—':KN86[c]||c.")
    A(".replace('Left',' sx').replace('Right',' dx')",".replace('Left',LANG==='it'?' sx':' left').replace('Right',LANG==='it'?' dx':' right')")
    A("'🎮 Comandi (tastiera e joystick)','🎮 Controls (keyboard and gamepad)'","'Comandi','Controls'")
    A("<label>${L2('Le tue stanze','Your rooms')}</label>","${L.length?`<label>${L2('Le tue stanze','Your rooms')}</label>`:''}")
    i=s.index("const TABS=['match','squad','market','club','set']");j=s.index("'Impostazioni','Settings'",i);assert j-i<2500,j-i
    s=s[:j]+"'Opzioni','Options'"+s[j+len("'Impostazioni','Settings'"):]
    A('aria-label="Laboratorio rigori"><header><b>Laboratorio rigori</b>','aria-label="DEV · Rigori"><header><b>DEV · Rigori</b>')
    for c in n:
        if not c[0]: print('ZERO',c)
    return s
