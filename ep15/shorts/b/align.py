"""Word timings, and pauses set to the picture: voice_edit.wav -> voice.wav, cues.js. Pauses over 0.32 s are shortened; GAP sets named ones."""
import json,wave,re,subprocess,sys,numpy as np
from pocketsphinx import Decoder
T="""When money grows six per cent a year, a one per cent charge adds over two years to every doubling. Watch. Ten thousand pounds in each jar. Both grow six per cent a year. But this jar has a tap. One per cent drips out, every year. Year twelve. The first jar has doubled. The jar with the charge? Still filling. It takes about fourteen point four years. And the gap keeps growing. After thirty years, the first jar holds about fifty-seven thousand pounds. With the charge, about forty-three thousand pounds. One small drip. About fourteen thousand pounds less. The full episode has the quick sum behind it."""
PRE=.35;TEMPO=1.05;MAXP=.27;SR=48000
GAP={'doubling.':.45,'Watch.':.6,'tap.':.4,'doubled.':.4,'filling.':.35,'growing.':.35,'less.':.5}   # silence left after the word (s)
def load(r):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice_edit.wav','-af',f'atempo={TEMPO}','-ac','1','-ar',str(r),'-f','s16le','-'],capture_output=True,check=True).stdout,np.int16)
a16=load(16000);x=load(SR).astype(float)/32768
w=T.split();toks=[];own=[]
for i,q in enumerate(w):
    for p in re.sub(r"[^a-z' -]","",q.lower()).split('-'):toks.append(p);own.append(i)
d=Decoder(samprate=16000,lm=None)
for q in set(toks):assert d.lookup_word(q),q
d.set_align_text(' '.join(toks));d.start_utt();d.process_raw(np.r_[a16,np.zeros(9600,np.int16)].tobytes(),full_utt=True);d.end_utt()
seg=[(s.word,s.start_frame/100,s.end_frame/100+.01) for s in d.seg() if not s.word.startswith(('<','['))];assert len(seg)==len(toks),[s.word for s in d.seg()]
S=[[seg[j] for j in range(len(toks)) if own[j]==i] for i in range(len(w))];W=[(s[0][1],s[-1][2]) for s in S]
k=w.index('year,')+1;assert w[k:k+2]==['a','one'];h=W[k+1][0]   # the aligner puts this 'a' before the pause; it is spoken just before 'one'
W[k]=(h-.08,h)
# real edges of the silence between two words, from the sound itself
env=np.convolve(abs(a16.astype(float)),np.ones(320)/320,'same');TH=max(60,env.max()*.012)
parts=[];cut=0;shift=0;out=[]
for i,q in enumerate(w):
    out.append([q,round(W[i][0]+PRE+shift,2),round(W[i][1]+PRE+shift,2)])
    if i==len(w)-1:break
    lo,hi=W[i][1]-.12,W[i+1][0]+.08;z=env[int(lo*16000):int(hi*16000)]<TH
    best=(0,0);k=0
    while k<len(z):
        if z[k]:
            m=k
            while m<len(z) and z[m]:m+=1
            if m-k>best[1]-best[0]:best=(k,m)
            k=m
        else:k+=1
    s0,s1=lo+best[0]/16000,lo+best[1]/16000;gap=s1-s0;want=GAP.get(q)
    if want is None:want=min(gap,MAXP)
    elif gap<.05:sys.exit('no silence after '+q)
    if abs(want-gap)<.02:continue
    mid=int((s0+min(gap,want)/2)*SR);p=x[cut:mid].copy();e=x[int((s1-min(gap,want)/2)*SR):]
    f=96;p[-f:]*=np.linspace(1,0,f);parts+=[p,np.zeros(int(max(0,want-gap)*SR))];cut=int((s1-min(gap,want)/2)*SR);shift+=want-gap
parts.append(x[cut:int((W[-1][1]+.25)*SR)]);y=np.concatenate(parts)
o=wave.open('voice.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes());o.close()
open('cues.js','w').write('const PRE=%s,W=%s;'%(PRE,json.dumps(out)))
print(' '.join(f'{a}@{b}' for a,b,c in out));print('voice ends',out[-1][2],'film',out[-1][2]+3.9)
