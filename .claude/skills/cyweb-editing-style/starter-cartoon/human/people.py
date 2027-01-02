"""Who the people are: age, weight, face, and how their hair grows."""
import numpy as np
V=lambda *a:np.stack(a,1)
def owner_hair(c):
    P,ey,S=c['P'],c['ey'],c['S'];back=lambda p:V(np.sign(p[:,0])*.25,-.55+0*p[:,0],-.9+0*p[:,0])
    c['grow']('hair',*c['roots'](2600,c['scalp']),back,.026*S,.00052*S,4,.5,.05,.003,.55,.22,.008)
    top=c['side'](np.exp(-((P[:,0])/.022)**2-((P[:,2]-c['hz']-.03)/.03)**2)*(c['u']>.9));c['grow']('hair',*c['roots'](34,top),lambda p:V(.8+0*p[:,0],.5+0*p[:,0],-.5+0*p[:,0]),.05*S,.0003*S,4,.9,.1,.004,.75,.25)
    mc,t=c['mc'],c['tip'];y=mc[1]+.0125*S;w=np.exp(-((P[:,1]-y+.10*np.abs(P[:,0])) /(.0062*S))**2)*(np.abs(P[:,0])<.034*S)*(P[:,2]>ey[2]-.005)*(c['LIP']<.6)
    fl=lambda p:V(np.tanh(p[:,0]/.008)*(.6+9*np.abs(p[:,0])),-.8+6*np.abs(p[:,0]),.10-3*np.abs(p[:,0]))
    c['grow']('stache',*c['roots'](2600,w),fl,.027*S,.00057*S,6,.7,.05,.005,.5,.15,.014)
def neph_hair(c):
    P,ey,S=c['P'],c['ey'],c['S'];cr=np.array([.01,c['top'],c['hz']-.02])
    def fl(p):d=p-cr;d=d/np.linalg.norm(d,axis=1,keepdims=True);lo=np.clip((cr[1]-.05*S-p[:,1])/(.05*S),0,1);return V(d[:,0]*(1.1-1.3*lo)+.22*np.sin(p[:,1]*60+p[:,2]*50),-.6-.8*lo+.2*np.sin(p[:,0]*90),d[:,2]*(1.1-1.2*lo))
    c['grow']('hair',*c['roots'](7000,c['scalp']),fl,.066*S,.00060*S,6,.5,.1,.005,.5,.16,.018)
    u=c['u'];mc=c['mc'];x=np.abs(P[:,0]);jaw=(P[:,1]<mc[1]-.006*S+np.clip(x-.028*S,0,1)*1.1)*(P[:,1]>mc[1]-.075*S)*(c['th']<100)*(c['LIP']<.3)*(P[:,2]>c['hz']+.005)
    cheek=(P[:,1]<ey[1]-.03*S)*(P[:,1]>mc[1]-.02)*(c['th']>52)*(c['th']<84)
    dn=lambda p:V(-p[:,0]*(5.5*np.clip((mc[1]-p[:,1])/.25,0,1)-.9)+.14*np.sin(p[:,1]*45+p[:,0]*90),-1+0*p[:,0],.22-1.0*np.clip((mc[1]-p[:,1])/.2,0,1)+.1*np.sin(p[:,1]*38))
    R=c['roots'](5200,c['side'](np.clip(jaw+.8*cheek,0,1).astype(float)));L=(.10+.22*np.exp(-(R[0][:,0]/(.03*S))**2))*(.55+.5*c['rng'].random(5200))
    c['grow']('beard',*R,dn,L,.00065*S,9,.9,.02,.006,.72,.14,.018)
    y=mc[1]+.012*S;w=np.exp(-((P[:,1]-y+.12*x)/(.006*S))**2)*(x<.034*S)*(P[:,2]>ey[2]-.005)*(c['LIP']<.6)
    c['grow']('beard',*c['roots'](1300,w),lambda p:V(np.tanh(p[:,0]/.008)*1.0,-.85+0*p[:,0],.1-3*np.abs(p[:,0])),.034*S,.00057*S,5,.6,.05,.003,.6,.16,.008)
def yia_hair(c):
    P,S=c['P'],c['S'];w=c['scalp']*(c['th']<75);c['grow']('hair',*c['roots'](2400,w),lambda p:V(np.sign(p[:,0]+1e-9)*(.8-6*np.abs(p[:,0])),.1-14*np.abs(p[:,0]),-.6+0*p[:,0]),.034*S,.00052*S,5,.12,0,.003,.5,.08,.006)
