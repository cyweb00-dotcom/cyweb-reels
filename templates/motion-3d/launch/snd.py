import os,wave,numpy as np
os.environ.setdefault('KOKORO','/tmp/kokoro')
from soundkit import dec,nz,room,lowpass,load,SR
from voice import speak
D=23.6;N=int(D*SR)+SR*4;m=np.zeros((N,2),np.float32);f=m.copy();v=m.copy();dr=m.copy()
def put(b,a,t,g):
    i=int(t*SR)
    if a.ndim==1:a=np.stack([a,a],1)
    if i<0:a=a[-i:];i=0
    b[i:i+len(a)]+=(a*g)[:max(0,N-i)].astype(np.float32)
NN={n:i for i,n in enumerate(['C','Cs','D','Ds','E','F','Fs','G','Gs','A','As','B'])};hz=lambda n:440*2**((NN[n[:-1]]+12*(int(n[-1])+1)-69)/12)
rg=np.random.default_rng(2)
def saw(fq,n,k=18):
    t=np.arange(n)/SR;y=np.zeros(n);p=rg.random()
    for h in range(1,k):
        if fq*h<9000:y+=np.sin(2*np.pi*(h*fq*t+p*h))/h
    return y
def pad(ch,l,c):
    n=int(l*SR);o=np.zeros((n,2))
    for q in ch:
        for d,pn in((-.0035,.2),(0,.5),(.0035,.8)):
            s=saw(hz(q)*(1+d),n,14);o[:,0]+=s*(1-pn);o[:,1]+=s*pn
    o=lowpass(o.astype(np.float32),c);e=np.minimum(1,np.arange(n)/(.06*SR))*np.minimum(1,np.arange(n)[::-1]/(.25*SR));return nz(o*e[:,None])
def pluck(q,l=.42,c=3200):
    n=int(l*SR);t=np.arange(n)/SR;s=(saw(hz(q),n,20)+.5*saw(hz(q)*1.004,n,20))*np.exp(-t*9);b=lowpass(np.stack([s,s],1).astype(np.float32),900);h=lowpass(np.stack([s,s],1).astype(np.float32),c)*np.exp(-t*22)[:,None];return nz(b+h)
def sub(q,l):
    n=int(l*SR);t=np.arange(n)/SR;w=np.sin(2*np.pi*hz(q)*t)+.25*np.sin(4*np.pi*hz(q)*t);return w*np.minimum(1,t/.008)*np.minimum(1,(l-t)/.06)
def kick():
    n=int(.32*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(48*t+ (120/38)*(1-np.exp(-38*t))))*np.exp(-t*11)
def noise(l,dec_,lo):
    n=int(l*SR);x=rg.normal(size=(n,2)).astype(np.float32);x=x-lowpass(x,lo);return nz(x*np.exp(-np.arange(n)/SR*dec_)[:,None])
K=kick();HH=noise(.07,70,7000);CL=sum(np.roll(np.pad(noise(.16,26,1500),((0,1600),(0,0))),int(d*SR),0) for d in(0,.011,.023))
CH=[('D',['D4','F4','A4','C5']),('As',['As3','D4','F4','A4']),('F',['F3','A3','C4','E4']),('C',['G3','C4','E4','G4'])]
pc={}
for b in range(12):
    r,c=CH[b%4];t=b*2.0
    if t>=D-.6:break
    sec='intro' if t<2.4 else 'busy' if t<5.4 else 'tense' if t<8.2 else 'drop' if t<18.6 else 'end'
    c_=1500 if sec in('intro','tense') else 2600
    put(m,pad(c,2.15,c_),t,.30 if sec=='tense' else .36)
    if sec!='tense':
        for q in range(4) if sec!='intro' else (0,):put(m,sub(r+'2' if r in('C','D') else r+'1',.42 if sec!='intro' else 1.6),t+q*.5+(0.0 if sec=='intro' else .25 if q%2 else 0),.34)
        for j in range(16):
            if sec=='intro' and j%2:continue
            n=c[[0,2,1,3,2,1,3,2][j%8]];n=n[:-1]+str(int(n[-1])+1);key=(n,sec=='drop')
            if key not in pc:pc[key]=pluck(n,.42,4200 if key[1] else 2400)
            put(m,pc[key],t+j*.125,(.26 if j%4==0 else .16)*(1 if sec!='end' else .8))
