"""Builds the cast as ONE smooth human body each, from the free CC0 MakeHuman body (shape, bones, face muscles).
usage: build.py OUTDIR [name ...]   MH=/path/to/makehuman/makehuman/data"""
import sys,os,json,glob,numpy as np
from scipy.spatial import cKDTree
import scipy.sparse as sp
MH=os.environ.get('MH','/tmp/makehuman/makehuman/data');OUT=sys.argv[1];HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE);from people import PEOPLE
V0=[];VT=[];g='';FV={};FT={}
for l in open(MH+'/3dobjs/base.obj'):
    p=l.split()
    if not p:continue
    if p[0]=='v':V0.append([float(x) for x in p[1:4]])
    elif p[0]=='vt':VT.append([float(x) for x in p[1:3]])
    elif p[0]=='g':g=p[1]
    elif p[0]=='f':
        q=[x.split('/') for x in p[1:]];FV.setdefault(g,[]).append([int(x[0])-1 for x in q]);FT.setdefault(g,[]).append([int(x[1])-1 for x in q])
V0=np.array(V0);VT=np.array(VT);FV={k:np.array(v) for k,v in FV.items()};FT={k:np.array(v) for k,v in FT.items()};NV=len(V0)
def target(path):
    f=f'{MH}/targets/{path}.target'
    if not os.path.exists(f):print('   missing',path);return np.zeros((NV,3))
    D=np.zeros((NV,3))
    for l in open(f):
        if l[0]=='#' or not l.strip():continue
        a=l.split();D[int(a[0])]=[float(x) for x in a[1:4]]
    return D
SK=json.load(open(MH+'/rigs/default.mhskel'));WT=json.load(open(MH+'/rigs/default_weights.mhw'))['weights'];J=SK['joints'];BN=SK['bones']
# small skeleton: every original bone is added to the nearest bone that we keep
KEEP=['root','spine04','spine02','neck01','head','clavicle.L','upperarm01.L','lowerarm01.L','lowerarm02.L','wrist.L','upperleg01.L','lowerleg01.L','foot.L']+[f'finger{i}-{j}.L' for i in range(1,6) for j in (1,2,3)]
KEEP+=[k.replace('.L','.R') for k in KEEP if k.endswith('.L')];KI={k:i for i,k in enumerate(KEEP)}
def keep(b):
    while b not in KI:b=BN[b]['parent']
    return b
W=np.zeros((NV,len(KEEP)))
for b,ws in WT.items():
    k=KI[keep(b)]
    for i,w in ws:W[i,k]+=w
W/=np.maximum(W.sum(1,keepdims=True),1e-9)
def top4(W):
    i=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,i,1);return i,w/np.maximum(w.sum(1,keepdims=True),1e-9)
def normals(P,T):
    n=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]);N=np.zeros_like(P)
    for c in range(3):np.add.at(N,T[:,c],n)
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
tri=lambda F:np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]])
def lap(F,n):
    e=np.concatenate([F[:,[i,(i+1)%4]] for i in range(4)]);e=np.concatenate([e,e[:,::-1]]);A=sp.csr_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n));A.data[:]=1;return sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A
def subdiv(F,arrs):
    """one quad split; new points are averages"""
    n=len(arrs[0]);E={};Fq=[];em=[]
    def mid(a,b):
        k=(min(a,b),max(a,b))
        if k not in E:E[k]=n+len(E);em.append(k)
        return E[k]
    M=[[mid(f[i],f[(i+1)%4]) for i in range(4)] for f in F];c0=n+len(E)
    for j,(f,m) in enumerate(zip(F,M)):
        for i in range(4):Fq.append([f[i],m[i],c0+j,m[i-1]])
    em=np.array(em);return np.array(Fq),[np.concatenate([a,(a[em[:,0]]+a[em[:,1]])/2,a[F].mean(1)]) for a in arrs]
U='expression/units/caucasian/'
both=lambda s:target(U+s.replace('*','left'))+target(U+s.replace('*','right'))
MORPH={'open':target(U+'mouth-open')+.25*target(U+'mouth-part-later'),'smile':target(U+'mouth-corner-puller')+.25*both('eye-*-slit'),'frown':.9*target(U+'mouth-depression')+.3*target(U+'mouth-depression-retraction'),
 'blink':both('eye-*-closure'),'wide':both('eye-*-opened-up'),'up':both('eyebrows-*-up'),'down':both('eyebrows-*-down')+.3*target(U+'nose-compression'),'oo':target(U+'mouth-pursing'),'inner':both('eyebrows-*-inner-up'),
 'ee':target(U+'mouth-retraction')+.5*target(U+'mouth-part-later'),'ow':target(U+'mouth-protusion')+.5*target(U+'mouth-eversion'),'mbp':target(U+'mouth-compression'),'fv':target(U+'mouth-elevation'),
 'squint':both('eye-*-slit'),'nose':target(U+'nose-compression')+.5*both('nose-*-elevation'),'browL':target(U+'eyebrows-left-up')+.5*target(U+'eyebrows-left-extern-up'),'smirk':target(U+'mouth-corner-puller')*np.clip(.5+V0[:,0:1]/.5,0,1)}
