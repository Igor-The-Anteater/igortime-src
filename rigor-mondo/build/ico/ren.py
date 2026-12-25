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
if which=='shoe':
    world('#5b6fd0','#ff9a5c',1.0);grass();stands();p=boot();p.location=(-.10,0,.36);p.scale=(1.08,)*3;ball(.52,(1.25,1.25,.56));key((0,0,.6));cam((.35,-5.4,1.35),(.10,0,.46),54,1.6,5.3)
    def pose(u):p.rotation_euler=(0,-.10+.05*math.sin(u),.42+.36*math.sin(u))
elif which=='hat':
    world('#4a58c0','#ff9a5c',.8);wd=mat('dw','#5a2f18',.28,coat=.7,bump=(3,.15,.02));prim('cube',wd,smooth=False,size=1,location=(0,3.2,-.1),scale=(20,10,.2));stands(16);p=hat();key((0,0,.7))
    brs=mat('br','#ffc02e',.2,1);g=cup();g.location=(1.95,2.1,0);g.scale=(.8,)*3;pass
    cam((0,-5.2,1.75),(0,0,.44),56,1.5,5.4)
    def pose(u):p.rotation_euler=(.0,0,.55*math.sin(u))
elif which=='cup':
    world('#4a58c0','#ff9a5c',1.0);stands(22);pd=mat('pd','#24348a',.3,coat=.5);lathe('pod',[(0,0),(1.25,0),(1.3,-.04),(1.3,-.3),(1.32,-.32),(1.5,-.34),(1.52,-.38),(1.52,-2)],pd,96);g=grass();confetti();p=cup();key((0,0,1.0));area((0,-3,6),(0,0,1),1,260,'#fff4da')
    for o in bpy.data.objects:
        if o.name.startswith(('Plane','blades')) and o.name not in('x',):
            if o.name.startswith('blades') or o.dimensions.x>50:o.location.z=-1.2
    cam((0,-6.0,1.55),(0,0,.74),54,1.5,6.0)
    def pose(u):p.rotation_euler=(0,0,.60*math.sin(u))
elif which=='bell':
    world('#5b6fd0','#ffa868',1.0);grass();stands();p=bell();p.scale=(.98,)*3;key((0,0,.6));co=mat('co','#ff7a1f',.45,coat=.3);cw=mat('cw','#ffffff',.5)
    for x,y in((-1.9,2.2),(-.65,2.9),(.7,3.1),(2.0,2.3)):
        lathe('cn',[(0,0),(.36,0),(.38,.03),(.36,.06),(.27,.07),(.05,.82),(0,.84)],co,48).location=(x,y,.02);lathe('cs',[(.205,.28),(.21,.285),(.145,.48),(.14,.475)],cw,48).location=(x,y,.02)
    ball(.42,(-1.35,.9,.45));cam((.2,-5.2,1.4),(.05,0,.40),54,1.6,5.2)
    def pose(u):p.location=(0,0,.60+.10*math.sin(u));p.rotation_euler=(.12*math.sin(u),-.08*math.sin(u),-.42+.16*math.sin(u))
else:
    world('#5b6fd0','#ff9a5c',1.0);grass();stands();p=gloves();p.location=(0,0,1.02);p.scale=(.88,)*3;key((0,0,1.1));nt=mat('nt','#ffffff',.6);po=mat('po','#ffffff',.25,coat=.6)
    for i in range(27):tube('n',[(-4+i*.31,2.3,0),(-4+i*.31,2.3,4)],.011,nt)
    for i in range(13):tube('n',[(-4,2.3,i*.31),(4.2,2.3,i*.31)],.011,nt)
    prim('cylinder',po,radius=.09,depth=9,location=(-2.35,1.0,2));cam((0,-5.6,1.25),(0,0,.80),54,1.7,5.6)
    def pose(u):p.rotation_euler=(.05,.13*math.sin(u),.30*math.sin(u))
s.cycles.samples=24 if mode=='t' else 20
if mode=='t':
    pose(.6);s.render.filepath=f'/home/claude/v79/ico/t_{which}.png';bpy.ops.render.render(write_still=True)
else:
    os.makedirs(f'/home/claude/v79/ico/{which}',exist_ok=True)
    for i in range(19):
        a=-math.pi/2+i/18*math.pi;fp=f'/home/claude/v79/ico/{which}/{i:02d}.png'
        if os.path.exists(fp):continue
        pose(a);s.render.filepath=fp;bpy.ops.render.render(write_still=True)
