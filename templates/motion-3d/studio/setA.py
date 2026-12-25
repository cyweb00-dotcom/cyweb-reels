exec(open('/tmp/hon/jar.py').read())
import random
rg=random.Random(4)
# counter: speckled laminate
m=mat('counter',Roughness=.38);nt=m.node_tree;b=nt.nodes['Principled BSDF'];n=nt.nodes.new('ShaderNodeTexVoronoi');n.inputs['Scale'].default_value=70;r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(.10,.09,.08,1);r.color_ramp.elements[0].position=.12;r.color_ramp.elements[1].color=(.36,.33,.29,1);r.color_ramp.elements[1].position=.34;co2=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(co2.outputs['Object'],n.inputs['Vector']);nt.links.new(n.outputs['Distance'],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Base Color'])
box('counter',(0,.3,-.1),(9,2.6,.2),m,.02)
tile=mat('tile',Base_Color=(.50,.47,.38,1),Roughness=.16);gr=mat('grout',Base_Color=(.22,.19,.15,1),Roughness=.9);box('grout',(0,1.62,2.4),(9,.05,5),gr)
for i in range(-5,6):
    for j in range(0,9):box(f't{i}{j}',(i*.57+.13,1.58,.29+j*.57),(.545,.05,.545),tile,.008)
# things that lie around
wh=mat('plast',Base_Color=(.72,.71,.68,1),Roughness=.35);o=box('sock',(1.02,1.53,1.66),(.40,.05,.40),wh,.02);dk=mat('dk',Base_Color=(.02,.02,.02,1),Roughness=.6)
for x in(-.08,.0,.08):box('h',(1.02+x,1.50,1.66+(.06 if x==0 else -.02)),(.022,.02,.05),dk)
def lathe(n,rows,m,loc,seg=48):
    bm=bmesh.new();R=[[bm.verts.new((r*math.cos(2*math.pi*i/seg),r*math.sin(2*math.pi*i/seg),z)) for i in range(seg)] for r,z in rows]
    for a,b_ in zip(R,R[1:]):
        for i in range(seg):bm.faces.new((a[i],a[(i+1)%seg],b_[(i+1)%seg],b_[i]))
    bm.faces.new(R[-1]);o=obj(n,bm,m);o.location=loc;return o
soap=mat('soap',Base_Color=(.03,.42,.10,1),Roughness=.15,Transmission_Weight=.55);lathe('soap',[(.17,0),(.19,.03),(.19,.62),(.17,.72),(.06,.80),(.06,.86)],soap,(-.93,.95,0));lathe('cap',[(.075,.85),(.075,1.0),(.03,1.02),(.03,1.12)],wh,(-.93,.95,0))
sp=mat('sponge',Base_Color=(.75,.55,.04,1),Roughness=1);box('sponge',(-.60,.20,.09),(.34,.24,.14),sp,.03).rotation_euler=(0,0,.5);sg=mat('scour',Base_Color=(.03,.16,.06,1),Roughness=1);box('scour',(-.60,.20,.175),(.34,.24,.035),sg,.012).rotation_euler=(0,0,.5)
mug=mat('mug',Base_Color=(.38,.05,.04,1),Roughness=.2);lathe('mug',[(.18,0),(.2,.02),(.2,.44),(.18,.44),(.18,.08),(.001,.08)],mug,(.86,.72,0))
pa=mat('paper',Base_Color=(.75,.74,.70,1),Roughness=.9);o=box('rec',(.66,-.25,.004),(.24,.52,.004),pa);o.rotation_euler=(0,0,-.5)
# phone flash next to the lens + tired kitchen light
f=area('flash',(.16,-6.5,1.35),(0,0,.7),.10,.10,760,(.93,.97,1));area('ceil',(.6,-.6,4.4),(0,.2,0),.5,1.2,42,(1,.86,.60));BG.inputs[0].default_value=(.05,.045,.035,1)
C.sample_clamp_indirect=4
