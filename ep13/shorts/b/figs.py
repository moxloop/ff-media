"""Every figure in E13 Short B, worked out year by year and again by formula. Writes figs.js."""
import json
P0=250000.;W0=15000.;INF=.025;G=.05;BAD=[-.2,-.1]
def run(ret):
    """income at the start of each year, then the rest grows or falls. Returns run-out age (first age the pot can't pay the full year) and rows"""
    pot=P0;w=W0;age=65;o=[]
    while True:
        if pot<w-1e-9:o.append(dict(age=age,pot=pot,after=pot,end=pot,r=0));return age,o
        r=ret[age-65] if age-65<len(ret) else G;after=pot-w;end=after*(1+r);o.append(dict(age=age,pot=pot,after=after,end=end,r=r));pot=end;w*=1+INF;age+=1
steady,S=run([]);first,A=run(BAD);second,B=run([G]*15+BAD)
assert (steady,first,second)==(85,78,84) and (steady-first,steady-second)==(7,1)
def formula(ret,n):   # pot at 65+n = grown pot less each income grown from the year it was paid
    f=lambda i:1+(ret[i] if i<len(ret) else G)
    def pr(a,b):
        q=1.
        for i in range(a,b):q*=f(i)
        return q
    return P0*pr(0,n)-sum(W0*(1+INF)**k*pr(k,n) for k in range(n))
for ret,rows in(([],S),(BAD,A),([G]*15+BAD,B)):assert all(abs(formula(ret,i)-r['pot'])<1e-4 for i,r in enumerate(rows))
la=[r['after']-r['end'] for r in A if r['r']<0];lb=[r['after']-r['end'] for r in B if r['r']<0]
assert [r['age'] for r in A if r['r']<0]==[65,66] and [r['age'] for r in B if r['r']<0]==[80,81]
assert abs(la[0]-47000)<1e-6 and abs(la[1]-17262.5)<1e-6 and int(sum(la))==64262 and round(sum(la),-3)==64000
assert round(lb[0])==20142 and round(sum(lb))==25972 and round(sum(lb),-3)==26000
assert B[15]['pot']<P0/2 and S[15]['pot']==B[15]['pot']      # "a smaller pot by then": £122,435
assert all(q['pot']>r['pot'] for R in(A,B) for q,r in zip(R,R[1:]))   # both pots only ever shrink, so a candle is a fair picture
AMT=[['a quarter of a million pounds','£250,000'],['fifteen thousand pounds','£15,000'],['sixty-four thousand pounds','£64,000'],['twenty-six thousand','£26,000']]
open('figs.js','w').write('const F='+json.dumps(dict(A=A,B=B,la=la,lb=lb,steady=steady,first=first,second=second))+',AMT='+json.dumps([[a.split(),b] for a,b in AMT])+';')
print(steady,first,second,la,sum(la),lb,sum(lb),B[15]['pot'],A[-1]['pot'],B[-1]['pot'])
