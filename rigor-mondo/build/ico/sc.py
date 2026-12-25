import bpy,bmesh,math,sys,random
from mathutils import Vector as V,Matrix
W,H=440,400
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.max_bounces=4;s.cycles.transparent_max_bounces=4
    s.render.resolution_x=W;s.render.resolution_y=H;s.render.threads_mode='FIXED';s.render.threads=2
    s.view_settings.view_transform='AgX'
    try:s.view_settings.look='AgX - Medium High Contrast'
    except Exception:pass
    s.render.image_settings.file_format='PNG';s.render.use_persistent_data=True
    return s
def lin(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return[(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4)for x in c]+[1]
def mat(name,col,rough=.5,metal=0,coat=0,sheen=0,emit=None,es=0,bump=None):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;b=next(x for x in n if x.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=lin(col);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.12;b.inputs['Sheen Weight'].default_value=sheen
    if emit:b.inputs['Emission Color'].default_value=lin(emit);b.inputs['Emission Strength'].default_value=es
    if bump:
        t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=bump[0];t.inputs['Detail'].default_value=6;bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump[1];bp.inputs['Distance'].default_value=bump[2]
        c=n.new('ShaderNodeTexCoord');L=m.node_tree.links;L.new(c.outputs['Object'],t.inputs['Vector']);L.new(t.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    return m
def bsdf(m):return next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
def obj(name,verts,faces,m=None,smooth=True,sub=0):
    me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces);me.validate();bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o)
    if m:me.materials.append(m)
    if smooth:
        for p in me.polygons:p.use_smooth=True
    if sub:q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=sub
    return o
def lathe(name,prof,m,n=72,ax='z',sub=0):
    v=[];f=[];k=len(prof)
    for i in range(n):
        a=i/n*math.tau
        for r,z in prof:v.append((r*math.cos(a),r*math.sin(a),z) if ax=='z' else (z,r*math.cos(a),r*math.sin(a)))
    for i in range(n):
        for j in range(k-1):f.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+j+1,i*k+j+1))
    o=obj(name,v,f,m,True,sub);bv=o.modifiers.new('e','EDGE_SPLIT');bv.split_angle=math.radians(50);return o
def tube(name,pts,r,m,cyc=False,res=10):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=6;c.resolution_u=res;s=c.splines.new('NURBS' if len(pts)>3 else 'POLY');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts):
        p.co=(*q[:3],1);p.radius=q[3] if len(q)>3 else 1
    s.use_cyclic_u=cyc;s.use_endpoint_u=True;s.order_u=4;c.use_fill_caps=True
    o=bpy.data.objects.new(name,c);bpy.context.collection.objects.link(o);c.materials.append(m);return o
def prim(fn,m,sub=0,smooth=True,**k):
    getattr(bpy.ops.mesh,'primitive_'+fn+'_add')(**k);o=bpy.context.active_object;o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons:p.use_smooth=True
    if sub:q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=sub
    return o
def par(objs):
    e=bpy.data.objects.new('piv',None);bpy.context.collection.objects.link(e)
    for o in objs:o.parent=e
    return e
def area(loc,to,size,power,col):
    l=bpy.data.lights.new('l','AREA');l.size=size;l.energy=power;l.color=lin(col)[:3];o=bpy.data.objects.new('l',l);o.location=loc;o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(o);return o
def cam(loc,to,lens,f,focus):
    c=bpy.data.cameras.new('c');c.lens=lens;c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=focus;o=bpy.data.objects.new('c',c);o.location=loc;o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.collection.objects.link(o);bpy.context.scene.camera=o
def world(top,hor,st=1):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;n=w.node_tree.nodes;L=w.node_tree.links;bg=next(x for x in n if x.type=='BACKGROUND');bg.inputs[1].default_value=st
    c=n.new('ShaderNodeTexCoord');s=n.new('ShaderNodeSeparateXYZ');r=n.new('ShaderNodeValToRGB');L.new(c.outputs['Generated'],s.inputs[0]);L.new(s.outputs[2],r.inputs[0]);L.new(r.outputs[0],bg.inputs[0])
    e=r.color_ramp.elements;e[0].position=.02;e[0].color=lin(hor);e[1].position=.42;e[1].color=lin(top)
