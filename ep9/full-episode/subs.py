import re,json;DUR=json.load(open('info.json'))['DUR']-12
import re,json,numpy as np
from narr import SEC
FIG=[('three hundred and five thousand pounds','£305,000'),('three hundred and five thousand','£305,000'),('two hundred and eighty-one thousand','£281,000'),('a hundred and thirty-nine thousand','£139,000'),('a hundred and sixty-six thousand','£166,000'),('a hundred and thirty-eight thousand','£138,000'),('a hundred and thirty-two thousand','£132,000'),('fourteen thousand, eight hundred pounds','£14,800'),('three hundred and sixty-seven','£367'),('a hundred and sixty-seven pounds','£167'),('two hundred pounds','£200'),('a thousand pounds','£1,000'),('twenty-four thousand pounds','£24,000'),('thirty-one thousand','£31,000'),('fifty-one thousand pounds','£51,000'),('eighty-four thousand','£84,000'),('seventeen thousand pounds','£17,000'),('ninety-six thousand','£96,000'),('forty-eight thousand pounds','£48,000'),('eighty-two thousand','£82,000'),('sixty-nine thousand pounds','£69,000'),('fifty-six pounds','£56'),('five per cent','5%'),('three per cent','3%'),('two per cent','2%'),('a hundred and sixty-six bundles','166 bundles'),('a hundred and sixty-six','166'),('a hundred and thirty-nine','139')]
def figures(L):
    o=[];i=0
    while i<len(L):
        for p,q in FIG:
            m=len(p.split());s=' '.join(x[0] for x in L[i:i+m]).lower()
            if s.rstrip('.,?!:')==p:o.append([q+s[len(p):],L[i][1],L[i+m-1][2]]);i+=m;break
        else:o.append(L[i]);i+=1
    return o
s=open('E09_full_episode.srt').read();c=[b.split('\n') for b in s.strip().split('\n\n')];f=lambda x:sum(float(a)*b for a,b in zip(re.split('[:,]',x),(3600,60,1,.001)))
T=[tuple(map(f,b[1].split(' --> '))) for b in c];print(len(c),'cues; overlaps',sum(a[1]>b[0] for a,b in zip(T,T[1:])),'; longest line',max(len(l) for b in c for l in b[2:]),'; shortest',round(min(b-a for a,b in T),2),'; top speed',round(max(len(' '.join(b[2:]))/(t[1]-t[0]) for b,t in zip(c,T)),1),'; words match',' '.join(' '.join(b[2:]) for b in c)==' '.join(x[0] for n in SEC for x in figures([[w,0,0] for w in SEC[n].split()])))
v=np.fromfile('vox.f32',np.float32);e=lambda a,b:np.sqrt((v[int(a*48000):int(b*48000)]**2).mean());print('no voice at start',[b[0] for b,t in zip(c,T) if e(t[0],t[0]+.3)<.01])
print('voice without subtitle',[i/20 for i in range(int(DUR*20)) if e(i/20,i/20+.05)>.03 and not any(a-.12<=i/20<=b+.05 for a,b in T)][:20])
