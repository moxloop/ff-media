import re,json;DUR=json.load(open('info.json'))['DUR']-12
import re,json,numpy as np
from narr import SEC
FIG=[('a quarter of a million pounds','£250,000'),('nearly seven thousand pounds','nearly £7,000'),('fifteen thousand, six hundred pounds','£15,600'),('thirteen thousand, four hundred pounds','£13,400'),('two and a half thousand','£2,500'),('another five','another £5,000'),('nearly twenty-one thousand pounds','nearly £21,000'),('thirty thousand pounds','£30,000'),('twenty-five thousand pound','£25,000'),('twenty-five thousand','£25,000'),('five thousand pounds','£5,000'),('five thousand','£5,000'),('thirty thousand','£30,000'),('four per cent','4%'),('one thousand, four hundred and fifty pounds','£1,450'),('about two hundred','about £200'),('one thousand, six hundred and fifty-eight','£1,658'),('thirteen hundred','£1,300'),('three hundred and fifty-eight pounds','£358'),('two hundred and fifty thousand','£250,000'),('two per cent','2%'),('twenty-nine thousand pounds','£29,000'),('nearly thirty-six','nearly £36,000'),('thirty-eight','£38,000'),('forty-one','£41,000'),('forty-eight thousand','£48,000'),('forty-six','£46,000'),('a hundred and twenty-seven thousand pounds','£127,000'),('seventy-four','£74,000'),('four thousand pounds','£4,000'),('three per cent','3%'),('one point one per cent','1.1%'),('five per cent','5%'),('twelve hundred pounds','£1,200'),('eight thousand pounds','£8,000'),('fifty thousand pounds','£50,000'),('six per cent','6%'),('the rule of seventy-two','the rule of 72')]
def figures(L):
    o=[];i=0
    while i<len(L):
        for p,q in FIG:
            m=len(p.split());s=' '.join(x[0] for x in L[i:i+m]).lower()
            if s.rstrip('.,?!:')==p:o.append([q+s[len(p):],L[i][1],L[i+m-1][2]]);i+=m;break
        else:o.append(L[i]);i+=1
    return o
s=open('E14_full_episode.srt').read();c=[b.split('\n') for b in s.strip().split('\n\n')];f=lambda x:sum(float(a)*b for a,b in zip(re.split('[:,]',x),(3600,60,1,.001)))
T=[tuple(map(f,b[1].split(' --> '))) for b in c];print(len(c),'cues; overlaps',sum(a[1]>b[0] for a,b in zip(T,T[1:])),'; longest line',max(len(l) for b in c for l in b[2:]),'; shortest',round(min(b-a for a,b in T),2),'; top speed',round(max(len(' '.join(b[2:]))/(t[1]-t[0]) for b,t in zip(c,T)),1),'; words match',' '.join(' '.join(b[2:]) for b in c)==' '.join(x[0] for n in SEC for x in figures([[w,0,0] for w in SEC[n].split()])))
v=np.fromfile('vox.f32',np.float32);e=lambda a,b:np.sqrt((v[int(a*48000):int(b*48000)]**2).mean());print('no voice at start',[b[0] for b,t in zip(c,T) if e(t[0],t[0]+.3)<.01])
print('voice without subtitle',[i/20 for i in range(int(DUR*20)) if e(i/20,i/20+.05)>.03 and not any(a-.12<=i/20<=b+.05 for a,b in T)][:20])
