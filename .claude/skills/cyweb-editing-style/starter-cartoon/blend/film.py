"""Draws dumped film frames with Blender (Cycles): film.py DATADIR OUTDIR scale samples frame [frame ...]"""
import bpy,sys,os,json,time,math,numpy as np
from mathutils import Matrix,Vector
D,OUT,SC,SP=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]);FR=[int(x) for x in sys.argv[5:]];os.makedirs(OUT,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=Matrix.Rotation(math.pi/2,4,'X')
S.render.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=SP;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.05;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=5;cy.diffuse_bounces=2;cy.glossy_bounces=2;cy.transmission_bounces=2;cy.transparent_max_bounces=6;cy.sample_clamp_indirect=3;cy.caustics_reflective=cy.caustics_refractive=False;cy.use_fast_gi=False
S.render.use_persistent_data=True;S.render.resolution_x=round(1080*SC);S.render.resolution_y=round(1920*SC);S.render.resolution_percentage=100;S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=float(os.environ.get('EXPO','.55'));cy.use_light_tree=False;cy.denoising_prefilter='FAST';cy.denoising_input_passes='RGB_ALBEDO_NORMAL'
size={};mats={};imgs={};geos={};objs={}
def img(k,data=False):
    q=(k,data)
    if q not in imgs:im=bpy.data.images.load(f'{D}/{k}.png',check_existing=False);im.colorspace_settings.name='Non-Color' if data else 'sRGB';imgs[q]=im
    return imgs[q]
def material(d):
    m=d['mat'];key=json.dumps([m,d['part'],d.get('hair',[0,0,0])[2],d.get('hc'),'ic' in d])
    if key in mats:return mats[key]
    M=bpy.data.materials.new('m');M.use_nodes=True;N=M.node_tree.nodes;L=M.node_tree.links;N.clear();o=N.new('ShaderNodeOutputMaterial');mk=lambda t,**k:[setattr(n:=N.new(t),a,b) for a,b in k.items()] and n or N.new(t)
    def mul(a,b,f=1):
        n=N.new('ShaderNodeMix');n.data_type='RGBA';n.blend_type='MULTIPLY';n.inputs[0].default_value=f;L.new(a,n.inputs[6])
        if isinstance(b,(tuple,list)):n.inputs[7].default_value=(*b[:3],1)
        else:L.new(b,n.inputs[7])
        return n.outputs[2]
    def at(n_):n=N.new('ShaderNodeAttribute');n.attribute_name=n_;return n
    if 'hair' in d:
        h=N.new('ShaderNodeBsdfHairPrincipled');h.model='CHIANG';h.parametrization='COLOR';c=N.new('ShaderNodeRGB');hc=d['hc'];c.outputs[0].default_value=(*[max(.012,x*(.35 if d['hair'][2]=='lash' else .9 if max(hc)>.45 else .42)) for x in hc],1);L.new(mul(c.outputs[0],at('shade').outputs['Color']),h.inputs['Color']);h.inputs['Roughness'].default_value=.34;h.inputs['Radial Roughness'].default_value=.42;h.inputs['Random Roughness'].default_value=.3;L.new(h.outputs[0],o.inputs[0]);mats[key]=M;return M
    col=None
    if m['map']:
        t=N.new('ShaderNodeTexImage');t.image=img(m['map'][0]);mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(m['map'][1],m['map'][2],1);mp.inputs['Location'].default_value=(m['map'][3],m['map'][4],0);uv=N.new('ShaderNodeUVMap');L.new(uv.outputs[0],mp.inputs[0]);L.new(mp.outputs[0],t.inputs[0]);col=mul(t.outputs[0],m['c'])
    else:c=N.new('ShaderNodeRGB');c.outputs[0].default_value=(*m['c'],1);col=c.outputs[0]
    if m['vc']:col=mul(col,at('c').outputs['Color'])
    if 'ic' in d:n=at('ic');n.attribute_type='INSTANCER' if False else 'OBJECT';n.attribute_name='color';col=mul(col,n.outputs['Color'])
    if m['n']=='MeshBasicMaterial':
        e=N.new('ShaderNodeEmission');L.new(col,e.inputs[0]);e.inputs[1].default_value=1;out=e.outputs[0]
    else:
        p=N.new('ShaderNodeBsdfPrincipled');L.new(col,p.inputs['Base Color']);p.inputs['Roughness'].default_value=m['r'];p.inputs['Metallic'].default_value=m['m'];p.inputs['Coat Weight'].default_value=m['cc'];out=p.outputs[0]
        if max(m['e'])>0 and d['part']!='skin':p.inputs['Emission Color'].default_value=(*m['e'],1);p.inputs['Emission Strength'].default_value=1
        if d['part']=='skin':
            p.subsurface_method='BURLEY';p.inputs['Subsurface Weight'].default_value=.55;p.inputs['Subsurface Radius'].default_value=(1,.42,.28);p.inputs['Subsurface Scale'].default_value=.0045;p.inputs['Roughness'].default_value=.46;p.inputs['Specular IOR Level'].default_value=.42;p.inputs['Coat Weight'].default_value=.06;p.inputs['Coat Roughness'].default_value=.3
            t=N.new('ShaderNodeTexImage');t.image=img(m['nm'][0],True);n=N.new('ShaderNodeNormalMap');n.inputs[0].default_value=1.5;L.new(t.outputs[0],n.inputs['Color']);L.new(n.outputs[0],p.inputs['Normal'])
        elif d['part'] in('teeth','tongue'):p.inputs['Subsurface Weight'].default_value=.5;p.inputs['Subsurface Radius'].default_value=(1,.7,.5);p.inputs['Subsurface Scale'].default_value=.003
        elif m['sh']:
            p.inputs['Sheen Weight'].default_value=.35;p.inputs['Sheen Roughness'].default_value=.4;p.inputs['Roughness'].default_value=.9
            w=N.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=900;w.inputs['Detail'].default_value=1;g=N.new('ShaderNodeTexCoord');L.new(g.outputs['Object'],w.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.12;b.inputs['Distance'].default_value=.0006;L.new(w.outputs[0],b.inputs['Height']);L.new(b.outputs[0],p.inputs['Normal'])
    al=None
    if m['tr'] and m['map']:al=t.outputs[1] if m['n']!='x' and 'nm' in m and not m['nm'] else None
    if d.get('cut'):n=at('k');q=N.new('ShaderNodeMath');q.operation='GREATER_THAN';q.inputs[1].default_value=0;L.new(n.outputs['Fac'],q.inputs[0]);al=q.outputs[0]
    if al is not None or (m['tr'] and m['o']<1):
        tr=N.new('ShaderNodeBsdfTransparent');x=N.new('ShaderNodeMixShader');
        if al is not None:L.new(al,x.inputs[0])
        else:x.inputs[0].default_value=m['o']
        L.new(tr.outputs[0],x.inputs[1]);L.new(out,x.inputs[2]);out=x.outputs[0]
    L.new(out,o.inputs[0]);mats[key]=M;return M
def geo(d,blob):
    k=d['id']
    if k in geos:return geos[k]
    h=json.load(open(f'{D}/g{k}.json'));b=open(f'{D}/g{k}.bin','rb').read();f=lambda n,t='f4':np.frombuffer(b,t,h[n][1],h[n][0]) if n in h else None
    I=f('i','u4').reshape(-1,3);P=(f('p') if 'p' in h else f('rp')).reshape(-1,3);dyn='rp' in h;w=None
    _,w0,w=np.unique(P.round(6),axis=0,return_index=True,return_inverse=True);w=w.ravel();Nn=f('n').reshape(-1,3)
    if not dyn or d['part'] not in('skin',):                     # keep hard edges, join only points with the same direction
        _,w0,w=np.unique(np.concatenate([P.round(6),Nn.round(1)],1),axis=0,return_index=True,return_inverse=True);w=w.ravel()
    T=w[I];ok=(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2]);I=I[ok];T=T[ok]
    if 'k' in h:K=f('k');q=K[I].max(1)>0;I=I[q];T=T[q];d['cut']=bool(K[I].min()<0)
    me=bpy.data.meshes.new(k);me.vertices.add(len(w0));me.vertices.foreach_set('co',P[w0].ravel());me.loops.add(len(T)*3);me.loops.foreach_set('vertex_index',T.ravel().astype('i4'));me.polygons.add(len(T));me.polygons.foreach_set('loop_start',np.arange(0,len(T)*3,3,dtype='i4'))
    if 'uv' in h:me.uv_layers.new(name='UVMap').data.foreach_set('uv',f('uv').reshape(-1,2)[I.ravel()].ravel())
    if 'c' in h:n=h['c'][1]//h['nv'];c=f('c').reshape(-1,n)[w0][:,:3];a=me.attributes.new('c','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.concatenate([c,np.ones((len(c),1))],1).astype('f4').ravel())
    if 'k' in h:me.attributes.new('k','FLOAT','POINT').data.foreach_set('value',K[w0])
    me.update();me.validate();me.shade_smooth();me.materials.append(material(d));size[k]=P[w0];geos[k]=(me,w0);return geos[k]
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;WN=W.node_tree.nodes;WL=W.node_tree.links;bg=WN['Background'];lp=WN.new('ShaderNodeLightPath');bg2=WN.new('ShaderNodeBackground');mx=WN.new('ShaderNodeMixShader');gr=WN.new('ShaderNodeMix');gr.data_type='RGBA';tc=WN.new('ShaderNodeTexCoord');sx=WN.new('ShaderNodeSeparateXYZ');mr=WN.new('ShaderNodeMapRange');mr.inputs[1].default_value=-1
WL.new(tc.outputs['Generated'],sx.inputs[0]);WL.new(sx.outputs[2],mr.inputs[0]);WL.new(mr.outputs[0],gr.inputs[0]);WL.new(gr.outputs[2],bg.inputs[0]);WL.new(lp.outputs['Is Camera Ray'],mx.inputs[0]);WL.new(bg.outputs[0],mx.inputs[1]);WL.new(bg2.outputs[0],mx.inputs[2]);WL.new(mx.outputs[0],WN['World Output'].inputs[0])
def light(n,t):l=bpy.data.lights.new(n,t);o=bpy.data.objects.new(n,l);S.collection.objects.link(o);return o
key=light('key','SUN');rim=light('rim','SUN');pt=light('pt','POINT');key.data.angle=.22;rim.data.angle=.12;pt.data.shadow_soft_size=.15
cd=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cd);S.collection.objects.link(co);S.camera=co;cd.sensor_fit='VERTICAL';cd.dof.use_dof=True;cd.dof.aperture_fstop=6
def sun(o,a,k):
    o.data.color=a[:3];o.data.energy=a[3]*k;p,q=C@Vector(a[4:7]),C@Vector(a[7:10]);o.matrix_world=(p-q).to_track_quat('Z','Y').to_matrix().to_4x4()
