# Every E16 figure, two ways: month by month, and by formula where one exists
from math import log
P,r,PAY=200000.0,0.05/12,1169.18
def run(extra,bal=P,pay=PAY,r=r):
    m,I=0,0.0
    while bal>0.005 and m<300:
        m+=1;i=bal*r;I+=i;bal+=i-min(pay+extra(m),bal+i)
    return m,I
at=lambda a,mo:(lambda m:a if m==mo else 0)
drip=lambda m:100 if m<=60 else 0
base=run(lambda m:0)[1];saved=lambda f:round(base-run(f)[1])
pm=lambda b,r,n:round(b*r/(1-(1+r)**-n),2)
assert pm(P,r,300)==PAY and round(base)==150754
F=(at(6000,1),drip,at(6000,60))
assert [saved(f) for f in F]==[14108,11903,9854]
assert [300-run(f)[0] for f in F]==[17,15,13]
# formula check: last payment month after the lump = ceil(n)
def n_left(b):return -log(1-b*r/PAY)/log(1+r)
b1=P*(1+r)-PAY-6000;assert 283>=1+n_left(b1)>282
b60=P*(1+r)**60-PAY*((1+r)**60-1)/r-6000;assert 287>=60+n_left(b60)>286
assert round(14108/6000,2)==2.35 and round(9854/6000,2)==1.64
def gaps(s):
    j=s/12;pot=sum(100*(1+j)**k for k in range(60));left=6000*(1+j)**60
    for k in range(60):left-=100*(1+j)**k
    held=(run(lambda m:drip(m)+(left if m==60 else 0))[1]-left)-run(F[0])[1]
    wait=(run(at(pot,60))[1]-(pot-6000))-run(drip)[1]
    return round(pot),round(held),round(wait)
assert gaps(.0268)==(6413,1068,991) and gaps(.0459)==(6730,134,180)
assert 14108-11903==2205 and round(run(drip)[1]-run(F[0])[1])==2204
assert .10*P==20000 and (25000-20000)*.03==150
low=pm(194000,r,300);assert low==1134.10 and round(PAY-low,2)==35.08 and round(base-run(lambda m:0,194000,low)[1])==4521
p6=pm(P,.005,300);b6=run(lambda m:0,pay=p6,r=.005)[1]
assert p6==1288.60 and [round(b6-run(f,pay=p6,r=.005)[1]) for f in F]==[19429,16173,13181]
print('all figures agree')
# the pattern: the same £6,000 paid at the start of the path and every five years after it
PAT=[saved(at(6000,m)) for m in(1,60,120,180,240)];print(PAT)
assert PAT[:2]==[14108,9854] and PAT==sorted(PAT,reverse=True)
assert 235-164==71 and round((saved(at(6000,1))-saved(at(6000,60)))/6000*100)==71
assert 2000<saved(drip)-saved(at(6000,60))<2100
# ---- the second half
assert round(saved(drip)-saved(at(6000,60)))==2049 and gaps(.05)[1]<5 and gaps(.05)[2]<5   # equal rates: timing hardly matters
LEAD=dict(monthly=(2049,991,180),once=(2204,1068,134))
assert gaps(0)[1]==2204 and abs(gaps(0)[2]-2049)<=1 and .45<991/2049<.55 and .45<1068/2204<.55 and max(gaps(.0459)[1:])<200
# savings account month by month: £100 in at the end of each month, interest monthly at 2.68%/12
b=0
for k in range(60):b=b*(1+.0268/12)+100
assert round(b)==6413
assert 100*.05==5 and round(100*.0268,2)==2.68 and round(1000*.03)==30 and 5*30==150
assert saved(at(25000,1))==50686 and 4521/14108<1/3 and round(35.08/PAY,3)==.030
AT6=[round(b6-run(f,pay=p6,r=.005)[1]) for f in F];assert all(a>b for a,b in zip(AT6,[14108,11903,9854])) and AT6==sorted(AT6,reverse=True)
print('second half agrees',gaps(.0268),gaps(.0459),gaps(.05),AT6)
