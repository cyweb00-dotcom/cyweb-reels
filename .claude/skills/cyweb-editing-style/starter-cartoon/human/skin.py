"""Paints skin detail for one person into two pictures: NAME-n.jpg (relief) and NAME-c.jpg (colour).
Knuckles, palm lines, nails, wrists, elbows, neck rings, face lines, pores, freckles. Everything is measured on the real 3D body."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter,distance_transform_edt
from PIL import Image
def paint(out,P,Nv,Tv,U,Tu,J,E,er,ey,mc,S,LIP,old,fre=0,stub=0,spots=0,seed=1,N=3072):
    rng=np.random.default_rng(seed);H=np.zeros((N,N),'f4');own=np.full((N,N),-1,'i4');uv=np.stack([U[:,0]*N-.5,(1-U[:,1])*N-.5],1);BC=np.zeros((N,N,2),'f4')
    for t,(a,b,c) in enumerate(uv[Tu]):       # which triangle covers each pixel
        x0,y0=np.maximum(np.floor(np.minimum(np.minimum(a,b),c)).astype(int),0);x1,y1=np.minimum(np.ceil(np.maximum(np.maximum(a,b),c)).astype(int)+1,N)
        D=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
        if abs(D)<1e-9 or x1<=x0 or y1<=y0:continue
        X,Y=np.meshgrid(np.arange(x0,x1)-a[0],np.arange(y0,y1)-a[1]);u=(X*(c[1]-a[1])-Y*(c[0]-a[0]))/D;v=(Y*(b[0]-a[0])-X*(b[1]-a[1]))/D;m=(u>=-.02)&(v>=-.02)&(u+v<=1.02);own[y0:y1,x0:x1][m]=t;BC[y0:y1,x0:x1][m]=np.stack([u,v],-1)[m]
    iy,ix=np.where(own>=0);t=own[iy,ix];w=BC[iy,ix];w=np.stack([1-w.sum(1),w[:,0],w[:,1]],1)[...,None];Q=(P[Tv[t]]*w).sum(1).astype('f4');G=(Nv[Tv[t]]*w).sum(1).astype('f4');lip=(LIP[Tv[t]]*w[...,0]).sum(1)
    A3=np.linalg.norm(np.cross(P[Tv[:,1]]-P[Tv[:,0]],P[Tv[:,2]]-P[Tv[:,0]]),axis=1);e1=uv[Tu[:,1]]-uv[Tu[:,0]];e2=uv[Tu[:,2]]-uv[Tu[:,0]];A2=abs(e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0]);ppm=np.sqrt(A2/np.maximum(A3,1e-12))[t]   # pixels per metre
    h=np.zeros(len(Q),'f4');cav=np.zeros(len(Q),'f4');tint=np.ones((len(Q),3),'f4');mm=.001
    def press(i,d,wd,dep,tap=1.,c=1.):       # one crease: a groove with soft skin bulging on both sides
        g=np.exp(-(d/wd)**2)*tap;h[i]+=dep*(-g+.5*np.exp(-((np.abs(d)-2.1*wd)/(1.15*wd))**2)*tap);cav[i]=np.maximum(cav[i],g*np.clip(dep/(.9*mm),0,1)*c)
    # ---- hands
    for s in 'LR':
        Wr=J['wrist.'+s];F=[[J[f'finger{i}-{j}.{s}'] for j in(1,2,3)] for i in range(1,6)];K2,K3,K5=F[1][0],F[2][0],F[4][0];hd=(K3-Wr);HL=np.linalg.norm(hd);hd/=HL;ac=K5-K2;pn=np.cross(hd,ac);pn/=np.linalg.norm(pn);pn=-pn if pn[1]>0 else pn
        R=np.where((np.linalg.norm(Q-(Wr+hd*HL*.9),axis=1)<HL*2.1)&((Q-Wr)@hd>-.05))[0];q=Q[R];pal=G[R]@pn;best=np.full(len(R),9.);fi=np.zeros(len(R),int)
        for i,f in enumerate(F):
            f=f+[f[2]+(f[2]-f[1])*1.1]
            for a,b in zip(f[:-1],f[1:]):
                v=b-a;k=np.clip((q-a)@v/(v@v),0,1);d=np.linalg.norm(q-a-k[:,None]*v,axis=1);m=d<best;best[m]=d[m];fi[m]=i
        isf=best<.016
        for i,f in enumerate(F):
            ax=f[2]-f[1];seg=np.linalg.norm(ax);ax/=seg;lat=np.cross(pn,ax);lat/=np.linalg.norm(lat);M=(fi==i)&isf;tipl=max(((q[M]-f[2])@ax).max() if M.any() else .02,.012)
            for j in(0,1,2):
                a=f[j];aj=(f[min(j+1,2)]-f[max(j-1,0)] if j<2 else ax);aj=aj/np.linalg.norm(aj);ss=(q-a)@aj;la=(q-a)@lat;rr=np.linalg.norm(q-a,axis=1);near=M&(rr<.02)
                if j==0:
                    near=M&(np.abs((q-a)@aj)<.045)&(pal>.0)
                    base=(.5 if i else .25)*np.linalg.norm(f[1]-f[0]);
                    for o_,dp in((0,.75),(2.6*mm,.45)):press(R[near],ss[near]-base-o_,1.0*mm,dp*mm,np.clip(pal[near]*2.5,0,1))
                    dr=M&(rr<.016)&(pal<0)
                    for o_ in(-4,-1,2):press(R[dr],ss[dr]-o_*mm-9*la[dr]**2,1.1*mm,.3*mm*(.5+.7*old),np.clip(-pal[dr]*1.6,0,1)*np.exp(-(la[dr]/.007)**2))
                    continue
                for o_,dp in((-1.3,.6),(1.5,.8)) if j==1 else ((0,.7),):press(R[near],ss[near]-o_*mm,.95*mm,dp*mm,np.clip(pal[near]*2.2+.35,0,1))
                n_=6 if j==1 else 4
                for k in range(n_):
                    o_=(k-(n_-1)/2)*2.0*mm+rng.uniform(-.3,.3)*mm;bend=(o_/(5*mm))*26*la[near]**2;press(R[near],ss[near]-o_-bend,.72*mm,(.42 if j==1 else .3)*mm*(.65+.7*old),np.clip(-pal[near]*2.-.1,0,1)*np.exp(-(la[near]/.0062)**4))
                kn=near&(pal<0);tint[R[kn]]*=1-np.exp(-(ss[kn]/.006)**2-(la[kn]/.007)**2)[:,None]*np.array([.03,.16,.15])
            # nail
            v=ax;nl=M&(pal<.1);ss=(q-f[2])@v;la=(q-f[2])@lat;c0=tipl*.60;rx,ry=(.0052 if i else .0066),tipl*.34;rn=((np.abs(la)/rx)**3+(np.abs(ss-c0)/ry)**3)**(1/3);nn=nl&(rn<1.5)&(pal<-.15);ins=np.clip((1-rn[nn])*9,0,1);tint[R[nn]]=tint[R[nn]]*(1-ins[:,None])+ins[:,None]*np.array([1.10,.93,.90]);edge=(rn[nn]-1)*rx;h[R[nn]]-=.55*mm*np.exp(-(edge/(.55*mm))**2);cav[R[nn]]=np.maximum(cav[R[nn]],.55*np.exp(-(edge/(.5*mm))**2))
        # palm lines and wrist
        pv=((q-Wr)@hd)/HL;acn=np.linalg.norm(ac);pu=((q-K2)@ac)/acn**2;pm=(pal>.15)&(pv<1.3)&(pv>-.1)&~((fi==0)&isf&(pv>.55))
        for L,wd,dp in(([(1.15,.70),(.85,.78),(.5,.86),(.22,1.02)],1.35,.95),([(-.05,.74),(.25,.70),(.6,.58),(.95,.44)],1.25,.85),([(-.02,.76),(.2,.66),(.36,.48),(.42,.28),(.38,.06)],1.5,1.05),([(.55,.2),(.5,.5),(.48,.78)],.8,.35*(.5+old))):
            L=np.array(L);tt=np.linspace(0,len(L)-1,160);from_=np.stack([np.interp(tt,range(len(L)),L[:,k]) for k in(0,1)],1);from_=np.stack([gaussian_filter(from_[:,k],9,mode='nearest') for k in(0,1)],1);sc=np.array([acn,HL]);d,i_=cKDTree(from_*sc).query(np.stack([pu[pm],pv[pm]],1)*sc);press(R[pm],d,wd*mm,dp*mm,np.sin(np.pi*np.clip(i_/159*.96+.02,0,1))**.5*np.clip(pal[pm]*3,0,1))
        for k,(o_,dp) in enumerate(((-.05,.8),(-.13,.6),(.06,.45))):
            m=np.abs((q-Wr)@hd-o_*HL)<.012;sid=np.clip(pal[m]*2+.5,0,1);press(R[m],(q[m]-Wr)@hd-o_*HL-.0012*np.sin(pu[m]*5+k),1.1*mm,dp*mm,sid)
        for k in range(4):
            m=(np.abs(pv-(.02+.05*k))<.12)&(pal<0);press(R[m],((pv[m]-(.0+.06*k))*HL)+.0015*np.sin(pu[m]*6+k*2),.9*mm,.3*mm*(.4+.8*old),np.clip(-pal[m]*1.5,0,1)*.8)
        if old>.5:      # tendons and veins on older hands
            for f in F[1:]:
                a=Wr+hd*.01;v=f[0]-a;k=(q-a)@v/(v@v);pr=q-a-np.clip(k,0,1)[:,None]*v;d=np.abs(pr@(np.cross(pn,v)/np.linalg.norm(v)));m=(pal<-.1)&(k>.15)&(k<1.05)&(d<.01);h[R[m]]+=.55*mm*old*np.exp(-(d[m]/(2.3*mm))**2)*np.sin(np.pi*np.clip((k[m]-.15)/.9,0,1))
    # ---- elbows
    for s in 'LR':
        a=J['lowerarm01.'+s];u=a-J['upperarm01.'+s];v=J['wrist.'+s]-a;u/=np.linalg.norm(u);v/=np.linalg.norm(v);inn=v-u;inn/=np.linalg.norm(inn);ax=u+v;ax/=np.linalg.norm(ax);R=np.where(np.linalg.norm(Q-a,axis=1)<.08)[0];q=Q[R]-a;si=G[R]@inn;ss=q@ax;la=q@np.cross(ax,inn)
        for o_,dp in((-.004,1.3),(.007,.9)):press(R,ss-o_-3*la**2,1.9*mm,dp*mm,np.clip(si*2-.2,0,1)*np.exp(-(la/.035)**4))
        for k in range(6):o_=(k-2.5)*.0062;press(R,ss-o_*(1+12*np.abs(la))+.001*np.sin(la*160+k),1.5*mm,.75*mm*(.7+.5*old),np.clip(-si*2-.5,0,1)*np.exp(-(la/.022)**4))
        m=np.exp(-(ss/.02)**2-(la/.022)**2)*np.clip(-si*2,0,1);tint[R]*=1-m[:,None]*np.array([.03,.13,.13])
    # ---- neck rings
    nb=J['neck01'];R=np.where((np.abs(Q[:,1]-nb[1]-.05)<.1)&(np.hypot(Q[:,0],Q[:,2]-nb[2])<.12))[0];fz=np.clip(G[R][:,2]*1.6+.45,0,1);x=Q[R][:,0]
    for k,(o_,dp) in enumerate(((.022,1.2),(.036,.9),(.008,.7))):press(R,Q[R][:,1]-nb[1]-o_-1.6*x**2+.0016*np.sin(x*60+k*2),1.7*mm,dp*mm*(.3+.8*old),fz*np.clip((mc[1]-.058*S-Q[R][:,1])/.01,0,1)*np.clip((.075-np.hypot(x,Q[R][:,2]-nb[2]))/.01,0,1),.6)
    # ---- face: lines drawn from the front and pressed onto the surface
    fr=np.where((Q[:,1]>mc[1]-.06*S)&(Q[:,1]<ey[1]+.12*S)&(Q[:,2]>ey[2]-.06*S)&(G[:,2]>-.15))[0];fq=Q[fr];sub=np.random.default_rng(0).choice(len(fr),min(90000,len(fr)),False);outer=sub[G[fr[sub]][:,2]>.05];txy=cKDTree(fq[outer][:,:2]);ex=abs(E[0][0]);s_=S
    def face(L,wd,dp,tap=.6,mirror=True,c=.6):
        L=np.array(L,float);wd*=S/1.4;dp*=S/1.55
        for sg in((1,-1) if mirror else (1,)):
            j=np.array([sg,1.]);tt=np.linspace(0,len(L)-1,90);l=np.stack([np.interp(tt,range(len(L)),L[:,k]) for k in(0,1)],1);l=np.stack([gaussian_filter(l[:,k],6,mode='nearest') for k in(0,1)],1)*j;l=l+rng.normal(size=2)*.0009
            d_,i_=txy.query(l,k=6);z=fq[outer][i_][...,2].max(1);z=gaussian_filter(z,4,mode='nearest');p3=np.concatenate([l,z[:,None]],1);bb=np.where((np.abs(fq[:,1]-l[:,1].mean())<np.ptp(l[:,1])/2+.012)&(np.abs(fq[:,0]-l[:,0].mean())<np.ptp(l[:,0])/2+.012))[0];d,i=cKDTree(p3).query(fq[bb]);ok=d<.012;press(fr[bb[ok]],d[ok],wd*mm,dp*mm,np.sin(np.pi*np.clip(i[ok]/89*.94+.03,0,1))**tap,c)
    y=ey[1];a=old
    face([(.0185*s_,y-.046*s_),(.0265*s_,y-.058*s_),(.032*s_,mc[1]+.003*s_),(.0345*s_,mc[1]-.012*s_)],2.0,.3+.9*a,c=.35)
    face([(-.045*s_,y+.050*s_),(-.02*s_,y+.054*s_),(0,y+.051*s_),(.02*s_,y+.054*s_),(.045*s_,y+.050*s_)],1.9,.25+1.5*a,mirror=False)
    face([(-.04*s_,y+.063*s_),(-.018*s_,y+.067*s_),(.004*s_,y+.064*s_),(.022*s_,y+.067*s_),(.042*s_,y+.062*s_)],1.9,.2+1.4*a,mirror=False)
    if a>.4:face([(-.034*s_,y+.077*s_),(0,y+.079*s_),(.036*s_,y+.076*s_)],1.8,1.2*a,mirror=False);face([(.0075*s_,y+.010*s_),(.0065*s_,y+.022*s_),(.009*s_,y+.033*s_)],1.7,1.3*a)
    cx,cy=ex,y;arc=lambda r1,r2,a0,a1:[(cx+r1*np.cos(t),cy+r2*np.sin(t)) for t in np.radians(np.linspace(a0,a1,9))]
    face(arc(1.25*er,1.12*er,28,155),1.3,.9);face(arc(1.35*er,1.2*er,200,335),1.5,.4+.9*a)
    if a>.4:face(arc(1.75*er,1.75*er,212,330),1.8,1.1*a)
    for k,t in enumerate((24,2,-22,-44) if a>.4 else (12,-14)):
        t=np.radians(t);p=np.array([ex+1.5*er,y-.1*er]);v=np.array([np.cos(t),np.sin(t)]);face([p+v*.003*s_,p+v*.011*s_+[0,-.0006*s_],p+v*(.014+.007*a)*s_+[0,-.002*s_]],1.3,.25+1.1*a)
    if a>.4:face([(.0275*s_,mc[1]-.004*s_),(.0295*s_,mc[1]-.012*s_),(.028*s_,mc[1]-.024*s_)],1.7,.2+.7*a,c=.35)
    face([(-.014*s_,mc[1]-.0225*s_),(0,mc[1]-.0195*s_),(.014*s_,mc[1]-.0225*s_)],2.2,.9,mirror=False)
    if a>.8:
        for k in range(4):face([((.040+.006*k)*s_,y-(.034+.004*k)*s_),((.044+.005*k)*s_,y-(.055+.004*k)*s_),((.041+.004*k)*s_,y-(.078+.003*k)*s_)],1.6,.8)
        for k in range(7):x_=(-.018+.006*k)*s_;face([(x_*.95,mc[1]+.008*s_),(x_*1.05,mc[1]+.0165*s_)],1.0,.7,mirror=False)
    m=lip[fr]>.35;h[fr[m]]-=.22*mm*np.abs(np.sin(fq[m][:,0]*1500+np.sin(fq[m][:,1]*500)))**4
    # ---- colour: freckles, old age spots, beard shadow
    def dots(c,n,r,col,amp,area):
        pts=Q[rng.choice(np.where(area)[0],n)];tr=cKDTree(pts);d,i=tr.query(Q,distance_upper_bound=.012);rad=r*(.5+rng.random(n)**2)[np.minimum(i,n-1)];k=np.where(np.isfinite(d),amp*np.exp(-(d/rad)**4),0)*(.5+.5*rng.random(n))[np.minimum(i,n-1)];tint[:]*=1-k[:,None]*np.array(col)
    head=(Q[:,1]>mc[1]-.03*S);hands=np.zeros(len(Q),bool)
    for s in 'LR':hands|=np.linalg.norm(Q-J['finger3-1.'+s],axis=1)<.14
    if fre:dots(0,520,.0016,[.16,.34,.42],fre,head&(Q[:,1]<y-.008*S)&(Q[:,1]>y-.062*S)&(np.abs(Q[:,0])<.055*S)&(G[:,2]>.1)&(lip<.1));dots(0,300,.0016,[.14,.3,.36],fre*.7,hands)
    if spots:dots(0,46,.0034,[.16,.30,.36],spots,hands);dots(0,34,.0036,[.12,.24,.3],spots*.8,head&(G[:,2]>-.1)&(np.abs(Q[:,0])>.03*S)&(lip<.1))
    if stub:b=np.clip((mc[1]+.014*S-Q[:,1])/(.012*S)+np.clip((np.abs(Q[:,0])-.03*S)/(.02*S),0,1)*1.1,0,1)*np.clip((Q[:,1]-J['neck01'][1]-.03)/.03,0,1)*(Q[:,2]>ey[2]-.075*S)*(lip<.3)*np.clip((y-.045*S-Q[:,1])/(.012*S),0,1);b*=stub*(.75+.25*(rng.random(len(Q))>.5));tint*=1-b[:,None]*np.array([.30,.24,.19])
    # ---- write
    full=np.zeros((N,N),'f4');noise=rng.normal(size=(N,N)).astype('f4');pore=gaussian_filter(noise,1.1)-gaussian_filter(noise,2.6);pore/=pore.std();mot=gaussian_filter(rng.normal(size=(N//8,N//8)),5);mot/=mot.std();mot=np.kron(mot,np.ones((8,8)));full[iy,ix]=h*ppm;full+=pore*.045*(own>=0)
    idx=distance_transform_edt(own<0,return_distances=False,return_indices=True);full=full[idx[0],idx[1]];full=gaussian_filter(full,.8);gy,gx=np.gradient(full);nx,ny_=-gx,gy;nz=1/np.sqrt(1+nx**2+ny_**2);I=np.stack([nx*nz,ny_*nz,nz],-1)*.5+.5;Image.fromarray((I*255).clip(0,255).astype('u1')).save(out+'-n.jpg',quality=92,subsampling=0)
    C=np.ones((N,N,3),'f4');C[iy,ix]=tint*(1-cav[:,None]*np.array([.24,.46,.48]))*(1+mot[iy,ix][:,None]*np.array([.004,.018,.016]));C=C[idx[0],idx[1]]/1.12;C=np.where(C<=.0031308,C*12.92,1.055*np.clip(C,1e-6,None)**(1/2.4)-.055);Image.fromarray((C*255).clip(0,255).astype('u1')).save(out+'-c.jpg',quality=92,subsampling=0)
