"""Free Russian voice, runs here, no credits (Supertonic 3 through sherpa-onnx, licence OpenRAIL-M: business use allowed).
speak(outdir, [(text, time_in_reel, max_seconds)], sid) -> [(wav, None, time)], the same as voice.py.   hear(wav) -> what a listener understands: check EVERY line."""
import os,re,subprocess,numpy as np,soundfile as sf
from difflib import SequenceMatcher
norm=lambda x:re.sub('[^а-яa-z0-9]','',x.lower().replace('ё','е').replace('лл','л').replace('call','кол'))
D=os.environ.get('RUVOICE','/tmp/ruvoice');U='https://github.com/k2-fsa/sherpa-onnx/releases/download/';M='sherpa-onnx-supertonic-3-tts-int8-2026-05-11'
def _get(u,d):
    if not os.path.isdir(f'{D}/{d}'):os.makedirs(D,exist_ok=True);subprocess.run(f'curl -sfL -m 500 {U}{u} | tar xj -C {D}',shell=True,check=True)
    return f'{D}/{d}'
_t=_w=None
def tts():
    global _t
    import sherpa_onnx as s
    if _t is None:
        p=_get(f'tts-models/{M}.tar.bz2',M);_t=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(duration_predictor=f'{p}/duration_predictor.int8.onnx',text_encoder=f'{p}/text_encoder.int8.onnx',vector_estimator=f'{p}/vector_estimator.int8.onnx',vocoder=f'{p}/vocoder.int8.onnx',tts_json=f'{p}/tts.json',unicode_indexer=f'{p}/unicode_indexer.bin',voice_style=f'{p}/voice.bin'),num_threads=2)))
    return _t
def say(txt,sid,speed,lang='ru',steps=16):
    import sherpa_onnx as s
    g=s.GenerationConfig();g.sid=sid;g.speed=speed;g.num_steps=steps;g.extra['lang']=lang;a=tts().generate(txt,g);x=np.array(a.samples,dtype=np.float32);sr=a.sample_rate
    e=np.convolve(np.abs(x),np.ones(480)/480,'same');w=np.where(e>.004)[0];return x[max(0,w[0]-900):w[-1]+2600],sr
def speak(out,lines,sid=0,speed=1.0):
    os.makedirs(out,exist_ok=True);ph=[]
    for i,(txt,t,mx) in enumerate(lines):
        s=speed
        best=None
        for k in range(8):                      # new takes until a listener understands every word
            a,sr=say(txt,sid,s);d=len(a)/sr
            if d>mx and s<1.3:s=min(1.3,s*d/mx*1.03);continue
            sf.write(f'{out}/try.wav',a,sr);h=hear(f'{out}/try.wav');q=SequenceMatcher(None,norm(txt),norm(h)).ratio()
            if best is None or q>best[0]:best=(q,a,d,h)
            if q>.97:break
        q,a,d,h=best
        p=f'{out}/{i:02d}.wav';sf.write(p,a,sr);ph.append((p,None,t));print(f'{t:5.2f} {d:.2f}/{mx:.2f}s speed {s:.2f} {txt}'+('   TOO LONG: shorten the words' if d>mx else '')+(f'   UNCLEAR, heard: {h}   (say it another way)' if q<.9 else ''))
    return ph
def hear(p):
    global _w
    import sherpa_onnx as s
    if _w is None:
        q=_get('asr-models/sherpa-onnx-whisper-small.tar.bz2','sherpa-onnx-whisper-small');_w=s.OfflineRecognizer.from_whisper(encoder=f'{q}/small-encoder.int8.onnx',decoder=f'{q}/small-decoder.int8.onnx',tokens=f'{q}/small-tokens.txt',language='ru',num_threads=2)
    a,sr=sf.read(p,dtype='float32');z=np.zeros(sr//2,np.float32);st=_w.create_stream();st.accept_waveform(sr,np.concatenate([z,a,z]));_w.decode_stream(st);return st.result.text.strip()
