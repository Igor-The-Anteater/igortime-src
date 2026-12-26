import sys,os;sys.path.insert(0,'/home/claude/v79/ico')
from obj import *
which=sys.argv[1];mode=sys.argv[2]
s=reset();N=48
SUN=('#ffb070',)
def confetti(n=60):
    random.seed(3);ms=[mat('k%d'%i,c,.4,emit=c,es=.4) for i,c in enumerate(['#ff5a5a','#ffd84a','#7fe3ef','#91E51C','#ff8ad0'])]
    for i in range(n):
        o=prim('plane',random.choice(ms),smooth=False,size=.1,location=(random.uniform(-2.6,2.6),random.uniform(-.6,3),random.uniform(.6,3.6)));o.scale=(1,.55,1);o.rotation_euler=[random.uniform(0,6) for _ in range(3)]
def key(t,p=(3.2,-4,5.2),q=(-4,-2.6,2.6)):
    area(p,t,2.4,620,'#ffdcb0');area(q,t,3,240,'#9ec4ff');area((0,4.4,4.2),t,2.5,520,'#ffb27a')
world('#5b6fd0','#ff9a5c',1.0);grass();stands();key((0,0,1.0))
wd=mat('wd','#b8702e',.45,coat=.4,bump=(8,.2,.02));bd=mat('bd','#0f5a3c',.7,bump=(40,.12,.01));ch=mat('ch','#ffffff',.8,emit='#ffffff',es=.25);ye=mat('ye','#ffd84a',.7,emit='#ffd84a',es=.35);li=mat('li','#9bf01f',.7,emit='#9bf01f',es=.35);re_=mat('re','#ff6a4a',.7,emit='#ff6a4a',es=.3)
O=[]
def bx(m,l,sc,sub=0):
    o=prim('cube',m,sub,smooth=False,size=1,location=l,scale=sc);b=o.modifiers.new('b','BEVEL');b.width=.03;b.segments=3;O.append(o);return o
bx(bd,(0,0,1.05),(2.3,.06,1.5))
for z in(.27,1.83):bx(wd,(0,-.01,z),(2.5,.14,.12))
for x in(-1.2,1.2):bx(wd,(x,-.01,1.05),(.12,.14,1.66))
for x in(-.85,.85):
    o=bx(wd,(x,.12,.25),(.1,.1,1.1));o.rotation_euler=(.16,0,0)
Y=-.045
def ln(p,m,r=.02,c=False):O.append(tube('l',[(x,Y,z) for x,z in p],r,m,c))
# campo disegnato col gesso
ln([(-1.0,.42),(1.0,.42)],ch,.014);ln([(-1.0,1.68),(1.0,1.68)],ch,.014);ln([(-1.0,.42),(-1.0,1.68)],ch,.014);ln([(1.0,.42),(1.0,1.68)],ch,.014)
ln([(1.0,.72),(.62,.72)],ch,.014);ln([(1.0,1.38),(.62,1.38)],ch,.014);ln([(.62,.72),(.62,1.38)],ch,.014)
ln([(-.0,.42),(-.0,1.68)],ch,.012)
# due giocatori, un avversario e la freccia del tiro
for x,z in((-.72,.75),(-.30,1.36)):ln([(x+.11*math.cos(a),z+.11*math.sin(a)) for a in[i/12*math.tau for i in range(12)]],li,.024,True)
ln([(.18,.92),(.38,1.12)],re_,.026);ln([(.18,1.12),(.38,.92)],re_,.026)
ln([(-.62,.86),(-.52,1.0),(-.46,1.12),(-.40,1.24)],ye,.022)
ln([(-.17,1.37),(.10,1.50),(.45,1.45),(.80,1.22)],ye,.028)
ln([(.80,1.22),(.70,1.40)],ye,.028);ln([(.80,1.22),(.60,1.24)],ye,.028)
p=par(O);p.scale=(.98,)*3;ball(.40,(1.45,-.75,.42));cam((.1,-5.5,1.45),(.08,0,.90),54,1.8,5.5)
def pose(u):p.rotation_euler=(-.05,.02*math.sin(u),.34*math.sin(u))
s.cycles.samples=24 if mode=='t' else 20
if mode=='t':
    pose(.6);s.render.filepath=f'/home/claude/v81/ico/t_{which}.png';bpy.ops.render.render(write_still=True)
else:
    os.makedirs(f'/home/claude/v81/ico/{which}',exist_ok=True)
    for i in range(19):
        a=-math.pi/2+i/18*math.pi;fp=f'/home/claude/v81/ico/{which}/{i:02d}.png'
        if os.path.exists(fp):continue
        pose(a);s.render.filepath=fp;bpy.ops.render.render(write_still=True)
