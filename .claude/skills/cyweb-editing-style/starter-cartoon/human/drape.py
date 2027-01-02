# real cloth in Blender: drape.py in.npz out.npz   (python with bpy). in: v,f(quads),pin(0..1),cv,cf,grow,frames,gap,bend,self
import bpy,numpy as np,sys
d=np.load(sys.argv[1]);S=6.0 # Blender cloth likes bigger things: work at 6x size
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
up=lambda a:np.stack([a[:,0],-a[:,2],a[:,1]],1)*S
def mesh(n,v,f):
    m=bpy.data.meshes.new(n);m.from_pydata(up(v).tolist(),[],f.tolist());m.update();o=bpy.data.objects.new(n,m);sc.collection.objects.link(o);return o
c=mesh('body',d['cv'],d['cf']);c.modifiers.new('col','COLLISION');c.collision.thickness_outer=float(d['gap'])*S*.5;c.collision.cloth_friction=12
o=mesh('cloth',d['v'],d['f']);g=o.vertex_groups.new(name='pin')
for i in np.where(d['pin']>0)[0]:g.add([int(i)],float(d['pin'][i]),'REPLACE')
m=o.modifiers.new('cloth','CLOTH');s=m.settings;s.quality=7;s.mass=.25;s.tension_stiffness=s.compression_stiffness=22;s.shear_stiffness=10;s.bending_stiffness=float(d['bend']);s.air_damping=2.5
s.tension_damping=s.compression_damping=12;s.vertex_group_mass='pin';s.pin_stiffness=2;s.shrink_min=-float(d['grow'])
k=m.collision_settings;k.use_collision=True;k.collision_quality=3;k.distance_min=float(d['gap'])*S*.5;k.use_self_collision=bool(d['self']);k.self_distance_min=.0025*S
n=int(d['frames']);m.point_cache.frame_end=n;sc.frame_end=n
for i in range(1,n+1):sc.frame_set(i)
e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());v=np.empty(len(o.data.vertices)*3);e.data.vertices.foreach_get('co',v);v=v.reshape(-1,3)/S
np.savez(sys.argv[2],v=np.stack([v[:,0],v[:,2],-v[:,1]],1))
