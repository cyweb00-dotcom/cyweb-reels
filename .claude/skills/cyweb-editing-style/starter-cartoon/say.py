import numpy as np,soundfile as sf,os,sys
from scipy.signal import resample_poly
from kokoro_onnx import Kokoro
from lines import L
V={'owner':('im_nicola',1.0,1.0),'neph':('am_puck',1.0,1.17),'beard':('am_puck',1.0,.9),'yia':('if_sara',.92,.93),'cy':('bm_george',1.08,1.0),'no1':('im_nicola',.95,1.0),'no2':('am_puck',.95,.9)}
k=Kokoro('/tmp/kokoro/kokoro-v1.0.onnx','/tmp/kokoro/voices-v1.0.bin');os.makedirs('vo',exist_ok=True)
def one(t,w):
    v,s,p=V[w];a,sr=k.create(t,voice=v,speed=s/p,lang='en-gb' if v[0]=='b' else 'en-us')
    if p!=1:a=resample_poly(a,100,int(round(100*p)))
    e=np.convolve(np.abs(a),np.ones(240)/240,'same');q=np.where(e>.006)[0];return a[max(0,q[0]-200):q[-1]+1000],sr
for i,(w,t,s) in enumerate(L):
    if w=='both':
        a,sr=one('No!','no1');b,_=one('No!','no2');n=max(len(a),len(b));a=(np.pad(a,(0,n-len(a)))+np.pad(b,(0,n-len(b))))*.7
    else:a,sr=one(t,w)
    sf.write(f'vo/{i:02d}.wav',a,sr);nx=L[i+1][2] if i+1<len(L) else 30;d=len(a)/sr;print(f'{s:5.2f} -> {s+d:5.2f} ({d:.2f}) gap {nx-s-d:+.2f} {w} {t}')
