"""Free voice, runs here, no credits (Kokoro, Apache 2.0). Makes one wav per phrase, silence trimmed.
speak(outdir, [(text, time_in_reel, max_seconds)], voice) -> phrases for soundkit.build. A phrase that is too long is spoken a little faster."""
import os,urllib.request,numpy as np,soundfile as sf
D=os.environ.get('KOKORO','/tmp/kokoro');U='https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
def speak(out,lines,voice='bm_george',speed=1.05):
    from kokoro_onnx import Kokoro
    os.makedirs(D,exist_ok=True);os.makedirs(out,exist_ok=True)
    for f in('kokoro-v1.0.onnx','voices-v1.0.bin'):
        if not os.path.exists(f'{D}/{f}'):urllib.request.urlretrieve(U+f,f'{D}/{f}')
    k=Kokoro(f'{D}/kokoro-v1.0.onnx',f'{D}/voices-v1.0.bin');ph=[]
    for i,(txt,t,mx) in enumerate(lines):
        s=speed
        for _ in range(4):
            a,sr=k.create(txt,voice=voice,speed=s,lang='en-gb' if voice[0]=='b' else 'en-us');e=np.convolve(np.abs(a),np.ones(240)/240,'same');w=np.where(e>.006)[0];a=a[max(0,w[0]-240):w[-1]+1200];d=len(a)/sr
            if d<=mx or s>=1.3:break
            s=min(1.3,s*d/mx*1.03)
        p=f'{out}/{i:02d}.wav';sf.write(p,a,sr);ph.append((p,None,t));print(f'{t:5.2f} {d:.2f}/{mx:.2f}s speed {s:.2f} {txt}'+('   TOO LONG: shorten the words' if d>mx else ''))
    return ph
