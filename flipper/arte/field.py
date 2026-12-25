import bpy,sys,math,random,numpy as np
from mathutils import noise,Vector
TH=sys.argv[1];SCALE=float(sys.argv[2]) if len(sys.argv)>2 else 1;SPP=int(sys.argv[3]) if len(sys.argv)>3 else 48
rng=np.random.default_rng(7);random.seed(7)
K=1.3;XL,XO,YB,YT=-4.6,5.4,-1.6,21.3
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
col=S.collection
def smooth(a,b,x):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
# ---------- value noise (numpy)
def vn(x,y,f,seed):
    r=np.random.default_rng(seed).random((256,256));x=x*f+37.3;y=y*f+11.7
    xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);u=x-xi;v=y-yi;u=u*u*(3-2*u);v=v*v*(3-2*v)
    g=lambda a,b:r[a%256,b%256]
    return (g(xi,yi)*(1-u)+g(xi+1,yi)*u)*(1-v)+(g(xi,yi+1)*(1-u)+g(xi+1,yi+1)*u)*v
def fbm(x,y,f,seed,o=5):
    s=0;a=.5
    for i in range(o): s=s+a*vn(x,y,f*2**i,seed+i);a*=.5
    return s
# ---------- materials
def mat(name,c,rough=.7,c2=None,bump=0,bscale=20,spec=.4,trans=0,emit=0,vcol=False,metal=0,sss=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=[q for q in n if q.type=='BSDF_PRINCIPLED'][0]
    b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if 'Specular IOR Level' in b.inputs:b.inputs['Specular IOR Level'].default_value=spec
    if vcol:
        a=n.new('ShaderNodeVertexColor');a.layer_name='C';l.new(a.outputs[0],b.inputs['Base Color'])
    elif c2:
        o=n.new('ShaderNodeObjectInfo');r=n.new('ShaderNodeMixRGB');r.inputs[1].default_value=(*c,1);r.inputs[2].default_value=(*c2,1);l.new(o.outputs['Random'],r.inputs[0]);l.new(r.outputs[0],b.inputs['Base Color'])
    else: b.inputs['Base Color'].default_value=(*c,1)
    if bump:
        t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=bscale;t.inputs['Detail'].default_value=8;u=n.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.05;l.new(t.outputs[0],u.inputs['Height']);l.new(u.outputs[0],b.inputs['Normal'])
        g=n.new('ShaderNodeNewGeometry');l.new(g.outputs['Position'],t.inputs['Vector'])
    if emit: b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=emit
    return m
def lin(h):
    h=h.lstrip('#');return tuple(((int(h[i:i+2],16)/255)**2.2) for i in (0,2,4))
def mesh(name,v,f,m,cols=None,smooth_=False):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(p) for p in v],[],[tuple(int(i) for i in q) for q in f]);me.materials.append(m)
    if cols is not None:
        a=me.color_attributes.new('C','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[cols,np.ones(len(cols))].astype(np.float32).ravel())
    if smooth_: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    me.update();return me
def put(me,x,y,z=0,s=1,rz=None,rx=0,ry=0):
    o=bpy.data.objects.new(me.name,me);o.location=(x,y,z);o.scale=(s,s,s) if np.isscalar(s) else s;o.rotation_euler=(rx,ry,random.uniform(0,6.28) if rz is None else rz);col.objects.link(o);return o
# ---------- assets
def frond(L=1,n=16,w=.42,droop=.5,fold=.25):
    v=[];f=[]
    for i in range(n):
        t=(i+.5)/n;x=t*L;z=.35*math.sin(t*2.2)*L*.6-droop*t*t*L*.6
        ln=w*math.sin(math.pi*min(1,(t*.92+.1)))**.7
        for s in(-1,1):
            k=len(v);dx=.30*ln+.05;hw=.028*L
            v+=[(x-hw,0,z),(x+hw,0,z),(x+dx+.012,s*ln,z-fold*ln),(x+dx-.02,s*ln*.96,z-fold*ln)];f.append((k,k+1,k+2,k+3))
    for i in range(n):
        t0,t1=i/n,(i+1)/n;zf=lambda t:.35*math.sin(t*2.2)*L*.6-droop*t*t*L*.6+.01;k=len(v);h=.018*(1-t0*.7)
        v+=[(t0*L,-h,zf(t0)),(t1*L,-h,zf(t1)),(t1*L,h,zf(t1)),(t0*L,h,zf(t0))];f.append((k,k+1,k+2,k+3))
    return np.array(v),f
def rosette(fn,n,tilt=(0,.5),z0=0,js=.2):
    V=[];F=[];b=0
    for i in range(n):
        v,f=fn();a=i*2.39996+random.uniform(-.15,.15);s=random.uniform(1-js,1+js*.5);t=random.uniform(*tilt);v=v*s
        ct,st=math.cos(t),math.sin(t);v=np.c_[v[:,0]*ct-v[:,2]*st,v[:,1],v[:,0]*st+v[:,2]*ct];ca,sa=math.cos(a),math.sin(a)
        v=np.c_[v[:,0]*ca-v[:,1]*sa,v[:,0]*sa+v[:,1]*ca,v[:,2]+z0+i*.008];V.append(v);F+=[tuple(q+b for q in p) for p in f];b+=len(v)
    return np.concatenate(V),F
def broad(L=1,w=.26,n=7):
    v=[];f=[]
    for i in range(n+1):
        t=i/n;x=t*L;hw=w*math.sin(math.pi*min(.995,t**.8*.97+.03))**.8;z=.3*math.sin(t*2.6)*L*.7
        v+=[(x,-hw,z+hw*.35),(x,0,z-.01),(x,hw,z+hw*.35)]
        if i: k=3*i;f+=[(k-3,k,k+1,k-2),(k-2,k+1,k+2,k-1)]
    return np.array(v),f
def ico(sub,amp,fr,seed,flat=1):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub);o=bpy.context.object;me=o.data;off=Vector((seed*7.1,seed*3.3,0))
    for q in me.vertices:
        d=1+amp*(noise.noise(q.co*fr+off)+.5*noise.noise(q.co*fr*2.3+off));q.co*=d;q.co.z*=flat
    me.polygons.foreach_set('use_smooth',[amp<.3]*len(me.polygons));bpy.data.objects.remove(o);return me
