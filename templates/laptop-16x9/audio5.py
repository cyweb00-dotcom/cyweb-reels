import numpy as np, wave
SR=44100
def write(path,x):
    x=np.clip(x,-1,1); s=(x*32767).astype('<i2')
    with wave.open(path,'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.column_stack([s,s]).tobytes())
rng=np.random.default_rng(3)
def whoosh(d=.7):
    n=int(SR*d); t=np.linspace(0,d,n); noise=rng.standard_normal(n); y=np.zeros(n); prev=0.
    for i in range(n):
        a=.01+.22*(i/n)**1.5; prev+=a*(noise[i]-prev); y[i]=prev
    env=np.minimum(1,t/.18)*np.exp(-np.maximum(0,t-.25)*7); return y/np.abs(y).max()*env*.38
def tick(d=.07):
    t=np.linspace(0,d,int(SR*d)); return (np.sin(2*np.pi*1700*t)*.55+np.sin(2*np.pi*3400*t)*.12)*np.exp(-t*70)*.42
def click(d=.05):
    t=np.linspace(0,d,int(SR*d)); return np.sin(2*np.pi*1000*t)*np.exp(-t*130)*.55
def ding(d=1.3):
    t=np.linspace(0,d,int(SR*d)); return (np.sin(2*np.pi*1320*t)*.45+np.sin(2*np.pi*1980*t)*.16)*np.exp(-t*4.5)*.38
def slam(d=.5):
    t=np.linspace(0,d,int(SR*d)); return (np.sin(2*np.pi*70*t*(1-t))*.8)*np.exp(-t*9)*.6
K={'w':whoosh(),'t':tick(),'c':click(),'d':ding(),'s':slam()}
EV={
 'a':(32.0,[('w',.1),('t',.3),('t',.6),('w',2.7),('t',3.2),('w',4.2),('t',4.3),('t',4.85),('t',5.4),('t',5.95),('w',7.0),('t',7.13),('w',8.8),('w',10.3),('t',10.55),('t',12.1),('t',13.35),('t',14.56),('w',14.7),('w',15.0),('w',19.0),('t',19.25),('t',20.3),('t',22.0),('c',23.65),('d',23.9),('w',24.7),('d',25.1),('t',27.48),('t',27.93)]),
 'b':(19.6,[('w',.12),('d',2.2),('s',3.84),('t',4.8),('w',5.5),('w',6.7),('w',7.25),('t',7.85),('c',9.95),('t',10.05),('d',10.45),('t',11.2),('t',12.07),('t',12.23),('t',12.39),('t',12.55),('w',13.1),('d',13.55),('t',15.08),('t',15.53)]),
 'c':(20.2,[('t',.1),('t',.25),('w',1.58),('t',2.74),('w',3.0),('t',3.77),('w',4.0),('w',5.2),('w',5.9),('t',6.46),('w',7.98),('t',8.88),('w',9.9),('t',10.35),('w',11.0),('t',11.79),('w',12.75),('d',13.2),('t',15.53),('t',15.98)]),
}
for k,(dur,ev) in EV.items():
    N=int(SR*dur)+SR; tr=np.zeros(N); t=np.linspace(0,dur,int(SR*dur))
    pad=.022*np.sin(2*np.pi*110*t)+.016*np.sin(2*np.pi*164.81*t)+.012*np.sin(2*np.pi*220*t)+.008*np.sin(2*np.pi*277.18*t)
    pad*=np.minimum(1,t/1.5)*np.minimum(1,(dur-t)/2.0); tr[:len(pad)]+=pad
    for kind,at in ev:
        s=K[kind]; i=int(at*SR); tr[i:i+len(s)]+=s[:N-i]
    write(f'sfx_{k}.wav',tr[:int(SR*dur)]); print(k,len(ev))
