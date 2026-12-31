"""Word timings, and pauses set to the picture: voice_edit.wav -> voice.wav, cues.js. Pauses over 0.32 s are shortened; GAP sets named ones."""
import json,wave,re,subprocess,sys,numpy as np
from pocketsphinx import Decoder
T="""If today's rates held, prices would double in about twenty years. Easy-access savings would take about twenty-seven. Watch. This shopping costs a hundred pounds. This jar holds a hundred pounds. The shopping goes up three point six per cent a year. The jar grows two point six eight per cent. Year twenty. The shopping has doubled. The jar? A hundred and seventy pounds. Year twenty-seven. The jar doubles at last. But now the shopping costs two hundred and sixty pounds. So the savings doubled, and buy less than at the start. The full episode has the quick sum behind it."""
PRE=.35;TEMPO=1.05;MAXP=.32;SR=48000
GAP={'twenty-seven.':.5,'Watch.':.6,'doubled.':.45,'jar?':.3,'last.':.45,'start.':.5}   # silence left after the word (s)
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
k=w.index('jar?');assert w[k+1]=='A'   # the aligner puts this 'A' before the pause; it is spoken just before 'hundred'
h=W[k+2][0];W[k]=(W[k][0],W[k+1][0]);W[k+1]=(h-.08,h)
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
    s0,s1=lo+best[0]/16000,lo+best[1]/16000;gap=s1-s0;want=.55 if w[i-1:i+1]==['sixty','pounds.'] else GAP.get(q)
    if want is None:want=min(gap,MAXP)
    elif gap<.05:sys.exit('no silence after '+q)
    if abs(want-gap)<.02:continue
    mid=int((s0+min(gap,want)/2)*SR);p=x[cut:mid].copy();e=x[int((s1-min(gap,want)/2)*SR):]
    f=96;p[-f:]*=np.linspace(1,0,f);parts+=[p,np.zeros(int(max(0,want-gap)*SR))];cut=int((s1-min(gap,want)/2)*SR);shift+=want-gap
parts.append(x[cut:int((W[-1][1]+.25)*SR)]);y=np.concatenate(parts)
o=wave.open('voice.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes());o.close()
open('cues.js','w').write('const PRE=%s,W=%s;'%(PRE,json.dumps(out)))
print(' '.join(f'{a}@{b}' for a,b,c in out));print('voice ends',out[-1][2],'film',out[-1][2]+3.9)
