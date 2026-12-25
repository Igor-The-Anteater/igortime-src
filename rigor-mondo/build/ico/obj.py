from sc import *
def boot():
    up=mat('up','#1f2f8f',.34,coat=.55,bump=(26,.18,.02));n=up.node_tree.nodes;L=up.node_tree.links;c=n.new('ShaderNodeTexCoord');s=n.new('ShaderNodeSeparateXYZ');L.new(c.outputs['Object'],s.inputs[0])
    # saetta verde sul fianco: una banda obliqua
    m1=n.new('ShaderNodeMath');m1.operation='MULTIPLY_ADD';m1.inputs[1].default_value=.75;L.new(s.outputs[2],m1.inputs[0]);L.new(s.outputs[0],m1.inputs[2]);w=n.new('ShaderNodeMath');w.operation='SINE';m2=n.new('ShaderNodeMath');m2.operation='MULTIPLY';m2.inputs[1].default_value=6.2;L.new(m1.outputs[0],m2.inputs[0]);L.new(m2.outputs[0],w.inputs[0])
    r=n.new('ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT';e=r.color_ramp.elements;e[0].color=lin('#1f2f8f');e[1].position=.80;e[1].color=lin('#9bf01f');mr=n.new('ShaderNodeMath');mr.operation='MULTIPLY_ADD';mr.inputs[1].default_value=.5;mr.inputs[2].default_value=.5;L.new(w.outputs[0],mr.inputs[0])
    g=n.new('ShaderNodeMath');g.operation='COMPARE';g.inputs[1].default_value=.22;g.inputs[2].default_value=.42;L.new(s.outputs[0],g.inputs[0]);mu=n.new('ShaderNodeMath');mu.operation='MULTIPLY';L.new(mr.outputs[0],mu.inputs[0]);L.new(g.outputs[0],mu.inputs[1]);L.new(mu.outputs[0],r.inputs[0]);L.new(r.outputs[0],bsdf(up).inputs['Base Color'])
    S=[(-1.10,.10,.30,.16),(-1.06,.27,.62,.08),(-.92,.335,.90,.05),(-.68,.35,.97,.04),(-.42,.335,.93,.05),(-.14,.33,.80,.06),(.14,.36,.655,.05),(.44,.41,.545,.03),(.74,.425,.46,.02),(1.02,.385,.385,.03),(1.24,.27,.30,.06),(1.35,.12,.22,.10)]
    v=[];f=[];N=20
    for x,w,h,z0 in S:
        off=.05*math.sin((x+.2)*1.7)
        for i in range(N):
            a=i/N*math.tau;ca,sa=math.cos(a),math.sin(a);p=.72 if sa<0 else .92;y=w*math.copysign(abs(ca)**p,ca);zz=(sa+1)/2
            if sa>0:y*=1-.34*max(0,sa)**2*(1 if x<.2 else .55)
            v.append((x,y+off,z0+(h-z0)*zz))
    for k in range(len(S)-1):
        for i in range(N):f.append((k*N+i,k*N+(i+1)%N,(k+1)*N+(i+1)%N,(k+1)*N+i))
    f.append(tuple(range(N)));f.append(tuple(range((len(S)-1)*N,len(S)*N)))
    O=[obj('up',v,f,up,True,2)]
    blk=mat('in','#0a0d24',.8);pad=mat('pad','#31459f',.75,sheen=.6);cy=.05*math.sin(-.45*1.7)
    ring=[(-.63+.37*math.cos(a),cy+.205*math.sin(a),.915-.045*math.cos(a)+.03*math.sin(a)**2*-1) for a in[i/14*math.tau for i in range(14)]];O.append(tube('col',ring,.062,pad,True))
    d=prim('uv_sphere',blk,radius=1,segments=32,ring_count=16,location=(-.63,cy,.915),scale=(.36,.195,.045));d.rotation_euler=(0,.12,0);O.append(d)
    sole=mat('so','#e9edf6',.35,coat=.4);lime=mat('li','#9bf01f',.4,coat=.3)
    v=[];f=[];P=[(-1.1,.12),(-1.0,.28),(-.75,.345),(-.4,.32),(-.1,.31),(.2,.355),(.55,.43),(.85,.425),(1.1,.34),(1.3,.18)]
    R=[(x,w+.03) for x,w in P]+[(x,-w-.03) for x,w in reversed(P)];K=len(R)
    for z,g in((.115,1),(.02,.97),(-.02,.88)):
        for x,y in R:v.append((x*1.0,y*g+.05*math.sin((x+.2)*1.7),z+max(0,x-.9)*.16))
    for t in(0,1):
        for i in range(K):f.append((t*K+i,t*K+(i+1)%K,(t+1)*K+(i+1)%K,(t+1)*K+i))
    f.append(tuple(range(2*K,3*K)));f.append(tuple(range(K)));O.append(obj('sole',v,f,sole,True,2))
    for x,y in((-.86,.2),(-.86,-.2),(-.5,.2),(-.5,-.2),(.28,.24),(.28,-.24),(.66,.31),(.66,-.27),(1.02,.2),(1.02,-.14)):
        O.append(lathe('stud',[(0,-.235),(.055,-.235),(.068,-.22),(.095,-.02),(.095,.02)],lime,24));O[-1].location=(x,y+.05*math.sin((x+.2)*1.7),0)
    lac=mat('lac','#ffffff',.7);T=lambda x:.985-.0-((x+.42)*.5 if x<.14 else .28+(x-.14)*.36)
    ton=mat('ton','#16206b',.7)
    for i in range(6):
        x=-.24+i*.135;z=T(x)-.045+(.0 if i else .01);y0=.05*math.sin((x+.2)*1.7)
        O.append(tube('l',[(x-.03,y0-.17,z-.075),(x-.02,y0-.09,z+.028),(x+.01,y0+.03,z+.05),(x+.06,y0+.12,z+.015),(x+.07,y0+.175,z-.075)],.024,lac))
        if i<5:O.append(tube('l',[(x+.10,y0-.17,z-.11),(x+.07,y0-.08,z+.0),(x+.04,y0+.05,z+.05),(x-.01,y0+.12,z+.03),(x-.03,y0+.175,z-.07)],.024,lac))
    for sg in(1,-1):O.append(tube('fi',[(-.24,cy,T(-.24)+.03),(-.2,cy+sg*.12,T(-.2)+.12),(-.12,cy+sg*.26,T(-.12)+.05),(-.17,cy+sg*.2,T(-.2)-.05),(-.23,cy+sg*.03,T(-.24)+.03)],.022,lac))
    p=par(O);return p
def hat():
    silk=mat('sk','#14151f',.28,sheen=.12,coat=.5,bump=(90,.06,.01));band=mat('bd','#8fe31a',.45,sheen=.5,bump=(120,.25,.01));tr=mat('tr','#2a2c3f',.35,coat=.3)
    O=[lathe('crown',[(.60,.06),(.585,.2),(.575,.6),(.60,1.0),(.655,1.24),(.665,1.285),(.65,1.31),(.6,1.32),(0,1.325)],silk,96)]
    v=[];f=[];n=96;R=[(.6,.07),(.66,.035),(.78,.02),(.92,.03),(1.02,.065),(1.05,.09),(1.045,.115),(1.01,.10),(.92,.065),(.78,.055),(.66,.075),(.6,.12)]
    for i in range(n):
        a=i/n*math.tau;up=.17*math.sin(a)**2
        for r,z in R:v.append((r*math.cos(a)*1.10,r*math.sin(a),z+up*max(0,(r-.62)/.42)**1.6))
    k=len(R)
    for i in range(n):
        for j in range(k-1):f.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+j+1,i*k+j+1))
    O.append(obj('brim',v,f,silk,True,1));O.append(lathe('band',[(.6,.10),(.612,.115),(.603,.36),(.592,.375)],band,96))
    b=prim('cube',band,3,size=1,location=(.0,-.625,.24),scale=(.12,.05,.2));O.append(b)
    for s in(1,-1):
        q=prim('cube',band,3,size=1,location=(s*.16,-.615,.24),scale=(.30,.06,.25));q.rotation_euler=(0,s*.12,0);O.append(q)
    return par(O)
