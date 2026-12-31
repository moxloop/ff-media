import re,json;DUR=json.load(open('info.json'))['DUR']-12
import re,json,numpy as np
from narr import SEC
FIG=[('a hundred and seventy pounds','£170'),('a hundred pounds','£100'),('about twenty-one and a half per cent','about 21.5%'),('twenty-one and a half','21.5%'),('three point six per cent','3.6%'),('three point six','3.6%'),('two point six eight per cent','2.68%'),('four point five nine per cent','4.59%'),('seven point two per cent','7.2%'),('seventy-two per cent','72%'),('seventy-two blocks','72 blocks'),('seventy-two divided by ten','72 divided by 10'),('six per cent','6%'),('three per cent','3%'),('two per cent','2%'),('one per cent','1%'),('ten thousand pounds','£10,000'),('about twenty thousand','about £20,000'),('about forty thousand','about £40,000'),('about eighty','about £80,000'),('about fifty-seven thousand pounds','About £57,000'),('about forty-three thousand','About £43,000'),('a thousand pounds','£1,000'),('nearly eighteen hundred','nearly £1,800'),('well past two thousand','well past £2,000'),('seventeen thousand, two hundred','£17,200'),('fourteen point four','14.4'),('eleven point nine','11.9'),('six point one','6.1'),('seventy-two','72'),('sixty-nine','69'),('fourteen ninety-four','1494')]
def figures(L):
    o=[];i=0
    while i<len(L):
        for p,q in FIG:
            m=len(p.split());s=' '.join(x[0] for x in L[i:i+m]).lower()
            if s.rstrip('.,?!:')==p:o.append([q+s[len(p):],L[i][1],L[i+m-1][2]]);i+=m;break
        else:o.append(L[i]);i+=1
    return o
s=open('E15_full_episode.srt').read();c=[b.split('\n') for b in s.strip().split('\n\n')];f=lambda x:sum(float(a)*b for a,b in zip(re.split('[:,]',x),(3600,60,1,.001)))
T=[tuple(map(f,b[1].split(' --> '))) for b in c];print(len(c),'cues; overlaps',sum(a[1]>b[0] for a,b in zip(T,T[1:])),'; longest line',max(len(l) for b in c for l in b[2:]),'; shortest',round(min(b-a for a,b in T),2),'; top speed',round(max(len(' '.join(b[2:]))/(t[1]-t[0]) for b,t in zip(c,T)),1),'; words match',' '.join(' '.join(b[2:]) for b in c)==' '.join(x[0] for n in SEC for x in figures([[w,0,0] for w in SEC[n].split()])))
v=np.fromfile('vox.f32',np.float32);e=lambda a,b:np.sqrt((v[int(a*48000):int(b*48000)]**2).mean());print('no voice at start',[b[0] for b,t in zip(c,T) if e(t[0],t[0]+.3)<.01])
print('voice without subtitle',[i/20 for i in range(int(DUR*20)) if e(i/20,i/20+.05)>.03 and not any(a-.12<=i/20<=b+.05 for a,b in T)][:20])
