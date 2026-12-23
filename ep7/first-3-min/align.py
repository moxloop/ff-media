# Narration as voiced, word timings, and pauses added between sentences so the picture has time to finish.
import json,wave,re,subprocess,numpy as np
from pocketsphinx import Decoder
SEC={
1:"This heap is a credit card debt. Three thousand pounds, with one coin for every pound. The first minimum payment is eighty-six pounds forty-nine. That's a good shovelful. Now pay every minimum, on time, and nothing more. Five years. Ten. Twenty. It takes twenty-eight years and five months to clear. That's the slow end, and many cards ask for more. But why would it take so long at all? The answer is in the shovel.",
2:"Here's how our example card works. The rate is twenty-five point oh nine per cent a year, the average quoted for a credit card. Nothing new is spent on it. And each month, it asks for two things. That month's interest. Plus one per cent of what's left. But never less than five pounds. On newer cards, that's about the lowest the rules allow.",
3:"So take that first payment, eighty-six pounds forty-nine, and count it out. Fifty-six pounds forty-nine is interest. That's the price of owing the money for one month, and it doesn't shrink the debt at all. Which leaves thirty pounds. That's the only part that makes the heap smaller. One payment in, three thousand pounds has become two thousand, nine hundred and seventy.",
4:"Keep going for a year. Twelve payments, nine hundred and eighty-three pounds in all. Six hundred and forty-two pounds of that is interest. And the heap is just three hundred and forty-one pounds smaller.",
5:"Now, watch the shovel. The minimum is worked out from what's left. So as the heap shrinks, the payment shrinks with it. After five years, it's down to forty-seven pounds eighty. The shovel has become a scoop. And a smaller scoop means a slower job. It takes five years and nine months just to clear the first half. After ten years, the payment is twenty-six pounds fifteen. Now it's a serving spoon. And by year twenty-five, it's five pounds, the least this card will take. That's a teaspoon. Nobody missed a payment. The card got exactly what it asked for, every single month. It just kept asking for less."}
# extra silence after the sentence ending with this word (n-th use)
GAP={1:{'shovelful.':.7,'more.':.35,'years.':.5,'Ten.':.55,'Twenty.':.6,'clear.':.8,'all?':.5},2:{'works.':.3,'it.':.4,'things.':.4,'interest.':.5,'left.':.6,'pounds.':.6},
3:{'out.':.6,'interest.':1.0,'all.':.6,'pounds.':1.0,'smaller.':.5},4:{'year.':.8,'all.':.8,'interest.':.9},
5:{'shovel.':.6,'left.':.5,'it.':1.6,'eighty.':.6,'scoop.':.5,'job.':.6,'half.':1.4,'fifteen.':.4,'spoon.':1.4,'take.':.5,'teaspoon.':.8,'payment.':.4,'month.':.5}}
PRE={1:.5,2:.5,3:.6,4:.6,5:.6};STING=2.6;TAIL={1:.5,2:.6,3:.9,4:1.4,5:2.6};SR=48000
t0=0;out={};off={}
for n,T in SEC.items():
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'v{n}.mp3','-ac','1','-ar','16000',f'v{n}.wav'],check=True)
    wf=wave.open(f'v{n}.wav');N=wf.getnframes();pcm=wf.readframes(N);dur=N/16000;a16=abs(np.frombuffer(pcm,np.int16).astype(float))
    w=T.split();toks=[];own=[]
    for i,x in enumerate(w):
        for p in re.sub(r"[^a-z' -]","",x.lower()).split('-'):toks.append(p);own.append(i)
    d=Decoder(samprate=16000,lm=None)
    for q in sorted(set(toks)):
        if d.lookup_word(q) is None:
            print('missing',q)
            if q=='shovelful':d.add_word(q,'SH AH V AH L F UH L',True)
    d.set_align_text(' '.join(toks));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
    seg=[(s.word,s.start_frame/100,s.end_frame/100+.01) for s in d.seg() if not s.word.startswith(('<','['))]
    assert len(seg)==len(toks)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'v{n}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    off[n]=round(t0+PRE[n],3);L=[];add=0;parts=[];cut=0;used=set()
    for i,wd in enumerate(w):
        ss=[seg[j] for j in range(len(toks)) if own[j]==i];L.append([wd,round(ss[0][1]+off[n]+add,2),round(ss[-1][2]+off[n]+add,2)])
        if wd in GAP[n] and wd not in used and i<len(w)-1:
            used.add(wd);e=ss[-1][2];s=seg[[j for j in range(len(toks)) if own[j]==i+1][0]][1]
            # quietest 60 ms between the two words
            lo,hi=int((e-.12)*16000),int((s+.06)*16000);q=np.convolve(a16[lo:hi],np.ones(960)/960,'valid');c=(lo+int(q.argmin())+480)/16000
            print(n,wd,'cut',round(c,2),'level',int(q.min()),'gap was',round(s-e,2))
            k=int(c*SR);p=x[cut:k].copy();f=min(240,len(p));p[-f:]*=np.linspace(1,0,f);parts+=[p,np.zeros(int(GAP[n][wd]*SR),np.float32)];cut=k;add+=GAP[n][wd]
    assert used==set(GAP[n]),set(GAP[n])-used
    parts.append(x[cut:]);y=np.concatenate(parts).astype(np.float32);y.tofile(f'n{n}.f32')
    out[n]=L;end=L[-1][2]+TAIL[n];out[f's{n}']=[round(t0,3),round(end,3)];print(n,'starts',round(t0,2),'ends',round(end,2));t0=end
    if n==1:out['sting']=[round(t0,3),round(t0+STING,3)];t0+=STING
out['off']=off;open('cues.js','w').write('const W='+json.dumps(out)+';')
# subtitles: up to 42 characters a line, two lines, broken at sentence ends
def ts(t):return f'{int(t//3600):02}:{int(t//60)%60:02}:{int(t)%60:02},{int(round(t%1*1000))%1000:03}'
C=[]
for n in SEC:
    cur=[]
    for wd in out[n]:
        cur.append(wd);s=' '.join(q[0] for q in cur)
        if re.search(r'[.?]$',wd[0]) or (len(s)>52 and wd[0].endswith(',')) or len(s)>66:C.append(cur);cur=[]
    if cur:C.append(cur)
with open('E07_first_3_minutes.srt','w') as f:
    for i,c in enumerate(C):
        s=' '.join(q[0] for q in c);e=c[-1][2]+.3
        if i+1<len(C):e=min(e,C[i+1][0][1]-.04)
        if len(s)>42:
            k=min((abs(m.start()-len(s)/2),m.start()) for m in re.finditer(' ',s))[1];s=s[:k]+'\n'+s[k+1:]
        f.write(f'{i+1}\n{ts(c[0][1])} --> {ts(e)}\n{s}\n\n')
for n in SEC:print(n,' '.join(f"{a}@{b}" for a,b,c in out[n]))