for i in range(int(D/.5)):
    t=i*.5
    if t<2.5 or 5.4<t<8.4 or t>22.4:
        if 5.9<t<8.2:put(dr,K,t,.30);put(dr,K,t+.17,.20)
        continue
    put(dr,K,t,.62)
    if t>=8.5:
        put(dr,HH,t+.25,.12);put(dr,HH,t+.125,.05);put(dr,HH,t+.375,.05)
        if i%2:put(dr,CL,t,.13)
# riser into the opening of the phone and into the logo
for a,b in((7.2,8.45),(18.3,19.5)):
    n=int((b-a)*SR);x=noise(b-a,0,2500);put(m,x*(np.linspace(0,1,n)**2.5)[:,None],a,.10)
# side-chain: the music breathes with the kick
e=np.ones(N)
for i in range(int(D/.5)):
    t=i*.5
    if (t>=2.5 and t<5.4) or 8.4<=t<=22.4:
        k=int(t*SR);n=int(.3*SR);e[k:k+n]=np.minimum(e[k:k+n],.35+.65*np.linspace(0,1,n)**.8)
m*=e[:,None]
MAP={'pop1':('pop_1',4600),'pop2':('pop_2',4600),'pop3':('pop_4',4600),'click':('click_2',7000),'tick':('type_9',6500),'thump':('hit_3',420),'confirm':('confirm_1',6500),'notif':('confirm_2',5600)};ca={}
def s(n,t,g):
    F,l=MAP[n]
    if F not in ca:ca[F]=nz(lowpass(load(F),l))
    put(f,ca[F],t,g)
for i in range(8):s('pop1',.02+i*.055,.16)
for i in range(8):s('notif',2.5+i*.085,.20+.012*i);s('pop2',2.52+i*.085,.16)
for i in range(4):s('tick',3.7+i*.45,.18)
s('pop3',5.47,.45)
for i in range(8):s('pop1',5.9+i*.06,.22)
for i in range(26):s('tick',6.3+i*.055,.10+.004*i)
s('click',8.28,.5);s('thump',8.5,.9)
s('pop1',9.37,.38);s('pop3',10.47,.42);s('pop1',11.37,.36);s('pop3',12.17,.42);s('confirm',12.3,.35)
s('thump',13.15,.5)
for n in range(7):s('pop1',(13.95 if n==0 else 14.35+n*.17),.34);s('confirm',(13.97 if n==0 else 14.37+n*.17),.12)
for i in range(8):s('pop2',16.08+i*.05,.16);s('tick',16.62+i*.09,.16)
s('pop3',18.97,.45);s('thump',19.55,.9);s('pop1',20.72,.38);s('click',22.02,.6);s('confirm',22.1,.38)
T=[('You opened a restaurant.',.1,1.9),('Not a call centre.',2.6,1.8),('There goes your evening.',5.95,1.9),('Now, it answers itself.',9.0,1.9),('Your tables fill up.',13.6,1.7),('All answered.',16.4,1.1),('Without you.',17.4,1.1),('Get your evenings back.',19.8,1.8),('Send us a dee em.',22.0,1.45)]
VF='highpass=f=75,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3600:t=q:w=1.2:g=3.5,equalizer=f=9000:t=q:w=1:g=2,acompressor=threshold=-22dB:ratio=3.2:attack=6:release=120:makeup=3'
for p,_,t in speak('vo',T,'bm_george',1.03):put(v,dec(['-i',p,'-af',VF]),t,1)
m=room(m,1.6);f=room(f,.7);rms=lambda x:np.sqrt((x[np.abs(x)>1e-3]**2).mean());ev=np.convolve(np.abs(v[:,0]),np.ones(6000)/6000,'same');du=1-.40*np.clip(ev/.05,0,1)
v*=.13/rms(v);m*=.062/rms(m);x=(v+(m+dr*.36)*du[:,None]+f*.55)[:int(D*SR)];q=int(.7*SR);x[-q:]*=np.linspace(1,0,q)[:,None]
with wave.open('mix.wav','wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.tanh(x)*32000).astype('<i2').tobytes())