def withm(me,m): me.materials.clear();me.materials.append(m);return me
PAL={'home':dict(sky='#ffdcae',sun=4.4,w1='#0c5f78',w2='#2fb8b4',sand='#e2bd82',g1='#3f7a22',g2='#1f4f1c',g3='#7a9a38',dirt='#8a6236'),
 'carib':dict(sky='#fff0d0',sun=4.6,w1='#077a9c',w2='#38d6cf',sand='#f2d8a0',g1='#4c8a2a',g2='#2a6424',g3='#9ab84a',dirt='#c79a5e'),
 'lake':dict(sky='#dfe8ff',sun=3.4,w1='#123c5a',w2='#2a7f8c',sand='#8d8a6a',g1='#3a6e3a',g2='#1d4630',g3='#6f9a54',dirt='#6a5238'),
 'shroom':dict(sky='#c8b8ff',sun=2.3,w1='#102a2a',w2='#1f5a50',sand='#4a4030',g1='#2c5a2c',g2='#16341f',g3='#5a7a34',dirt='#4a3524')}[TH]
G=[mat('leafA',lin('#4f9a2c'),.45,lin('#2f7a26'),spec=.5),mat('leafB',lin('#7fae35'),.45,lin('#3f8f3a'),spec=.5),mat('leafC',lin('#1f6a3a'),.4,lin('#2f8a5a'),spec=.5)]
if TH=='shroom': G=[mat('leafA',lin('#2f6a34'),.5,lin('#1c4a30')),mat('leafB',lin('#4f7a2c'),.5,lin('#2a5a3a')),mat('leafC',lin('#1f5a50'),.4,lin('#2a6a40'))]
if TH=='lake': G=[mat('leafA',lin('#3f8a3a'),.45,lin('#2a6a3a')),mat('leafB',lin('#6a9a3a'),.45,lin('#3a7a4a')),mat('leafC',lin('#1f6a4a'),.4,lin('#2f7a6a'))]
PALMS=[mesh('palm%d'%i,*rosette(lambda:frond(1,24,.17+.02*i,.9,.5),9+i,(-.25,.4),0,.25),G[i%2]) for i in range(3)]
FERN=[mesh('fern%d'%i,*rosette(lambda:frond(1,14,.2,.5),9,(.1,.5)),G[i]) for i in range(3)]
BROAD=[mesh('broad%d'%i,*rosette(lambda:broad(1,.2+.05*i),9+i,(.15,.7)),G[i],smooth_=True) for i in range(3)]
ROCK=[withm(ico(4,.55,1.1,i,.6),mat('rock%d'%i,lin('#8b8478') if TH!='shroom' else lin('#4d4f4a'),.9,lin('#6a655c') if TH!='shroom' else lin('#343a36'),.6,6)) for i in range(4)]
WOOD=mat('wood',lin('#9a6a3c') if TH!='shroom' else lin('#5a3c24'),.65,lin('#6f4524') if TH!='shroom' else lin('#3c2818'),.5,9)
TRUNK=mat('trunk',lin('#7a5a3a'),.8,None,.6,12)
ROPE=mat('rope',lin('#d8bd86'),.9,None,.5,40)
FLOW=[mat('fl%d'%i,lin(c),.5,emit=.05) for i,c in enumerate(['#ff6fa5','#ffd23c','#ffffff','#c98bff'])]
# ---------- terrain
N=(340,600);gx=np.linspace((XL-1)*K,(XO+1)*K,N[0]);gy=np.linspace(YB-1.4,YT+1.2,N[1]);X,Y=np.meshgrid(gx,gy,indexing='ij');LX=X/K
n1=fbm(X,Y,.35,3)-.5;n2=fbm(X,Y,1.6,9)-.5;n3=fbm(X,Y,6,21)-.5
edge=np.minimum(LX-XL,XO-LX)
if TH=='home':
    sh=3.15+.25*np.sin(LX*1.1+.4)+1.1*n1+.10*np.abs(LX)**1.15      # shoreline
    h=np.clip((Y-sh)*.17,-.9,.32)
    lag=np.hypot((LX+4.1)/1.5,(Y-19.9)/1.7)+n1*.5;h=np.minimum(h,np.clip((lag-1)*.6,-.5,.4))
