# Word timings (pocketsphinx), pauses added between sentences, subtitles. Writes cues.js, cues_all.json, n1-n9.f32, the .srt
import json,wave,re,subprocess,numpy as np
from pocketsphinx import Decoder
from narr import SEC
# extra silence (s) after the word; 'word#2' = its second use
GAP={1:{'pounds.':.2,'it.':.25,'it.#2':.25,'it.#3':.45,'money?':.35,'pounds.#2':.45,'years?':.25,'renter.':.4,'front!':.5,'years.':.5,'year.':.25},
2:{'drain.':.3,'back.':.35,'gone.':.55,'door.':.25,'too!':.5,'year.':.45,'thousand.':.45,'five.':.45,'back.#2':.55,'away.':.3},
3:{'test.':.35,'each.':.6,'buyer.':.3,'buying.':.5,'cent.':.6,'bills.':.3,'pounds.':.4,'fifty-eight.':.45,'hundred.':.6,'month.':.45,'it.':.25},
4:{'clock.':.3,'year.':.45,'more?':.45,'mortgage.':.35,'savings.':.6,'one.':.3,'pounds.':.35,'thirty-six.':.45,'bite.':.45,'two.':.3,'forty-one.':.4,'in.':.45,'three.':.35,'forty-six.':.4,'ahead!':.5,'year.#2':.6},
5:{'up?':.3,'reasons.':.5,'loan.':.35,'pounds.':.35,'in.':.6,'leverage.':.4,'house.':.4},
6:{'catch.':.35,'ways.':.6,'prices.':.3,'same.':.45,'two.':.6,'three.':.6,'five.':.65,'still?':.35,'ten.':.6,'year?':.35,'seventeen.':.8,'rent.':.3,'changed.':.45},
7:{'far.':.35,'cent.':.4,'two.':.45,'five.':.5,'four.':.5,'again.':.7,'buy?':.25,'years?':.55,'ahead.':.5},
8:{'limits.':.3,'vary.':.25,'uk.':.5,'through.':.25,'change.':.45,'savings.':.45,'month.':.35,"don't.":.6,'either.':.3,'move.':.35,'put.':.5},
9:{'comments.':.25,'unfair?':.35,'why?':1.0,'short.':.25,'away.':.45,'money.':.45,'all.':.55,'years.':.65,'double?':.35,'seventy-two.':.4,'out.':.25}}
PRE={1:.5,**{i:.6 for i in range(2,10)}};STING=2.6;ENDC=12;TAIL={1:.8,2:1.1,3:1.3,4:1.4,5:1.2,6:1.2,7:1.2,8:1.2,9:.7};SR=48000
FIX={"jobseeker's":'JH AA B S IY K ER Z','underfoot':'AH N D ER F UH T','salaried':'S AE L ER IY D','freelance':'F R IY L AE N S'}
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
FIG=[('a quarter of a million pounds','£250,000'),('nearly seven thousand pounds','nearly £7,000'),('fifteen thousand, six hundred pounds','£15,600'),('thirteen thousand, four hundred pounds','£13,400'),('two and a half thousand','£2,500'),('another five','another £5,000'),('nearly twenty-one thousand pounds','nearly £21,000'),('thirty thousand pounds','£30,000'),('twenty-five thousand pound','£25,000'),('twenty-five thousand','£25,000'),('five thousand pounds','£5,000'),('five thousand','£5,000'),('thirty thousand','£30,000'),('four per cent','4%'),('one thousand, four hundred and fifty pounds','£1,450'),('about two hundred','about £200'),('one thousand, six hundred and fifty-eight','£1,658'),('thirteen hundred','£1,300'),('three hundred and fifty-eight pounds','£358'),('two hundred and fifty thousand','£250,000'),('two per cent','2%'),('twenty-nine thousand pounds','£29,000'),('nearly thirty-six','nearly £36,000'),('thirty-eight','£38,000'),('forty-one','£41,000'),('forty-eight thousand','£48,000'),('forty-six','£46,000'),('a hundred and twenty-seven thousand pounds','£127,000'),('seventy-four','£74,000'),('four thousand pounds','£4,000'),('three per cent','3%'),('one point one per cent','1.1%'),('five per cent','5%'),('twelve hundred pounds','£1,200'),('eight thousand pounds','£8,000'),('fifty thousand pounds','£50,000'),('six per cent','6%'),('the rule of seventy-two','the rule of 72')]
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
with open('E14_full_episode.srt','w') as f:
    for i,c in enumerate(C):
        s=' '.join(q[0] for q in c);e=c[-1][2]+.35
        if i+1<len(C):e=min(max(e,min(c[0][1]+1.0,C[i+1][0][1]-.04)),C[i+1][0][1]-.04)
        if len(s)>42:
            k=min((abs(m.start()-len(s)/2),m.start()) for m in re.finditer(' ',s))[1];s=s[:k]+'\n'+s[k+1:]
        f.write(f'{i+1}\n{ts(c[0][1])} --> {ts(e)}\n{s}\n\n')
for n in SEC:print(n,out[f's{n}'],' '.join(f"{a}@{b}" for a,b,c in out[n]))
print('end',out['end'],len(C),'cues')
