"""Cast voices + comedy music + one sound per movement -> assets/mix.wav (voice 70, rest 30)."""
import os,sys,subprocess,wave,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));KIT=os.environ.get('KIT','/home/user/cyweb-reels/templates/motion-3d');sys.path[:0]=[KIT,HERE]
from lines import L,D
os.chdir(HERE)
if not os.path.exists('sfx'):os.symlink(KIT+'/sfx','sfx')
if not os.path.exists('vo/16.wav'):subprocess.run([sys.executable,'say.py'],check=True)
subprocess.run([sys.executable,'say_env.py'],check=True)
from soundkit import mix7030,dec,nz,lowpass,load,SR
N=int(D*SR)+SR*3;v=np.zeros((N,2),np.float32);f=v.copy();m=v.copy()
def put(B,a,t,g):
    a=np.stack([a,a],1) if a.ndim==1 else a;i=int(t*SR);B[i:i+len(a)]+=(a*g)[:max(0,N-i)].astype(np.float32)
for i,(w,t,s) in enumerate(L):put(v,dec(['-i',f'vo/{i:02d}.wav','-af','highpass=f=75,equalizer=f=3400:t=q:w=1.2:g=3,acompressor=threshold=-22dB:ratio=3:attack=6:release=120:makeup=3,loudnorm=I=-17:TP=-2']),s,1)
M=os.environ.get('MUSIC','613')
if not os.path.exists(f'm{M}.mp3'):subprocess.run(['curl','-sfL','-m','100','-o',f'm{M}.mp3',f'https://assets.mixkit.co/music/{M}/{M}.mp3'],check=True)
x=dec(['-i',f'm{M}.mp3'])
q=np.abs(x).max(1);x=x[max(0,np.argmax(q>.05)-200):]
def music(a,b,src,g=1):
    n=int((b-a)*SR);y=x[int(src*SR):int(src*SR)+n].copy();k=int(.03*SR);y[:k]*=np.linspace(0,1,k)[:,None];y[-k:]*=np.linspace(1,0,k)[:,None];put(m,y,a,g)
music(0,9.28,0);music(11.3,13.9,11.3);music(14.3,26.95,14.3,1.1);music(27.72,D,27.72)      # silence = joke: empty taverna, "Grandma's", "No!"
t=np.arange(int(.05*SR))/SR;ch=np.sin(6.283*4300*t)*np.hanning(len(t));cr=np.concatenate([np.concatenate([ch,np.zeros(int(.018*SR))]) for _ in range(3)])   # cricket
for s in(9.42,10.05,10.72):put(f,cr,s,.16)
def bell(t0,g=.3):
    t=np.arange(int(.42*SR))/SR;put(f,(np.sin(6.283*1250*t)+np.sin(6.283*1580*t))*(.6+.4*np.sign(np.sin(6.283*22*t)))*np.exp(-t*2)*.25,t0,g)
bell(13.93,.8)
FX=[('pop_1',.02,.5),('hit_3',.16,.35),('pop_3',1.9,.3),('click_2',7.5,.8),('pop_5',7.62,.7),('hit_2',8.42,.7),('hit_3',13.97,.7),('pop_4',14.3,.3),('pop_2',15.8,.4),('pop_1',17.8,.35),('pop_3',19.68,.5),('pop_1',19.95,.3),('pop_2',20.09,.3),('pop_4',20.23,.3),('click_2',21.02,.9),('confirm_1',21.24,.7),('pop_5',22.1,.5),('pop_2',25.56,.5),('hit_1',26.97,.9),('pop_3',27.74,.5),('click_2',28.52,.7)]
FX+=[('pop_%d'%(1+i%5),4.14+i*.052,.2+.01*i) for i in range(20)]+[('type_%d'%(1+i%10),5.35+i*.11,.28) for i in range(19)]+[('type_%d'%(1+i%10),2.97+i*.1,.2) for i in range(3)]
for n,t0,g in FX:put(f,nz(lowpass(load(n),420 if n[:3]=='hit' else 5000)),t0,g)
r=lambda x:np.sqrt((x[np.abs(x)>1e-3]**2).mean())
y=mix7030(v,m*(.1/r(m))+f*.5,D);k=int(.25*SR);y[-k:]*=np.linspace(1,0,k)[:,None]
with wave.open('assets/mix.wav','wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.tanh(y)*32000).astype('<i2').tobytes())
print('SOUND READY',len(y)/SR)
