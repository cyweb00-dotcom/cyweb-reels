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
KEEP=['root','spine04','spine02','neck01','head','clavicle.L','upperarm01.L','lowerarm01.L','lowerarm02.L','wrist.L']+[f'finger{i}-{j}.L' for i in range(1,6) for j in (1,2,3)]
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
        P+=wa*target(f'macrodetails/caucasian-{sex}-{a}')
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
    def keepf(q,c,lo=-.02):
        ff=f[c[f].max(1)>lo];ix2,iv2=np.unique(ff,return_inverse=True);return ix2,tri(iv2.reshape(-1,4))
    def cloth(key,q,c,uvs):
        N_=normals(q,T);i2,t2=keepf(q,c);part(key,q[i2],N_[i2],t2,Wq[i2],{'k':c[i2]},np.stack([np.arctan2(q[i2][:,0],q[i2][:,2]-.02)/6.283*uvs+.5,q[i2][:,1]*uvs*.95],1))
    cloth('shirt',qs,sc,1.0)
    kn=joint['root'][1]*.52;lo_=np.clip((kn+.12-q[:,1])/(kn),0,1);leg=q+nn*(.003+.027*lo_+.003*np.sin(q[:,1]*48+q[:,2]*26+q[:,0]*12)*np.exp(-((q[:,1]-kn)/.1)**2)+.0045*np.clip((.3-q[:,1])/.25,0,1)*np.sin(q[:,1]*62+q[:,0]*22+q[:,2]*14))[:,None]
    for _ in range(6):leg=.5*leg+.5*(A@leg)
    leg=np.where((q[:,1]>.02)[:,None],leg,q);cloth('pants',leg,tc,1.0)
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
        half=o['apron'];nx,ny=56,90;y1=sY-.085;y0=hipY-.36;X,Y=np.meshgrid(np.linspace(-half,half,nx),np.linspace(y1,y0,ny));Z=zf(X.ravel(),Y.ravel()).reshape(ny,nx);Zr=Z.copy()
        for r in range(1,ny):Z[r]=np.maximum(Z[r],Z[r-1]-.0011*(1+r/ny))          # hangs from the widest point
        for _ in range(14):
            Zp=np.pad(Z,1,mode='edge');Z=np.maximum(.25*(Zp[2:,1:-1]+Zp[:-2,1:-1]+Zp[1:-1,2:]+Zp[1:-1,:-2]),Z-.0006)
        Z=np.maximum(Z,Zr+.006)
        low=np.clip((hipY-.02-Y)/.3,0,1);Z+=.008+.011*low*np.sin(X*34+.6)+.004*low*np.sin(X*71);pa=np.stack([X.ravel(),Y.ravel(),Z.ravel()],1)
        idx=np.arange(nx*ny).reshape(ny,nx);fa=np.stack([idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]],-1).reshape(-1,4);Ta=tri(fa);Na=normals(pa,Ta)
        if Na[:,2].mean()<0:Ta=Ta[:,::-1];Na=-Na
        mid=joint['spine02'][1]+.02;wd=half-.004-(half-.118)*1/(1+np.exp(-(pa[:,1]-mid)/.022));ka=np.minimum(wd-np.abs(pa[:,0]),np.minimum(y1-.003-pa[:,1],pa[:,1]-y0-.003))
        d,j=wt.query(pa,k=6);Wa=Wq[wi[j]].mean(1);Wa[:,[i for i,k in enumerate(KEEP) if any(s in k for s in('arm','wrist','finger','clav'))]]=0;Wa/=np.maximum(Wa.sum(1,keepdims=True),1e-6)
        part('apron',pa,Na,Ta,Wa,{'k':ka},np.stack([pa[:,0]/.46+.5,pa[:,1]],1))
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
