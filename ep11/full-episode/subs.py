import re,json,numpy as np
from narr import SEC
FIG=[('three hundred and thirty-eight pounds','£338'),('four hundred and fifty-six pounds','£456'),('four hundred and fourteen pounds','£414'),('ninety-five pounds fifty-five','£95.55'),('a hundred and forty-five pounds','£145'),('a hundred and ninety-four','£194'),('five thousand, four hundred pounds','£5,400'),('three thousand, six hundred pounds','£3,600'),('ten thousand, eight hundred','£10,800'),('eighteen hundred pounds','£1,800'),('two hundred pounds','£200'),('six thousand pounds','£6,000'),('fifty pounds','£50'),('three point six per cent','3.6%')]
def figures(L):
    o=[];i=0
    while i<len(L):
        for p,q in FIG:
            m=len(p.split());s=' '.join(x[0] for x in L[i:i+m]).lower()
            if s.rstrip('.,?')==p:o.append([q+s[len(p):],L[i][1],L[i+m-1][2]]);i+=m;break
        else:o.append(L[i]);i+=1
    return o
s=open('E11_full_episode.srt').read();c=[b.split('\n') for b in s.strip().split('\n\n')];f=lambda x:sum(float(a)*b for a,b in zip(re.split('[:,]',x),(3600,60,1,.001)))
T=[tuple(map(f,b[1].split(' --> '))) for b in c];print(len(c),'cues; overlaps',sum(a[1]>b[0] for a,b in zip(T,T[1:])),'; longest line',max(len(l) for b in c for l in b[2:]),'; shortest',round(min(b-a for a,b in T),2),'; top speed',round(max(len(' '.join(b[2:]))/(t[1]-t[0]) for b,t in zip(c,T)),1),'; words match',' '.join(' '.join(b[2:]) for b in c)==' '.join(x[0] for n in SEC for x in figures([[w,0,0] for w in SEC[n].split()])))
v=np.fromfile('vox.f32',np.float32);e=lambda a,b:np.sqrt((v[int(a*48000):int(b*48000)]**2).mean());print('no voice at start',[b[0] for b,t in zip(c,T) if e(t[0],t[0]+.3)<.01])
print('voice without subtitle',[i/20 for i in range(int(330*20)) if e(i/20,i/20+.05)>.03 and not any(a-.12<=i/20<=b+.05 for a,b in T)][:20])
