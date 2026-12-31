# Word timings (pocketsphinx), pauses added between sentences, subtitles. Writes cues.js, cues_all.json, n1-n9.f32, the .srt
import json,wave,re,subprocess,numpy as np
from pocketsphinx import Decoder
from narr import SEC
# extra silence (s) after the word; 'word#2' = its second use
GAP={1:{'double.':.3,'pounds.':.35,'savings.':.45,'first?':.45,'shopping!':.35,'years.':.55,'pounds.#2':.3,'years.#2':.5,'seventy-two.':.35},
2:{'seventy-two.':.35,'blocks.':.45,'rate.':.25,'cent.':.4,'year.':.45,'out.':.35,'twelve.':.55,'cent.#2':.4,'thousand.':.55,'again.':.35,'thousand.#2':.5,'eighty.':.6,'sum.':.3},
3:{'it?':.35,'answer.':.4,'years.':.4,'half.':.45,'nine.':.45,'eight.':.45,'one.':.4,'calculator.':.6,'seventy-two?':.4,'sixty-nine.':.4,'neatly.':.35,'twelves.':.6,'years.#2':.3},
4:{'work.':.3,'charge.':.4,'one.':.4,'five.':.5,'tiny.':.35,'years.':.5,'doubling.':.6,'grows.':.4,'cent.':.4,'five.#2':.55,'paying.':.25},
5:{'prices.':.3,'november.':.45,'twenty.':.7,'pounds?':.3,'baskets.':.55,'five.':.55,'pounds.':.25,'much.':.6,'savings?':.3,'cent.':.4,'twenty-seven.':.45},
6:{'debt.':.3,'cent.':.45,'short.':.45,'years.':.65,'back.':.45,'hundred.':.45,'thousand.':.55,'what-if.':.3},
7:{'too.':.35,'ten.':.4,'year.':.6,'it.':.45,'year.#2':.5,'hundred.':.4,'double!':.5},
8:{'limits.':.35,'move.':.35,'double.':.5,'too.':.25,'cent.':.3,'years.':.45,'tax.':.45,'fall.':.45,'alone.':.3},
9:{'comments.':.3,'rate?':1.0,'short.':.25,'double.':.45,'years.':.35,'twenty.':.35,'four.':.5,'picture.':.25,'easy.':.6,'mortgage.':.3,'month?':.45,'out.':.25}}
PRE={1:.5,**{i:.6 for i in range(2,10)}};STING=2.6;ENDC=12;TAIL={1:.9,2:1.2,3:1.3,4:1.2,5:1.2,6:1.2,7:1.2,8:1.3,9:.7};SR=48000
FIX={'twelves':'T W EH L V Z','eights':'EY T S','nines':'N AY N Z','sixes':'S IH K S IH Z','fives':'F AY V Z','threes':'TH R IY Z','twos':'T UW Z','fours':'F AO R Z','maths':'M AE TH S',"jobseeker's":'JH AA B S IY K ER Z','underfoot':'AH N D ER F UH T','salaried':'S AE L ER IY D','freelance':'F R IY L AE N S'}
t0=0;out={};off={};n9=lambda x:re.sub(r"[^a-z0-9.?!,'-]",'',x.lower())
for n,T in SEC.items():
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'v{n}.mp3','-ac','1','-ar','16000',f'v{n}.wav'],check=True)
    wf=wave.open(f'v{n}.wav');N=wf.getnframes();pcm=wf.readframes(N);dur=N/16000;a16=abs(np.frombuffer(pcm,np.int16).astype(float))
    w=T.split();toks=[];own=[]
    for i,x in enumerate(w):
        for p in re.sub(r"[^a-z' -]","",x.lower()).split('-'):toks.append(p);own.append(i)
    d=Decoder(samprate=16000,lm=None)
    for q in sorted(set(toks)):
        if d.lookup_word(q) is None:
            print('missing',q);d.add_word(q,FIX[q],True)
    d.set_align_text(' '.join(toks));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
    seg=[(s.word,s.start_frame/100,s.end_frame/100+.01) for s in d.seg() if not s.word.startswith(('<','['))];assert len(seg)==len(toks)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'v{n}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    off[n]=round(t0+PRE[n],3);L=[];add=0;parts=[];cut=0;used=set();cnt={}
    for i,wd in enumerate(w):
        ss=[seg[j] for j in range(len(toks)) if own[j]==i];L.append([wd,round(ss[0][1]+off[n]+add,2),round(ss[-1][2]+off[n]+add,2)])
        k0=n9(wd);cnt[k0]=cnt.get(k0,0)+1;key=k0+('' if cnt[k0]==1 else f'#{cnt[k0]}')
        if key in GAP[n] and i<len(w)-1:
            used.add(key);e=ss[-1][2];s=seg[[j for j in range(len(toks)) if own[j]==i+1][0]][1]
            lo,hi=int((e-.12)*16000),int((s+.06)*16000);q=np.convolve(a16[lo:hi],np.ones(960)/960,'valid');c=(lo+int(q.argmin())+480)/16000
            if q.min()>60 or s-e<.12:print('CHECK',n,wd,'cut',round(c,2),'level',int(q.min()),'gap was',round(s-e,2))
            k=int(c*SR);p=x[cut:k].copy();f=min(240,len(p));p[-f:]*=np.linspace(1,0,f);parts+=[p,np.zeros(int(GAP[n][key]*SR),np.float32)];cut=k;add+=GAP[n][key]
    assert used==set(GAP[n]),(n,set(GAP[n])-used)
    parts.append(x[cut:]);y=np.concatenate(parts).astype(np.float32);y.tofile(f'n{n}.f32')
    out[n]=L;end=L[-1][2]+TAIL[n];out[f's{n}']=[round(t0,3),round(end,3)];t0=end
    if n==1:out['sting']=[round(t0,3),round(t0+STING,3)];t0+=STING
