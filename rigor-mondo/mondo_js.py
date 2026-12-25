"""mondo.js per il gioco: nazioni, squadre, giocatori + 36 scudetti delle nazionali"""
import json,math,os,shutil,openpyxl
import crests2 as K
W=openpyxl.load_workbook('../mondo/squadre_e_nazioni.xlsx'); by=K.rows(); N={r[0]:r for r in list(W['Nations'].values)[1:]}
C=json.load(open('pag/teams.json')); CF=['Archipelagia','Abyssia','Hyperurania']
B={ # simbolo, colore, secondo colore
'Tofuland':('h:tofu','#D62839','#F8F9FA'),'Antaria':('g:ant','#8a4b1f','#FFC93C'),'Kalimbia':('g:african-mask','#c2571a','#FFE3A1'),'Pistachia':('g:almond','#5f8f2f','#F3F7DC'),'Fireflia':('g:lantern-flame','#f2a81d','#1b2150'),'Shroomland':('f:mushroom','#b3243b','#F8F9FA'),'Tubaland':('g:tuba','#1f5fae','#FFD35C'),'Lemonia':('f:lemon','#f4c91a','#1c6b3a'),'Radishia':('g:carrot','#d63c7b','#EAF7D8'),'Gingera':('g:ginger-root','#d98a2b','#fff3d6'),'Riceland':('g:rice-cooker','#2f9a50','#FFF8E0'),'Frostland':('f:snowflake','#3a7fc4','#FFFFFF'),
'Corallia':('g:coral','#e8506a','#FFE9DC'),'Kelpia':('g:algae','#1f7a45','#D8F5B0'),'Pearlia':('g:oyster-pearl','#6d5c78','#F8F2EA'),'Lanternia':('g:angler-fish','#101d3c','#FFE27A'),'Medusia':('g:jellyfish','#a23f9c','#FBE0F6'),'Tentacula':('g:octopus','#5a2c99','#EBDCFF'),'Whalia':('g:sperm-whale','#1f63a8','#DDF0FF'),'Sharkonia':('g:shark-jaws','#48586a','#F2F6F9'),'Crabia':('g:crab','#d4552a','#FFEBD6'),'Ventia':('g:volcano','#7c2316','#FFB35C'),'Anchovia':('g:school-of-fish','#15858c','#E3FAF8'),'Seahorsia':('g:seahorse','#8a8a1e','#FBF9D0'),
'Photonia':('g:sun','#f0a81c','#5a1f10'),'Quarkia':('g:atom','#5b46d6','#D8FFF6'),'Gravitonia':('g:orbital','#2c56b8','#EDF3FF'),'Cometia':('g:comet-spark','#1497b8','#EFFFFF'),'Nebulia':('f:cloud','#c2508f','#E8EDFF'),'Pulsaria':('g:heart-beats','#117a86','#E6FFFF'),'Stellaria':('f:star','#26345f','#FFE9A8'),'Eclipsia':('g:eclipse','#20180f','#FFC06A'),'Auroria':('g:dna1','#1c8a5c','#E7DCFF'),'Ringia':('g:ringed-planet','#a9632f','#E3F4F8'),'Singularia':('g:vortex','#b8461a','#FFE3BD'),'Ideonia':('g:cube','#6d6a55','#FBF6DF')}
def ok(r):
    p,n=r.split(':'); return p=='h' or n in K.IC[p]['icons'] or n in K.IC[p].get('aliases',{})
D='../igortime-src/rigor-prova-t3x9/mondo'; os.makedirs(D+'/n',exist_ok=True)
SZ={'very large':1,'large':.92,'medium':.82,'small':.7,'very small':.62}
nat=[];bad=[]
for i,n in enumerate(K.SPEC):
    ic,a,b=B[n]
    if not ok(ic) or (ic[0]!='h' and ic.split(':')[1] not in K.IC[ic[0]]['icons']): bad.append((n,ic)); ic=next(x.split('|')[0] for x in K.SPEC[n].split() if x[:2] in('g:','f:'))
    r=N[n]; h=__import__('colorsys').rgb_to_hls(*[int(a[k:k+2],16)/255 for k in(1,3,5)])[0]*360
    conf=CF.index(r[1]); nat.append(['w%d'%i,n,conf,r[3],r[4],round(h),SZ.get(str(r[9]),.8),a,b])
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><circle cx="100" cy="100" r="97" fill="#10131f"/><circle cx="100" cy="100" r="91" fill="{b}"/><circle cx="100" cy="100" r="83" fill="{a}"/><path d="M100 17A83 83 0 0 1 100 183Z" fill="#000" opacity=".13"/>'+K.icon(ic,100,100,112,b,K.dk(b,.25),0,a)+'</svg>'
    open(f'{D}/n/w{i}.svg','w').write(s)
print('icone sostituite',bad); idx={n[1]:k for k,n in enumerate(nat)}
T=[]
for k,c in enumerate(C):
    r=next(x for x in by[c[2]] if x[0]==c[1]); T.append([r[0],idx[c[2]],r[3],r[4],c[5],c[6],c[3],c[4],'|'.join(r[8:28])])
    assert all(r[8:28])
s=json.dumps({'n':nat,'t':T},ensure_ascii=False,separators=(',',':'))
open(D+'/mondo.js','w').write('/* mondo di Igor Soccer Stars: 3 confederazioni, 36 nazioni, 432 squadre, 8640 giocatori */\nwindow.WORLD='+s+';\n')
for f in('sky','islands','abyss'): shutil.copy(f'pag/{f}.webp',D)
for n in('CONARCH','CONFSA','CONFFHU'): shutil.copy(f'logo_{n}.svg',D); shutil.copy(f'logo_{n}_neg.svg',D)
shutil.rmtree(D+'/c',ignore_errors=True); shutil.copytree('pag/c',D+'/c')
# controlli
key=[(t[1],t[2][:8].lower()) for t in T]; print('chiavi corte doppie',len(key)-len(set(key)),'sigle doppie',len(T)-len({t[3] for t in T}),len(s)//1024,'KB')