elif TH=='carib':
    isl=np.minimum.reduce([np.hypot((LX-.15)/3.0,(Y-12.9)/2.9),np.hypot((LX+4.6)/1.5,(Y-6)/4),np.hypot((LX-5)/1.6,(Y-9)/7),np.hypot((LX+.3)/3.2,(Y-18.6)/1.9),np.hypot((LX-.0)/2.4,(Y-4.7)/1.3)])
    h=np.clip((1-isl+n1*.9)*.55,-.8,.3)
elif TH=='lake':
    isl=np.minimum.reduce([np.hypot((LX-.15)/2.9,(Y-12.9)/2.8),np.hypot((LX+5.0)/1.5,(Y-11)/13),np.hypot((LX-5.6)/1.5,(Y-11)/13),np.hypot((LX)/4,(Y-21.8)/1.8)])
    h=np.clip((1-isl+n1*.8)*.5,-.9,.3)
else:
    h=.18+.25*n1;pond=np.hypot(LX/2.6,(Y-1.0)/1.7)+n1*.7;h=np.minimum(h,np.clip((pond-1)*.6,-.6,.4))
Z=h+.05*n2+.02*n3
c=lambda q:np.array(lin(PAL[q]))
A=lambda m:m[...,None]
grass=c('g1')*A(1-smooth(-.12,.18,n1+.5*n2))+c('g3')*A(smooth(-.12,.18,n1+.5*n2));grass=grass*A(.75+.6*(n3+.5)*.9);grass=grass*A(1-.35*smooth(0,.25,-n2))+c('g2')*A(.35*smooth(0,.25,-n2))
sand=c('sand')*A(.86+.5*(n3)+.25*n2)
wet=c('sand')*A(.5*np.ones_like(h))
sand=wet*A(1-smooth(-.02,.05,Z))+sand*A(smooth(-.02,.05,Z))
hi={'home':(.17,.27),'carib':(.2,.3),'lake':(.1,.2),'shroom':(-1,-.5)}[TH]
gm=smooth(hi[0],hi[1],h+.12*n2+.05*n3)
cl=np.maximum(1-smooth(.75,1.25,np.hypot((LX-.1)/1.5,(Y-8.4)/3.2)+.8*n2),0)*.8                      # trodden clearing
if TH=='home' or TH=='shroom': gm=gm*(1-cl*.75)
ground=sand if TH!='shroom' else c('dirt')*A(.8+.7*n3+.4*n2)
base=ground if TH!='home' else sand*A(1-smooth(5.2,7,Y))+(c('dirt')*A(.95+.6*n3+.3*n2))*A(smooth(5.2,7,Y))
C=base*A(1-gm)+grass*A(gm);C=np.clip(C,0.002,1)
idx=np.arange(N[0]*N[1]).reshape(N);F=np.stack([idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]],-1).reshape(-1,4)
g=mesh('ground',np.stack([X,Y,Z],-1).reshape(-1,3),F,mat('ground',(1,1,1),.92,vcol=True,bump=.35,bscale=14,spec=.15),C.reshape(-1,3),True);put(g,0,0,rz=0)
def hz(x,y):
    i=min(N[0]-1,max(0,int((x*K-gx[0])/(gx[1]-gx[0]))));j=min(N[1]-1,max(0,int((y-gy[0])/(gy[1]-gy[0]))));return Z[i,j],gm[i,j],h[i,j]
