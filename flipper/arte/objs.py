import bpy,sys,math,bmesh
from mathutils import Vector
PPU=120
def lin(h):
    h=h.lstrip('#');return tuple(((int(h[i:i+2],16)/255)**2.2) for i in (0,2,4))
def reset():
    global S,col
    bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;col=S.collection
    sun=bpy.data.lights.new('sun','SUN');sun.energy=2.3;sun.color=(1,.93,.82);sun.angle=.12;o=bpy.data.objects.new('s',sun);o.rotation_euler=Vector((.62,-.55,-.95)).to_track_quat('-Z','Y').to_euler();col.objects.link(o)
    # soft boxes for glossy reflections
    for loc,size,en in(((-3,3,6),2.2,150),((3.5,1,7),1.2,70),((0,-5,5),2.5,35)):
        a=bpy.data.lights.new('a','AREA');a.energy=en;a.size=size;q=bpy.data.objects.new('a',a);q.location=loc;q.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler();col.objects.link(q)
    W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;nt=W.node_tree;bg=[q for q in nt.nodes if q.type=='BACKGROUND'][0];bg.inputs[0].default_value=(.5,.62,.8,1);bg.inputs[1].default_value=.45
def mat(c,rough=.35,metal=0,coat=0,sss=0,emit=0,bump=0,bs=8,spec=.5):
    m=bpy.data.materials.new('m');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=[q for q in n if q.type=='BSDF_PRINCIPLED'][0];b.inputs['Base Color'].default_value=(*lin(c),1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Coat Weight'].default_value=coat;b.inputs['Specular IOR Level'].default_value=spec
    if sss:b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(.2,.06,.04);b.inputs['Subsurface Scale'].default_value=.3
    if emit:b.inputs['Emission Color'].default_value=(*lin(c),1);b.inputs['Emission Strength'].default_value=emit
    if bump:
        t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=bs;u=n.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.04;l.new(t.outputs[0],u.inputs['Height']);l.new(u.outputs[0],b.inputs['Normal'])
    return m
def add(o,m):o.data.materials.clear();o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
def ball(x,y,z,s,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=1,location=(x,y,z));o=bpy.context.object;o.scale=s if hasattr(s,'__len__') else (s,s,s);o.rotation_euler=rot;return add(o,m)
def cyl(x,y,z,r,d,m,seg=64,bev=.02):
    bpy.ops.mesh.primitive_cylinder_add(vertices=seg,radius=r,depth=d,location=(x,y,z));o=bpy.context.object;add(o,m)
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=4;q.limit_method='ANGLE'
    try:
        bpy.ops.object.shade_auto_smooth()
    except Exception:pass
    return o
def tor(x,y,z,R,r,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=96,minor_segments=20,location=(x,y,z),rotation=rot);return add(bpy.context.object,m)
def skin(pts,m,n=28,zs=1):
    """tube body along points (x,y,z,rx) with smooth radius: loft of circles"""
    cs=bpy.data.curves.new('c','CURVE');cs.dimensions='3D';cs.bevel_depth=1;cs.bevel_resolution=12;cs.resolution_u=20;cs.use_fill_caps=True;sp=cs.splines.new('NURBS');sp.points.add(len(pts)-1);sp.use_endpoint_u=True;sp.order_u=4
    for p,q in zip(sp.points,pts):p.co=(q[0],q[1],q[2],1);p.radius=q[3]
    o=bpy.data.objects.new('t',cs);col.objects.link(o);cs.materials.append(m);o.scale=(1,1,zs);return o
def shot(name,x0,x1,y0,y1,spp=64):
    cam=bpy.data.cameras.new('c');cam.type='ORTHO';co=bpy.data.objects.new('c',cam);co.location=((x0+x1)/2,(y0+y1)/2,20);col.objects.link(co);S.camera=co;R=S.render;R.engine='CYCLES';R.film_transparent=True
    R.resolution_x=round((x1-x0)*PPU);R.resolution_y=round((y1-y0)*PPU);cam.ortho_scale=max(x1-x0,y1-y0);S.cycles.samples=spp;S.cycles.use_denoising=True;S.view_settings.view_transform='Standard';R.image_settings.file_format='PNG';R.image_settings.color_mode='RGBA';R.filepath=f'/home/claude/art/o_{name}.png';bpy.ops.render.render(write_still=True);print('SHOT',name,R.resolution_x,R.resolution_y)
GREEN='#94c80f'
def head(name,mir,closed):
    reset();k=-1 if mir else 1;g=mat(GREEN,.32,coat=.5,sss=.15,bump=.08,bs=5);gd=mat('#6f9d10',.4,coat=.3);w=mat('#ffffff',.12,coat=1);b=mat('#0a0a0c',.08,coat=1);pk=mat('#ff6f9f',.25,coat=.8,sss=.2);dk=mat('#3a0718',.6);tq=mat('#4fc98a',.4,coat=.3)
    # body lies along -x (k flips), mouth at the origin
    skin([(k*x,y,z,r) for x,y,z,r in[(-3.35,-.42,.30,.02),(-3.0,-.36,.34,.30),(-2.45,-.26,.42,.62),(-1.85,-.16,.46,.74),(-1.35,-.08,.44,.60),(-.95,.0,.40,.40),(-.55,.03,.36,.30),(-.2,.02,.34,.30),(.0,0,.34,.335)]],g,zs=.82)
    tor(k*.0,0,.30,.285,.085,pk,(0,math.pi/2,0));ball(k*-.02,0,.30,(.10,.26,.25),dk)
    # ears
    for sx,yy,rz in((-2.35,.52,.5),(-2.5,-.98,-.62)):
        ball(k*sx,yy,.62,(.40,.17,.10),g,(0,0,k*(rz+math.pi)*1));ball(k*(sx-.02),yy,.70,(.26,.085,.05),tq,(0,0,k*(rz+math.pi)))
    # eyes on top, looking at the ball
    for yy in(.30,-.30):
        ball(k*-1.42,yy-.08,.86,.30,g if closed else w)
        if closed: skin([(k*x,y,z,.03) for x,y,z in((-1.62,yy-.26,1.08),(-1.24,yy-.2,1.12),(-1.18,yy-.08,1.13),(-1.24,yy+.05,1.12),(-1.6,yy+.12,1.08))],b)
        else: ball(k*-1.30,yy-.0,1.075,(.125,.125,.07),b);ball(k*-1.34,yy+.05,1.15,(.032,.032,.02),w)
    # nostrils, eyebrow, smile
    for yy in(.10,-.10):ball(k*-.24,yy,.62,(.05,.032,.02),gd)
    skin([(k*x,y,z,.028) for x,y,z in((-1.25,-.62,.55),(-1.0,-.47,.55),(-.75,-.36,.52),(-.55,-.33,.48))],b)
    shot(name,-3.5 if not mir else -.42,.42 if not mir else 3.5,-1.3,.95)
def tongue():
    reset();pk=mat('#ff5f93',.2,coat=1,sss=.35,bump=.10,bs=26);d=mat('#d63a72',.35,coat=.6);bm=bmesh.new();L=2.1;r0,r1=.27,.165;n=70;m=26;rows=[]
    for i in range(n+1):
        t=i/n;a=t*L
        x=-r0+(L+r0+r1)*t
        if x<0:hw=math.sqrt(max(0,r0*r0-x*x))
        elif x>L:hw=math.sqrt(max(0,r1*r1-(x-L)**2))
        else:hw=r0+(r1-r0)*x/L
        row=[]
        for j in range(m+1):
            s=-1+2*j/m;e=math.sin(s*math.pi/2);prof=(1-abs(e)**2.6)**.5 if abs(e)<1 else 0;gr=.10*math.exp(-(e/.13)**2)*min(1,max(0,(x+.1)/.5))*min(1,max(0,(L+r1-x)/.45));endf=min(1,(hw/.16));z=.10+.30*prof*endf-gr*endf
            row.append(bm.verts.new((x,e*hw,z)))
        rows.append(row)
    for i in range(n):
        for j in range(m):bm.faces.new((rows[i][j],rows[i+1][j],rows[i+1][j+1],rows[i][j+1]))
    me=bpy.data.meshes.new('t');bm.normal_update();bm.to_mesh(me);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(pk);o=bpy.data.objects.new('t',me);col.objects.link(o);shot('tongue',-.32,2.32,-.32,.32,96)
def drum(name,c,r):
    reset();ch=mat('#e8ecf2',.12,1);sh=mat(c,.2,coat=1);sk=mat('#f7f1e2',.5,bump=.05,bs=12);cc=mat(c,.45)
    cyl(0,0,.18,r+.10,.10,ch);cyl(0,0,.40,r+.07,.42,sh,bev=.05);tor(0,0,.70,r-.02,.05,ch);cyl(0,0,.68,r-.04,.03,sk,bev=0)
    for i in range(8):
        a=i*math.tau/8+.2;cyl(math.cos(a)*(r+.045),math.sin(a)*(r+.045),.72,.052,.12,ch,24)
    # printed star/sun on the skin
    v=[];n=16
    for i in range(n*2):
        a=i*math.pi/n;q=r*(.70 if i%2==0 else .50);v.append((math.cos(a)*q,math.sin(a)*q,.6975))
    me=bpy.data.meshes.new('s');me.from_pydata(v,[],[tuple(range(n*2))]);me.materials.append(cc);col.objects.link(bpy.data.objects.new('s',me));cyl(0,0,.70,r*.36,.006,sk,bev=0);cyl(0,0,.704,r*.22,.006,cc,bev=0)
    q=r+.2;shot(name,-q,q,-q,q)
def cymbal():
    reset();ch=mat('#e8ecf2',.12,1);go=mat('#f2b632',.22,1);r=.84;cyl(0,0,.15,.55,.1,ch);bm=bmesh.new();prof=[(0,.92),(.05,.92),(.10,.90),(.15,.84),(.17,.80)]+[(.17+(r-.17)*i/40,.80-.10*(i/40)**1.3+.0045*math.sin(i*2.6)) for i in range(1,41)]+[(r,.68)]
    N=128;R=[[bm.verts.new((math.cos(a*math.tau/N)*x,math.sin(a*math.tau/N)*x,z)) for a in range(N)] for x,z in prof[1:]]
    for i in range(len(R)-1):
        for a in range(N):bm.faces.new((R[i][a],R[i+1][a],R[i+1][(a+1)%N],R[i][(a+1)%N]))
    me=bpy.data.meshes.new('c');bm.normal_update();bm.to_mesh(me);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(go);col.objects.link(bpy.data.objects.new('c',me))
    cyl(0,0,.95,.075,.12,ch,6,.01);cyl(0,0,.9,.13,.03,mat('#c23a2a',.7));shot('cymbal',-.9,.9,-.9,.9)
def bits():
    reset();ch=mat('#dfe4ea',.18,1);cyl(0,0,.1,.13,.1,ch,48,.035)
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,.15));o=bpy.context.object;o.scale=(.2,.032,.03);o.rotation_euler=(0,0,.6);add(o,mat('#15161a',.6));shot('screw',-.16,.16,-.16,.16)
    reset();cyl(0,0,.2,.15,.4,mat('#f5efe2',.55),48,.04);cyl(0,0,.42,.085,.08,mat('#dfe4ea',.15,1),32,.025);shot('post',-.2,.2,-.2,.2)
    reset();ch=mat('#e6ebf2',.12,1);tor(0,0,.05,.62,.085,ch);cyl(0,0,-.3,.6,.2,mat('#08060c',.9),bev=0);tor(0,0,-.08,.53,.05,mat('#8a5cff',.3,emit=2.5));shot('hole',-.75,.75,-.75,.75)
