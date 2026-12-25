from data2 import *; import random,re
from openpyxl import Workbook; from openpyxl.styles import Font,PatternFill,Alignment; from openpyxl.utils import get_column_letter as L
random.seed(2612)
COL={'red':'#D62839','navy':'#14213D','yellow':'#FFC93C','green':'#2A9D4B','sky blue':'#48BFE3','white':'#F8F9FA','purple':'#7B2CBF','orange':'#F77F00','black':'#1B1B1E','pink':'#FF7EB6','teal':'#12B5A6','burgundy':'#7A1631'}
PAIR=[('red','white'),('navy','yellow'),('green','white'),('black','orange'),('sky blue','navy'),('purple','yellow'),('orange','white'),('burgundy','sky blue'),('teal','black'),('pink','navy'),('yellow','green'),('white','purple')]
ROLE=['GK']*3+['DEF']*6+['MID']*4+['WNG']*3+['FWD']*4
SFX={A:['FC {}','{} City','Real {}','{} United','AC {}','{} Rovers','Racing {}','{} Town','Union {}','{} Athletic','Star {}','{} Albion'],B:['FC {}','{} Divers','Real {}','{} Tide','AC {}','{} Rovers','Harbour {}','{} Deep','Union {}','{} Waves','Ocean {}','{} Anchors'],H:['FC {}','{} Orbit','Real {}','{} Cosmos','AC {}','{} Rovers','Astro {}','{} Nova','Union {}','{} Comets','Star {}','{} Rockets']}
cnt={};RH=[]
for r in ROLE: cnt[r]=cnt.get(r,0)+1; RH.append(f'{r} {cnt[r]}')
SH={A:'classic shield, with a small wave along the bottom',B:'round porthole, with a rope border',H:'hexagon, with a dot of light on top'}
used=set();T=[]
for ni,x in enumerate(N):
  w=[*dict.fromkeys(x['w'])]; bag=[]; codes=set()
  for ti,(city,sy) in enumerate(x['t']):
    sur=[]
    while len(sur)<20:
      if not bag: bag=w[:]; random.shuffle(bag)
      k=next((i for i,b in enumerate(bag) if b not in sur),None)
      if k is None: rest=bag; bag=w[:]; random.shuffle(bag); bag=rest+bag; continue
      sur.append(bag.pop(k))
    firsts=[];pl=[]
    for s in sur:
      o=[f for f in (x['f'] or (FB if x['c']==B else FH)) if f not in firsts and f.lower()[:4]!=s.lower()[:4] and (f,s) not in used]
      f=random.choice(o); firsts.append(f); used.add((f,s)); pl.append(f+' '+s)
    code=next(c for c in [city[:3].upper()]+[(city[0]+a+b).upper() for i,a in enumerate(city[1:],1) for b in city[i+1:]] if c not in codes); codes.add(code)
    a,b=PAIR[(ti*5+ni)%12]
    T.append([city if ' ' in city else SFX[x['c']][(ti*7+ni)%12].format(city),x['it'],x['c'],city.split()[0],code,sy,f'{a} {COL[a]}',f'{b} {COL[b]}']+pl)
names=[p for t in T for p in t[8:]]
assert len(T)==432 and len(names)==8640==len(set(names)) and len({t[0] for t in T})==432 and all(len({p.split()[1] for p in t[8:]})==20 for t in T)
print(max(map(len,names)),max(len(t[0]) for t in T),sum(map(len,names))/8640); [print(T[i]) for i in (0,13,30,45,60,85,120,150,250,300,340,431)]; print(sorted({t[3] for t in T if len(t[3])>12}))
wb=Workbook(); ws=wb.active; ws.title='Teams'
H1=['Team','Nation','Confederation','Short name','Code','Crest symbol','Colour 1','Colour 2']+RH
ws2=wb.create_sheet('Nations')
H2=['Nation','Confederation','Type of place','Language of the names','Theme of the names','National team symbol','Crest shape','Map position: from left (0-100)','Map position: from top (0-100)','Size','Shape on the map']
FL={A:'E3F4DC',B:'DCEEFA',H:'ECE4FA'}
def fill(ws,h,rows,wd,cc,fz):
  ws.append(h)
  for r in rows: ws.append(r)
  for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='1F3B57'); c.alignment=Alignment(wrap_text=True,vertical='center')
  for r in ws.iter_rows(min_row=2):
    for c in r[:3]: c.fill=PatternFill('solid',fgColor=FL[r[cc].value])
    r[0].font=Font(bold=True)
  for i,k in enumerate(wd,1): ws.column_dimensions[L(i)].width=k
  ws.freeze_panes=fz; ws.auto_filter.ref=ws.dimensions
fill(ws,H1,T,[22,14,15,15,7,30,20,20]+[20]*20,2,'B2')
fill(ws2,H2,[[x['it'],x['c'],x['kind'],x['lang'],x['theme'],x['sym'],SH[x['c']],x['x'],x['y'],x['g'],x['shape']] for x in N],[15,15,22,36,34,34,42,20,20,14,58],1,'B2')
wb.save('squadre_e_nazioni.xlsx')