def cy_hair(c):
    P,S=c['P'],c['S'];u=c['u'];k=np.clip((u-.35)/.4,0,1)*np.clip((115-c['th'])/50,0,1)
    fl=lambda p:V(.55-15*np.clip(p[:,0]-.01,0,1),.32-7*np.abs(p[:,0]),-.75+0*p[:,0])
    c['grow']('hair',*c['roots'](4200,c['scalp']*k),fl,.046*S,.00056*S,6,.8,.05,.006,.55,.12,.014)
    c['grow']('hair',*c['roots'](3800,c['scalp']*(1-k)+1e-4*c['scalp']),lambda p:V(p[:,0]*1.5,-.8+0*p[:,0],-.55+0*p[:,0]),.013*S,.00052*S,3,.35,0,.002,.5,.14,.002)
NORM=([0,25,45,62,78,92,110,140,180],[.60,.60,.52,.36,-.12,.12,-.42,-.72,-.78])
PEOPLE={
 'owner':dict(old=.72,stubble=.55,spots=.3,sex='male',age=.42,muscle=.45,weight=.93,height=.5,long=0,head=1.2,hand=1.1,red=1.25,brow=1.7,lash=.22,apron=.225,hairline=([0,60,74,84,95,110,140,180],[2,2,2,.0,.15,-.4,-.72,-.78]),band=lambda th:np.interp(th,[0,70,90,130,180],[-1,.1,.42,.5,.42]),hairdark=[.55,.5,.46],scalp=.5,hair=owner_hair,
  detail={'nose/nose-scale-horiz-incr':1.35,'nose/nose-scale-vert-incr':.35,'nose/nose-scale-depth-incr':.9,'nose/nose-point-width-incr':.7,'nose/nose-hump-incr':.35,'neck/neck-double-incr':1.0,'head/head-fat-incr':.8,'head/head-square':.25,'ears/*-ear-scale-incr':.45,'eyes/*-eye-scale-incr':1.75,'eyes/*-eye-bag-incr':.4,'stomach/stomach-pregnant-incr':1.15,'mouth/mouth-scale-horiz-incr':.2,'cheek/*-cheek-volume-incr':.4}),
 'neph':dict(old=.12,freckles=.9,sex='male',age=0,muscle=.3,weight=.3,height=.52,long=1,head=1.2,hand=1.05,brow=.85,lash=.32,hairline=NORM,hairdark=[.4,.22,.14],hair=neph_hair,
  detail={'nose/nose-scale-vert-incr':.25,'nose/nose-point-up':.3,'eyes/*-eye-scale-incr':2.0,'ears/*-ear-scale-incr':.3,'ears/*-ear-wing-incr':.5,'head/head-oval':.5,'chin/chin-width-decr':.3,'mouth/mouth-scale-horiz-incr':.15}),
 'yia':dict(old=1.,spots=.8,sex='female',age=.85,muscle=.4,weight=.8,height=.5,long=1,head=1.24,hand=1.0,red=1.1,brow=.75,lash=.45,scarf=1,apron=.19,hairline=NORM,hairdark=[.8,.78,.76],scalp=.6,hair=yia_hair,lip=[.88,.5,.5],
  detail={'nose/nose-scale-horiz-incr':.9,'nose/nose-scale-depth-incr':.35,'nose/nose-point-width-incr':.5,'eyes/*-eye-scale-incr':1.8,'head/head-round':.5,'cheek/*-cheek-volume-incr':.5,'chin/chin-prominent-incr':.3}),
 'cy':dict(old=.2,stubble=.4,sex='male',age=.0,muscle=.68,weight=.5,height=.53,long=0,head=1.18,hand=1.05,brow=.8,lash=.28,logo=1,hairline=NORM,hairdark=[.45,.3,.2],hair=cy_hair,
  detail={'eyes/*-eye-scale-incr':1.8,'chin/chin-width-incr':.3,'chin/chin-prominent-incr':.25,'head/head-rectangular':.3,'mouth/mouth-scale-horiz-incr':.15,'cheek/*-cheek-bones-incr':.3}),
 'm1':dict(sex='male',age=.2,muscle=.5,weight=.6,height=.5,long=0,crowd=1,hairline=NORM,hairdark=[.35,.25,.2],scalp=1,hair=lambda c:None,detail={'eyes/*-eye-scale-incr':1.6}),
 'f1':dict(sex='female',age=.1,muscle=.5,weight=.5,height=.5,long=0,crowd=1,hairline=NORM,hairdark=[.4,.28,.2],scalp=1,hair=lambda c:None,detail={'eyes/*-eye-scale-incr':1.6}),
 'm2':dict(sex='male',age=.75,muscle=.4,weight=.9,height=.45,long=0,crowd=1,hairline=NORM,hairdark=[.8,.78,.75],scalp=1,hair=lambda c:None,detail={'eyes/*-eye-scale-incr':1.5,'stomach/stomach-pregnant-incr':.8,'nose/nose-scale-horiz-incr':.9}),
}
