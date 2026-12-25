"""Posizione delle 432 citta' (una per squadra) sulle tre mappe + stemmi in file separati"""
import json,math,os,runpy,random,re
import numpy as np, shapely
from shapely.geometry import box,Point
import crests2 as K
by=K.rows(); R=random.Random(5)
A=runpy.run_path('arc.py',run_name='x'); B=runpy.run_path('aby.py',run_name='x'); S=runpy.run_path('sky.py',run_name='x')
rect=lambda n,x,y,k=14.5:box(x-len(n)*k/2-6,y-28,x+len(n)*k/2+6,y+10)
def spread(area,avoid,wt,n=12):
    """12 punti il piu' possibile distanti fra loro dentro l'area"""
    a,b,c,d=area.bounds; C=[(x,y) for x in np.arange(a,c,2.5) for y in np.arange(b,d,2.5)]; P=shapely.points(C); m=shapely.contains(area,P)&~shapely.intersects(avoid,P); C=np.array(C)[m]; W=np.array([wt(x,y) for x,y in C]); best=None
    for t in range(40):
        i=R.randrange(len(C)); I=[i]; D=np.hypot(*(C-C[i]).T)
        while len(I)<n: j=int((D*W).argmax()); I.append(j); D=np.minimum(D,np.hypot(*(C-C[j]).T))
        q=min(math.dist(C[i],C[j]) for i in I for j in I if i<j)
        if best is None or q>best[0]: best=(q,C[I])
    return best
out=[];q=[]
lab=[rect(n,*A['label'](n)) for n in A['G']]; av=shapely.union_all(lab)
for n,g in A['G'].items():
    ld=shapely.union_all([p.buffer(-3) if p.buffer(-3).area>12 else p.buffer(-1) for p in g.geoms]); d,P=spread(ld,av,lambda x,y:1); q.append((n,round(d))); out.append((1,n,P))
used=[]; LB={n:B['lbl'](n,used) for n in sorted(B['ZO'],key=lambda n:B['ZO'][n].area)}; av=shapely.union_all([rect(n,*p) for n,p in LB.items()]); D,smp=B['D'],B['smp']
for n,g in B['ZO'].items():
    lim=np.percentile(D[B['own']==B['NB'][n]],99); d,P=spread(g.buffer(-19).intersection(box(42,42,1458,958)),av,lambda x,y:.55+.45*min(1,smp(D,x,y)/lim)); q.append((n,round(d))); out.append((2,n,P))
for n,P in S['CP'].items(): out.append((0,n,P))
print(q)
os.makedirs('pag/c',exist_ok=True); J=[];tot=0
for lv,n,P in out:
    cr=K.nation(n,False,by); T=by[n]; P=[tuple(map(float,p)) for p in P]
    if lv: P=sorted(P,key=lambda p:(p[1]//60,p[0]))
    for k,(r,p) in enumerate(zip(T,P)):
        i=len(J); c=[x.rsplit(' ',1)[1] for x in r[6:8]]; J.append([lv,r[0],n,round(p[0],1),round(p[1],1),*c]); s=re.sub(r'(\d+\.\d\d)\d+',r'\1',cr[k]); open(f'pag/c/{i}.svg','w').write(s); tot+=len(s)
json.dump(J,open('pag/teams.json','w'),ensure_ascii=False,separators=(',',':')); print(len(J),len({t[1] for t in J}),tot//1024,'KB stemmi',os.path.getsize('pag/teams.json'))
# il corpo celeste disegnato col nome della squadra deve essere proprio quello
assert all(S['by'][n]==[r[3] for r in by[n]] for n in S['CP']), 'nomi cielo'
