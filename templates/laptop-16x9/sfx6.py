# Sound-effect track from real recorded sounds in sfx/ (see sfx/CREDITS.md).
import numpy as np, wave, sys, json, random
SR=44100
def load(n):
    with wave.open(f'sfx/{n}.wav') as w: a=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').reshape(-1,2).astype(np.float32)/32767
    return a
VAR={'swish':5,'click':3,'pop':5,'confirm':2,'notif':3,'switch':2,'hit':3,'scroll':2,'type':8}
def typing(t0,n,rng,cps=22):
    ev=[];t=t0
    for i in range(n): ev.append(('type',t,.55)); t+=1/cps*rng.uniform(.75,1.3)
    return ev
def build(name,dur,events,out):
    rng=random.Random(7); N=int(dur*SR)+SR; mix=np.zeros((N,2),np.float32)
    for e in events:
        role,t=e[0],e[1]; g=e[2] if len(e)>2 else 1.0
        n=role if '_' in role else f'{role}_{rng.randint(1,VAR[role])}'
        a=load(n)*g; i=int(t*SR); j=min(N,i+len(a)); mix[i:j]+=a[:j-i]
    mix=mix[:int(dur*SR)]
    s=(np.clip(mix*.8,-1,1)*32767).astype('<i2')
    with wave.open(out,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(s.tobytes())
    print(name,len(events),'events')
rng=random.Random(3)
A=[('hit_1',0,.9),('pop',.12,.7),('swish',.45,.6),('pop',1.35,.6),('click_3',1.25,.5),('click_3',1.45,.5),('click_3',1.65,.5),('swish',2.5,.6),('swish',2.72,.7),('switch',3.2,.7),
   *[x for i,l in enumerate([20,30,29,27]) for x in typing(4.3+i*.55,int(l*.55*.9),rng,34)],
   ('swish',6.78,.7),('hit_3',6.8,.5),('switch',7.13,.7),*typing(7.3,17,rng,22),('click_2',8.15,.6),('pop',8.85,.7),('swish',10.3,.6),('pop_4',10.55,.7),('scroll',11.5,.6),('pop_4',12.1,.7),('scroll',12.7,.6),('pop_4',13.35,.7),
   ('swish',14.5,.7),('hit_3',14.53,.5),('switch',14.56,.7),('swish',14.75,.6),('swish',15.05,.6),('swish',18.95,.6),('hit_3',19.2,.5),('switch',19.25,.7),('pop',20.3,.7),('pop',22.0,.7),('pop',23.4,.7),('click_2',23.65,.8),('confirm_1',23.9,.8),
   ('swish',24.7,.7),('hit_3',24.9,.6),('confirm_2',25.15,.8),('pop',27.48,.8),('pop',27.93,.8)]
B=[('hit_1',0,.9),*[('click_3',.15+i*.09,.35) for i in range(4)],*[('click_1',.55+i*.22,.45) for i in range(4)],('notif_1',2.2,.9),('hit_2',3.84,.8),('swish',4.8,.6),('swish',5.45,.7),('notif_3',5.8,.5),
   ('swish',6.7,.8),('hit_3',6.75,.6),('swish',7.25,.6),('pop_1',7.85,.8),('click_2',9.95,.8),('pop_3',10.05,.7),('confirm_1',10.45,.8),('pop_4',11.2,.8),*[('pop',12.07+i*.16,.6) for i in range(4)],
   ('swish',13.1,.7),('hit_3',13.35,.6),('confirm_2',13.55,.8),('pop',15.08,.8),('pop',15.53,.8)]
C=[('hit_1',0,.9),('swish',.1,.5),('swish',1.55,.8),('hit_3',1.58,.6),('pop_4',1.9,.6),('swish',2.74,.6),('swish',3.05,.5),('swish',3.95,.5),('swish',4.6,.5),('swish',5.2,.7),('swish',5.9,.6),('pop_4',6.46,.8),
   ('swish',7.98,.7),('pop_4',8.88,.8),('swish',9.7,.6),('scroll',9.75,.5),('pop_4',10.35,.8),('scroll',11.0,.5),('pop_4',11.79,.8),('swish',12.75,.7),('hit_3',12.95,.6),('confirm_2',13.2,.8),('pop',15.53,.8),('pop',15.98,.8)]
if __name__=='__main__':
    build('a',32.0,A,'sfx_a.wav'); build('b',19.6,B,'sfx_b.wav'); build('c',20.2,C,'sfx_c.wav')
