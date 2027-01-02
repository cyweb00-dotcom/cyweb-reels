"""Study reels: python3 study.py OUTDIR video1.mp4 [video2.mp4 ...]
For each video: words with times, speaking speed, cuts, and two picture sheets (first 3 seconds, whole film)."""
import sys,os,re,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
out=sys.argv[1];vids=[os.path.abspath(v) for v in sys.argv[2:]];os.makedirs(out,exist_ok=True)
run=lambda *a:subprocess.run(a,capture_output=True,check=True)
def look(f):
    n=os.path.splitext(os.path.basename(f))[0];d=float(run('ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f).stdout)
    e=run('ffmpeg','-i',f,'-vf',"scale=180:-2,select='gt(scene,0.25)',showinfo",'-an','-f','null','-').stderr.decode()
    cuts=[]
    for t in map(float,re.findall(r'pts_time:([\d.]+)',e)):
        if not cuts or t-cuts[-1]>.3:cuts.append(t)
    run('ffmpeg','-v','error','-y','-t','3','-i',f,'-vf','fps=4,scale=220:-2,tile=6x2','-frames:v','1',f'{out}/{n}-first3s.jpg')
    rows=max(1,int(np.ceil(d/8)));run('ffmpeg','-v','error','-y','-i',f,'-vf',f'fps=1,scale=180:-2,tile=8x{rows}','-frames:v','1',f'{out}/{n}-all.jpg')
    return n,d,cuts
with ThreadPoolExecutor(2) as p:L=list(p.map(look,vids))
from faster_whisper import WhisperModel
m=WhisperModel(os.environ.get('WHISPER','small'),compute_type='int8',cpu_threads=4)
for f,(n,d,cuts) in zip(vids,L):
    print(f'\n## {n}: {d:.1f} s, {len(cuts)} cuts: '+' '.join(f'{c:.1f}' for c in cuts))
    if not run('ffprobe','-v','error','-select_streams','a','-show_entries','stream=index','-of','csv=p=0',f).stdout.strip():print('no sound');continue
    a=np.frombuffer(run('ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','16000','-f','s16le','-').stdout,np.int16).astype(np.float32)/32768
    seg,i=m.transcribe(a);w=0
    for x in seg:w+=len(x.text.split());print(f'{x.start:5.1f}-{x.end:5.1f} {x.text.strip()}')
    print(f'language {i.language}, {w} words, {w/d:.1f} words per second')
print('\nSheets are in',out)
