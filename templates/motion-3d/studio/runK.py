# jar mask and the blocks coming up (jar only throws its shadow)
exec(open('/tmp/hon/setB.py').read())
jar=[bpy.data.objects[n] for n in('glass','honey','lid','label')]
if sys.argv[1]=='mask':
    for o,*_ in cols:o.hide_render=True
    for n in('floor','bk'):bpy.data.objects[n].hide_render=True
    w=bpy.data.materials.new('w');w.use_nodes=True;nt=w.node_tree;nt.nodes.clear();em=nt.nodes.new('ShaderNodeEmission');ou=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(em.outputs[0],ou.inputs[0])
    for o in jar:o.data.materials[0]=w
    BG.inputs[0].default_value=(0,0,0,1);S.view_settings.view_transform='Standard';C.use_denoising=False
    for l in(L1,L2,L3,L4,L5):l.hide_render=True
    shot('/tmp/hon/r/mask.png',32,100)
else:
    pr=mat('proxy',Base_Color=(.5,.25,.02,1),Roughness=1);C.max_bounces=4;C.diffuse_bounces=2
    for o in jar[1:3]:o.data.materials[0]=pr;o.visible_camera=False
    jar[0].hide_render=True;jar[3].hide_render=True
    a,z,spp,pct=map(int,sys.argv[2:6])
    for f in range(a,z):
        pose(f/30);shot(f'/tmp/hon/r/k{f:03d}.png',spp,pct)
