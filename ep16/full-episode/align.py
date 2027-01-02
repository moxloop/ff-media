# Word timings (pocketsphinx), pauses added between sentences, subtitles. Writes cues.js, cues_all.json, n1-n9.f32, the .srt
import json,wave,re,subprocess,numpy as np
from pocketsphinx import Decoder
from narr import SEC
# extra silence (s) after the word; 'word#2' = its second use
GAP={1:{'pounds.':.45,'month.':.35,'years.':.35,'lot.':.5,'payments.':.25,'disappears.':.75,'gone.':.75,'fifteen.':.7,'thirteen.':.6,'interest.':.5,'hundred.':.5,'fifty.':.6,'pounds.#2':.25},
2:{'path.':.5,'payment.':.45,'door.':.6,'cent.':.6,'start.':.6,'off.':.45,'end!':.5,'year.':.7,'months.':.7},
3:{'more?':.45,'pound.':.5,'owed.':.5,'charged.':.4,'once.':.25,'end.':.6,'thirty-five.':.35,'thirty-five.#2':.7,'five.':.6,'work.':.4,'pennies.':.6},
4:{'winner?':.4,'there.':.5,'time.':.45,'payday.':.55,'month.':.4,'payment.':.6,'wins!':.5,'there.#2':.5,'more.':.6,'pattern.':.35,'saves.':.6,'on.':.3,'wait.':.35},
5:{'account.':.35,'cent.':.5,'thirteen.':.55,'mortgage.':.45,'lead.':.35,'pounds.':.3,'ninety.':.75,'much.':.65,'there?':.35,'hundred.':.35,'seventy.':.7,'rates.':.45,'year.':.35,'sixty-eight.':.6,'pounds.#2':.55},
6:{'catches.':.45,'limit.':.3,'year.':.45,'pounds.':.45,'room.':.6,'once?':.5,'line!':.4,'charged.':.45,'thirty.':.45,'pounds.#2':.65,'too.':.45,'saving.':.25},
7:{'path.':.45,'them.':.35,'pounds.':.6,'way.':.35,'cheaper.':.6,'payment.':.35,'pounds.#2':.5,'easier.':.4,'thousand.':.6,'saving.':.6},
8:{'limits.':.35,'example.':.35,'shorter.':.45,'cent.':.35,'order.':.65,'interest.':.45,'lender.':.5,'back.':.45},
9:{'comments.':.3,'otherwise?':1.0,'short.':.25,'saves.':.5,'once.':.45,'monthly.':.5,'gap.':.45,'result.':.7,'funds.':.3,'one?':.45,'up.':.3}}
PRE={1:.5,**{i:.6 for i in range(2,10)}};STING=2.6;ENDC=12;TAIL={1:.9,2:1.3,3:1.3,4:1.6,5:1.3,6:1.3,7:1.3,8:1.2,9:.7};SR=48000
FIX={"monthly's":'M AH N TH L IY Z','moneyhelper':'M AH N IY HH EH L P ER','easy-access':'IY Z IY AE K S EH S','index':'IH N D EH K S','overpayment':'OW V ER P EY M AH N T','overpayments':'OW V ER P EY M AH N T S','payday':'P EY D EY','twelves':'T W EH L V Z','eights':'EY T S','nines':'N AY N Z','sixes':'S IH K S IH Z','fives':'F AY V Z','threes':'TH R IY Z','twos':'T UW Z','fours':'F AO R Z','maths':'M AE TH S',"jobseeker's":'JH AA B S IY K ER Z','underfoot':'AH N D ER F UH T','salaried':'S AE L ER IY D','freelance':'F R IY L AE N S'}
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
FIG=[('two point six eight per cent','2.68%'),('four point five nine per cent','4.59%'),('six thousand, four hundred and thirteen','£6,413'),('about two thousand, two hundred','about £2,200'),('about nine hundred and ninety','about £990'),('about a thousand and seventy','about £1,070'),('two pounds sixty-eight','£2.68'),('two hundred pounds','£200'),('five pounds a year','£5 a year'),('ten per cent','10%'),('three per cent','3%'),('six per cent','6%'),('about twenty thousand pounds','about £20,000'),('so six thousand','So £6,000'),('twenty-five thousand','£25,000'),('five thousand goes','£5,000 goes'),('every thousand pounds','every £1,000'),('costs thirty','costs £30'),('a hundred and fifty pounds','£150'),('about thirty-five pounds','about £35'),('about four and a half thousand','about £4,500'),('at six','At 6%'),('six thousand pounds','£6,000'),('about fourteen thousand, one hundred pounds','about £14,100'),('eleven thousand, nine hundred','£11,900'),('nine thousand, eight hundred and fifty','£9,850'),('a hundred pounds a month','£100 a month'),('a hundred pounds','£100'),('two hundred thousand pounds','£200,000'),('five per cent','5%'),('three hundred stones','300 stones'),('two pounds thirty-five','£2.35'),('two hundred and thirty-five','235'),('a hundred and sixty-four pennies','164 pennies'),('one pound','£1'),('seventy-one pence','71p'),('about two thousand pounds','about £2,000')]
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
with open('E16_full_episode.srt','w') as f:
    for i,c in enumerate(C):
        s=' '.join(q[0] for q in c);e=c[-1][2]+.35
        if i+1<len(C):e=min(max(e,min(c[0][1]+1.0,C[i+1][0][1]-.04)),C[i+1][0][1]-.04)
        if len(s)>42:
            k=min((abs(m.start()-len(s)/2),m.start()) for m in re.finditer(' ',s))[1];s=s[:k]+'\n'+s[k+1:]
        f.write(f'{i+1}\n{ts(c[0][1])} --> {ts(e)}\n{s}\n\n')
for n in SEC:print(n,out[f's{n}'],' '.join(f"{a}@{b}" for a,b,c in out[n]))
print('end',out['end'],len(C),'cues')
