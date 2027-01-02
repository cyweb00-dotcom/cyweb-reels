"""Voice + real music + one sound per movement -> assets/mix.wav. The times are the same as in index.html.
The mix is always mix7030: voice 70%, music and effects 30%. Never a swish or anything airy."""
import os,sys,subprocess,wave,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));KIT=os.environ.get('KIT','/home/user/cyweb-reels/templates/motion-3d')
sys.path.insert(0,KIT);os.environ.setdefault('KOKORO','/tmp/kokoro')
WORK=os.environ.get('WORK','/tmp/cyweb-sound');os.makedirs(WORK,exist_ok=True);os.chdir(WORK)
if not os.path.exists('sfx'):os.symlink(KIT+'/sfx','sfx')
from soundkit import mix7030,dec,nz,lowpass,load,SR
from voice import speak
D=20.3;DROP=18                       # seconds; beat of the music drop (130 bpm: 18 beats = 8.31 s, the turn of the story)
TRACK='893'                          # take 893, 1153, 1280 or 429 in turn
T=[('Water everywhere.',.05,1.5),('She texts you.',1.65,1.3),('You are asleep.',3.1,1.5),('So she texts the next plumber.',4.85,2.4),
   ('Same leak. We answer.',8.4,2.6),('And book the job.',11.3,1.7),('You wake up to a new job.',13.8,1.9),('You fix leaks. We catch them.',16.15,2.0),('Send us a message.',18.35,1.5)]
FX=[('pop_1',.02,.35),('pop_2',3.2,.4),('pop_4',5.55,.4),('hit_3',8.3,.9),('pop_1',8.4,.4),('pop_2',9.5,.45),('pop_4',10.75,.4),('confirm_1',11.6,.4),
    ('hit_3',13.75,.6),('pop_1',14.3,.4),('pop_2',16.5,.45),('pop_4',17.4,.45),('click_2',19.1,.6)]
N=int(D*SR)+SR*3;v=np.zeros((N,2),np.float32);f=v.copy()
def put(B,a,t,g):
    a=np.stack([a,a],1) if a.ndim==1 else a;i=int(t*SR);B[i:i+len(a)]+=(a*g)[:max(0,N-i)].astype(np.float32)
subprocess.run([sys.executable,KIT+'/beat/music.py',TRACK,str(DROP),str(D)],check=True)
m=dec(['-i','music.wav']);m=np.pad(m,((0,max(0,N-len(m))),(0,0)))[:N]
for p,_,t in speak('vo',T,'bm_george',1.03):put(v,dec(['-i',p,'-af','highpass=f=75,equalizer=f=3600:t=q:w=1.2:g=3.5,acompressor=threshold=-22dB:ratio=3.2:attack=6:release=120:makeup=3']),t,1)
for n,t,g in FX:put(f,nz(lowpass(load(n),420 if n[:3]=='hit' else 5000)),t,g)
r=lambda x:np.sqrt((x[np.abs(x)>1e-3]**2).mean())
x=mix7030(v,m*(.1/r(m))+f*.5,D);q=int(.6*SR);x[-q:]*=np.linspace(1,0,q)[:,None]
with wave.open(HERE+'/assets/mix.wav','wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.tanh(x)*32000).astype('<i2').tobytes())
print('SOUND READY')