# ---------- water: coloured by depth, with foam
wz=-.02;dep=np.clip((wz-Z)/.75,0,1);foam=smooth(.10,.0,np.abs(dep-.045+.05*n2))*(dep>0)*.9+smooth(.05,0,np.abs(dep-.2+.10*n2))*.35*(n3>-.05)*(dep>0)
wc=c('w2')*A((1-dep)**1.3)+c('w1')*A(1-(1-dep)**1.3);cau=np.clip(1-np.abs(fbm(X+n1*2,Y+n2,1.4,55,3)-.44)*16,0,1);wc=wc*A(1+.55*cau*(1-dep*.6));wc=wc*A(1-np.clip(foam,0,1))+np.array([.9,.95,.92])*A(np.clip(foam,0,1))
ripple=.018*(fbm(X,Y,3,71,3)-.5)*4*.35
WV=np.stack([X,Y,wz+ripple],-1).reshape(-1,3);wm=mat('water',(1,1,1),.12,vcol=True,bump=.12,bscale=5,spec=.6)
al=np.clip(dep*4+.15,0,.97)*(Z<wz+.02)
wm.node_tree.nodes['Principled BSDF' if 'Principled BSDF' in wm.node_tree.nodes else [q.name for q in wm.node_tree.nodes if q.type=='BSDF_PRINCIPLED'][0]]
me=mesh('water',WV,F,wm,np.clip(wc,0,1).reshape(-1,3),True);a2=me.color_attributes.new('Al','FLOAT_COLOR','POINT');a2.data.foreach_set('color',np.repeat(al.reshape(-1,1),4,1).astype(np.float32).ravel())
nt=wm.node_tree;va=nt.nodes.new('ShaderNodeVertexColor');va.layer_name='Al';bs=[q for q in nt.nodes if q.type=='BSDF_PRINCIPLED'][0];nt.links.new(va.outputs[0],bs.inputs['Alpha']);put(me,0,0,rz=0)
# ---------- grass blades in one mesh
def blades(n,ymin,ymax,hgt,colr,where):
    x=rng.uniform(XL-.3,XO+.3,n*3);y=rng.uniform(ymin,ymax,n*3);i=np.clip(((x*K-gx[0])/(gx[1]-gx[0])).astype(int),0,N[0]-1);j=np.clip(((y-gy[0])/(gy[1]-gy[0])).astype(int),0,N[1]-1)
    k=(rng.random(n*3)<gm[i,j]*where(x,y));x,y,i,j=x[k][:n],y[k][:n],i[k][:n],j[k][:n];m=len(x);z=Z[i,j];a=rng.uniform(0,6.28,m);l=hgt*rng.uniform(.5,1.2,m);w=.018*rng.uniform(.8,1.4,m);b=rng.uniform(0,6.28,m);le=l*rng.uniform(.3,.9,m)
    P=np.stack([np.stack([x*K-np.cos(a)*w,y-np.sin(a)*w,z],-1),np.stack([x*K+np.cos(a)*w,y+np.sin(a)*w,z],-1),np.stack([x*K+np.cos(b)*le,y+np.sin(b)*le,z+l],-1)],1).reshape(-1,3)
    cc=(np.array(lin(colr[0]))+(np.array(lin(colr[1]))-np.array(lin(colr[0])))*rng.random((m,1)));cc=np.stack([cc*.45,cc*.45,cc*1.25],1).reshape(-1,3)
    put(mesh('blades',P,np.arange(3*m).reshape(-1,3),mat('blade',(1,1,1),.6,vcol=True,spec=.25),cc),0,0,rz=0)