t0=np.ceil(t0*30)/30;out['end']=[round(t0,4),round(t0+ENDC,4)];out['off']=off;open('cues.js','w').write('const W='+json.dumps(out)+';');json.dump(out,open('cues_all.json','w'))
def ts(t):return f'{int(t//3600):02}:{int(t//60)%60:02}:{int(t)%60:02},{int(round(t%1*1000))%1000:03}'
FIG=[('a hundred and seventy pounds','£170'),('a hundred pounds','£100'),('about twenty-one and a half per cent','about 21.5%'),('twenty-one and a half','21.5%'),('three point six per cent','3.6%'),('three point six','3.6%'),('two point six eight per cent','2.68%'),('four point five nine per cent','4.59%'),('seven point two per cent','7.2%'),('seventy-two per cent','72%'),('seventy-two blocks','72 blocks'),('seventy-two divided by ten','72 divided by 10'),('six per cent','6%'),('three per cent','3%'),('two per cent','2%'),('one per cent','1%'),('ten thousand pounds','£10,000'),('about twenty thousand','about £20,000'),('about forty thousand','about £40,000'),('about eighty','about £80,000'),('about fifty-seven thousand pounds','About £57,000'),('about forty-three thousand','About £43,000'),('a thousand pounds','£1,000'),('nearly eighteen hundred','nearly £1,800'),('well past two thousand','well past £2,000'),('seventeen thousand, two hundred','£17,200'),('fourteen point four','14.4'),('eleven point nine','11.9'),('six point one','6.1'),('seventy-two','72'),('sixty-nine','69'),('fourteen ninety-four','1494')]
def figures(L):
    o=[];i=0
    while i<len(L):
        for p,q in FIG:
            m=len(p.split());s=' '.join(x[0] for x in L[i:i+m]).lower()
            if s.rstrip('.,?!:')==p:o.append([q+s[len(p):],L[i][1],L[i+m-1][2]]);i+=m;break
        else:o.append(L[i]);i+=1
    return o
def fits(t):return len(t)<=42 or any(m.start()<=42 and len(t)-m.start()-1<=42 for m in re.finditer(' ',t))
C=[]
for n in SEC:
    L=figures(out[n]);S=[];cur=[]
    for w_ in L:
        cur.append(w_)
        if re.search(r'[.?!:]$',w_[0]):S.append(cur);cur=[]
    i=0
    while i<len(S): # very short sentences share a caption with the next one
        if i+1<len(S) and len(' '.join(q[0] for q in S[i]))<22 and fits(' '.join(q[0] for q in S[i]+S[i+1])) and S[i+1][0][1]-S[i][-1][2]<1:S[i:i+2]=[S[i]+S[i+1]];continue
        i+=1
    for x in S:
        while x:
            t=' '.join(q[0] for q in x)
            if fits(t) and len(t)<=76:C.append(x);break
            # split at the comma nearest the middle, else at the space nearest the middle
            best=min(range(1,len(x)),key=lambda k:(abs(len(' '.join(q[0] for q in x[:k]))-len(t)/2)+(0 if x[k-1][0].endswith(',') else 18)+(99 if not fits(' '.join(q[0] for q in x[:k])) else 0)))
            C.append(x[:best]);x=x[best:]
with open('E15_full_episode.srt','w') as f:
    for i,c in enumerate(C):
        s=' '.join(q[0] for q in c);e=c[-1][2]+.35
        if i+1<len(C):e=min(max(e,min(c[0][1]+1.0,C[i+1][0][1]-.04)),C[i+1][0][1]-.04)
        if len(s)>42:
            k=min((abs(m.start()-len(s)/2),m.start()) for m in re.finditer(' ',s))[1];s=s[:k]+'\n'+s[k+1:]
        f.write(f'{i+1}\n{ts(c[0][1])} --> {ts(e)}\n{s}\n\n')
for n in SEC:print(n,out[f's{n}'],' '.join(f"{a}@{b}" for a,b,c in out[n]))
print('end',out['end'],len(C),'cues')
