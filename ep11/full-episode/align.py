# Word timings (pocketsphinx), pauses added between sentences, subtitles. Writes cues.js, cues_all.json, n1-n9.f32, the .srt
import json,wave,re,subprocess,numpy as np
from pocketsphinx import Decoder
from narr import SEC
# extra silence (s) after the word; 'word#2' = its second use
GAP={1:{'pay.':.35,'savings.':1.7,'short.':1.1,'stopped.':.9,'be?':.5,'price.':.3},
2:{'plank.':.35,'bills.':.4,'mortgage.':.25,'food.':.25,'water.':.25,'travel.':.25,'debts.':.5,'pounds.':.8,'pounds.#2':.6,'hundred.':.9,'months.':.5,'months.#2':.5,'years.':1.0,'guide.':.4},
3:{'plank.':.7,'month.':.5,'underfoot.':.7,'missing.':.7,'card.':.6,'month.#2':1.0,'interest.':1.5,'short.':.5},
4:{'get?':.5,'october.':1.0,'months.':.6,'holding.':.8,'year.':.7,'year.#2':.9,'them.':.8,'forecast.':.4,'last.':.5},
5:{'up.':.5,'allowance.':.5,'week.':.5,'month.':.7,'quarter.':1.4,'qualify.':.7},
6:{'long.':.6,'planks.':.8,'unused.':.4,'pounds.':.8,'year.':1.0,'november.':.5,'ninety-four.':.8,'year.#2':1.2,'used.':.5,'ready.':.7,'side.':.6,'once.':1.0},
7:{'bridge.':.6,'one.':.7,'one.#2':.7,'in.':.7,'carry.':.7},
8:{'limits.':.5,'move.':.6,'it.':.6,'lot.':.6},
9:{'comments.':.4,'bills.':.4,'salaried.':.35,'freelance.':.4,'why?':1.4,'short.':.4,'bills.#2':.5,'borrowing.':.5,'spare.':.5,'guide.':.5,'it.':1.0,'thirty-five?':.4,'out.':.3}}
PRE={1:.5,2:.55,3:.6,4:.6,5:.6,6:.6,7:.6,8:.6,9:.6};STING=2.6;ENDC=12;TAIL={1:.7,2:.9,3:.9,4:.9,5:1.8,6:1.8,7:1.2,8:1.2,9:.7};SR=48000
FIX={"jobseeker's":'JH AA B S IY K ER Z','underfoot':'AH N D ER F UH T','salaried':'S AE L ER IY D','freelance':'F R IY L AE N S'}
t0=0;out={};off={};n9=lambda x:re.sub(r"[^a-z0-9.?,'-]",'',x.lower())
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
C=[]
for n in SEC:
    cur=[]
    for wd in out[n]:
        cur.append(wd);s=' '.join(q[0] for q in cur)
        if re.search(r'[.?:]$',wd[0]) or (len(s)>44 and wd[0].endswith(',')) or len(s)>66:C.append(cur);cur=[]
    if cur:C.append(cur)
with open('E11_full_episode.srt','w') as f:
    for i,c in enumerate(C):
        s=' '.join(q[0] for q in c);e=c[-1][2]+.35
        if i+1<len(C):e=min(max(e,min(c[0][1]+1.0,C[i+1][0][1]-.04)),C[i+1][0][1]-.04)
        if len(s)>42:
            k=min((abs(m.start()-len(s)/2),m.start()) for m in re.finditer(' ',s))[1];s=s[:k]+'\n'+s[k+1:]
        f.write(f'{i+1}\n{ts(c[0][1])} --> {ts(e)}\n{s}\n\n')
for n in SEC:print(n,out[f's{n}'],' '.join(f"{a}@{b}" for a,b,c in out[n]))
print('end',out['end'],len(C),'cues')
