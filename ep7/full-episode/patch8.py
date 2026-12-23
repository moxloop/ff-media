# Run after align2.py. Puts v8b.mp3 in place of the two old sentences of section 8, inside the same gap, so nothing after it moves.
import json,re,subprocess,wave,numpy as np
from pocketsphinx import Decoder
from narr2 import SEC,OLD8,NEW8
START=302.95;SR=48000;W=json.load(open('cues_all.json'));L=W['8'];o=W['off']['8'];n=len(OLD8.split())
i=next(k for k in range(len(L)) if ' '.join(q[0] for q in L[k:k+n])==OLD8);nxt=L[i+n][1];prev=L[i-1][2]
subprocess.run(['ffmpeg','-v','error','-y','-i','v8b.mp3','-ac','1','-ar','16000','v8b.wav'],check=True);w=wave.open('v8b.wav');pcm=w.readframes(w.getnframes())
toks=[re.sub(r"[^a-z']","",x.lower()) for x in NEW8.split()];d=Decoder(samprate=16000,lm=None);d.set_align_text(' '.join(toks));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
sg=[(s.start_frame/100,s.end_frame/100+.01) for s in d.seg() if not s.word.startswith(('<','['))];assert len(sg)==len(toks)
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','v8b.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
at=START-sg[0][0];new=[[a,round(at+s,2),round(at+e,2)] for a,(s,e) in zip(NEW8.split(),sg)]
y=np.fromfile('n8.f32',np.float32).copy();a,b=int((prev+.12-o)*SR),int((nxt-.12-o)*SR);old=y[a:b].copy();y[a:b]=0;y[a:a+480]=old[:480]*np.linspace(1,0,480);y[b-480:b]=old[-480:]*np.linspace(0,1,480)
k=int((at-o)*SR);x=x[max(0,a-k):];k=max(k,a);x=x[:b-k];x[-480:]*=np.linspace(1,0,480);y[k:k+len(x)]+=x
rms=lambda z:float(np.sqrt((z[abs(z)>.004]**2).mean()));print('voice level new',round(rms(x),4),'rest of section',round(rms(np.fromfile('n8.f32',np.float32)),4))
y.tofile('n8.f32');W['8']=L[:i]+new+L[i+n:];print('gap before',round(new[0][1]-prev,2),'gap after',round(nxt-new[-1][2],2));print(new)
json.dump(W,open('cues_all.json','w'))
out={k:W[k] for k in('6','s6','7','s7','8','s8','9','s9','end')};open('cues2.js','w').write('Object.assign(W,'+json.dumps(out)+',{off:Object.assign(W.off,'+json.dumps({k:W['off'][k] for k in '6789'})+')});')
def ts(t):return f'{int(t//3600):02}:{int(t//60)%60:02}:{int(t)%60:02},{int(round(t%1*1000))%1000:03}'
C=[]
for n in '6789':
    assert ' '.join(q[0] for q in W[n])==SEC[int(n)];cur=[]
    for wd in W[n]:
        cur.append(wd);s=' '.join(q[0] for q in cur)
        if re.search(r'[.?]$',wd[0]) or (len(s)>46 and wd[0].endswith((',',':'))) or len(s)>66:C.append(cur);cur=[]
    if cur:C.append(cur)
o=open('E07_first_3_minutes.srt').read().rstrip()+'\n\n';k0=o.count('-->')
for i,c in enumerate(C):
    s=' '.join(q[0] for q in c);e=c[-1][2]+.3
    if i+1<len(C):e=min(e,C[i+1][0][1]-.04)
    if len(s)>42:
        k=min((abs(m.start()-len(s)/2),m.start()) for m in re.finditer(' ',s))[1];s=s[:k]+'\n'+s[k+1:]
    o+=f'{k0+i+1}\n{ts(c[0][1])} --> {ts(e)}\n{s}\n\n'
open('E07_full_episode.srt','w').write(o)
