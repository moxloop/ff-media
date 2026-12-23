import re,numpy as np,json
from narr2 import SEC
s=open('E07_full_episode.srt').read();old=open('E07_first_3_minutes.srt').read().rstrip();print('opening subtitles unchanged',s.startswith(old))
c=[b.split('\n') for b in s.strip().split('\n\n')];f=lambda x:sum(float(a)*b for a,b in zip(re.split('[:,]',x),(3600,60,1,.001)))
T=[tuple(map(f,b[1].split(' --> '))) for b in c];print(len(c),'cues; numbered',[int(b[0]) for b in c]==list(range(1,len(c)+1)),'; overlaps',sum(a[1]>b[0] for a,b in zip(T,T[1:])),'; longest line',max(len(l) for b in c for l in b[2:]),'; most lines',max(len(b)-2 for b in c),'; shortest',round(min(b-a for a,b in T),2),'; top reading speed (chars/s)',round(max(len(' '.join(b[2:]))/(t[1]-t[0]) for b,t in zip(c,T)),1))
n=len(old.split('\n\n'));print('words match script',' '.join(' '.join(b[2:]) for b in c[n:])==' '.join(SEC.values()))
v=np.fromfile('vox.f32',np.float32);e=lambda a,b:np.sqrt((v[int(a*48000):int(b*48000)]**2).mean())
# each cue: sound starts within 0.25 s of the cue and it is quiet or a word boundary before
W=json.load(open('cues_all.json'));bad=[(b[0],t) for b,t in zip(c[n:],T[n:]) if e(t[0],t[0]+.3)<.01];print('cues with no voice at their start',bad)
gaps=[]  # voice heard with no subtitle showing
for i in range(int(159*20),int(353*20)):
    t=i/20
    if e(t,t+.05)>.03 and not any(a-.12<=t<=b for a,b in T):gaps.append(round(t,2))
print('voice without a subtitle',gaps)
