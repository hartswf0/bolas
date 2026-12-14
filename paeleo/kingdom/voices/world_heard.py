"""Words to world, measured: each found sentence heard on its own span of the finished film -> found-story/part-2-world-heard.json"""
import json, subprocess, re, numpy as np
from faster_whisper import WhisperModel
import os; V=os.path.dirname(os.path.abspath(__file__))+'/'
d=json.load(open(V+'found-story/part-2-world.json')); film=V+'found-story/part-2-world.mp4'
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
norm=lambda s:re.sub(r"[^a-z' ]",' ',s.lower()).split()
out=[]; tot=hit=0; last=0
for r in d['record']:
    if r['voice']!='archive': continue
    t0=r['f0']/24-.15; t1=r['f1']/24+.35
    a=subprocess.run(['ffmpeg','-v','error','-ss',f'{t0:.3f}','-t',f'{t1-t0:.3f}','-i',film,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(a,np.float32)
    segs,_=m.transcribe(x,language='en',beam_size=5,vad_filter=False)
    heard=' '.join(s.text.strip() for s in segs)
    w=norm(r['said']); h=norm(heard); hs=set(h)
    k=sum(1 for t in w if t in hs); tot+=len(w); hit+=k; lw=w[-1] in hs; last+=lw
    out.append(dict(id=r['id'],said=r['said'],heard=heard,recall=round(k/len(w),3),last_word=lw,f0=r['f0'],f1=r['f1']))
    print(r['id'],round(k/len(w),2),lw,'|',r['said'],'|',heard,flush=True)
res=dict(recall=round(hit/tot,3),last_word_heard=f'{last}/{len(out)}',sentences=out,how='faster-whisper small.en, beam 5, on each sentence\'s own span in the finished film (f0/24-0.15 s to f1/24+0.35 s)')
json.dump(res,open(V+'found-story/part-2-world-heard.json','w'),indent=1)
print('recall',res['recall'],'last word',res['last_word_heard'])