dm=lambda x,y:np.hypot((x-.15)*K,y-12.95)
blades(90000,3,21.5,.11,{'home':('#4f8a2a','#9ab84a'),'carib':('#5a9a34','#b0c65a'),'lake':('#3f7a3a','#86a85a'),'shroom':('#2f5a2c','#6a8a3a')}[TH],lambda x,y:(dm(x,y)>2.6)*(.35+.65*(np.abs(x)>1.6)))
# ---------- wooden stage under the drums
cx,cy,Rr=.15*K,12.95,2.62
import bmesh
def box(sx,sy,sz,m,bev=.02):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);
    for v in bm.verts:v.co=Vector((v.co.x*sx,v.co.y*sy,v.co.z*sz))
    bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bev,segments=2,affect='EDGES');me=bpy.data.meshes.new('box');bm.to_mesh(me);bm.free();me.materials.append(m);return me
if True:
    w=.29;n=int(2*Rr/w)
    for i in range(n+1):
        yy=-Rr+i*w+w/2
        if abs(yy)>=Rr:continue
        hw=math.sqrt(Rr*Rr-yy*yy);cut=random.uniform(-.6,.6)*hw
        for a,b in((-hw,cut-.012),(cut+.012,hw)):
            if b-a>.1:put(box(b-a,w-.025,.12,WOOD),cx+(a+b)/2,cy+yy,.34+random.uniform(-.008,.008),rz=random.uniform(-.004,.004))
    bpy.ops.mesh.primitive_torus_add(major_radius=Rr+.02,minor_radius=.085,major_segments=96,minor_segments=10,location=(cx,cy,.42));bpy.context.object.data.materials.append(ROPE)
    for i in range(16):
        a=i*math.tau/16;bpy.ops.mesh.primitive_cylinder_add(radius=.13,depth=.6,location=(cx+math.cos(a)*(Rr+.03),cy+math.sin(a)*(Rr+.03),.25));o=bpy.context.object;o.data.materials.append(TRUNK)
