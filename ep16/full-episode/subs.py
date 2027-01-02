import re,json;DUR=json.load(open('info.json'))['DUR']
import re,json,numpy as np
from narr import SEC
FIG=[('two point six eight per cent','2.68%'),('four point five nine per cent','4.59%'),('six thousand, four hundred and thirteen','£6,413'),('about two thousand, two hundred','about £2,200'),('about nine hundred and ninety','about £990'),('about a thousand and seventy','about £1,070'),('two pounds sixty-eight','£2.68'),('two hundred pounds','£200'),('five pounds a year','£5 a year'),('ten per cent','10%'),('three per cent','3%'),('six per cent','6%'),('about twenty thousand pounds','about £20,000'),('so six thousand','So £6,000'),('twenty-five thousand','£25,000'),('five thousand goes','£5,000 goes'),('every thousand pounds','every £1,000'),('costs thirty','costs £30'),('a hundred and fifty pounds','£150'),('about thirty-five pounds','about £35'),('about four and a half thousand','about £4,500'),('at six','At 6%'),('six thousand pounds','£6,000'),('about fourteen thousand, one hundred pounds','about £14,100'),('eleven thousand, nine hundred','£11,900'),('nine thousand, eight hundred and fifty','£9,850'),('a hundred pounds a month','£100 a month'),('a hundred pounds','£100'),('two hundred thousand pounds','£200,000'),('five per cent','5%'),('three hundred stones','300 stones'),('two pounds thirty-five','£2.35'),('two hundred and thirty-five','235'),('a hundred and sixty-four pennies','164 pennies'),('one pound','£1'),('seventy-one pence','71p'),('about two thousand pounds','about £2,000')]
def figures(L):
    o=[];i=0
    while i<len(L):
        for p,q in FIG:
            m=len(p.split());s=' '.join(x[0] for x in L[i:i+m]).lower()
            if s.rstrip('.,?!:')==p:o.append([q+s[len(p):],L[i][1],L[i+m-1][2]]);i+=m;break
        else:o.append(L[i]);i+=1
    return o
s=open('E16_full_episode.srt').read();c=[b.split('\n') for b in s.strip().split('\n\n')];f=lambda x:sum(float(a)*b for a,b in zip(re.split('[:,]',x),(3600,60,1,.001)))
T=[tuple(map(f,b[1].split(' --> '))) for b in c];print(len(c),'cues; overlaps',sum(a[1]>b[0] for a,b in zip(T,T[1:])),'; longest line',max(len(l) for b in c for l in b[2:]),'; shortest',round(min(b-a for a,b in T),2),'; top speed',round(max(len(' '.join(b[2:]))/(t[1]-t[0]) for b,t in zip(c,T)),1),'; words match',' '.join(' '.join(b[2:]) for b in c)==' '.join(x[0] for n in SEC for x in figures([[w,0,0] for w in SEC[n].split()])))
v=np.fromfile('vox.f32',np.float32);e=lambda a,b:np.sqrt((v[int(a*48000):int(b*48000)]**2).mean());print('no voice at start',[b[0] for b,t in zip(c,T) if e(t[0],t[0]+.3)<.01])
print('voice without subtitle',[i/20 for i in range(int(DUR*20)) if e(i/20,i/20+.05)>.03 and not any(a-.12<=i/20<=b+.05 for a,b in T)][:20])