MN=list(MORPH)
mask=lambda *p:np.clip(sum(np.linalg.norm(target(x),axis=1) for x in p)/.08,0,1)
LIP=mask('mouth/mouth-upperlip-volume-incr','mouth/mouth-lowerlip-volume-incr');EAR=(mask('ears/l-ear-scale-incr','ears/r-ear-scale-incr')>.3)
rng=np.random.default_rng(7)
def build(name,o):
    P=V0.copy()
    sex,age,mus,wei,hei=o['sex'],o['age'],o['muscle'],o['weight'],o['height']
    ax=lambda v,lo,mid,hi:[(lo,max(0,1-2*v)),(mid,1-abs(2*v-1)),(hi,max(0,2*v-1))]
    for a,wa in(('young',1-age),('old',age)):
        if wa<=0:continue
        for rc,rw in zip(('caucasian','african','asian'),o.get('race',(.7,.12,.18))):P+=wa*rw*target(f'macrodetails/{rc}-{sex}-{a}')
        for m,wm in ax(mus,'minmuscle','averagemuscle','maxmuscle'):
            for w,ww in ax(wei,'minweight','averageweight','maxweight'):
                k=wa*wm*ww
                if k<=1e-4:continue
                P+=k*target(f'macrodetails/universal-{sex}-{a}-{m}-{w}')
                h='maxheight' if hei>.5 else 'minheight';P+=k*abs(hei-.5)*2*target(f'macrodetails/height/{sex}-{a}-{m}-{w}-{h}')
    for t,k in o['detail'].items():
        if '/*' in t:
            for s in 'lr':P+=k*target(t.replace('/*','/'+s))
        else:P+=k*target(t)
    P*=.1;JP=lambda n:P[J[n]].mean(0)
    # a slightly larger head: still human, easier to read on a phone
    hw=W[:,KI['head']];piv=JP('neck01____head')*.3+JP('head____head')*.7;S=o.get('head',1.18)*1.19;P=P+(hw[:,None]**1.0)*(P-piv)*(S-1);P=np.where(hw[:,None]>=0,P,P)
    for s,k in(('L',1),('R',1)):
        w=W[:,KI['wrist.'+s]]+sum(W[:,KI[f'finger{i}-{j}.{s}']] for i in range(1,6) for j in(1,2,3));q=JP('wrist.'+s+'____head');P=P+w[:,None]*(P-q)*(o.get('hand',1.06)-1)
    P[:,1]-=P[FV['body']].reshape(-1,3)[:,1].min()
    joint={k:JP(BN[k]['head']) for k in KEEP};joint['handEnd.L']=(JP(BN['finger3-1.L']['head']));joint['handEnd.R']=(JP(BN['finger3-1.R']['head']))
    sY=(joint['upperarm01.L'][1]);bo=sY-.53;meta={'name':name,'bones':[[k,(KI[keep(BN[k]['parent'])] if BN[k]['parent'] else -1),joint[k].tolist()] for k in KEEP],'by':float(bo),'morph':MN,'parts':{},'joint':{k:v.tolist() for k,v in joint.items()}}
    blob=[];pos=[0]
    def put(a,dt):
        a=np.ascontiguousarray(a,dtype=dt);b=a.tobytes();b+=b'\0'*(-len(b)%4);r=[pos[0],int(a.size),{'f4':'f','u4':'u','i2':'s','u1':'b'}[dt]];blob.append(b);pos[0]+=len(b);return r
    TB=tri(FV['body']);Nb=normals(P,TB);MD={k:MORPH[k]*.1*S for k in MN}
    def part(key,Pp,Np,T,Wp,extra={},uv=None,mor=None):
        if o.get('crowd') and key in('skin','shirt','pants','shoe'):     # far away people: few triangles
            import fast_simplification as fs
            tgt={'skin':2600,'shirt':1500,'pants':900,'shoe':400}[key];pq,tq=fs.simplify(Pp.astype('f4'),np.asarray(T).astype('i4'),target_reduction=max(0,1-tgt/len(T)));_,j=cKDTree(Pp).query(pq);Np=normals(pq.astype(float),tq);Np=np.where((Np*Np_old(Pp,j,Np)).sum(1)[:,None]<0,-Np,Np) if False else Np;Pp=pq;T=tq;Wp=Wp[j];extra={k:v[j] for k,v in extra.items()};uv=None;mor=None
        i,w=top4(Wp);d={'p':put(Pp,'f4'),'n':put(Np,'f4'),'i':put(T,'u4'),'si':put(i,'u1'),'sw':put(w,'f4')}
        if uv is not None:d['uv']=put(uv,'f4')
        for k,v in extra.items():d[k]=put(v,'f4')
        if mor:
            d['m']=[]
            for dp,dn in mor:
                a=max(1e-6,np.abs(dp).max());b=max(1e-6,np.abs(dn).max());d['m'].append([a/32767,put(np.round(dp/a*32767),'i2'),b/32767,put(np.round(dn/b*32767),'i2')])
        meta['parts'][key]=d
    # ---- where clothes begin and end, as distances in metres (positive = covered)
    nb=joint['neck01'];wr=.5*(joint['wrist.L']+joint['wrist.R']);hipY=joint['root'][1]
    def armpos(Q):
        r=np.full(len(Q),-1.);  # distance along the arm from the shoulder joint
        for s in 'LR':
            A,B,C=joint['upperarm01.'+s],joint['lowerarm01.'+s],joint['wrist.'+s];sg=np.sign(A[0]);l1=np.linalg.norm(B-A);l2=np.linalg.norm(C-B)
            a1=(Q-A)@(B-A)/l1;a2=(Q-B)@(C-B)/l2;side=(Q[:,0]*sg>0);r=np.where(side&(a1>0),np.where(a2>0,l1+a2,np.minimum(a1,l1)),r)
        return r,l1,l2
    def cuts(Q,Wq):
        ap,l1,l2=armpos(Q);armw=sum(Wq[:,KI[k]] for k in KEEP if any(x in k for x in('upperarm','lowerarm','wrist','finger')))
        end=l1+l2-.012 if o['long'] else l1*.68
        sle=np.where(armw>.5,end-ap,.2)
        ring=np.sqrt((Q[:,0]/1.0)**2+((Q[:,2]-nb[2])/1.0)**2);fr=np.clip((Q[:,2]-nb[2])/.06,-1,1)
        neck=(nb[1]+.012-.034*fr*(fr>0)-Q[:,1])+.55*(ring-.075);neck=np.where(ring>.16,.2,neck);neck=np.where((Q[:,1]>nb[1]+.045)|(Wq[:,KI['head']]>.25),-.2,neck)
        shirt=np.minimum(np.minimum(sle,neck),Q[:,1]-(hipY-.072));trou=np.minimum(hipY-.065-Q[:,1],Q[:,1]-.045);trou=np.where(armw>.3,-.1,trou);shirt=np.where((armw>.3)|(Q[:,1]>hipY-.3),shirt,-.1);shoe=.085-Q[:,1]
        return shirt,trou,shoe,ap
    cb=cuts(P,W);cov=np.maximum(np.maximum(cb[0],cb[1]),cb[2])
    eb=np.unique(F_eye) if False else None
    er0=.5*np.ptp(P[np.unique(FV['helper-l-eye'])][:,1])
    for g_ in('helper-l-eye','helper-r-eye'):
        e_=P[np.unique(FV[g_])];c_=np.array([.5*(e_[:,0].min()+e_[:,0].max()),.5*(e_[:,1].min()+e_[:,1].max()),e_[:,2].max()-er0*1.06]);d_=P-c_;r_=np.linalg.norm(d_,axis=1);m_=(r_<er0*1.045)&(P[:,2]>c_[2]+.15*er0);m_[13380:]=False;P[m_]=c_+d_[m_]/r_[m_][:,None]*er0*1.045
    Nb=normals(P,TB)
    # ---- skin: one continuous surface, faces deep under clothes removed
    F=FV['body'];Ft=FT['body'];F_=F[(cov[F].min(1)<.03)];Ft_=Ft[(cov[F].min(1)<.03)]
    pr=np.stack([F_.ravel(),Ft_.ravel()],1);uq,inv=np.unique(pr,axis=0,return_inverse=True);Fi=inv.reshape(-1,4);vi=uq[:,0]
    eL=P[np.unique(FV['helper-l-eye'])];eR=P[np.unique(FV['helper-r-eye'])];er=.5*(eL[:,1].max()-eL[:,1].min());E=[np.array([.5*(e[:,0].min()+e[:,0].max()),.5*(e[:,1].min()+e[:,1].max()),e[:,2].max()-er*1.06]) for e in(eL,eR)]
    hz_=.5*(E[0]+E[1])[2]-.085*S;hd=hw>.9;body=np.unique(F);top=P[body][:,1].max();ey=.5*(E[0]+E[1]);chin=P[body][(hw[body]>.8)&(P[body][:,2]>ey[2]-.02)];tip=chin[np.argmax(chin[:,2]-.3*np.abs(chin[:,0])-5*np.abs(chin[:,1]-(ey[1]-.045*S)).clip(.018*S)*1)]
    lipv=body[LIP[body]>.5];mc=P[lipv].mean(0);H=top-ey[1]
    G=lambda c,r:np.exp(-((P-np.array(c))**2).sum(1)/r**2)
    earc=P[body][EAR[body]]
    red=.75*G(tip,.024*S)+.75*G((ey[0]+.043*S,ey[1]-.043*S,ey[2]-.005),.03*S)+.75*G((ey[0]-.043*S,ey[1]-.043*S,ey[2]-.005),.03*S)+.45*EAR+.25*G((mc[0],mc[1]-.045*S,mc[2]),.03*S);red*=o.get('red',1)
    for s in 'LR':
        for i in range(1,6):red=red+.35*G(joint[f'finger{i}-2.{s}'],.014)+.3*G(joint[f'finger{i}-3.{s}'],.013)
    red=np.clip(red,0,1);col=np.stack([1-.04*red,1-.3*red,1-.29*red],1)
    lc=np.array(o.get('lip',[.86,.55,.52]));col=col*(1-LIP[:,None]*(1-lc))
    sock=.35*(G(E[0]+[0,0,er],.017*S)+G(E[1]+[0,0,er],.017*S));col*=(1-np.clip(sock,0,.4)*[.25,.38,.38][0:3] if False else 1-np.clip(sock,0,.4)[:,None]*np.array([.35,.55,.5]))
    th=np.degrees(np.arctan2(np.abs(P[:,0]),P[:,2]-(ey[2]-.085*S)));u=(P[:,1]-ey[1])/H
    hl=np.interp(th,*o['hairline']);scalp=np.clip((u-hl)/.08+.5,0,1)*(hw>.5)*(~EAR)
    if 'band' in o:scalp*=np.clip((o['band'](th)-u)/.08+.5,0,1)
    hc=np.array(o['hairdark']);col=col*(1-scalp[:,None]*o.get('scalp',.85)*(1-hc))
    # inside of the mouth is dark red: every point with skin in front of it
    nm=body[(np.abs(P[body][:,0])<.036*S)&(np.abs(P[body][:,1]-mc[1])<.03*S)&(P[body][:,2]>mc[2]-.085*S)];ck=TB[np.isin(TB,nm).any(1)];A_,B_,C_=P[ck[:,0]],P[ck[:,1]],P[ck[:,2]];den=(B_[:,1]-C_[:,1])*(A_[:,0]-C_[:,0])+(C_[:,0]-B_[:,0])*(A_[:,1]-C_[:,1]);den=np.where(np.abs(den)<1e-12,1e-12,den);ins=np.zeros(NV)
    for v_ in nm:
        x_,y_,z_=P[v_];l1_=((B_[:,1]-C_[:,1])*(x_-C_[:,0])+(C_[:,0]-B_[:,0])*(y_-C_[:,1]))/den;l2_=((C_[:,1]-A_[:,1])*(x_-C_[:,0])+(A_[:,0]-C_[:,0])*(y_-C_[:,1]))/den;l3_=1-l1_-l2_;h_=(l1_>=0)&(l2_>=0)&(l3_>=0);zz=(l1_*A_[:,2]+l2_*B_[:,2]+l3_*C_[:,2])[h_]
        if len(zz) and (zz.max()>z_+.006*S or (Nb[v_,2]<.2 and zz.max()>z_+.0015*S)):ins[v_]=1
    col=col*(1-ins[:,None])+ins[:,None]*np.array([.16,.035,.035])
    im=(ins>0)&(P[:,1]-mc[1]<.013*S)&(P[:,1]-mc[1]>-.036*S);dz=np.clip(P[:,2]-(mc[2]-.040*S),0,1)*im;P[:,2]-=dz;P[:,0]*=1-.18*im;Nb=normals(P,TB)
    for k in('blink','smile','wide','squint'):            # eyelids always stay outside the eyeball
        k_=1.25 if k=='blink' else 1;MD[k]=MD[k]*k_;Q_=P+MD[k];mv=np.linalg.norm(MD[k],axis=1)>1e-5
        for e in E:
            d_=Q_-e;r_=np.linalg.norm(d_,axis=1);m=mv&(r_<er*1.055)&(P[:,2]>e[2]+.2*er)&(np.abs(d_[:,0])<er*1.3);Q_[m]=e+d_[m]/r_[m][:,None]*er*1.055
        MD[k]=Q_-P
    mn=[]
    for k in MN:mn.append((MD[k],normals(P+MD[k],TB)-Nb))
    part('skin',P[vi],Nb[vi],tri(Fi),W[vi],{'c':col[vi]},VT[uq[:,1]],[(a[vi],b[vi]) for a,b in mn])
    if not o.get('crowd'):
        from skin import paint;import time;t0=time.time();old=o.get('old',.3);paint(f'{OUT}/{name}',P[vi],Nb[vi],tri(Fi),VT[uq[:,1]],tri(Fi),joint,E,er,ey,mc,S,LIP[vi],old,o.get('freckles',0),o.get('stubble',0),o.get('spots',0),sum(map(ord,name)));print('   skin',round(time.time()-t0,1),'s')
    # ---- teeth and tongue
    lo=body[(np.abs(P[body][:,0])<.008*S)&(P[body][:,2]>mc[2]-.02*S)&(P[body][:,1]<mc[1]-.012*S)&(P[body][:,1]>mc[1]-.03*S)];jaw={m:MD[m][lo].mean(0)*(1 if m in('open',) else 0) for m in MN};hw1=np.zeros(len(KEEP));hw1[KI['head']]=1
    fz=P[lipv][:,2].max()-.0125*S;rx,rz=.0215*S,.030*S
    def arch(y0,y1,sgn,drop):       # one row of teeth on a curve, each tooth slightly rounded
        na,nh=155,9;an=np.linspace(-1.45,1.45,na);tq=(an/2.9+.5)*12;tf=tq%1;bump=1-np.abs(2*tf-1)**5;h=np.linspace(0,1,nh);AN,HH=np.meshgrid(an,h);BU=np.broadcast_to(bump,AN.shape)
        y=y0+(y1-y0)*HH*(1-.10*(1-BU))-sgn*0;t_=.0016*S*BU*np.sin(np.clip(HH,.0,1)*2.6+.3);X=(rx+t_)*np.sin(AN)*(1-.06*HH);Z=fz-rz*(1-np.cos(AN))+t_*np.cos(AN);Q=np.stack([X,y,Z],-1).reshape(-1,3)
        Qb=Q-np.stack([np.sin(AN)*.004*S,0*AN,np.cos(AN)*.004*S],-1).reshape(-1,3);i_=np.arange(na*nh).reshape(nh,na);f1=np.stack([i_[:-1,:-1],i_[:-1,1:],i_[1:,1:],i_[1:,:-1]],-1).reshape(-1,4);n_=na*nh;e=i_[-1];f2=np.stack([e[:-1],e[1:],e[1:]+n_,e[:-1]+n_],-1);f3=f1[:,::-1]+n_;f=np.concatenate([f1,f2,f3]);Q=np.concatenate([Q,Qb])
        T=tri(f);N_=normals(Q,T);fr=(N_[:n_]*np.stack([np.sin(AN),0*AN,np.cos(AN)],-1).reshape(-1,3)).sum();
        if fr<0:T=T[:,::-1];N_=-N_
        return Q,N_,T,np.full(len(Q),float(drop))
    U_=arch(mc[1]+.0075*S,mc[1]-.0015*S,1,0);L_=arch(mc[1]-.0115*S,mc[1]-.0035*S,-1,1);Q=np.concatenate([U_[0],L_[0]]);N_=np.concatenate([U_[1],L_[1]]);T=np.concatenate([U_[2],L_[2]+len(U_[0])]);dr_=np.concatenate([U_[3],L_[3]])
    part('teeth',Q,N_,T,np.tile(hw1,(len(Q),1)),{},None,[(dr_[:,None]*jaw[m],0*Q) for m in MN])
    a1,a2=np.meshgrid(np.linspace(0,np.pi,18),np.linspace(0,2*np.pi,25));Dn=np.stack([np.sin(a1)*np.cos(a2),np.cos(a1),np.sin(a1)*np.sin(a2)],-1).reshape(-1,3);Q=Dn*np.array([.0155,.0042,.024])*S;Q[:,1]-=.002*S*np.exp(-(Q[:,0]/(.003*S))**2);Q+=np.array([0,mc[1]-.0095*S,fz-.0275*S]);i_=np.arange(18*25).reshape(25,18);f=np.stack([i_[:-1,:-1],i_[:-1,1:],i_[1:,1:],i_[1:,:-1]],-1).reshape(-1,4);T=tri(f);N_=Dn/np.array([.0155,.0042,.024]);N_/=np.linalg.norm(N_,axis=1,keepdims=True);tn=np.cross(Q[T[:,1]]-Q[T[:,0]],Q[T[:,2]]-Q[T[:,0]])
    if (tn*N_[T[:,0]]).sum()<0:T=T[:,::-1]
    part('tongue',Q,N_,T,np.tile(hw1,(len(Q),1)),{},None,[(np.ones((len(Q),1))*jaw[m]*.93,0*Q) for m in MN])
    nu,nv=49,14;uu,vv=np.meshgrid(np.linspace(0,2*np.pi,nu),np.linspace(0,1,nv));f_=np.sqrt(np.clip(1-vv**2.2,0,1));X=.0285*S*np.cos(uu)*f_;Y=mc[1]-.002*S+.0155*S*np.sin(uu)*f_;Z=fz-.001*S-.030*S*(1-np.sqrt(np.clip(1-(X/(.031*S))**2,0,1)))-.055*S*vv;Q=np.stack([X,Y,Z],-1).reshape(-1,3);lw=np.clip(.5-1.1*np.sin(uu)*f_,0,1).ravel()[:,None]
    i_=np.arange(nu*nv).reshape(nv,nu);f=np.stack([i_[:-1,:-1],i_[:-1,1:],i_[1:,1:],i_[1:,:-1]],-1).reshape(-1,4);T=tri(f);N_=np.tile([0,0,1.],(len(Q),1));part('bag',Q,N_,T,np.tile(hw1,(len(Q),1)),{},None,[(lw*jaw[m],0*Q) for m in MN])
    meta['eye']=[e.tolist() for e in E];meta['er']=float(er)
    # ---- clothes: the same body a little larger and calmer
    f=FV['helper-tights'];ix,iv=np.unique(f,return_inverse=True);f=iv.reshape(-1,4);Q=P[ix];Wq=W[ix]
    f,(Q,Wq)=subdiv(f,[Q,Wq]);f,(Q,Wq)=subdiv(f,[Q,Wq]);A=lap(f,len(Q));bt=cKDTree(P[body])
    for _ in range(4):Wq=A@Wq
    def shell(it,mar):
        q=Q.copy()
        for _ in range(it):q=.4*q+.6*(A@q)
        T=tri(f);n=normals(q,T)
        for _ in range(3):
            dd,j=bt.query(q);b=body[j];h=((q-P[b])*Nb[b]).sum(1);push=np.clip(mar-h,0,.05);
            for _ in range(3):push=np.maximum(push*.5,A@push)
            q=q+n*push[:,None];n=normals(q,T)
        for _ in range(2):q=.5*q+.5*(A@q)
        return q,T
    q,T=shell(22 if o['long'] else 26,.008);sc,tc,oc,ap=cuts(q,Wq)
    nn=normals(q,T);l1=np.linalg.norm(joint['lowerarm01.L']-joint['upperarm01.L']);fold=np.zeros(len(q))
    for s in 'LR':
        e=joint['lowerarm01.'+s];d=np.linalg.norm(q-e,axis=1);fold+=np.exp(-(d/.085)**2)*.0026*np.sin((q-e)@np.array([.5,1,.35])*95+q[:,2]*30)
        a=joint['upperarm01.'+s]-[0,.09,0];d=np.linalg.norm(q-a,axis=1);fold+=np.exp(-(d/.1)**2)*.002*np.sin((q-a)@np.array([-np.sign(a[0])*.8,1,.2])*105)
    wy=hipY+.02;fold+=0*np.exp(-((q[:,1]-wy)/.085)**2)*.0042*np.sin(q[:,1]*120+np.sin(q[:,0]*14+1)*2.2+q[:,2]*8)*(np.abs(ap)<.05*0+10)*(sc<.3)
    flare=np.clip((hipY-.02-q[:,1])/.07,0,1)*(sc>-.2)
    qs=q+nn*(fold+.004+.006*flare)[:,None]
    # boxy drape: cloth falls from chest and belly instead of hugging the waist
    # the shirt hangs from chest, back and belly (never sucked in at the waist)
    armq=sum(Wq[:,KI[k]] for k in KEEP if any(x in k for x in('upperarm','lowerarm','wrist','finger')));tor=(armq<.3)&(qs[:,1]<sY-.06)&(qs[:,1]>hipY-.2);ang=np.arctan2(qs[:,0],qs[:,2]-nb[2]-.02);rad=np.hypot(qs[:,0],qs[:,2]-nb[2]-.02);na,nh=64,60;ys=np.linspace(sY-.06,hipY-.2,nh);ai=((ang+np.pi)/(2*np.pi)*na)%na
    gr=np.zeros((nh,na));tk=cKDTree(np.stack([np.cos(ang[tor])*.25,np.sin(ang[tor])*.25,qs[tor][:,1]],1));aa=(np.arange(na)/na*2-1)*np.pi;G1,G2=np.meshgrid(aa,ys);d,j=tk.query(np.stack([np.cos(G1.ravel())*.25,np.sin(G1.ravel())*.25,G2.ravel()],1),k=6);gr=rad[tor][j].mean(1).reshape(nh,na);g0=gr.copy();dy=ys[0]-ys[1]
    for r_ in range(1,nh):gr[r_]=np.maximum(gr[r_],gr[r_-1]-o.get('drape',.16)*dy)
    for _ in range(8):gr=.5*gr+.125*(np.roll(gr,1,1)+np.roll(gr,-1,1)+np.vstack([gr[:1],gr[:-1]])+np.vstack([gr[1:],gr[-1:]]))
    gr=np.maximum(gr,g0);from_=np.clip((ys[0]-qs[:,1])/dy,0,nh-1.001);r0=from_.astype(int);fr_=from_-r0;a0=ai.astype(int)%na;fa_=ai-np.floor(ai);a1=(a0+1)%na
    gv=(1-fr_)*((1-fa_)*gr[r0,a0]+fa_*gr[r0,a1])+fr_*((1-fa_)*gr[r0+1,a0]+fa_*gr[r0+1,a1]);armq=sum(Wq[:,KI[k]] for k in KEEP if any(x in k for x in('upperarm','lowerarm','wrist','finger')));bl_=np.clip((sY-.06-qs[:,1])/.08,0,1)*(armq<.25)*(qs[:,1]>hipY-.2);dr=np.clip(gv-rad,0,.09)*bl_
    low_=np.clip((sY-.2-qs[:,1])/.3,0,1)*bl_;dr=dr+.0045*low_*np.sin(ang*9+qs[:,1]*9)+.003*low_*np.sin(ang*17-qs[:,1]*14);
    for _ in range(3):dr=A@dr
    qs=qs+np.stack([np.sin(ang),0*ang,np.cos(ang)],1)*dr[:,None]
    BP=os.environ.get('BPY','/tmp/bpyenv/bin/python');import subprocess,hashlib,tempfile
    def drape(key,v,fq,pin,cv,cf,grow,frames=26,gap=.004,bend=.6,self_=0):   # let Blender drop the cloth on the body (result is kept, so it runs only once)
        d_=os.path.join(tempfile.gettempdir(),'drape');os.makedirs(d_,exist_ok=True);h_=hashlib.md5(b''.join(np.ascontiguousarray(x).round(6).tobytes() for x in(v,fq,pin,cv))+str((grow,frames,gap,bend,self_)).encode()).hexdigest()[:12];i_=f'{d_}/{name}-{key}-{h_}.npz';o_=i_[:-4]+'-out.npz'
        if not os.path.exists(o_):
            np.savez(i_,v=v,f=fq,pin=pin,cv=cv,cf=cf,grow=grow,frames=frames,gap=gap,bend=bend,self=self_);r=subprocess.run([BP,os.path.join(HERE,'drape.py'),i_,o_],capture_output=True,text=True)
            if r.returncode or not os.path.exists(o_):print('   no Blender cloth for',key,r.stderr[-300:]);return v
        return np.load(o_)['v']
    sim=o.get('sim',not o.get('crowd'))
    def sub(mask,v):        # only the quads that are this garment
        ff=f[mask[f].max(1)];i_,j_=np.unique(ff,return_inverse=True);return i_,j_.reshape(-1,4)
    # ---- folds: single creases pressed along lines on the cloth, each a soft ridge with a valley beside it
    fr2=np.random.default_rng(77+sum(map(ord,name)))
    def crease(q,lines):
        N_=normals(q,T);tq=cKDTree(q);h=np.zeros(len(q))
        for pts,amp,w in lines:
            pts=np.asarray(pts,float);_,j=tq.query(pts)
            for _k in range(2):pts=q[j]*.5+pts*.5
            pts[1:-1]=.25*pts[:-2]+.5*pts[1:-1]+.25*pts[2:];_,j=tq.query(pts);nl=N_[j];m=len(pts);d,i=cKDTree(pts).query(q,distance_upper_bound=w*5);ok=np.isfinite(d);i=i[ok];d=d[ok];tt=i/(m-1);tap=np.sin(np.pi*np.clip(tt*.94+.03,0,1)**.75)**.8;fc=np.clip((N_[ok]*nl[i]).sum(1)*2-.3,0,1)
            h[ok]+=amp*tap*fc*(np.exp(-(d/w)**2)-.5*np.exp(-((d-w*1.9)/(w*.9))**2))
        h=np.clip(h,-.008,.013);return .6*h+.4*(A@h)
    jit=lambda a=1:fr2.uniform(-1,1)*a
    def ln(a,b,sag=0.,n=34):        # a slightly hanging line from a to b
        t=np.linspace(0,1,n)[:,None];a=np.array(a,float);b=np.array(b,float);p=a+(b-a)*t;p[:,1]-=sag*np.sin(np.pi*t[:,0]);p[:,1]+=.004*np.sin(t[:,0]*7+jit(3));return p
    def ring(A0,B0,f0,th0,th1,slope,r=.06,n=34):  # part of a ring round an arm or leg
        ax=(B0-A0);L=np.linalg.norm(ax);ax/=L;e1=np.cross(ax,[1.,0,0]) if abs(ax[0])<.8 else np.cross(ax,[0,1.,0]);e1/=np.linalg.norm(e1);e2=np.cross(ax,e1);e1=-e1 if e1[2]<0 else e1;th=np.linspace(th0,th1,n);return A0+ax*(f0*L)+np.outer(np.cos(th),e1)*r+np.outer(np.sin(th),e2)*r+np.outer((th-th0)/(th1-th0)-.5,ax)*slope
    FA=.35 if sim else 1.;LS=[];bz=nb[2];
    for s_ in(1,-1):
        ax_=s_*(abs(joint['upperarm01.L'][0])-.035);ay=sY-.105
        for z_ in(.16,-.16):
            for k_ in range(4):
                if fr2.random()<.42:continue
                an=np.radians(20+k_*19+jit(13));L_=.15+.05*k_+jit(.03);a_=[ax_-s_*.004*k_,ay-.012*k_,bz+z_*.7];LS.append((ln(a_,[a_[0]-s_*np.cos(an)*L_,a_[1]-np.sin(an)*L_,bz+z_],-.008),.0058*FA*(1+jit(.35)),.012+.002*k_))
            for k_ in range(2):LS.append((ln([s_*(.10+.03*k_),sY-.01,bz+z_*.6],[s_*(.045+.05*k_),sY-.13-.03*k_,bz+z_],0),.004*FA,.012))
            for k_ in range(3):     # bunching above the hem
                if fr2.random()<.3:continue
                y_=hipY+.015+.05*k_+jit(.024);x_=s_*(.15-.01*k_);LS.append((ln([x_,y_+.018,bz+z_*.5],[s_*(.03+jit(.075)),y_-.014+jit(.03),bz+z_],.014),.0075*FA,.0115))
        for k_ in range(3):LS.append((ln([s_*.19,hipY+.02+.05*k_,bz+.06],[s_*.19,hipY+.03+.05*k_+jit(.02),bz-.07],.012),.007*FA,.011))
        S0,E0,W0=joint['upperarm01.'+('L' if s_>0 else 'R')],joint['lowerarm01.'+('L' if s_>0 else 'R')],joint['wrist.'+('L' if s_>0 else 'R')]
        for k_ in range(4):t_=jit(3.1);LS.append((ring(S0,E0,.2+.14*k_,t_,t_+2.2+jit(.5),.07*(1 if k_%2 else -1)),.0055*FA,.010))
        if o['long']:
            for k_ in range(6):t_=jit(.9)+(0 if k_%2 else .8);LS.append((ring(S0,E0,.82+.07*k_,t_-1.5,t_+1.5,.035*(1 if k_%2 else -1)),.0075*FA,.0095))
            for k_ in range(4):t_=jit(3.1);LS.append((ring(E0,W0,.28+.15*k_,t_,t_+2.3,.06*(1 if k_%2 else -1)),.005*FA,.009))
            for k_ in range(3):LS.append((ring(E0,W0,.84+.055*k_,k_*2.,k_*2.+4.2,.012),.0055*FA,.0075))
    hs_=crease(qs,LS);qs=qs+normals(qs,T)*hs_[:,None]
    bd_=FV['body'];bd_=bd_[(hw[bd_].max(1)<.5)]
    if sim:
        import time;t0=time.time();si,sf=sub(sc>-.012,qs);pin=np.clip(1-sc[si]/.012,0,1)*((Q[si][:,1]>sY-.12)|(ap[si]>.05));pin=np.maximum(pin,(Q[si][:,1]>sY-.015)*(ap[si]<.0)*.6);qn=drape('shirt',qs[si]+normals(qs,T)[si]*.004,sf,pin,P,tri(bd_),.04,bend=2.2);mv=qn-qs[si];L_=lap(sf,len(si));
        for _ in range(3):mv=.4*mv+.6*(L_@mv)
        mv*=np.clip(.09/np.maximum(np.linalg.norm(mv,axis=1),1e-9),0,1)[:,None];qs=qs.copy();qs[si]+=mv;print('   shirt',round(time.time()-t0,1),'s, moved mm',np.round(np.percentile(np.linalg.norm(mv,axis=1)*1000,[50,95,100]),1))
    def keepf(q,c,lo=-.02):
        ff=f[c[f].max(1)>lo];ix2,iv2=np.unique(ff,return_inverse=True);return ix2,tri(iv2.reshape(-1,4))
    def cloth(key,q,c,uvs):
        N_=normals(q,T);i2,t2=keepf(q,c);hv=((A@(A@(A@q))-q)*N_).sum(1);hv=A@hv;part(key,q[i2],N_[i2],t2,Wq[i2],{'k':c[i2],'fo':hv[i2]},np.stack([np.arctan2(q[i2][:,0],q[i2][:,2]-.02)/6.283*uvs+.5,q[i2][:,1]*uvs*.95],1))
    cloth('shirt',qs,sc,1.0)
    kn=joint['root'][1]*.52;lo_=np.clip((kn+.12-q[:,1])/(kn),0,1);leg=q+nn*(.003+.027*lo_+.003*np.sin(q[:,1]*48+q[:,2]*26+q[:,0]*12)*np.exp(-((q[:,1]-kn)/.1)**2)+.0045*np.clip((.3-q[:,1])/.25,0,1)*np.sin(q[:,1]*62+q[:,0]*22+q[:,2]*14))[:,None]
    for _ in range(6):leg=.5*leg+.5*(A@leg)
    LP=[];hx_=abs(joint['upperarm01.L'][0])*.5
    for s_ in(1,-1):
        xk=np.median(np.abs(leg[(np.abs(leg[:,1]-kn)<.02)][:,0]))*s_;H0=np.array([s_*.095,hipY-.06,0.01]);K0=np.array([xk,kn,0.01]);F0=np.array([xk*1.12,.06,0.0])
        for z_ in(.13,-.13):
            for k_ in range(4):an=np.radians(-12+k_*20+jit(5));L_=.13+.02*k_;a_=[s_*.02,hipY-.115-.012*k_,z_*.8];LP.append((ln(a_,[a_[0]+s_*np.cos(an)*L_,a_[1]+np.sin(an)*L_*(-1 if k_>2 else 1)*.6,z_],0),.0065*FA,.0115))
        for k_ in range(6):t_=(0 if k_%2 else np.pi)+jit(.6);LP.append((ring(H0,F0,(hipY-.06-kn)/(hipY-.12)-.11+.042*k_,t_-1.25,t_+1.25,.05*(1 if k_%2 else -1),r=.08),.0075*FA,.0115))
        for k_ in range(3):t_=jit(3.1);LP.append((ring(H0,K0,.3+.16*k_,t_,t_+2.,.10*(1 if k_%2 else -1),r=.09),.005*FA,.013))
        for k_ in range(6):t_=k_*2.1+jit(.5);LP.append((ring(K0,F0,.52+.085*k_,t_-1.5,t_+1.5,.035*(1 if k_%2 else -1),r=.07),(.005+.0008*k_)*FA,.011))
    leg=leg+normals(leg,T)*crease(leg,LP)[:,None]
    if sim:
        t0=time.time();si,sf=sub(tc>-.012,leg);pin=np.clip((leg[si][:,1]-(hipY-.11))/.03,0,1);pin=np.maximum(pin,(tc[si]<.004)*.9);qn=drape('pants',leg[si]+normals(leg,T)[si]*.003,sf,pin,P,tri(bd_),.035,bend=2.6);mv=qn-leg[si];L_=lap(sf,len(si))
        for _ in range(2):mv=.5*mv+.5*(L_@mv)
        mv*=np.clip(.09/np.maximum(np.linalg.norm(mv,axis=1),1e-9),0,1)[:,None];leg=leg.copy();leg[si]+=mv;print('   pants',round(time.time()-t0,1),'s, moved mm',np.round(np.percentile(np.linalg.norm(mv,axis=1)*1000,[50,95,100]),1))
    leg=np.where((q[:,1]>.02)[:,None],leg,q)
    sh=q.copy();As=A
    for _ in range(25):sh=np.where((q[:,1]<.16)[:,None],.4*sh+.6*(As@sh),sh)
    sh=sh+normals(sh,T)*.007;sh[:,1]=np.maximum(sh[:,1],.004);cloth('shoe',sh,np.minimum(.088-sh[:,1],.1),1.0)
    # ---- apron: a real hanging cloth over chest and belly
    wi=np.where(((sc>-.05)|(tc>-.05))&(armq<.15))[0];wt=cKDTree(qs[wi]);
    def front(x,y,rad=.016):
        m=(np.abs(ap)>=0);return None
    nq=normals(qs,T);sel=(np.maximum(sc,tc)>-.02)&(armq<.3)&(nq[:,2]>.02);pf=np.where((sc>0)[:,None],qs,leg)[sel];pf=pf;t2=cKDTree(pf[:,:2])
    def zf(x,y):
        d,j=t2.query(np.stack([x,y],1),k=14);w=np.exp(-(d/.014)**2)+1e-9;z=pf[j,2];return (z*w*np.exp(z*25)).sum(1)/(w*np.exp(z*25)).sum(1)
    if o.get('apron'):
        half=o['apron'];nx,ny=96,150;y1=sY-.085;y0=hipY-.36;X,Y=np.meshgrid(np.linspace(-half,half,nx),np.linspace(y1,y0,ny));Z=zf(X.ravel(),Y.ravel()).reshape(ny,nx);Zr=Z.copy()
        for r in range(1,ny):Z[r]=np.maximum(Z[r],Z[r-1]-.00066*(1+r/ny))          # hangs from the widest point
        for _ in range(36):
            Zp=np.pad(Z,1,mode='edge');Z=np.maximum(.25*(Zp[2:,1:-1]+Zp[:-2,1:-1]+Zp[1:-1,2:]+Zp[1:-1,:-2]),Z-.0006)
        Z=np.maximum(Z,Zr+.006)
        low=np.clip((hipY-.02-Y)/.3,0,1);Z+=.009
        def pl(x0,y0_,x1,y1_,amp,w):        # one hanging fold from the tie or strap, wider and deeper towards the hem
            t=np.clip((y0_-Y)/(y0_-y1_),0,1);xc=x0+(x1-x0)*t**.8+.006*np.sin(t*5+x0*40);w_=w*(.55+.75*t);on=np.clip((y0_-Y)/.06,0,1);d=(X-xc)/w_;return amp*on*(.45+.75*t)*(np.exp(-d**2)-.45*np.exp(-((np.abs(d)-1.9)/.9)**2))
        wy_=joint['spine02'][1]-.0
        for s_ in(1,-1):
            Z+=pl(s_*half*.97,wy_-.02,s_*half*.60,y0,.016*FA,.020)+pl(s_*half*.90,wy_+.0,s_*half*.22,y0,.013*FA,.018)+pl(s_*half*.98,wy_-.07,s_*half*.88,y0,.013*FA,.016)
            a_=np.array([s_*.105,y1-.01]);
            for k_,(dx,dy_) in enumerate(((-.085,-.10),(-.05,-.16),(-.008,-.19))):    # pulls from the straps
                b_=a_+[s_*dx,dy_];v_=b_-a_;t=np.clip(((X-a_[0])*v_[0]+(Y-a_[1])*v_[1])/(v_@v_),0,1);d=np.hypot(X-a_[0]-v_[0]*t,Y-a_[1]-v_[1]*t)/.0095;Z+=.0055*FA*np.sin(np.pi*t**.7)*(np.exp(-d**2)-.4*np.exp(-((d-1.9)/.9)**2))
        Z+=pl(.012,wy_-.04,-.02,y0,.008*FA,.018);
        for k_ in range(4):y_=wy_+.03-.022*k_;s_=1 if k_%2 else -1;xr=np.clip((s_*X+.02)/half,0,1);d=(Y-(y_+.02*xr-.01))/.0085;Z+=.0022*FA*np.sin(np.pi*xr)*(np.exp(-d**2)-.4*np.exp(-((np.abs(d)-1.9)/.9)**2))
        pa=np.stack([X.ravel(),Y.ravel(),Z.ravel()],1)
        idx=np.arange(nx*ny).reshape(ny,nx);fa=np.stack([idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]],-1).reshape(-1,4);Ta=tri(fa);Na=normals(pa,Ta)
        if Na[:,2].mean()<0:Ta=Ta[:,::-1];Na=-Na
        mid=joint['spine02'][1]+.02;wd=half-.004-(half-.118)*1/(1+np.exp(-(pa[:,1]-mid)/.022));ka=np.minimum(wd-np.abs(pa[:,0]),np.minimum(y1-.003-pa[:,1],pa[:,1]-y0-.003))
        d,j=wt.query(pa,k=60);Wa=Wq[wi[j]].mean(1);Wa[:,[i for i,k in enumerate(KEEP) if any(s in k for s in('arm','wrist','finger','clav'))]]=0;lg_=[i for i,k in enumerate(KEEP) if 'leg' in k or 'foot' in k];pass;Wa/=np.maximum(Wa.sum(1,keepdims=True),1e-6)
        if sim:
            m_=ka>-.004;ff=fa[m_[fa].all(1)];i_,j_=np.unique(ff,return_inverse=True);ff=j_.reshape(-1,4);v_=pa[i_];pin=np.clip(1-(y1-.003-v_[:,1])/.014,0,1)*.95;pin=np.maximum(pin,.95*(np.abs(v_[:,1]-mid+.045)<.016)*(half-np.abs(v_[:,0])<.014))
            mix_=np.where((sc>0)[:,None],qs,leg);cf_=f[(armq[f].max(1)<.6)&(q[f][:,:,1].min(1)>.15)];c_=[mix_,tri(cf_)];qn=drape('apron',v_+np.array([0,0,.004]),ff,pin,c_[0],c_[1],.03,frames=34,gap=.009,bend=2.2);pa=pa.copy();pa[i_]=qn;G_=pa.reshape(ny,nx,3)
            d_=cKDTree(pa[i_]).query(pa)[1];pa=np.where(m_[:,None],pa,pa[i_][d_]+(np.stack([X.ravel(),Y.ravel(),Z.ravel()],1)-v_[d_]));Na=normals(pa,Ta);Na=Na if Na[:,2].mean()>0 else -Na
        Gq=pa.reshape(ny,nx,3).copy();G0=Gq.copy()
        for _ in range(6):Zp=np.pad(Gq,((1,1),(1,1),(0,0)),mode='edge');Gq=.25*(Zp[2:,1:-1]+Zp[:-2,1:-1]+Zp[1:-1,2:]+Zp[1:-1,:-2])
        fo_=((Gq-G0).reshape(-1,3)*Na).sum(1);uva=np.stack([X.ravel()/.46+.5,Y.ravel()],1)
        part('apron',pa,Na,Ta,Wa,{'k':ka,'fo':fo_},uva)
        # no trousers or shirt right behind the apron, so nothing can poke through when they move
        for kk in(0,1):
            g_=(leg,qs)[kk];ng=normals(g_,T);d_,j_=cKDTree(pa[m_][:,:2] if sim else pa[:,:2]).query(g_[:,:2]);hid=np.minimum(np.minimum(half-(.06 if kk else .03)-np.abs(g_[:,0]),g_[:,1]-y0-.05),y1-.06-g_[:,1]);hid=np.minimum(hid,(ng[:,2]-.30)*.08);hid=np.minimum(hid,np.interp(g_[:,1],[mid-.01,mid+.05],[9,-9]) if True else hid)
            if kk:sc2=np.where(hid>0,np.minimum(sc,-hid-.0005),np.minimum(sc,9))
            else:tc=np.where(hid>0,np.minimum(tc,-hid-.0005),tc)
        cloth('shirt',qs,sc2,1.0)
        # straps
        PP,TT,NN=[],[],[];n0=0
        for s in(-1,1):
            t=np.linspace(0,1,14);x=s*(.108-.035*t);y=y1-.012+t*(nb[1]-.0-y1+.02);z=zf(x,y)+.007;c=np.stack([x,y,z],1);c=np.concatenate([c,[[s*.066,nb[1]+.018,nb[2]-.0],[s*.05,nb[1]+.0,nb[2]-.06]]]);tg=np.gradient(c,axis=0);tg/=np.linalg.norm(tg,axis=1,keepdims=True);bi=np.cross(tg,[0,0,1.]);bi/=np.linalg.norm(bi,axis=1,keepdims=True);no=np.cross(bi,tg)
            for a in range(8):
                th_=a/8*6.283;PP.append(c+bi*np.cos(th_)*.011+no*np.sin(th_)*.003);NN.append(bi*np.cos(th_)*.3+no*np.sin(th_))
            m=len(c)
            for a in range(8):
                for i in range(m-1):A0,B0=n0+a*m+i,n0+((a+1)%8)*m+i;TT+=[[A0,B0,A0+1],[B0,B0+1,A0+1]]
            n0+=8*m
        PP=np.concatenate(PP);NN=np.concatenate(NN);d,j=wt.query(PP,k=4);part('strap',PP,NN,np.array(TT),Wq[wi[j]].mean(1),{},PP[:,:2]*2)
    cloth('pants',leg,tc,1.0)
    if o.get('scarf'):   # head scarf: cloth over the head and round the chin
        c0=np.array([0,ey[1]-.012*S,hz_-.006]);nt,nf=96,80;vs=body[(hw[body]+W[body][:,KI['neck01']]>.5)&(P[body][:,1]>nb[1]+.0)];dv=P[vs]-c0;rv=np.linalg.norm(dv,axis=1);dv/=rv[:,None];td=cKDTree(dv)
        ph=np.linspace(0,2*np.pi,nt,endpoint=False);tv=np.linspace(.001,np.pi*.86,nf);PH,TV=np.meshgrid(ph,tv);D_=np.stack([np.sin(TV)*np.sin(PH),np.cos(TV),np.sin(TV)*np.cos(PH)],-1);d,j=td.query(D_.reshape(-1,3),k=10);r_=rv[j].max(1).reshape(nf,nt);r0_=r_.copy()
        for _ in range(26):
            u_=np.vstack([r_[:1].mean()*np.ones((1,nt)),r_[:-1]]);w_=np.vstack([r_[1:],r_[-1:]]);r_=.5*r_+.125*(np.roll(r_,1,1)+np.roll(r_,-1,1)+u_+w_);r_=np.maximum(r_,np.where(TV<2.3,r0_*.985,0))
        r_=r_+.007*S+.0016*np.sin(PH*13+TV*6)*np.clip(TV,0,1)+.0012*np.sin(PH*7-TV*17);qq=(c0+D_*r_[...,None]).reshape(-1,3);ii=np.arange(nf*nt).reshape(nf,nt);ff=np.stack([ii[:-1],ii[1:],np.roll(ii,-1,1)[1:],np.roll(ii,-1,1)[:-1]],-1).reshape(-1,4)
        cy_=ey[1]-.014*S;xx=qq[:,0]/(.061*S);yy=(qq[:,1]-cy_)/np.where(qq[:,1]>cy_,.081*S,.094*S);kq=np.where(qq[:,2]>hz_-.01,(np.sqrt(xx**2+yy**2)-1)*.065*S,.05);kq=np.minimum(kq,qq[:,1]-(nb[1]+.012));T3=tri(ff);n3=normals(qq,T3)
        if (n3*(qq-c0)).sum()<0:T3=T3[:,::-1];n3=-n3
        qq=qq+n3*(.0045*np.exp(-(np.clip(kq,0,1)/.007)**2))[:,None];n3=normals(qq,T3);d,j=cKDTree(P[body]).query(qq,k=3);part('scarf',qq,n3,T3,W[body[j]].mean(1),{'k':kq},np.stack([((PH.ravel()+np.pi)%(2*np.pi))/6.283*1.0,TV.ravel()*.36],1))
    if o.get('logo'):   # the print follows the chest
        n=14;cx,cy_,s=.088,sY-.095,.058;X,Y=np.meshgrid(np.linspace(-s,s,n),np.linspace(s,-s,n));pl=np.stack([X.ravel()+cx,Y.ravel()+cy_],1);z=zf(pl[:,0],pl[:,1])+.0045;pl=np.column_stack([pl,z]);ii=np.arange(n*n).reshape(n,n);fa=np.stack([ii[:-1,:-1],ii[1:,:-1],ii[1:,1:],ii[:-1,1:]],-1).reshape(-1,4);d,j=wt.query(pl,k=4);part('logo',pl,normals(pl,tri(fa)),tri(fa),Wq[wi[j]].mean(1),{},np.stack([X.ravel()/s/2+.5,Y.ravel()/s/2+.5],1))
    # ---- hair: thousands of single strands that grow from the skin
    hb=body[(hw[body]>.35)];ht=cKDTree(P[hb]);Ft3=TB[(hw[TB].min(1)>.3)]
    ar=.5*np.linalg.norm(np.cross(P[Ft3[:,1]]-P[Ft3[:,0]],P[Ft3[:,2]]-P[Ft3[:,0]]),axis=1)
    def roots(n,w):
        pw=ar*np.maximum(0,w[Ft3].mean(1));k=rng.choice(len(Ft3),n,p=pw/pw.sum());r1,r2=np.sqrt(rng.random(n)),rng.random(n);b=np.stack([1-r1,r1*(1-r2),r1*r2],1);t=Ft3[k];R=(P[t]*b[...,None]).sum(1);N=(Nb[t]*b[...,None]).sum(1);return R,N/np.linalg.norm(N,axis=1,keepdims=True),t,b
    hairs={}
    def grow(key,R,N,t,b,flow,ln,rad,seg=5,stand=.35,grav=0.,clear=.004,stiff=.5,rnd=.18,thick=.0,shade=(.55,1.25)):
        n=len(R);ln=ln*(.75+.5*rng.random(n)) if np.ndim(ln)==0 else ln;lay=rng.random(n)*thick;C=[R+N*(-.001)];nn=N.copy();d=flow(R)+nn*stand;d+=rng.normal(size=(n,3))*rnd;d/=np.linalg.norm(d,axis=1,keepdims=True);p=C[0]+nn*lay[:,None]*.0
        for s in range(seg):
            f2=flow(p);d=d*stiff+(1-stiff)*(f2/np.maximum(np.linalg.norm(f2,axis=1,keepdims=True),1e-9));d[:,1]-=grav*(s+1)/seg;d/=np.linalg.norm(d,axis=1,keepdims=True);p=p+d*(ln/seg)[:,None]
            dd,j=ht.query(p);v=hb[j];h=((p-P[v])*Nb[v]).sum(1);need=clear+lay*min(1,(s+1)/2);p=p+Nb[v]*np.clip(need-h,0,.05)[:,None];C.append(p)
        C=np.stack(C,1);mo=[np.round(((MD[m][t]*b[...,None]).sum(1))*(({'open':.0,'oo':.4}.get(m,1)) if key=='stache' else 1)/.05*32767).clip(-32767,32767) for m in MN];sh=shade[0]+(shade[1]-shade[0])*rng.random(n)
        hairs.setdefault(key,[]).append((C,np.full(n,rad)*(.8+.4*rng.random(n)),sh,np.stack(mo,1)))
    hz=ey[2]-.085*S;out=lambda p:(p-np.array([0,ey[1]+.01,hz]))
    def side(w):return w*(~EAR)*(hw>.5)
    ctx=dict(P=P,S=S,ey=ey,H=H,u=u,th=th,E=E,er=er,mc=mc,tip=tip,chin=chin,scalp=side(scalp),roots=roots,grow=grow,out=out,side=side,rng=rng,np=np,hz=hz,LIP=LIP,N=Nb,top=top,EAR=EAR)
    # brows and lashes for everybody
    ex=abs(E[0][0]);bw=o.get('brow',1)
    for s in(1,-1):
        x=P[:,0]*s;bx=np.clip((x-.25*ex)/(1.62*ex),0,1);yc=ey[1]+er*(1.42+.55*np.sin(np.minimum(bx*1.25,1)*2.2)-.3*bx**3);hh=er*.2*bw*(1.1-.6*bx);w=np.exp(-((P[:,1]-yc)/hh)**2)*(x>.25*ex)*(x<1.87*ex)*(P[:,2]>ey[2]-.01)
        def fl(p,s=s):
            bx=np.clip((p[:,0]*s-.25*ex)/(1.62*ex),0,1);return np.stack([s*(.45+.8*bx),.75-1.25*bx,np.zeros(len(p))],1)
        grow('brow',*roots(int(420*bw),w),fl,.0125*S*(.7+.3*bw),.00042*S,4,.25,0,.0015,.6,.12,.004*bw)
    for g in('helper-l-eyelashes-1','helper-r-eyelashes-1','helper-l-eyelashes-2','helper-r-eyelashes-2'):
        c=E[0] if '-l-' in g else E[1];iv=np.unique(FV[g]);dd=np.linalg.norm(P[iv]-c,axis=1);o_=np.argsort(dd);m=len(iv)//2;ro=iv[o_[:m]];ti=iv[o_[m:]];tr=cKDTree(P[ti]);_,j=tr.query(P[ro]);
        rep=4 if g.endswith('1') else 2
        for _ in range(rep):
            k2=rng.integers(0,m,m);a=rng.random(m)[:,None];near=cKDTree(P[ro]).query(P[ro],k=2)[1][:,1];R=P[ro]*(1-a)+P[ro[near]]*a;D_=P[ti[j]]-P[ro];t=np.stack([ro,ro[near],ro],1);b=np.concatenate([1-a,a,a*0],1);L=o.get('lash',.5)*(1 if g.endswith('1') else .6)
            C=np.stack([R+D_*L*q+np.array([0,.0015*q*q if g.endswith('1') else 0,0]) for q in(0,.35,.7,1)],1);mo=[np.round(((MD[mm][t]*b[...,None]).sum(1))/.05*32767).clip(-32767,32767) for mm in MN];hairs.setdefault('lash',[]).append((C,np.full(m,.0003*S),np.full(m,.25),np.stack(mo,1)))
    if o.get('crowd'):hairs.clear()
    o['hair'](ctx)
    meta['hair']={}
    for k,v in hairs.items():
        sg={c[0].shape[1] for c in v}
        for q_ in sg:
            vv=[c for c in v if c[0].shape[1]==q_];C=np.concatenate([c[0] for c in vv]);meta['hair'][k+str(q_)]={'kind':k,'seg':int(q_),'c':put(C,'f4'),'r':put(np.concatenate([c[1] for c in vv]),'f4'),'s':put(np.concatenate([c[2] for c in vv]),'f4'),'m':put(np.concatenate([c[3] for c in vv]),'i2')}
    meta.update(top=float(top),hz=float(hz),H=float(H),S=float(S),ey=ey.tolist(),tip=tip.tolist(),mouth=mc.tolist(),earY=float(earc[:,1].mean()),earX=float(np.abs(earc[:,0]).max()),earZ=float(earc[:,2].mean()))
    open(f'{OUT}/{name}.bin','wb').write(b''.join(blob));json.dump(meta,open(f'{OUT}/{name}.json','w'));print(name,'%.1f MB'%(pos[0]/1e6),'height %.2f'%top,'hip %.2f'%bo,{k:v['i'][1]//3 for k,v in meta['parts'].items()},{k:v['r'][1] for k,v in meta['hair'].items()})
os.makedirs(OUT,exist_ok=True)
for n in (sys.argv[2:] or PEOPLE):build(n,PEOPLE[n])
