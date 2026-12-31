"""Word timings, and pauses set to the picture: voice_edit.wav -> voice.wav, cues.js. Pauses over 0.32 s are shortened; GAP sets named ones."""
import json,wave,re,subprocess,sys,numpy as np
from pocketsphinx import Decoder
T="""Same thirty thousand pounds. One year later, the renter is about six thousand seven hundred pounds ahead. Why? Watch the gates. To get in, the buyer pays five thousand pounds, for things like legal fees and a survey. The renter drives straight through. Now, one year in the same home. The buyer gains nine thousand. The renter gains five thousand six hundred. Then they both leave. To get out, the buyer pays five thousand one hundred more, to sell. That's ten thousand one hundred pounds, just to go in and out. So buying needs time to catch up. The full episode finds the year it does."""
PRE=.35;TEMPO=1.05;MAXP=.32;SR=48000
GAP={'ahead.':.5,'Why?':.35,'survey.':.45,'through.':.55,'home.':.45,'hundred.':.45,'leave.':.5,'sell.':.5,'out.':.5,'up.':.45}   # silence left after the word (s)
def load(r):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice_edit.wav','-af',f'atempo={TEMPO}','-ac','1','-ar',str(r),'-f','s16le','-'],capture_output=True,check=True).stdout,np.int16)
a16=load(16000);x=load(SR).astype(float)/32768
w=T.split();toks=[];own=[]
for i,q in enumerate(w):
    for p in re.sub(r"[^a-z' -]","",q.lower()).split('-'):toks.append(p);own.append(i)
d=Decoder(samprate=16000,lm=None)
for q in set(toks):assert d.lookup_word(q),q
d.set_align_text(' '.join(toks));d.start_utt();d.process_raw(a16.tobytes(),full_utt=True);d.end_utt()
seg=[(s.word,s.start_frame/100,s.end_frame/100+.01) for s in d.seg() if not s.word.startswith(('<','['))];assert len(seg)==len(toks)
S=[[seg[j] for j in range(len(toks)) if own[j]==i] for i in range(len(w))];W=[(s[0][1],s[-1][2]) for s in S]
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