# ---------- boardwalks: orbit lane (left) and shooter lane (right)
def walk(x0,x1,y0,y1):
    y=y0
    while y<y1:
        w=random.uniform(.24,.34);put(box((x1-x0)*K*random.uniform(.94,1),w-.03,.09,WOOD),(x0+x1)/2*K+random.uniform(-.02,.02),y+w/2,.43+random.uniform(-.012,.012),rz=random.uniform(-.02,.02));y+=w
walk(4.66,5.4,-1.7,16.4);walk(-4.55,-3.62,9.2,16.6)
# ---------- scatter
def ok(x,y,r=0):
    if math.hypot((x-.15)*K,y-12.95)<2.9+r:return False
    if x>4.45-r*.7 and y<16.8:return False
    if x<-3.45+r*.7 and 8.9<y<16.8:return False
    if abs(x)<2.2 and 2.6<y<9.6:return False          # calm middle, so the ball reads well
    if -2.3<x<4.0 and 16.2<y<19.1 :return False       # note lanes
    return True
def scat(ms,n,y0,y1,s,need=.4,r=.3,zz=0,pref=None):
    k=t=0
    while k<n and t<n*60:
        t+=1;x=random.uniform(XL-.2,XO+.2);y=random.uniform(y0,y1)
        if pref and random.random()>pref(x,y):continue
        z,gg,hh=hz(x,y)
        if gg<need or not ok(x,y,r):continue
        put(random.choice(ms),x*K,y,z+zz,random.uniform(*s));k+=1
sides=lambda x,y:.12+.88*float(smooth(1.8,3.6,abs(x-.2)))
if TH in('home','carib','lake'):
    scat(BROAD,{'home':120,'carib':50,'lake':60}[TH],5,21.6,(.45,.95),.5,.35,0,sides)
    scat(FERN,{'home':150,'carib':60,'lake':110}[TH],5,21.6,(.35,.8),.5,.25,0,sides)
    for x,y,s in {'home':[(-3.9,18.4,1.5),(-2.7,20.6,1.35),(4.75,18.9,1.5),(3.4,20.9,1.25),(5.0,20.9,1.4),(-4.5,7.2,1.35),(4.3,7.4,1.3),(-3.0,9.6,.95),(-.6,20.9,1.0),(3.9,11.0,1.0),(1.2,20.7,.9),(-4.3,4.6,.95),(4.25,4.2,.9)],
      'carib':[(-4.3,6.4,1.5),(4.3,7.6,1.4),(4.0,12.6,1.2),(-.9,19.7,1.2),(1.9,19.9,1.3),(-3.6,4.2,1.1),(3.9,4.1,1.1),(-2.6,19.0,1.0),(4.6,18.6,1.3)],
      'lake':[(-4.3,19.5,1.3),(4.5,19.5,1.4),(4.2,8,1.1),(-4.4,6.6,1.2)]}[TH]:
        z=hz(x,y)[0];put(random.choice(PALMS),x*K,y,max(z,0)+1.1,s)
        bpy.ops.mesh.primitive_cylinder_add(radius=.09*s,depth=1.3,location=(x*K,y,max(z,0)+.5));bpy.context.object.data.materials.append(TRUNK)
FL=mesh('flower',*rosette(lambda:broad(.09,.035,3),6,(.2,.4)),FLOW[0])
FLS=[]
for m in FLOW:
    q=FL.copy();q.materials.clear();q.materials.append(m);FLS.append(q)
scat(FLS,{'home':260,'carib':90,'lake':160,'shroom':60}[TH],4,21.4,(.8,1.6),.5,-.1,.1)
def rocks(L):
    for x,y,s in L: put(random.choice(ROCK),x*K,y,max(hz(x,y)[0],-.1),s)