def cup():
    G=mat('gold','#ffb61e',.31,1,emit='#ff9a10',es=.16);wd=mat('wood','#3a1d10',.3,coat=.6);pl=mat('plq','#ffd873',.25,1)
    O=[lathe('base',[(0,0),(.52,0),(.53,.02),(.53,.20),(.50,.23),(.44,.24),(.43,.26),(.43,.40),(.40,.43),(0,.43)],wd,96),
       lathe('body',[(0,.43),(.30,.43),(.30,.455),(.22,.49),(.12,.56),(.075,.66),(.075,.72),(.12,.75),(.125,.785),(.09,.815),(.085,.86),(.16,.92),(.30,.99),(.43,1.12),(.51,1.30),(.545,1.52),(.56,1.72),(.585,1.80),(.60,1.815),(.595,1.835),(.565,1.83),(.53,1.72),(.5,1.5),(.44,1.28),(.3,1.1),(0,1.03)],G,128)]
    for z in(1.50,1.56):O.append(lathe('r',[(.545,z-.012),(.565,z),(.548,z+.012)],G,96))
    for s in(1,-1):O.append(tube('h',[(s*.50,0,1.66,.8),(s*.66,0,1.76,1),(s*.88,0,1.70,1.1),(s*.92,0,1.46,1.15),(s*.80,0,1.24,1.05),(s*.62,0,1.13,.9),(s*.42,0,1.12,.7)],.045,G))
    p=prim('cube',pl,2,size=1,location=(0,-.525,.11),scale=(.42,.03,.13));O.append(p)
    # stella in rilievo
    st=[];
    for i in range(10):
        a=math.pi/2+i*math.pi/5;r=.17 if i%2==0 else .075;st.append((r*math.cos(a),r*math.sin(a)))
    v=[(x,-.0,z) for x,z in st]+[(0,-.06,0)];f=[(i,(i+1)%10,10) for i in range(10)];o=obj('star',v,f,G,False);o.location=(0,-.525,1.36);o.rotation_euler=(.12,0,0);O.append(o)
    return par(O)
