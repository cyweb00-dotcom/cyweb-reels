"""Real music with its drop on the right beat. Tracks: Mixkit free music licence (mixkit.co), downloaded when needed, never stored in this repo.
python3 music.py TRACK DROPBEAT SECONDS -> music.wav: 130 bpm, beat 0 at second 0, the drop of the track exactly on DROPBEAT of the film. It must print DROP OK.
In the film one beat is 60/130 = 0.4615 s."""
import sys,os,subprocess,numpy as np
from scipy.signal import butter,sosfiltfilt
# track: name, kind, bpm, first beat (s), beat of the drop
T={'893':('Walking Dead','electronic, deep bass, CHOSEN BY THE OWNERS',133.95,.071,127),'1153':('Protesting Robot','electronic',140.0,.048,19),'1280':('Razor Edge','electronic',122.05,.087,17),'429':('State of Mind','electronic',120.05,.157,143),'762':('Dance 02','dance',127.6,.213,161),'567':('Anthem #01','house',130.0,.021,16),'264':('Trap Beat 6','trap',130.0,.030,128)}
SR=44100
def main(n,db,D):
    name,kind,bpm,ph,i=T[n];f=f'm{n}.mp3'
    if not os.path.exists(f):subprocess.run(['curl','-sfL','-m','120','-o',f,f'https://assets.mixkit.co/music/{n}/{n}.mp3'],check=True)
    rd=lambda *a:np.frombuffer(subprocess.run(['ffmpeg','-v','error',*a,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
    P=60/bpm;t0=ph+i*P;lo=butter(4,130,'low',fs=SR,output='sos')
    x=rd('-ss',f'{t0-2:.4f}','-i',f,'-t','4').mean(1);l=np.abs(sosfiltfilt(lo,x));E=lambda a,b:l[int(a*SR):int(b*SR)].mean()
    d=np.arange(-.6,.61,.01);d=d[np.argmax([E(2+q,2+q+.10)/(E(2+q-.30,2+q-.02)+.15*l.max()) for q in d])]   # first strong bass hit near the expected place
    k=130/bpm;st=t0+d-db*(60/130)*k
    if st<0:sys.exit(f'FAIL: this track has only {(t0+d)/P:.0f} beats before its drop, choose another or a smaller DROPBEAT')
    y=rd('-ss',f'{st:.4f}','-i',f,'-t',f'{D*k+1:.3f}','-af',f'atempo={k:.6f}' if abs(k-1)>1e-4 else 'anull');N=int(D*SR);y=np.pad(y,((0,max(0,N-len(y))),(0,0)))[:N]
    l=np.abs(sosfiltfilt(lo,y.mean(1)));q=db*60/130;a,b=l[int((q-.25)*SR):int((q-.03)*SR)].mean(),l[int(q*SR):int((q+.12)*SR)].mean()
    import soundfile as sf;sf.write('music.wav',y,SR);print(f'{name} ({kind}) shift {d:+.2f}s bass before {a:.3f} after {b:.3f}','DROP OK' if b>1.8*a else 'DROP WEAK: choose another track')
if __name__=='__main__':main(sys.argv[1],float(sys.argv[2]),float(sys.argv[3]))
