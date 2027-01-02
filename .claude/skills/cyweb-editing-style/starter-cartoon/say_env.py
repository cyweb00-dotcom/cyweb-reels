# mouth movement: loudness of each voice line, 30 values a second -> assets/env.js ; captions come from lines.py too
import numpy as np,soundfile as sf,json
from lines import L,D
E={}
for i,(w,t,s) in enumerate(L):
    a,sr=sf.read(f'vo/{i:02d}.wav');n=int(len(a)/sr*30)+2;v=[float(np.sqrt((a[int(j/30*sr):int((j+1.2)/30*sr)]**2).mean())) if int(j/30*sr)<len(a) else 0 for j in range(n)];m=np.percentile(v,92)
    for k in(['owner','neph','cy'] if w=='both' else ['neph' if w=='beard' else w]):
        for j,x in enumerate(v):E.setdefault(k,{})[round(s*30)+j]=round(min(1,x/m),2)
open('assets/env.js','w').write('window.ENV='+json.dumps(E)+';window.LINES='+json.dumps([[w,t,s,round(s+len(sf.read(f"vo/{i:02d}.wav")[0])/24000,2)] for i,(w,t,s) in enumerate(L)])+';')