def bell():
    ch=mat('ch','#d5dae4',.18,1);rb=mat('rb','#d8262b',.42,coat=.35,bump=(60,.12,.01));dk=mat('dk','#20222e',.55)
    O=[lathe('bar',[(0,-.52),(.075,-.52),(.075,-.3),(.092,-.2),(.098,0),(.092,.2),(.075,.3),(.075,.52),(0,.52)],ch,48,'x')]
    for i in range(-9,10):O.append(lathe('kn',[(.092,i*.022-.007),(.102,i*.022),(.092,i*.022+.007)],ch,40,'x'))
    for s in(1,-1):
        P=lambda L:[(r,s*z) for r,z in L]
        O.append(lathe('p1',P([(0,.44),(.12,.44),(.13,.46),(.47,.46),(.52,.48),(.545,.52),(.545,.70),(.52,.74),(.47,.76),(.40,.755),(.38,.735),(.22,.735),(.20,.755),(.12,.76),(0,.76)]),rb,96,'x'))
        O.append(lathe('p2',P([(0,.76),(.40,.76),(.43,.78),(.44,.81),(.44,.93),(.42,.965),(.38,.975),(.16,.975),(0,.975)]),rb,96,'x'))
        O.append(lathe('nut',P([(0,.97),(.13,.97),(.14,.985),(.14,1.05),(.12,1.07),(.07,1.075),(.065,1.12),(0,1.125)]),ch,40,'x'))
        O.append(lathe('rg',P([(.40,.755),(.415,.768),(.43,.757)]),ch,96,'x'))
    return par(O)
def gloves():
    wh=mat('wh','#f4f6fb',.6,sheen=.25,bump=(60,.22,.012));lm=mat('lm','#9bea22',.5,sheen=.25,bump=(60,.25,.012));og=mat('og','#ff6a1f',.5,sheen=.3,bump=(50,.2,.012));bk=mat('bk','#171b3a',.6)
    def rb(loc,sc,m,rad=.12,rot=0):
        q=prim('cube',m,0,size=1,location=loc);q.scale=sc;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);b=q.modifiers.new('b','BEVEL');b.width=rad;b.segments=6;b.limit_method='NONE';q.rotation_euler=(0,rot,0);return q
    def cap(x,z,l,rad,t,m,y=0,fl=.95):
        P=[(rad*math.sin(a),-rad*math.cos(a)) for a in[i/8*math.pi/2 for i in range(9)]]+[(rad*math.cos(a),l+rad*math.sin(a)) for a in[i/8*math.pi/2 for i in range(9)]]
        q=lathe('fg',P,m,36);q.scale=(1,fl,1);q.location=(x,y,z);q.rotation_euler=(0,t,0);return q
    def one(sx):
        O=[rb((0,0,0),(1.10,.36,.98),wh,.15)]
        for x,l,t in((-.405,.36,-.10),(-.137,.50,-.035),(.137,.48,.035),(.405,.34,.10)):
            O.append(cap(x,.42,l,.137,t,wh));O.append(cap(x+math.sin(t)*.06,.50,l-.04,.088,t,lm,-.075,.9))
            O.append(rb((x+math.sin(t)*l*.45,-.148,.42+l*.45),(.19,.04,.035),bk,.012,t))
        O.append(cap(.50*sx,-.12,.42,.145,.80*sx,wh));O.append(cap(.55*sx,-.06,.32,.092,.80*sx,lm,-.08,.9))
        O.append(rb((0,-.165,.03),(.84,.12,.62),lm,.05));O.append(rb((0,-.215,.08),(.50,.07,.26),bk,.03));O.append(rb((0,-.245,.08),(.30,.04,.09),wh,.015))
        O.append(rb((0,0,-.62),(.98,.42,.46),og,.10));O.append(rb((.06*sx,-.2,-.62),(.70,.07,.22),wh,.03))
        return par(O)
    a=one(1);a.location=(-.66,.0,.0);a.rotation_euler=(0,-.14,0);b=one(-1);b.location=(.70,.22,.05);b.rotation_euler=(0,.16,0);return par([a,b])
