# Sections 6 to 9: added pauses, word timings (cues2.js) and the full subtitle file. The approved opening keeps cues.js and its own subtitles as they are.
import json,wave,re,subprocess,numpy as np
from pocketsphinx import Decoder
from narr2 import SEC_RECORDED as SEC
GAP={6:{'up.':.3,'scale.':.5,'interest.':.4,'debt.':.4,'cake.':2.6,'payments.':.5,'one.':1.4,'borrowed.':.6,'it.':1.1},
7:{'thing.':.35,'card.':.15,'forty-nine.':.4,'before.':.3,'started.':.5,'it.':1.0,'see.':1.1,'clear.':.9,'go.':1.0,'months.':.6,'pounds.':.5,'less.':1.3,'payment.':.3,'shrinks.':.8},
8:{'limits.':.4,'time.':.3,'more.':.5,'interest.':1.0,'in.':.5,'months.':.4,'debt?':.5,'yes.':.2,'ninety-six.':.9,'thirty-six.':1.2,'again.':.5,'help.':.9},
9:{'comments.':.2,'take?':1.8,'short.':.3,'shovel.':.5,'teaspoon.':.5,'years.':1.5,'be?':.6}}
PRE={6:.55,7:.7,8:.7,9:.7};TAIL={6:1.3,7:1.0,8:1.6,9:.5};END=12.;SR=48000
OLD=json.loads(open('cues.js').read()[8:-1]);t0=OLD['s5'][1];out={};off={}
for n,T in SEC.items():
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'v{n}.mp3','-ac','1','-ar','16000',f'v{n}.wav'],check=True)
    wf=wave.open(f'v{n}.wav');N=wf.getnframes();pcm=wf.readframes(N);a16=abs(np.frombuffer(pcm,np.int16).astype(float))
    w=T.split();toks=[];own=[]
    for i,x in enumerate(w):
        for p in re.sub(r"[^a-z' -]","",x.lower()).split('-'):toks.append(p);own.append(i)
    d=Decoder(samprate=16000,lm=None)
    for q in sorted(set(toks)):
        if d.lookup_word(q) is None:
            print('missing',q);d.add_word(q,{'moneyhelper':'M AH N IY HH EH L P ER','teaspoon':'T IY S P UW N'}[q],True)
    d.set_align_text(' '.join(toks));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
    seg=[(s.word,s.start_frame/100,s.end_frame/100+.01) for s in d.seg() if not s.word.startswith(('<','['))]
    assert len(seg)==len(toks),(n,len(seg),len(toks))
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'v{n}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    off[n]=round(t0+PRE[n],3);L=[];add=0;parts=[];cut=0;used=set()
    for i,wd in enumerate(w):
        ss=[seg[j] for j in range(len(toks)) if own[j]==i];L.append([wd,round(ss[0][1]+off[n]+add,2),round(ss[-1][2]+off[n]+add,2)])
        if wd in GAP[n] and wd not in used and i<len(w)-1:
            used.add(wd);e=ss[-1][2];s=seg[[j for j in range(len(toks)) if own[j]==i+1][0]][1]
            lo,hi=int((e-.12)*16000),int((s+.06)*16000);q=np.convolve(a16[lo:hi],np.ones(960)/960,'valid');c=(lo+int(q.argmin())+480)/16000
            print(n,wd,'cut',round(c,2),'level',int(q.min()),'gap was',round(s-e,2))
            k=int(c*SR);p=x[cut:k].copy();f=min(240,len(p));p[-f:]*=np.linspace(1,0,f);parts+=[p,np.zeros(int(GAP[n][wd]*SR),np.float32)];cut=k;add+=GAP[n][wd]
    assert used==set(GAP[n]),set(GAP[n])-used
    parts.append(x[cut:]);np.concatenate(parts).astype(np.float32).tofile(f'n{n}.f32')
    out[n]=L;end=round((L[-1][2]+TAIL[n])*30)/30;out[f's{n}']=[round(t0,3),round(end,3)];print(n,'starts',round(t0,2),'ends',round(end,2));t0=end
out['end']=[t0,t0+END];open('cues2.js','w').write('Object.assign(W,'+json.dumps(out)+',{off:Object.assign(W.off,'+json.dumps(off)+')});')
json.dump(dict(OLD,**{str(k):v for k,v in out.items()},off=dict(OLD['off'],**{str(k):v for k,v in off.items()})),open('cues_all.json','w'))
def ts(t):return f'{int(t//3600):02}:{int(t//60)%60:02}:{int(t)%60:02},{int(round(t%1*1000))%1000:03}'
C=[]
for n in SEC:
    cur=[]
    for wd in out[n]:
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
for n in SEC:print(n,' '.join(f"{a}@{b}" for a,b,c in out[n]))
