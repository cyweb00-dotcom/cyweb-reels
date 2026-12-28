"""Voice + soft beat + one real sound per movement, for tall reels. 120 BPM: a beat every 0.5 s.
build(out, dur, voice_mp3, phrases, fx, bars, drop, tempo, climb, logo_at)
 phrases = output of voice.speak(...) (free voice, normal way), or [(start_in_voice_file, end_in_voice_file, time_in_reel)]   (word times come from the ElevenLabs result)
 fx      = [(name, time, volume)]  names: pop1 pop2 pop3 click tick type thump switch confirm notif
 bars    = chord per 2 s, e.g. 'C Am F Am G C G F Am F C'; drop = (first_bar, last_bar) of the fuller solution part; quiet = second from which the beat stops (closing scene)
Only real recordings (sfx/) and real piano + bass (Meta open sound, CC0). Never swish/whoosh."""
import os,subprocess,wave,random,glob,numpy as np
IN=os.environ.get('INSTR','/tmp/sfxsrc/Meta-open-sound/systems/instruments');os.environ['PIANO']=IN+'/meta-piano/ogg'
from sfx7 import piano,lowpass,load
SR=44100
CH={'C':('C2',['C4','E4','G4','C5']),'Am':('A1',['A3','C4','E4','A4']),'F':('F2',['A3','C4','F4','C5']),'G':('G2',['B3','D4','G4','D5']),'Em':('E2',['B3','E4','G4','B4']),'Dm':('D2',['A3','D4','F4','A4'])}
nz=lambda a:a/np.abs(a).max()
def dec(args):return np.frombuffer(subprocess.run(['ffmpeg','-v','error',*args,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,dtype=np.float32).reshape(-1,2).copy()
_b={}
def bass(n,l):
    if n not in _b:_b[n]=nz(dec(['-i',sorted(glob.glob(f'{IN}/meta-electric-bass/ogg/*Finger_{n}_01.ogg'))[0]]))
    a=_b[n][:int(l*SR)].copy();q=int(.08*SR);a[-q:]*=np.linspace(1,0,q)[:,None];return a
def room(x,am):
    d=lowpass(x,2600);y=x.copy()
    for dl,g in [(.045,.2),(.11,.16),(.19,.12),(.31,.08)]:k=int(dl*SR);y[k:]+=d[:-k]*g*am
    return y
def build(out,dur,voice,phrases,fx,bars,drop=(5,8),dark_bar=8,tempo=1.1,climb=None,logo_at=None,music=1.0,quiet=None):
    N=int(dur*SR)+SR*4;m=np.zeros((N,2),np.float32);f=m.copy();v=m.copy()
    def put(b,a,t,g):
        i=int(t*SR)
        if i<0:a=a[-i:];i=0
        b[i:i+len(a)]+=(a*g)[:max(0,N-i)]
    kick=nz(lowpass(load('hit_3'),170));tick=nz(lowpass(load('type_9'),5000))
    for i,c in enumerate(bars.split()):
        if i*2>=dur:break
        b,ch=CH[c];t0=i*2.0;up=drop[0]<=i<drop[1]
        for n in (ch if up else ch[:3]):put(m,piano(n,1,2.4),t0,.30)
        ok=(lambda x:not(quiet and x>=quiet)) if quiet else (lambda x:True)
        if not quiet and (i==dark_bar or i>dark_bar+1):continue
        for j in ([0,.75,1,1.5] if up else [0,1]):ok(t0+j) and put(m,bass(b,.42 if up else .7),t0+j,.2 if up else .15)
        for j in range(4):ok(t0+j*.5) and put(m,kick,t0+j*.5,.34 if up else .2)
        if up:
            for j in range(4):put(m,tick,t0+j*.5+.25,.07)
            for j,n in enumerate([ch[0],ch[1],ch[2],ch[1]]*2):put(m,piano(n[:-1]+str(int(n[-1])+1),1,.6),t0+j*.25,.16)
    if climb is not None:
        for i,n in enumerate(['G4','A4','B4','D5','E5','G5']):put(m,piano(n,1,.5),climb-.58+i*.09,.12+.035*i)
    if logo_at is not None:
        for i,n in enumerate(['C4','E4','G4','B4','D5']):put(m,piano(n,1,3),logo_at+i*.05,.32)
    MAP={'pop1':('pop_1',4200),'pop2':('pop_2',4200),'pop3':('pop_4',4200),'click':('click_2',5000),'tick':('type_9',5200),'thump':('hit_3',420),'switch':('switch_1',4000),'confirm':('confirm_1',6000),'notif':('notif_1',6000)}
    cache={};rg=random.Random(4)
    for n,t,g in fx:
        file,lp=(rg.choice(['type_9','type_10','type_3','type_5']),5200) if n=='type' else MAP[n]
        if file not in cache:cache[file]=nz(lowpass(load(file),lp))
        put(f,cache[file],t,g*(rg.uniform(.75,1.1) if n=='type' else 1))
    m=room(m,1.2);f=room(f,.7);end=0
    for a,b,t in phrases:
        x=dec(['-i',a]) if b is None else dec(['-i',voice,'-af',f'atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={tempo}']);q=int(.012*SR);x[:q]*=np.linspace(0,1,q)[:,None];x[-q:]*=np.linspace(1,0,q)[:,None]
        if t<end-.02:print(f'WARNING: the phrase at {t} starts before the last one ends ({end:.2f})')
        end=t+len(x)/SR;put(v,x,t,1)
    if end>dur-.3:print('WARNING: the voice ends too close to the end',end)
    rms=lambda x:np.sqrt((x[np.abs(x)>1e-3]**2).mean());e=np.convolve(np.abs(v[:,0]),np.ones(6000)/6000,'same');duck=1-.45*np.clip(e/.05,0,1)
    m*=.055*music/rms(m);x=mix7030(v,m+f*.62,dur);q=int(.7*SR);x[-q:]*=np.linspace(1,0,q)[:,None]
    with wave.open(out,'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.tanh(x)*32000).astype('<i2').tobytes())
    print(out,'voice ends',round(end,2),'sounds',len(fx))
def mix7030(v,bed,D,share=.30):
    """The owners' rule (28 Dec 2026): speaking 70%, all other sound (music + effects together) 30%, measured while the voice speaks.
    v = voice, bed = music + effects, stereo arrays, no ducking needed. Prints VOICE 70 / SOUNDS 30."""
    n=int(D*SR);v=v[:n];bed=bed[:n];e=np.convolve(np.abs(v[:,0]),np.ones(6000)/6000,'same');on=e>.08*e.max();r=lambda x:float(np.sqrt((x[on]**2).mean()))
    v=v*(.13/r(v));bed=bed*(r(v)*share/(1-share)/r(bed));a,b=r(v),r(bed);print(f'VOICE {100*a/(a+b):.0f} / SOUNDS {100*b/(a+b):.0f}');return v+bed
def typing(t,n,d,g=.27):return [('type',t+i*d/n,g) for i in range(n)]
