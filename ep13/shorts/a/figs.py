"""Every figure in E13 Short A, year by year and again by formula. Writes figs.js."""
import json
P0=250000.;G=.05;INF=.025;INC=[20000.,15000.,12500.]
def run(w,p=P0):
    """Income at the start of each year, the rest grows, income then rises. -> run-out age, pot at each age, share of the last year the pot can still pay"""
    a=65;R=[]
    while p>=w:R.append(p);p=(p-w)*(1+G);w*=1+INF;a+=1
    return a,R+[p],p/w
def closed(w):
    n=0
    while P0*(1+G)**n-w*(1+G)*((1+G)**n-(1+INF)**n)/(G-INF)>=w*(1+INF)**n:n+=1
    return 65+n
R=[run(w) for w in INC];assert [r[0] for r in R]==[79,85,91]==[closed(w) for w in INC]
assert all(0<r[2]<1 for r in R) and R[2][0]-R[0][0]==12
AMT=[['two hundred and fifty thousand pounds','£250,000'],['twenty thousand pounds','£20,000'],['fifteen thousand','£15,000'],['twelve and a half','£12,500'],['five per cent','five per cent']]
open('figs.js','w').write('const F='+json.dumps(dict(inc=INC,out=[r[0] for r in R],pot=[[round(x,2) for x in r[1]] for r in R],dry=[round(r[0]+r[2],4) for r in R]))+',AMT='+json.dumps([[a.split(),b] for a,b in AMT])+';')
for w,r in zip(INC,R):print(w,'runs out at',r[0],'with',round(r[1][-1]),'left, needs',round(w*(1+INF)**(r[0]-65)))
