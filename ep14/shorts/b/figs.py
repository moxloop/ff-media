"""Every figure in E14 Short B: the brief's month-by-month sum, checked again by formula. Writes figs.js."""
import json
def run(hg,rate=.06,rent0=1300,price=250000,dep=25000,costs=5000,rg=.03,sav=.04,upkeep=.01,sell=.02,term=25,years=25):
    L=price-dep;r=rate/12;n=term*12;pm=L*r/(1-(1+r)**-n)
    bal,val,rent,rs,bs=L,price,rent0,dep+costs,0.;out=[dict(y=0,buy=price*(1-sell)-L,rent=rs,val=price)]   # year 0: sell the day after buying
    for m in range(1,years*12+1):
        if m>1 and (m-1)%12==0:rent*=1+rg;val*=1+hg
        d=pm+val*upkeep/12-rent;bal=bal+bal*r-pm;rs=rs*(1+sav/12)+max(d,0);bs=bs*(1+sav/12)+max(-d,0)
        if m%12==0:out.append(dict(y=m//12,buy=val*(1+hg)*(1-sell)-bal+bs,rent=rs,val=val*(1+hg)))
    return pm,out
be=lambda o:next(d['y'] for d in o if d['buy']>d['rent'])
pm,A=run(.02);_,B=run(0.);_,M=run(.011)
assert round(pm,2)==1449.68 and (be(A),be(B),be(M))==(3,10,5)
R=lambda o,y:(round(o[y]['buy']),round(o[y]['rent']))
assert [R(A,y) for y in(1,2,3,10)]==[(28905,35598),(38155,40998),(47768,46180),(126862,74239)]     # the brief's table
assert R(A,0)==R(B,0)==(20000,30000) and [R(B,y) for y in(3,9,10)]==[(32772,46024),(66345,69192),(73675,72011)]
assert all(d['buy']<d['rent'] for d in A[:3]) and all(d['buy']<d['rent'] for d in B[:10]) and all(d['buy']>d['rent'] for d in A[3:]) and all(d['buy']>d['rent'] for d in B[10:])
def formula(hg,y):      # closed form for each month's saving, summed at 4%
    r=.005;s=.04/12;n=12*y;bal=225000*(1+r)**n-pm*((1+r)**n-1)/r;rs=30000*(1+s)**n;bs=0
    for k in range(1,n+1):
        q=(k-1)//12;d=pm+250000*(1+hg)**q*.01/12-1300*1.03**q
        if d>0:rs+=d*(1+s)**(n-k)
        else:bs-=d*(1+s)**(n-k)
    return 250000*(1+hg)**y*.98-bal+bs,rs
for g,o in((.02,A),(0.,B)):
    for y in range(11):
        b,q=formula(g,y);assert abs(b-o[y]['buy'])<.01 and abs(q-o[y]['rent'])<.01
# coins: one is £1,000, rounded. The rounded piles still show the right side ahead
c=lambda v:int(v/1000+.5)
for o in(A[:4],B[:11]):
    for d in o:d['cb'],d['cr']=c(d['buy']),c(d['rent']);assert (d['cb']>d['cr'])==(d['buy']>d['rent']) and d['cb']!=d['cr']
open('figs.js','w').write('const F='+json.dumps(dict(A=A[:4],B=B[:11],mid=be(M)))+',AMT=[];')
for o in(A[:4],B[:11]):print(*[(d['y'],d['cb'],d['cr'],round(d['val'])) for d in o])
