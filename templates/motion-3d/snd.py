import glob,os,random,subprocess,wave,numpy as np
os.environ.setdefault('KOKORO','/tmp/kokoro')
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
B=[(k,*_[k]) for k in 'G C G C Am D G C Em C G'.split()]
for i,(n,b,c) in enumerate(B):
    t=i*2.0;drive=3<=i<10;soft=i<2
    for j,k in enumerate([0,2,1,3,2,3,1,2]):
        if t+j*.25<20.4 and not(soft and j%2):put(m,gtr(c[k]),t+j*.25,.34 if j%4==0 else .24)
    if t<20:
        for j in ([0,.75,1,1.5] if drive else [0,1]):put(m,bass(b,.45 if drive else .8),t+j,.26 if drive else .18)
        for j in range(4):
            put(m,kick,t+j*.5,.42 if drive else .14)
            if drive:put(m,tick,t+j*.5+.25,.1);(j%2) and put(m,knock,t+j*.5,.10)
for j,k in enumerate(['G3','B3','D4','G4','B4']):put(m,gtr(k,3),20.5+j*.045,.36)
for j,k in enumerate(['D3','G3','A3','B3','D4','G4']):put(m,gtr(k,.6),4.75+j*.11,.2+.03*j)
MAP={'pop1':('pop_1',4600),'pop2':('pop_2',4600),'pop3':('pop_4',4600),'click':('click_2',6000),'tick':('type_9',6000),'thump':('hit_3',420),'slam':('hit_1',1500),'clink':('confirm_2',7000),'switch':('switch_1',4500),'confirm':('confirm_1',6500),'scratch':('scroll_1',5000)}
ca={};rg=random.Random(3)
def s(n,t,g):
    F,l=MAP[n]
    if F not in ca:ca[F]=nz(lowpass(load(F),l))
    put(f,ca[F],t,g)
MAP['brush']=('scroll_2',3000)
s('pop1',.02,.35)
for i in range(11):s('tick',1.74+i*.071,.16)
s('click',2.72,.35);s('pop2',2.80,.35)
for i in range(7):s('tick',3.78+i*.09,.07)
s('confirm',4.42,.26);s('pop3',4.5,.35);s('thump',5.0,.3)
for a in(5.5,6.9,8.15,9.45):
    s('thump',a+.28,.75);s('slam',a+.28,.20)
    for q in range(4):s('brush',a+q*.06,.10)
s('pop1',9.7,.2);s('thump',10.33,.8);s('click',10.34,.3)
for i in range(8):s('pop2' if i%2 else 'pop1',10.64+i*.10,.20);s('tick',10.62+i*.10,.2)
s('confirm',11.5,.16)
for q in range(4):s('brush',12.42+q*.07,.1)
s('thump',12.68,.7);s('slam',12.68,.16)
for q in range(4):s('brush',14.18+q*.07,.1)
s('thump',14.62,.55);s('pop3',14.9,.4);s('click',16.02,.4);s('confirm',16.1,.2)
for q in range(5):s('brush',16.85+q*.07,.1)
s('thump',17.25,.6);s('slam',17.80,.24);s('thump',17.80,.6)
for i,a in enumerate((18.66,18.78,18.92,19.04)):s('thump',a,.5);s('click',a,.18)
for i in range(4):s('pop1',19.15+i*.09,.2)
s('pop3',19.05,.3);s('thump',20.5,.5);s('pop2',20.58,.4)
T=[('We only have one photo.',.1,1.7),('One is enough.',2.85,1.3),('New light.',5.72,.95),('New colours.',7.07,1.0),('New mood.',8.34,.95),('Your posts.',10.42,1.1),('Your menu.',12.62,1.1),('Your website.',14.66,1.25),('One photo.',17.5,.85),('All of this.',18.5,1.2),('Send us your photo.',20.85,1.5)]
for p,_,t in speak('vo',T,'bm_george',1.0):put(v,dec(['-i',p]),t,1)
m=room(m,1.4);f=room(f,.8);rms=lambda x:np.sqrt((x[np.abs(x)>1e-3]**2).mean());e=np.convolve(np.abs(v[:,0]),np.ones(6000)/6000,'same');du=1-.42*np.clip(e/.05,0,1)
v*=.13/rms(v);m*=.066/rms(m);x=(v+m*du[:,None]+f*.62)[:int(D*SR)];q=int(.8*SR);x[-q:]*=np.linspace(1,0,q)[:,None]
with wave.open('mix.wav','wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.tanh(x)*32000).astype('<i2').tobytes())