def grass():
    m=mat('gr','#3f9a35',.9);n=m.node_tree.nodes;L=m.node_tree.links;t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1.2;r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin('#1d6b22');r.color_ramp.elements[1].color=lin('#58b63e');r.color_ramp.elements[0].position=.35;r.color_ramp.elements[1].position=.65
    c=n.new('ShaderNodeTexCoord');L.new(c.outputs['Object'],t.inputs['Vector']);L.new(t.outputs[0],r.inputs[0]);L.new(r.outputs[0],bsdf(m).inputs['Base Color'])
    g=prim('plane',m,size=80,location=(0,0,0))
    # fili d'erba veri vicino all'oggetto
    random.seed(4);v=[];f=[]
    for i in range(26000):
        x=random.uniform(-4.2,4.2);y=random.uniform(-2.6,4.5);a=random.uniform(0,math.tau);h=random.uniform(.07,.17);w=.011;dx,dy=math.cos(a)*w,math.sin(a)*w;bx,by=random.gauss(0,.05),random.gauss(0,.05);k=len(v)
        v+=[(x-dx,y-dy,0),(x+dx,y+dy,0),(x+dx*.6+bx*.5,y+dy*.6+by*.5,h*.6),(x-dx*.6+bx*.5,y-dy*.6+by*.5,h*.6),(x+bx,y+by,h)];f+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
    obj('blades',v,f,m);return m
def stands(y=24,hues=('#f4c534','#e8504a','#7fe3ef','#ffffff','#5a78e6','#91E51C','#24306a'),n=3600):
    base=mat('st','#28305f',.9);b=prim('cube',base,smooth=False,size=1,location=(0,y+5.2,2.6),scale=(90,13,.3));b.rotation_euler=(.50,0,0)
    prim('cube',mat('wl','#e9ecf8',.6),smooth=False,size=1,location=(0,y-1.2,.35),scale=(90,.3,.9))
    for i,c in enumerate(['#91E51C','#ff6a1f','#3f6bff','#ffd84a','#ff4f8b','#35c9c0']*4):prim('cube',mat('ad%d'%i,c,.5,emit=c,es=.25),smooth=False,size=1,location=(-34+i*3,y-1.4,.4),scale=(2.7,.1,.72))
    random.seed(7);src=[]
    for i,c in enumerate(hues):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=8,ring_count=6,radius=.2,location=(0,-99,0));o=bpy.context.active_object;o.data.materials.append(mat('p%d'%i,c,.8,emit=c,es=.2));src.append(o.data)
    for i in range(n):
        r=random.randrange(17);o=bpy.data.objects.new('t',random.choice(src));o.location=(random.uniform(-16,16),y+r*.62,.95+r*.335+random.uniform(-.05,.08));o.scale=(1,1,1.3);bpy.context.collection.objects.link(o)
    wh=mat('fl','#ffffff',.5,emit='#fff3d6',es=30);roof=mat('rf','#cfd4ea',.6);q=prim('cube',roof,smooth=False,size=1,location=(0,y+10,8.6),scale=(90,5,.25));q.rotation_euler=(-.12,0,0)
    for x in(-10.5,10.5):
        prim('cylinder',base,radius=.14,depth=16,location=(x,y+11,6))
        for a in range(4):
            for c in range(3):prim('uv_sphere',wh,radius=.24,segments=12,ring_count=8,location=(x+(a-1.5)*.66,y+10.6,11+c*.62))
    # montagna dell'isola dietro lo stadio
    prim('cone',mat('mt','#7a5a86',.95),smooth=True,vertices=9,radius1=17,depth=15,location=(-9,y+42,7));prim('cone',mat('mt2','#8f6a80',.95),smooth=True,vertices=8,radius1=13,depth=10,location=(15,y+46,5))
def ball(r=.62,loc=(0,0,.62)):
    # pallone vero: icosaedro tronco gonfiato, cuciture incise
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1);o=bpy.context.active_object;me=o.data;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.bevel(bm,geom=bm.verts[:],offset=100/3,offset_type='PERCENT',affect='VERTICES',segments=1,profile=.5)
    A=mat('bw','#fbfbf8',.32,coat=.6);B=mat('bb','#1c2350',.3,coat=.6);me.materials.clear();me.materials.append(A);me.materials.append(B)
    bmesh.ops.dissolve_limit(bm,angle_limit=.01,verts=bm.verts[:],edges=bm.edges[:]);bmesh.ops.split_edges(bm,edges=bm.edges[:])
    for f in bm.faces:f.material_index=1 if len(f.verts)==5 else 0;f.smooth=True
    r1=bmesh.ops.inset_individual(bm,faces=bm.faces[:],thickness=.035,depth=.0);bm.to_mesh(me);bm.free()
    for f in me.polygons:f.use_smooth=True
    q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=4;q.subdivision_type='SIMPLE';c=o.modifiers.new('c','CAST');c.factor=1;c.radius=1;c.use_radius_as_size=False
    sol=o.modifiers.new('w','SOLIDIFY');sol.thickness=.0
    o.scale=(r,r,r);o.location=loc;return o
