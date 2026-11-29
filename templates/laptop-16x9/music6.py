# Soft piano bed played from the recorded Meta Piano samples (CC0). No AI, no synthesis:
# every note is a real piano recording, placed in a simple chord progression.
import numpy as np, subprocess, glob, os, sys, wave
SR=44100
PIANO=os.environ.get('PIANO','/root/sfxsrc/facebookincubator_Meta-open-sound/systems/instruments/meta-piano/ogg')
cache={}
def note(n,vel=1):
    key=(n,vel)
    if key in cache: return cache[key]
    f=f'{PIANO}/INSPiano_Vel0{vel}_{n.replace("#","s")}_01.ogg'
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    a=np.frombuffer(raw,dtype=np.float32).reshape(-1,2).copy(); cache[key]=a; return a
def build(dur,out,bpm=72,seed=0):
    beat=60/bpm; N=int((dur+4)*SR); mix=np.zeros((N,2),np.float32)
    def put(n,at,vel=1,g=1.0,length=None):
        a=note(n,vel)*g
        if length: L=int(length*SR); a=a[:L].copy(); f=min(len(a),int(.25*SR)); a[-f:]*=np.linspace(1,0,f)[:,None]
        i=int(at*SR); j=min(N,i+len(a)); mix[i:j]+=a[:j-i]
    # Cmaj7 - Am7 - Fmaj7 - G6, one bar each, gentle arpeggio
    prog=[('C3',['G3','B3','E4','G4']),('A2',['E3','G3','C4','E4']),('F2',['C3','E3','A3','C4']),('G2',['D3','B3','E4','G4'])]
    melody=['E5','C5','A4','B4','G5','E5','C5','D5']
    bar=4*beat; t=0.0; b=0
    while t<dur:
        root,up=prog[b%4]
        put(root,t,2,.55,length=bar+1.5)
        for k,nn in enumerate([up[0],up[1],up[2],up[3],up[2],up[1],up[0],up[1]]):
            put(nn,t+k*beat/2,1,.32,length=beat*1.6)
        if b%2==1: put(melody[(b//2)%len(melody)],t+beat*2,1,.22,length=beat*3)
        t+=bar; b+=1
    # gentle room: a few soft echoes, then fade in/out
    out_=mix.copy()
    for d,g in [(.11,.28),(.23,.18),(.37,.12),(.53,.07)]:
        k=int(d*SR); out_[k:]+=mix[:-k]*g
    out_=out_[:int(dur*SR)]
    t=np.arange(len(out_))/SR; env=np.minimum(1,t/1.2)*np.minimum(1,(dur-t)/2.5); out_*=env[:,None]
    out_/=max(1e-6,np.abs(out_).max()); out_*=.5
    s=(np.clip(out_,-1,1)*32767).astype('<i2')
    with wave.open(out,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(s.tobytes())
if __name__=='__main__':
    for arg in sys.argv[1:]:
        name,d=arg.split(':'); build(float(d),f'music_{name}.wav'); print('music',name,d)