if TH=='home': rocks([(-4.4,3.0,.5),(-3.95,2.5,.32),(-4.6,2.2,.42),(4.2,2.7,.42),(4.45,2.2,.3),(-3.1,20.2,.3),(-3.3,18.9,.35),(-3.0,19.2,.22),(2.9,8.9,.22),(-2.9,6.1,.25),(3.0,20.0,.35),(-2.35,10.6,.22),(3.1,.2,.25),(-3.2,.4,.3)])
if TH=='carib': rocks([(-3.2,8.8,.35),(2.8,8.6,.3),(-3.1,16.3,.3),(3.2,2.2,.4),(-3.4,1.6,.35),(4.0,16.8,.35)])
if TH=='lake':
    rocks([(-3.4,4.0,.4),(3.5,3.6,.4),(-3.3,9.0,.35),(3.2,9.3,.35),(-2.9,17.0,.35),(-3.7,1.5,.35),(3.9,1.2,.45),(3.6,17.6,.3)])
    pv=[(0,0,0)]+[(math.cos(a),math.sin(a),.03*math.sin(a*5)+.03) for a in np.linspace(.3,6.1,28)];pf=[(0,i,i+1) for i in range(1,28)]
    PAD=mesh('pad',np.array(pv),pf,mat('pad',lin('#4fa03e'),.35,lin('#2f7a3a'),spec=.6),smooth_=True);LOT=mesh('lotus',*rosette(lambda:broad(.3,.09,4),14,(.3,1.0)),mat('lotus',lin('#ff9ad0'),.4,lin('#ffe0f0'),emit=.05),smooth_=True)
    k=0
    while k<95:
        x=random.uniform(XL,XO);y=random.uniform(-1.4,21);z,_,hh=hz(x,y)
        if hh>-.12 or(abs(x)<1.7 and 2.8<y<9.4 and random.random()<.8):continue
        s=random.uniform(.16,.42);put(PAD,x*K,y,.0+k*.0004,s);k+=1
        if random.random()<.22:put(LOT,x*K,y,.03,random.uniform(.6,1.1))
if TH=='carib':
    st=[];sf=[]
    for i in range(10):
        a=i*math.pi/5;r=.42 if i%2 else 1;st.append((math.cos(a)*r,math.sin(a)*r,.02))
    st.append((0,0,.22));sf=[(i,(i+1)%10,10) for i in range(10)];SF=mesh('star',np.array(st),sf,mat('star',lin('#ff7a3c'),.7,lin('#ff5a5a'),.6,30))
    for x,y in [(-1.6,9.0),(1.9,8.0),(-2.2,4.0),(2.3,5.0),(-2.4,18.2),(3.4,14.7),(-2.7,11.2),(.4,2.8)]:put(SF,x*K,y,max(hz(x,y)[0],-.35)+.03,random.uniform(.16,.26))
    CO=[mat('cor%d'%i,lin(q),.6,None,.8,14) for i,q in enumerate(['#ff6f7a','#ffb04a','#b06aff'])]
    for i in range(46):
        x=random.uniform(XL,XO);y=random.uniform(-1.4,20)
        if hz(x,y)[2]>-.2 or(abs(x)<1.8 and y>2.5 and y<9.5):continue
        q=ico(3,.8,2.2,i,.6);withm(q,random.choice(CO));put(q,x*K,y,-.12,random.uniform(.12,.3))
