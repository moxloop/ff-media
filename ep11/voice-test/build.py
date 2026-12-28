"""E11 voice test. A = first 62.9 s of the finished video. B, C = new takes with the film's own music and effects,
effects moved to the same words. All: same fade, levelled to the same LUFS. Run in a folder with B/C .mp3 .json; E = film build folder."""
import re,json,subprocess,difflib,numpy as np
from scipy.ndimage import minimum_filter1d,uniform_filter1d
E='/home/claude/e11/';VID='/mnt/user-data/outputs/e11_full/E11_full_episode.mp4';OUT='/mnt/user-data/outputs/e11_voice_test/';SR=48000
W=json.load(open(E+'cues_all.json'));EV=json.load(open(E+'info.json'))['EV'];norm=lambda x:re.sub('[^a-z]','',x.lower())
def ff(f,*a):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,*a,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def lufs(x):
    p=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','ebur128=peak=true:dualmono=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode().split('Summary')[1]
    return float(re.search(r'I:\s+(\S+)',p)[1]),float(re.search(r'Peak:\s+(\S+)',p)[1])
def fade(x,last):
    n=int((last+.78)*SR);x=x[:n].copy();f=int(.5*SR);x[-f:]*=np.linspace(1,0,f);return x
def limit(x,CE=.80):
    need=np.minimum(1,CE/np.maximum(abs(x),1e-9));return x*np.minimum(1,uniform_filter1d(minimum_filter1d(need,int(.03*SR)),int(.012*SR)))
# extra silence (s) after a sentence, about a third of what the film adds; n-th use as 'word#2'
GAP={'B':{'savings.':.6,'short.':.35,'stopped.':.3,'be?':.2,'price.':.1,'plank.':.1,'bills.':.15,'debts.':.2,'pounds.':.3,'pounds.#2':.2,'hundred.':.35},
     'C':{'savings.':.6,'short.':.35,'stopped.':.3,'be?':.2,'plank.':.1,'bills.':.15,'debts.':.2,'pounds.':.3,'pounds.#2':.2,'hundred.':.3,'building.':.1}}
src=open(E+'audio.py').read();lib={'np':np,'subprocess':subprocess}
Aw=[w for w in W['1']]+W['2'];iA=next(i for i,w in enumerate(Aw) if w[0]=='months.' and w[1]>60)+1;Aw=Aw[:iA];s0,s1=W['sting'];aend=Aw[-1][2]
vA=np.fromfile(E+'vox.f32',np.float32).astype(float)[:int(aend*SR)];rms=lambda v:np.sqrt((v[abs(v)>.01]**2).mean());R=rms(vA/1.55)
res={'A':fade(ff(VID,'-t','70','-af','pan=mono|c0=c0'),aend)};print('A film cut',lufs(res['A']))
for k in 'BC':
    x=ff(k+'.mp3');L=json.load(open(k+'.json'));sp=next(i for i,w in enumerate(L) if w[0]=='long.')
    parts=[];T=[];pos=.5;cut=0.;cnt={};used=set();parts.append(np.zeros(int(.5*SR)))
    def quiet(i): # quietest point between word i and i+1
        lo,hi=int((L[i][2]-.05)*SR),int((L[i+1][1]+.03)*SR);q=np.convolve(abs(x[lo:hi]),np.ones(1440)/1440,'valid');return (lo+int(q.argmin())+720)/SR
    for i,(w,a,b) in enumerate(L):
        T.append([w,pos+a-cut,pos+b-cut]);key=w.lower();cnt[key]=cnt.get(key,0)+1;key+='' if cnt[key]==1 else f'#{cnt[key]}'
        g=None
        if i==sp:c=quiet(i);send=T[-1][2]+.7;g=send+(s1-s0)+.55-(pos+L[i+1][1]-cut)
        elif key in GAP[k]:c=quiet(i);g=GAP[k][key];used.add(key)
        if g is not None:
            p=x[int(cut*SR):int(c*SR)].copy();p[-240:]*=np.linspace(1,0,240);parts+=[p,np.zeros(int(g*SR))];pos+=c-cut+g;cut=c
    assert used==set(GAP[k]),set(GAP[k])-used
    parts.append(x[int(cut*SR):]);v=np.concatenate(parts);v=v*R/rms(v);last=T[-1][2]
    m=difflib.SequenceMatcher(None,[norm(w[0]) for w in Aw],[norm(w[0]) for w in T],autojunk=False).get_matching_blocks()
    P=sorted([(Aw[a+j][1],T[b+j][1]) for a,b,n in m for j in range(n)]+[(0,0),(s0,send),(s1,send+s1-s0),(aend,last)])
    xs,ys=map(np.array,zip(*P));assert (np.diff(ys)>=0).all(),'order'
    ev=[[float(np.interp(t,xs,ys)),n,g] for t,n,g in EV if t<aend+.7]
    N=int((last+3)*SR);v=np.pad(v,(0,max(0,N-len(v))))[:N]
    # the film's own effects code, music and ducking (audio.py), on the new timing
    g={'np':np,'SR':SR,'N':N,'I':{'EV':ev}};body=src[src.index('def load'):src.index('v=np.zeros(N)')].replace("'-i',f","'-i',"+repr(E)+"+f");g['subprocess']=subprocess;exec(body,g)
    exec(src[src.index('s=np.zeros(N)'):src.index("m=load('music.mp3')")],g);s=g['s'];mu=g['load']('music.mp3')[:N]*np.minimum(1,np.arange(N)/SR/.3)
    c=np.cumsum(np.r_[0,v**2]);w=12000;I=np.arange(N);env=np.sqrt(np.maximum(0,(c[np.minimum(N,I+w//2)]-c[np.maximum(0,I-w//2)])/w))
    sg=np.ones(N);sg[int(send*SR):int((send+s1-s0)*SR)]=.4;sg=np.convolve(np.pad(sg,2400,'edge'),np.ones(4801)/4801,'valid')
    res[k]=fade(v*1.55+s+mu*.105/(1+env*9)*sg,last)
    print(k,'pause added',round(sum(GAP[k].values()),2),'sting',round(send,2),'len',round(len(res[k])/SR,1))
for k,n in zip('ABC',('original','livelier','livelier_wording')):
    y=res[k];g=1.
    for _ in range(6):
        z=limit(y*g);q=lufs(z);g*=10**((-16-q[0])/20)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-b:a','192k',f'{OUT}E11_voice_{k}_{n}.mp3'],input=np.repeat(z.astype(np.float32),2).tobytes(),check=True)
    print(k,'level',q,'length',round(len(z)/SR,1))
