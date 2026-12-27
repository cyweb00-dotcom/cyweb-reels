import os,wave,subprocess,numpy as np
os.environ.setdefault('KOKORO','/tmp/kokoro')
from soundkit import dec,nz,room,lowpass,load,SR
from voice import speak
BT=60/130;b=lambda k:k*BT
D=23.1;N=int(D*SR)+SR*3;f=np.zeros((N,2),np.float32);v=f.copy()
def put(B,a,t,g):
    i=int(t*SR)
    if a.ndim==1:a=np.stack([a,a],1)
    if i<0:a=a[-i:];i=0
    B[i:i+len(a)]+=(a*g)[:max(0,N-i)].astype(np.float32)
# music.wav comes from: python3 music.py 893 12 23.1 (track, beat of the drop, seconds)
m=dec(['-i','music.wav']);m=np.asarray(m,np.float32);m=np.pad(m,((0,max(0,N-len(m))),(0,0)))[:N].copy()
MAP={'pop1':('pop_1',4600),'pop2':('pop_2',4600),'pop3':('pop_4',4600),'click':('click_2',7000),'tick':('type_9',6500),'thump':('hit_3',420),'confirm':('confirm_1',6500),'notif':('confirm_2',5600),'sw1':('swish_2',5200),'sw2':('swish_4',6000),'sw3':('swish_1',5200),'scr':('scroll_1',6000)};ca={}
def s(n,k,g,dt=0):
    F,l=MAP[n]
    if F not in ca:ca[F]=nz(lowpass(load(F),l))
    put(f,ca[F],b(k)+dt,g)
s('sw1',0,.25);s('pop1',1,.32);s('thump',2,1.0,-.02);s('click',2,.4,-.02);s('sw2',4.9,.42);s('pop3',6.15,.42)
for k in(7,9.1,10.4):s('pop3',k,.40)
for k in(8,9.8):s('pop1',k,.40)
for i in range(8):s('pop2',11+i*.09,.10+.03*i)
s('sw3',11.3,.4);s('thump',12,.8,-.02);s('confirm',12.02,.3)
for i in range(14):s('tick',12.76+i*.075,.30)
s('sw2',13.6,.35);s('click',14.1,.45)
s('thump',14.3,.6)
for k in(14.75,15.25,15.5,16,16.5,17):s('sw3',k-.35,.16);s('pop3',k+.3,.30);s('click',k+.36,.22)
s('confirm',17.75,.34);s('scr',18.6,.35);s('scr',19.8,.35);s('pop1',19.5,.3)
for i in range(6):s('pop2',20.6+i*.15,.32)
s('sw2',20.7,.40);s('sw1',24.6,.3)
for i in range(14):s('pop2',24.9+i*.07,.07+.05*(i%3==0))
s('sw2',26.0,.60);s('confirm',27.2,.34);s('sw1',27.5,.35);s('click',30,.75);s('confirm',30.15,.3);s('pop1',30.5,.3);s('scr',31.6,.32)
for i in range(3):s('pop3',31.6+i*.5,.36)
s('sw2',33.6,.45);s('pop1',35,.34);s('pop1',37.6,.34);s('sw3',40.4,.35);s('sw2',41.8,.45)
for i in range(3):s('pop1',43+i*.5,.40);s('confirm',43.05+i*.5,.15)
s('thump',45,1.0,-.02);s('confirm',45.05,.32);s('pop1',46,.42);s('sw1',46.35,.22);s('click',48,.8);s('confirm',48.15,.42)
T=[('You pay first.',.04,1.5),('Then you wait.',b(5.6),1.6),('We build it first.',b(12.2),1.8),('A bakery in Larnaca.',b(18.15),2.0),('A cleaning company in Germany.',b(27.15),2.3),('You see it.',b(34.6),1.0),('You love it.',b(37.25),1.05),('Then you pay.',b(41.35),1.3),('Send us a dee em.',b(46.5),1.45)]
VF='highpass=f=75,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3600:t=q:w=1.2:g=3.5,equalizer=f=9000:t=q:w=1:g=2,acompressor=threshold=-22dB:ratio=3.2:attack=6:release=120:makeup=3'
for p,_,t in speak('vo',T,'bm_george',1.03):put(v,dec(['-i',p,'-af',VF]),t,1)
rms=lambda x:np.sqrt((x[np.abs(x)>1e-3]**2).mean());f=room(f,.6)
ev=np.convolve(np.abs(v[:,0]),np.ones(5000)/5000,'same');du=1-.52*np.clip(ev/.05,0,1)
t=np.arange(N)/SR;i0=int(b(12)*SR);I=float(np.clip(.074/.098*rms(m[i0:int(D*SR)])/rms(m[:i0]),.6,3.2));lift=np.interp(t,[0,b(11),b(11.95),b(12),D],[I,I*1.1,min(I,1.1),1,1])       # quiet intro a bit louder, short dip right before the drop
i0=int(b(12)*SR);v*=.135/rms(v);m*=.098/rms(m[i0:int(D*SR)]);lm=lowpass(m,130)[:,0];ee=np.abs(lm);w0=[float(np.sqrt((ee[int((b(12)+d)*SR):int((b(12)+d+.03)*SR)]**2).mean())) for d in np.arange(-.15,.2,.03)];print('bass around the drop',[int(1000*z) for z in w0]);print('music level intro/after',rms(m[:i0]),rms(m[i0:]))
x=(v+m*(du*lift)[:,None]+f*.50)[:int(D*SR)];q=int(.75*SR);x[-q:]*=(np.linspace(1,0,q)**.8)[:,None]
with wave.open('mix.wav','wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.tanh(x*1.05)*31500).astype('<i2').tobytes())
e=x[:,0]**2;print('level per beat',[int(1000*np.sqrt(e[int(b(k)*SR):int(b(k+1)*SR)].mean())) for k in range(50)])