if TH=='shroom':
    scat(FERN,230,1,21.6,(.35,.85),-1,.2,0,sides);scat(BROAD,70,2,21.6,(.35,.7),-1,.3,0,sides);rocks([(-3.4,3,.4),(3.6,2.7,.4),(3.0,8.8,.3),(-3.1,8.4,.3),(-3.4,19.6,.45),(3.9,19.8,.45),(1.9,1.0,.25)])
    stem=mat('stem',lin('#e8dcc0'),.7);dot=mat('dot',lin('#fff6e0'),.6,emit=.15)
    def shroom(x,y,s,cc):
        z=hz(x,y)[0]
        bpy.ops.mesh.primitive_cylinder_add(radius=.22*s,depth=.8*s,location=(x*K,y,z+.4*s));bpy.context.object.data.materials.append(stem)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=20,radius=s,location=(x*K,y,z+.7*s));o=bpy.context.object;o.scale=(1,1,.55);o.data.materials.append(cc);bpy.ops.object.shade_smooth()
        for i in range(17):
            e=math.acos(1-(i+.5)/17*.85);a=i*2.4;rr=s*random.uniform(.07,.15);bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,radius=rr,location=(x*K+math.sin(e)*math.cos(a)*s,y+math.sin(e)*math.sin(a)*s,z+.7*s+math.cos(e)*s*.55));q=bpy.context.object;q.scale=(1,1,.4);q.rotation_euler=(0,e*.7,a);q.data.materials.append(dot);bpy.ops.object.shade_smooth()
    CC=[mat('cap%d'%i,lin(q),.3,None,spec=.6,emit=.12) for i,q in enumerate(['#d8301f','#e88a22','#9a4fe0','#2fa8a0'])]
    for x,y,s in[(-4.1,19.3,.95),(-3.0,20.6,.6),(4.5,19.2,1.0),(3.3,20.7,.65),(-4.1,7.1,.75),(4.0,7.2,.8),(-2.8,9.2,.42),(3.1,10.6,.4),(-4.2,4.2,.5),(4.2,4.0,.55),(-2.6,7.0,.33),(2.9,8.2,.36),(.8,20.6,.5),(-1.3,20.7,.42),(-2.4,16.1,.3),(3.9,17.0,.5),(-1.9,3.0,.28),(2.3,2.5,.3)]:shroom(x,y,s,random.choice(CC))
    gl=mat('glow',lin('#c8ff6a'),.5,emit=9)
    for i in range(70):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=random.uniform(.015,.035),location=(random.uniform(XL,XO)*K,random.uniform(-1,21),random.uniform(.5,.9)));bpy.context.object.data.materials.append(gl)
# ---------- light & camera
sun=bpy.data.lights.new('sun','SUN');sun.energy=PAL['sun'];sun.color=(1,.86,.66) if TH in('home','carib') else (.9,.92,1);sun.angle=.03;so=bpy.data.objects.new('sun',sun);so.rotation_euler=(math.radians(-38),math.radians(-36),0);so.rotation_euler=Vector((.62,-.55,-.8)).to_track_quat('-Z','Y').to_euler();col.objects.link(so)
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;bg=[q for q in W.node_tree.nodes if q.type=='BACKGROUND'][0];bg.inputs[0].default_value=(*([.42,.60,.95] if TH!='shroom' else [.35,.35,.8]),1);bg.inputs[1].default_value=.75 if TH!='shroom' else .6
cam=bpy.data.cameras.new('c');cam.type='ORTHO';co=bpy.data.objects.new('c',cam);co.location=((XL+XO)/2*K,(YB+YT)/2,30);col.objects.link(co);S.camera=co
RW=int(1248*SCALE);RH=int(RW*(YT-YB)/((XO-XL)*K));cam.ortho_scale=YT-YB
R=S.render;R.engine='CYCLES';R.resolution_x=RW;R.resolution_y=RH;R.resolution_percentage=100;S.cycles.device='CPU';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.05;S.cycles.max_bounces=5;S.cycles.transparent_max_bounces=6
S.view_settings.view_transform='AgX' if TH!='x' else 'Standard'
try:S.view_settings.look='AgX - Medium High Contrast'
except Exception as e:print(e)
R.image_settings.file_format='PNG';R.filepath=f'/home/claude/art/{TH}.png';bpy.ops.render.render(write_still=True);print('DONE',TH,RW,RH)
