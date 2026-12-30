# Word timings (pocketsphinx), pauses added between sentences, subtitles. Writes cues.js, cues_all.json, n1-n9.f32, the .srt
import json,wave,re,subprocess,numpy as np
from pocketsphinx import Decoder
from narr import SEC
# extra silence (s) after the word; 'word#2' = its second use
GAP={1:{'sixty-five.':.3,'needed.':.35,'eighty-five.':.4,'seventy-nine.':.3,'ninety-one.':.4,'apart.':.4,'income?':.2},
2:{'routes.':.35,'life.':.25,'annuity.':.3,'live.':.35,'on.':.5,'it.':.2,'drawdown.':.35,'on.#2':.3,'out.':.5,'two.':.35,'income.':.45,'whole.':.3},
3:{'time.':.3,'pounds.':.35,'out.':.4,'income.':.3,'fees.':.3,'back.':.45,'bad!':.5,'still.':.25,'cent.':.35,'start.':.6,'grow.':.35,'slowly.':.45,'quickly.':.5,'twenty-five.':.45,'close!':.25},
4:{'growth.':.3,'pot.':.3,'eighty-five.':.35,'eighty-two.':.35,'ninety-three.':.6,'thousand.':.25,'hundred.':.5,'thousand?':.2,'eighty-two.#2':.7,'closely.':.35,'worst.':.7},
5:{'last?':.35,'average.':.35,'eighty-eight.':.5,'averages.':.3,'them.':.5,'go.':.45},
6:{'risk.':.4,'time.':.45,'again.':.3,'start.':.4,'cent.':.5,'ten.':.5,'year.':.4,'out?':.4,'seventy-eight.':.4,'sooner!':.7,'eighty.':.4,'eighty-four.':.4,'sooner.':.6,'timing.':.4,'gap?':.4,'out.':.35,'forty-three.':.6,'back.':.5},
7:{'give.':.35,'year.':.4,'down.':.4,'lower.':.45,'pot.':.3},
8:{'trade.':.35,'live.':.5,'insurer.':.35,'flexibility.':.5,'too.':.5,'better.':.3,'worries.':.3},
9:{'limits.':.3,'forecast.':.35,'prices.':.45,'now.':.35,'picture.':.5,'undo.':.35},
10:{'comments.':.25,'taken?':.35,'why?':1.0,'short.':.25,'story.':.35,'pot.':.3,'it.':.3,'reach.':.6,'eighty-five.':.35,'seventy-eight.':.5,'much.':.25,'long.':.6,'buy?':.35,'out.':.2}}
PRE={1:.5,**{i:.6 for i in range(2,11)}};STING=2.6;ENDC=12;TAIL={1:.7,2:.9,3:1.3,4:1.2,5:1.0,6:1.3,7:1.2,8:1.1,9:1.1,10:.7};SR=48000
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
FIG=[('a quarter of a million pounds','£250,000'),('nearly twenty-two thousand pounds','nearly £22,000'),('two hundred and fifty coins','250 coins'),('a thousand pounds','£1,000'),('ten thousand pounds','£10,000'),('fifteen thousand pounds','£15,000'),('twelve and a half thousand','£12,500'),('a hundred and fifty-five thousand pounds','£155,000'),('two hundred and forty-three','£243,000'),('fifteen thousand','£15,000'),('twenty thousand','£20,000'),('twelve and a half','£12,500'),('two and a half per cent','2.5%'),('twenty per cent','20%'),('six per cent','6%'),('five per cent','5%'),('four per cent','4%'),('three per cent','3%')]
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
with open('E13_full_episode.srt','w') as f:
    for i,c in enumerate(C):
        s=' '.join(q[0] for q in c);e=c[-1][2]+.35
        if i+1<len(C):e=min(max(e,min(c[0][1]+1.0,C[i+1][0][1]-.04)),C[i+1][0][1]-.04)
        if len(s)>42:
            k=min((abs(m.start()-len(s)/2),m.start()) for m in re.finditer(' ',s))[1];s=s[:k]+'\n'+s[k+1:]
        f.write(f'{i+1}\n{ts(c[0][1])} --> {ts(e)}\n{s}\n\n')
for n in SEC:print(n,out[f's{n}'],' '.join(f"{a}@{b}" for a,b,c in out[n]))
print('end',out['end'],len(C),'cues')
