exec(open('/tmp/hon/setB.py').read());pose(9)
for o,top,x,y,d,c in cols:
    if not c:o.hide_render=True
for l in(L2,L3,L4,L5,L1):l.hide_render=True
bk.hide_render=True
e=bpy.data.materials.new('sun');e.use_nodes=True;nt=e.node_tree;nt.nodes.clear();em=nt.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(1,.47,.07,1);em.inputs[1].default_value=1.45;ou=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(em.outputs[0],ou.inputs[0])
bm=bmesh.new();bmesh.ops.create_circle(bm,cap_ends=True,segments=160,radius=.93);s=obj('sun',bm,e,False);s.rotation_euler=(math.pi/2,0,0);s.location=(0,1.7,.80)
area('edge',(-2.6,.6,1.7),(0,0,.6),.25,2.2,34,(1,.93,.82));area('edge2',(2.6,.6,1.7),(0,0,.6),.25,2.2,34,(1,.93,.82));area('lab',(-1.4,-4.5,2.4),(0,0,.5),1.2,1.2,16,(1,.9,.75))
BG.inputs[0].default_value=(.003,.002,.001,1);shot('/tmp/hon/r/L.png',int(sys.argv[1]),int(sys.argv[2]))
