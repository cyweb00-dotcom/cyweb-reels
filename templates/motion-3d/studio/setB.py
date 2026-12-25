exec(open('/tmp/hon/jar.py').read())
import random
AN='anim' in sys.argv
yl=mat('yl',Base_Color=(.80,.43,.018,1),Roughness=.75);cr=mat('cr',Base_Color=(.90,.76,.50,1),Roughness=.55);am=mat('am',Base_Color=(.075,.028,.010,1),Roughness=.4,Coat_Weight=.3)
box('floor',(0,3,-2.6),(16,14,.2),yl)
# sweep behind
bk=box('bk',(0,6.2,3),(20,.2,16),yl)
def hexp(n,R,h,m,bev):
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=6,radius1=R,radius2=R,depth=h);bmesh.ops.rotate(bm,verts=bm.verts,cent=(0,0,0),matrix=__import__('mathutils').Matrix.Rotation(math.pi/6,3,'Z'));bmesh.ops.translate(bm,verts=bm.verts,vec=(0,0,-h/2));bmesh.ops.bevel(bm,geom=[e for e in bm.edges],offset=bev,segments=4,profile=.5,affect='EDGES');o=obj(n,bm,m);md=o.modifiers.new('w','WEIGHTED_NORMAL');return o
R=.60;dx=R*math.sqrt(3);dy=R*1.5;cols=[];rg=random.Random(11)
for j in range(-1,5):
    for i in range(-3,4):
        x=i*dx+(dx/2 if j%2 else 0);y=j*dy
        if abs(x)>3.2:continue
        c=i==0 and j==0
        d=math.hypot(x,y)
        top=0 if c else (-.30-rg.random()*.35 if j<0 else -.10-rg.random()*.3 if j==0 else .05+(j)*.36+rg.uniform(-.28,.34)+abs(x)*.13)
        m=cr if c else [yl,cr,yl,am,yl,cr][rg.randrange(6)]
        o=hexp(f'c{i}{j}',R*.975,4,m,.035);o.location=(x,y,top);cols.append((o,top,x,y,d+rg.random()*.5,c))
L1=area('back',(.9,1.0,2.7),(0,0,.45),.9,.9,85,(1,.95,.85));L2=area('key',(-3.4,-3.0,4.4),(0,.3,.4),1.5,1.5,205,(1,.96,.90));L3=area('rim',(2.9,-.9,1.7),(0,0,.6),.35,2.4,55,(1,.97,.92));L4=area('front',(0,-6,4.5),(0,1,.5),4,3,60);L5=area('wall',(0,2.6,5.6),(0,6,3.2),5,1,150,(1,.92,.78))
BG.inputs[0].default_value=(.10,.085,.06,1)
def ease_(u):
    u=max(0,min(1,u));return 1-math.exp(-6.2*u)*math.cos(7*u) if u<1 else 1
def pose(t): # t seconds, 0 = everything below, 1.7 = ready
    for o,top,x,y,d,c in cols:
        if c:continue
        o.location.z=-3.2+(top+3.2)*ease_((t-.05-d*.19)/.85)
