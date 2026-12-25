# Calm sound design: soft recorded UI sounds + real piano accents (Meta Piano, CC0), all in C major
# so they sit with the music. Harsh sounds (scratchy scroll, sharp switch/click, thumps) are not used.
import numpy as np, wave, random, subprocess, os
SR=44100
PIANO=os.environ.get('PIANO','/root/sfxsrc/facebookincubator_Meta-open-sound/systems/instruments/meta-piano/ogg')
def load(n):
    with wave.open(f'sfx/{n}.wav') as w: return np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').reshape(-1,2).astype(np.float32)/32767
_pc={}
def piano(n,vel=1,length=2.5):
    k=(n,vel)
    if k not in _pc:
        raw=subprocess.run(['ffmpeg','-loglevel','error','-i',f'{PIANO}/INSPiano_Vel0{vel}_{n.replace("#","s")}_01.ogg','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout
        _pc[k]=np.frombuffer(raw,dtype=np.float32).reshape(-1,2).copy()
    a=_pc[k][:int(length*SR)].copy(); f=min(len(a),int(.4*SR)); a[-f:]*=np.linspace(1,0,f)[:,None]; return a
def lowpass(a,fc):  # gentle one-pole low-pass, applied twice
    al=np.exp(-2*np.pi*fc/SR); y=a.copy()
    for _ in range(2):
        out=np.zeros_like(y); prev=np.zeros(2,np.float32)
        for i in range(len(y)): prev=(1-al)*y[i]+al*prev; out[i]=prev
        y=out
    return y
SOFT={'thump':['hit_3'],'swish':['swish_2','swish_4','swish_1'],'pop':['pop_4','pop_2'],'click':['click_2'],'type':['type_9','type_10','type_3','type_5'],'confirm':['confirm_1'],'notif':['notif_1']}
CHILL=True   # softer, warmer, roomier: owners asked for chill sounds that match the vibe
NO_SWISH=True  # zoom/camera swishes removed until the owners send a sound they like
CHILL_GAIN={'thump':.6,'type':.65,'pop':.7,'click':.6,'confirm':.75,'notif':.8,'swish':.5}
def build(dur,events,out):
    if NO_SWISH: events=[e for e in events if e[0]!='swish']
    rng=random.Random(5); N=int(dur*SR)+SR*3; mix=np.zeros((N,2),np.float32); cache={}
    for e in events:
        kind,t,g=e[0],e[1],(e[2] if len(e)>2 else 1.0)
        if kind=='piano':  # e = ('piano', t, gain, [notes], spread)
            for j,n in enumerate(e[3]):
                a=piano(n,1)*g*(.8 if CHILL else 1); i=int((t+j*(e[4] if len(e)>4 else 0))*SR); mix[i:i+len(a)]+=a[:N-i]
            continue
        name=rng.choice(SOFT[kind]); key=(name,kind)
        if key not in cache:
            fc=({'thump':300,'swish':2000,'type':2200,'pop':2300,'click':1900,'confirm':3200,'notif':3300} if CHILL else {'thump':420,'swish':2600,'type':3200,'pop':3500,'click':3000,'confirm':5000,'notif':5000})[kind]
            cache[key]=lowpass(load(name),fc)
        a=cache[key]*g*(CHILL_GAIN.get(kind,.7) if CHILL else 1); i=int(t*SR); mix[i:i+len(a)]+=a[:N-i]
    # small room so everything blends with the music
    wet=mix.copy()
    taps=[(.09,.30),(.19,.22),(.33,.16),(.5,.11),(.72,.07)] if CHILL else [(.07,.22),(.15,.14),(.26,.08)]
    if CHILL:  # warm, soft reverb tail: feed a dark copy of the sound back at several delays
        dark=lowpass(mix,2400)
        for d,gg in taps:
            k=int(d*SR); wet[k:]+=dark[:-k]*gg
    else:
        for d,gg in taps:
            k=int(d*SR); wet[k:]+=mix[:-k]*gg
    wet=wet[:int(dur*SR)]
    s=(np.clip(wet*(1.5 if CHILL else .75),-1,1)*32767).astype('<i2')
    with wave.open(out,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(s.tobytes())
    print(out,len(events),'events')
def typing(t0,n,cps,rng,g=.22):
    ev=[];t=t0
    for i in range(n): ev.append(('type',t,g*rng.uniform(.8,1.1))); t+=1/cps*rng.uniform(.8,1.25)
    return ev
r=random.Random(2)
UP=['C5','E5','G5','C6']
CHORD_IN=['C3','G3','E4']; LOGO=['C4','E4','G4','B4','D5']
A=[('piano',0,.55,CHORD_IN,.03),('swish',.12,.35),('swish',.5,.25),('swish',1.35,.3),
   *[('piano',1.2+i*.22,.35,[n]) for i,n in enumerate(['E5','G5','C6'])],
   ('swish',2.5,.3),('swish',2.75,.4),('piano',3.2,.35,['G5']),
   *[x for i,l in enumerate([20,30,29,27]) for x in typing(4.3+i*.55,int(l*.3),17,r)],
   ('swish',6.8,.35),('piano',7.13,.35,['A5']),*typing(7.3,9,11,r),('click',8.15,.35),('pop',8.85,.35),
   ('swish',10.3,.3),('pop',10.55,.3),('pop',12.1,.3),('pop',13.35,.3),
   ('swish',14.5,.35),('piano',14.56,.35,['C6']),('swish',14.8,.25),('swish',15.1,.25),('swish',18.95,.3),('piano',19.25,.35,['E6']),
   ('pop',20.3,.3),('pop',22.0,.3),('pop',23.4,.3),('click',23.65,.4),('confirm',23.9,.4),
   ('swish',24.75,.35),('piano',25.1,.5,LOGO,.06),('pop',27.48,.35),('pop',27.93,.35)]
B=[('piano',0,.55,CHORD_IN,.03),*[('piano',.55+i*.22,.28,[n]) for i,n in enumerate(['C5','D5','E5','G5'])],
   ('notif',2.2,.55),('swish',3.84,.35),('piano',3.86,.4,['C2','C3']),('swish',4.8,.25),('swish',5.45,.3),('piano',5.6,.3,['E6','G6'],.25),
   ('swish',6.7,.4),('swish',7.25,.25),('pop',7.85,.35),('click',9.95,.35),('pop',10.05,.3),('confirm',10.45,.45),('pop',11.2,.35),
   *[('piano',12.07+i*.16,.3,[n]) for i,n in enumerate(UP)],('swish',13.1,.35),('piano',13.5,.5,LOGO,.06),('pop',15.08,.35),('pop',15.53,.35)]
C=[('piano',0,.55,CHORD_IN,.03),('swish',.12,.3),('swish',1.55,.4),('piano',1.6,.35,['G5','C6'],.08),('swish',2.74,.25),('swish',3.05,.25),('swish',3.95,.25),
   ('swish',5.2,.35),('swish',5.9,.25),('piano',6.46,.35,['C5']),('swish',7.98,.35),('piano',8.88,.35,['E5']),('swish',9.7,.3),('piano',10.35,.35,['G5']),
   ('swish',11.0,.25),('piano',11.79,.35,['C6']),('swish',12.75,.35),('piano',13.15,.5,LOGO,.06),('pop',15.53,.35),('pop',15.98,.35)]
if __name__=='__main__':
    build(32.0,A,'sfx_a.wav'); build(19.6,B,'sfx_b.wav'); build(20.2,C,'sfx_c.wav')
