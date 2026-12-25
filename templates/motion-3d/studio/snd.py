import glob,os,random,subprocess,wave,numpy as np
os.environ.setdefault('KOKORO','/home/claude/kokoro')
from soundkit import dec,nz,room,piano,lowpass,load,bass,SR,IN
from voice import speak
D=22.6;N=int(D*SR)+SR*4;m=np.zeros((N,2),np.float32);f=m.copy();v=m.copy()
def put(b,a,t,g):
    i=int(t*SR)
    if i<0:a=a[-i:];i=0
    b[i:i+len(a)]+=(a*g)[:max(0,N-i)]
_g={}
def gtr(n,l=1.6):
    if n not in _g:
        c=sorted(glob.glob(f'{IN}/meta-nylon-guitar/ogg/*Vel02Finger_{n}_01.ogg')+glob.glob(f'{IN}/meta-nylon-guitar/ogg/*Vel01Finger_{n}_01.ogg'));_g[n]=nz(dec(['-i',c[0]]))
    a=_g[n][:int(l*SR)].copy();q=int(.3*SR);a[-q:]*=np.linspace(1,0,q)[:,None];return a
kick=nz(lowpass(load('hit_3'),150));tick=nz(lowpass(load('type_9'),6000));knock=nz(lowpass(load('hit_1'),900))
# 2 s per bar. warm open, tense for the old site, then driving
_={'G':('G2',['G2','B2','D3','G3']),'C':('C2',['C3','E3','G3','C4']),'Em':('E2',['E3','G3','B3','E4']),'D':('D2',['D3','A3','D4','Fs3']),'Am':('A1',['A2','E3','A3','C4'])}
B=[(k,*_[k]) for k in 'Em C G G C D G C Em C G'.split()]
for i,(n,b,c) in enumerate(B):
    t=i*2.0
    if 4.4<=t<5: continue
    drive=3.5<=i<9;soft=i<2.2
    for j,k in enumerate([0,2,1,3,2,3,1,2]):
        T0=t+j*.25
        if 4.42<T0<5.35 or T0>20.4 or (soft and j%2):continue
        put(m,gtr(c[k]),T0,.34 if j%4==0 else .24)
    if t<20:
        for j in ([0,.75,1,1.5] if drive else [0,1]):
            if not 4.42<t+j<5.3:put(m,bass(b,.45 if drive else .8),t+j,.26 if drive else .18)
        for j in range(4):
            if 4.42<t+j*.5<7:continue
            put(m,kick,t+j*.5,.40 if drive else .12)
            if drive:put(m,tick,t+j*.5+.25,.1);(j%2) and put(m,knock,t+j*.5,.10)
for j,k in enumerate(['G3','B3','D4','G4','B4']):put(m,gtr(k,3),20.6+j*.045,.36)
for j,k in enumerate(['D3','G3','A3','B3','D4','G4']):put(m,gtr(k,.6),6.35+j*.1,.2+.03*j)
MAP={'pop1':('pop_1',4600),'pop2':('pop_2',4600),'pop3':('pop_4',4600),'click':('click_2',6000),'tick':('type_9',6000),'thump':('hit_3',420),'slam':('hit_1',1500),'clink':('confirm_2',7000),'switch':('switch_1',4500),'confirm':('confirm_1',6500),'scratch':('scroll_1',5000)}
ca={};rg=random.Random(3)
def s(n,t,g):
    F,l=MAP[n]
    if F not in ca:ca[F]=nz(lowpass(load(F),l))
    put(f,ca[F],t,g)
MAP['brush']=('scroll_2',3000)
s('click',.17,.55);s('switch',.21,.5)
s('pop2',2.62,.2)
s('switch',4.45,.9);s('thump',4.47,.5)
s('switch',5.0,.7);s('tick',5.12,.3);s('switch',5.2,.35);s('thump',5.26,.35)
for i in range(22):s('thump' if i%3 else 'slam',7.12+i*.062,.34 if i%3 else .12);s('pop1' if i%2 else 'pop2',7.2+i*.062,.10)
for a in(9.72,10.32,10.92):s('switch',a,.55);s('click',a+.03,.5);s('thump',a+.32,.5);s('brush',a+.18,.12)
for q in range(4):s('brush',12.1+q*.07,.1)
s('thump',12.62,.6);s('pop3',13.05,.3);s('click',14.0,.5);s('pop2',14.24,.35);s('confirm',14.45,.35)
for q in range(7):s('brush',15.75+q*.08,.1)
s('thump',16.35,.4)
for q in range(5):s('scratch',16.7+q*.09,.1)
for q in range(5):s('brush',17.75+q*.08,.1)
s('thump',18.55,.6);s('pop1',18.6,.25);s('thump',20.1,.45)
s('switch',22.45,.5)
T=[('We didn\'t touch the honey.',.38,1.75),('Only what\'s around it.',2.72,1.5),('The light.',5.45,.95),('The set.',7.35,.95),('The photos.',9.95,1.05),('The page.',12.55,1.0),('Same honey.',16.1,1.15),('What do you make?',18.62,1.3),('Send us a dee em.',20.2,1.5)]
for p,_,t in speak('vo',T,'bm_george',1.0):put(v,dec(['-i',p]),t,1)
m=room(m,1.4);f=room(f,.8);rms=lambda x:np.sqrt((x[np.abs(x)>1e-3]**2).mean());e=np.convolve(np.abs(v[:,0]),np.ones(6000)/6000,'same');du=1-.42*np.clip(e/.05,0,1)
v*=.13/rms(v);m*=.066/rms(m);x=(v+m*du[:,None]+f*.62)[:int(D*SR)];q=int(.8*SR);x[-q:]*=np.linspace(1,0,q)[:,None]
with wave.open('mix.wav','wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.tanh(x)*32000).astype('<i2').tobytes())