def box(x,y,z,sx,sy,sz,m,b=.03,rz=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.scale=(sx,sy,sz);o.rotation_euler=(0,0,rz);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);q=o.modifiers.new('b','BEVEL');q.width=b;q.segments=4;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
def extra():
    reset();to=mat('#f3e4bd',.55,sss=.3,bump=.35,bs=16);to2=mat('#e6cf98',.6,bump=.3,bs=18);bl=mat('#141014',.15,coat=1);lg=mat('#b98f52',.5)
    for sy in(-1,1):
        for i,(x0,dx) in enumerate(((.20,.22),(.02,.02),(-.16,-.20))):
            skin([(x0,sy*.10,.22,.035),(x0+dx*.5,sy*.30,.34,.032),(x0+dx,sy*.42,.20,.028),(x0+dx*1.3,sy*.54,.03,.02)],lg)
        skin([(.55,sy*.06,.34,.02),(.72,sy*.14,.46,.018),(.88,sy*.24,.42,.016)],lg)
    box(-.40,0,.30,.50,.44,.40,to,.07);box(-.02,0,.26,.26,.28,.28,to2,.05);box(.18,0,.26,.18,.24,.26,to,.05);box(.44,0,.32,.34,.36,.32,to,.07)
    for sy in(-1,1):ball(.53,sy*.10,.49,.055,bl);ball(.545,sy*.10-.0,.535,.016,mat('#ffffff',.2,emit=1))
    shot('ant',-.75,.95,-.62,.62)
    reset();gr=mat('#5fb81e',.25,coat=1);cyl(0,0,.1,.34,.16,mat('#dfe4ea',.15,1));cyl(0,0,.25,.27,.2,gr,64,.07)
    w=mat('#f4ffe6',.4,emit=.3)
    me=bpy.data.meshes.new('a');me.from_pydata([(0,.17,.352),(.15,0,.352),(.065,0,.352),(.065,-.15,.352),(-.065,-.15,.352),(-.065,0,.352),(-.15,0,.352)],[],[tuple(range(7))]);me.materials.append(w);col.objects.link(bpy.data.objects.new('a',me));shot('plug',-.38,.38,-.38,.38)
    for n,c in(('drop','#ffc21f'),('target','#74d62a')):
        reset();ch=mat('#dfe4ea',.16,1);p=mat(c,.2,coat=1,emit=.12);box(0,-.02,.16,.72,.12,.24,ch,.03);box(0,.075,.22,.66,.12,.36,p,.035)
        for x in(-.22,.22):cyl(x,-.11,.2,.04,.1,ch,24,.01)
        shot(n,-.4,.4,-.18,.18)
for a in sys.argv[1:]:
    if a=='extra':extra()
    if a=='heads':
        for nm,m,c in(('headL',0,0),('headLc',0,1),('headR',1,0),('headRc',1,1)):head(nm,m,c)
    if a=='tongue':tongue()
    if a=='drums':drum('kick','#d8352c',.72);drum('snare','#2f9fd0',.66);cymbal()
    if a=='bits':bits()
