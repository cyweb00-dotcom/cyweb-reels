# when each word is really said -> assets/words.js (used for mouth shapes)
import json,re,sys;sys.path.insert(0,'.')
from lines import L
import soundfile as sf,numpy as np
from faster_whisper import WhisperModel
import glob
M=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4);out={}
for i,(w,t,s) in enumerate(L):
    a,sr=sf.read(f'vo/{i:02d}.wav',dtype='float32');dur=len(a)/sr;n_=int(dur*16000);a=np.interp(np.arange(n_)/16000,np.arange(len(a))/sr,a).astype('float32');seg,_=M.transcribe(a,word_timestamps=True,language='en',initial_prompt=t);ws=[(x.start,x.end) for g in seg for x in g.words];T=re.findall(r"[A-Za-z']+",t)
    if len(ws)!=len(T):
        a,b=(ws[0][0],ws[-1][1]) if ws else (.05,dur-.1);n=sum(len(x)+1 for x in T);c=a;k=[];
        for x in T:k.append((c,c+(b-a)*len(x)/n));c+=(b-a)*(len(x)+1)/n
        print('spread',t,[round(z[0],2) for z in ws]);ws=k
    for k in(['owner','neph','cy'] if w=='both' else ['neph' if w=='beard' else w]):out.setdefault(k,[]).extend([[x.lower(),round(s+a,3),round(s+b,3)] for x,(a,b) in zip(T,ws)])
open('assets/words.js','w').write('window.WORDS='+json.dumps(out)+';');print({k:v[:6] for k,v in out.items()})