def frame(fr):
    J=json.load(open(f'{D}/f{fr:04d}.json'));blob=open(f'{D}/f{fr:04d}.bin','rb').read();F=lambda r:np.frombuffer(blob,'f4',r[1],r[0]);seen=set();cnt={}
    for d in J['list']:
        n=cnt[d['id']]=cnt.get(d['id'],-1)+1;k=f"{d['id']}#{n}";mw=C@Matrix(np.array(d['mw']).reshape(4,4).T.tolist())
        if 'hair' in d:
            nn,sg,kind=d['hair'];P=F(d['p'])
            if k not in objs:
                h=bpy.data.hair_curves.new(k);h.add_curves([sg]*nn);f=np.tile(np.linspace(0,1,sg),nn);h.points.foreach_set('radius',(np.repeat(F(d['r']),sg)*(1.1-.85*f*f)*.95).astype('f4'));sh=F(d['s'])*1.6;a=h.attributes.new('shade','FLOAT_COLOR','CURVE');a.data.foreach_set('color',np.stack([sh,sh,sh,sh*0+1],1).astype('f4').ravel());h.materials.append(material(d));o=bpy.data.objects.new(k,h);S.collection.objects.link(o);objs[k]=o
            o=objs[k];o.data.position_data.foreach_set('vector',P);o.data.update_tag();o.matrix_world=mw;o.hide_render=False;seen.add(k);continue
        me,w0=geo(d,blob)
        if 'inst' in d:
            A=F(d['inst']).reshape(-1,4,4);ic=F(d['ic']).reshape(-1,3) if 'ic' in d else None
            for i,a in enumerate(A):
                q=f'{k}/{i}'
                if q not in objs:
                    o=bpy.data.objects.new(q,me);S.collection.objects.link(o);objs[q]=o
                    if ic is not None:o.color=(*ic[i],1)
                objs[q].matrix_world=C@Matrix(a.T.tolist());objs[q].hide_render=False;seen.add(q)
            continue
        if k not in objs:
            if n and 'p' in d:me=me.copy()
            o=bpy.data.objects.new(k,me);S.collection.objects.link(o);objs[k]=o;sz=np.ptp(size[d['id']],axis=0)*np.array(mw.to_scale());
            if sz.max()>60 and sz.min()>12:o.visible_shadow=o.visible_diffuse=o.visible_glossy=False
        o=objs[k]
        if 'p' in d:o.data.vertices.foreach_set('co',F(d['p']).reshape(-1,3)[w0].ravel());o.data.update()
        o.matrix_world=mw;o.hide_render=False;seen.add(k)
    for k,o in objs.items():
        if k not in seen:o.hide_render=True
    day=J['hemi'][2]>.9 and J['hemi'][0]<.75 and not J['bg'];sun(key,J['key'],2.0 if day else 1.35);sun(rim,J['rim'],.5);pt.data.color=J['pt'][:3];pt.data.energy=J['pt'][3]*22;pt.location=C@Vector(J['pt'][4:7]);h=J['hemi'];w_=.75 if day else 0;gr.inputs[7].default_value=(*[x*(1-w_)+w_*y for x,y in zip(h[:3],(.95,.97,1))],1);gr.inputs[6].default_value=(*h[4:7],1);bg.inputs[1].default_value=h[3]*(.85 if day else .75);bg2.inputs[0].default_value=(*(J['bg'] or [.6,.8,.95]),1)
    co.matrix_world=C@Matrix(np.array(J['cam']).reshape(4,4).T.tolist());cd.angle=math.radians(J['fov']);cd.dof.focus_distance=J['focus']
for fr in FR:
    if os.path.exists(f'{OUT}/{fr:04d}.jpg') or os.path.exists(f'{OUT}/{fr:04d}.lock'):continue
    open(f'{OUT}/{fr:04d}.lock','w').close()
    t0=time.time();frame(fr);t1=time.time();S.render.filepath=f'{OUT}/{fr:04d}.jpg';bpy.ops.render.render(write_still=True);os.remove(f'{OUT}/{fr:04d}.lock');print('FRAME',fr,'load',round(t1-t0,1),'draw',round(time.time()-t1,1),flush=True)
