import bpy,math,sys,bmesh,random
from mathutils import Vector
S=bpy.context.scene;bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def mat(n,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    for a,v in k.items():
        a=a.replace('_',' ')
        for q in b.inputs:
            if q.name.lower()==a.lower():q.default_value=v
    return m
def obj(n,bm,m,sm=True):
    me=bpy.data.meshes.new(n);bm.to_mesh(me);o=bpy.data.objects.new(n,me);S.collection.objects.link(o);me.materials.append(m)
    for p in me.polygons:p.use_smooth=sm
    return o
# section: rounded hexagon (r = flat distance) blending to a circle at the neck. t=0 hexagon, 1 circle
N=192
def sect(r,t,cr=.22):
    out=[]
    for i in range(N):
        a=2*math.pi*i/N;d=(a+math.pi/6)%(math.pi/3)-math.pi/6
        h=r/math.cos(d);p=14;h=r*sum(max(0,math.cos(a-k*math.pi/3))**p for k in range(6))**(-1/p)  # soft corners
        q=h*(1-t)+r*1.0*t;out.append((q*math.cos(a-math.pi/2),q*math.sin(a-math.pi/2)))
    return out
def loft(rows,cap0=True,cap1=True):
    bm=bmesh.new();R=[]
    for r,z,t in rows:R.append([bm.verts.new((x,y,z)) for x,y in sect(r,t)])
    for a,b in zip(R,R[1:]):
        for i in range(N):bm.faces.new((a[i],a[(i+1)%N],b[(i+1)%N],b[i]))
    if cap0:bm.faces.new(list(reversed(R[0])))
    if cap1:bm.faces.new(R[-1])
    bm.normal_update();return bm
def ease(a,b,n):return [a+(b-a)*(.5-.5*math.cos(math.pi*i/n)) for i in range(n+1)]
H=1.02;W=.42
outer=[(W-.07,0,0),(W-.035,.006,0),(W-.012,.022,0),(W,.055,0),(W,.07,0),(W,H-.20,0),(W-.006,H-.17,.05)]+[(W-.006-(W-.006-.315)*k/8,H-.17+.13*math.sin(k/8*1.57),.05+.95*k/8) for k in range(1,9)]+[(.315,H,1),(.315,H+.10,1)]
g=.028
inner=[(r-g,max(z,.045)+ (0 if z>.06 else 0),t) for r,z,t in outer if z>=.055]
inner=[(W-.09,.045,0),(W-.05,.052,0)]+inner
glass=mat('glass',Base_Color=(1,1,1,1),Roughness=.0,IOR=1.46,Transmission_Weight=1)
bm=loft(outer,True,False);bi=loft(inner,True,False)
bmesh.ops.reverse_faces(bi,faces=bi.faces[:]);me=bpy.data.meshes.new('x');bi.to_mesh(me);bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6)
G=obj('glass',bm,glass)
# honey: slightly into the glass so there is no air gap
hon=bpy.data.materials.new('honey');hon.use_nodes=True;nt=hon.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(1,.93,.80,1);b.inputs['Roughness'].default_value=.02;b.inputs['IOR'].default_value=1.49;b.inputs['Transmission Weight'].default_value=1
v=nt.nodes.new('ShaderNodeVolumeAbsorption');v.inputs['Color'].default_value=(1.0,.845,.12,1);v.inputs['Density'].default_value=3.4;nt.links.new(v.outputs[0],nt.nodes['Material Output'].inputs['Volume'])
top=H-.075;hr=[(r+.003,z,t) for r,z,t in inner if z<top];obj('honey',loft(hr+[(hr[-1][0],top,hr[-1][2])]),hon)
# lid
gold=mat('lid',Base_Color=(.035,.03,.026,1),Metallic=.0,Roughness=.32,Coat_Weight=.6,Coat_Roughness=.12)
R0=.355;L=[(R0-.02,H+.012,1),(R0,H+.02,1),(R0,H+.165,1),(R0-.006,H+.18,1),(R0-.022,H+.19,1),(R0-.05,H+.192,1),(R0-.06,H+.186,1),(.001,H+.186,1)];obj('lid',loft(L,False,True),gold)
# label on the front, follows the glass
lm=bpy.data.materials.new('label');lm.use_nodes=True;nt=lm.node_tree;b=nt.nodes['Principled BSDF'];im=nt.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load('/tmp/hon/t/label.png');nt.links.new(im.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.62
bm=bmesh.new();uv=bm.loops.layers.uv.new();sc=sect(W+.0025,0);half=36;idx=[(i)%N for i in range(-half,half+1)];z0,z1=.185,.70
# arc length for uv
pts=[sc[i] for i in idx];s=[0]
for a,b_ in zip(pts,pts[1:]):s.append(s[-1]+math.dist(a,b_))
va=[bm.verts.new((x,y,z0)) for x,y in pts];vb=[bm.verts.new((x,y,z1)) for x,y in pts]
k=(z1-z0)*900/560;c=s[-1]/2
for i in range(len(pts)-1):
    u0,u1=(s[i]-c)/k+.5,(s[i+1]-c)/k+.5
    if u0<-.001 or u1>1.001:continue
    f=bm.faces.new((va[i],va[i+1],vb[i+1],vb[i]))
    for l,u in zip(f.loops,[(u0,0),(u1,0),(u1,1),(u0,1)]):l[uv].uv=u
bmesh.ops.delete(bm,geom=[q for q in bm.verts if not q.link_faces],context='VERTS');LB=obj('label',bm,lm);md=LB.modifiers.new('s','SOLIDIFY');md.thickness=.004;md.offset=1
# camera: the jar sits in the lower middle of a tall frame
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.angle=math.radians(24);co.location=(0,-6.6,1.05);tg=Vector((0,0,.86));co.rotation_euler=(tg-co.location).to_track_quat('-Z','Y').to_euler()
S.render.engine='CYCLES';C=S.cycles;C.device='CPU';C.use_denoising=True;C.max_bounces=14;C.transmission_bounces=14;C.transparent_max_bounces=14;C.glossy_bounces=6;C.diffuse_bounces=3;C.caustics_refractive=True;C.caustics_reflective=False;C.blur_glossy=.4;C.sample_clamp_indirect=8
S.render.resolution_x=1080;S.render.resolution_y=1920;S.view_settings.view_transform='Khronos PBR Neutral';S.render.image_settings.file_format='PNG';S.render.threads_mode='AUTO';S.render.use_persistent_data=True
wd=bpy.data.worlds.new('w');S.world=wd;wd.use_nodes=True;BG=wd.node_tree.nodes['Background'];BG.inputs[0].default_value=(0,0,0,1)
def area(n,loc,to,sx,sy,e,col=(1,1,1),vis=False):
    l=bpy.data.lights.new(n,'AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=col;o=bpy.data.objects.new(n,l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=vis;return o
def box(n,loc,dim,m,bev=.0):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=dim,verts=bm.verts)
    if bev:bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bev,segments=4,profile=.5,affect='EDGES')
    o=obj(n,bm,m,bool(bev));o.location=loc;bev and setattr(o.modifiers.new('w','WEIGHTED_NORMAL'),'weight',100);return o
def shot(f,spp,pct=100):
    import time;a=time.time();C.samples=spp;S.render.resolution_percentage=pct;S.render.filepath=f;bpy.ops.render.render(write_still=True);print('SHOT',f,round(time.time()-a,1),flush=True)
