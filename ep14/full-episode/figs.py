"""Episode 14 figures: the brief's model month by month, checked a second way with closed formulas. Writes figs.json."""
import json
def run(hg=0.02,rate=0.06,rent0=1300,price=250000,dep=25000,costs=5000,rg=0.03,sav=0.04,upkeep=0.01,sell=0.02,term=25,years=25):
    L=price-dep;r=rate/12;n=term*12;pm=L*r/(1-(1+r)**-n)
    bal,val,rent,rs,bs=L,price,rent0,dep+costs,0.;out=[];int1=0
    for m in range(1,years*12+1):
        if m>1 and (m-1)%12==0:rent*=1+rg;val*=1+hg
        diff=pm+val*upkeep/12-rent;int1+=bal*r if m<=12 else 0
        bal=bal+bal*r-pm;rs=rs*(1+sav/12)+max(diff,0);bs=bs*(1+sav/12)+max(-diff,0)
        if m%12==0:out.append((val*(1+hg)*(1-sell)-bal+bs,rs))
    return pm,out,int1
def closed(hg=.02,rate=.06,rent0=1300,price=250000,dep=25000,costs=5000,rg=.03,sav=.04,upkeep=.01,sell=.02,term=25,years=25):
    """second way: loan balance by formula, savings as yearly annuities"""
    L=price-dep;r=rate/12;n=term*12;pm=L*r/(1-(1+r)**-n);s=sav/12;Y=(1+s)**12;A=(Y-1)/s;R=dep+costs;B=0.;out=[]
    for y in range(1,years+1):
        d=pm+price*(1+hg)**(y-1)*upkeep/12-rent0*(1+rg)**(y-1);R=R*Y+max(d,0)*A;B=B*Y+max(-d,0)*A
        q=(1+r)**(12*y);out.append((price*(1+hg)**y*(1-sell)-(L*q-pm*(q-1)/r)+B,R))
    return out
be=lambda o:next((y+1 for y,(b,r) in enumerate(o) if b>r),None)
pm,o,int1=run();assert round(pm,2)==1449.68
G=(-.02,0,.01,.011,.02,.03);assert [be(run(hg=g)[1]) for g in G]==[17,10,6,5,3,2]
for kw in [dict(hg=g) for g in G]+[dict(rate=.05),dict(rate=.07),dict(rent0=1200),dict(rent0=1415),dict(costs=8000),dict(sell=.03),dict(upkeep=.02),dict(costs=7500)]:
    a,b=run(**kw)[1],closed(**kw);assert all(abs(x-y)<.01 for p,q in zip(a,b) for x,y in zip(p,q)),kw
assert [be(run(**k)[1]) for k in(dict(rate=.05),dict(rate=.07),dict(rent0=1200),dict(rent0=1415),dict(costs=8000),dict(sell=.03),dict(upkeep=.02))]==[2,5,4,2,4,4,6]
assert [[round(x) for x in o[y-1]] for y in(1,2,3,10)]==[[28905,35598],[38155,40998],[47768,46180],[126862,74239]]
assert round(pm+250000*.01/12)==1658 and round(pm+250000*.01/12-1300)==358
prin1=12*pm-int1;assert round(int1,-2)==13400 and round(prin1,-2)==4000
json.dump(dict(pm=pm,int1=int1,prin1=prin1,o=o,flat=run(hg=0)[1]),open('figs.json','w'))
if __name__=='__main__':
    print(pm,int1,prin1,int1+7500);print('main',[(y+1,round(b),round(r),round(b-r)) for y,(b,r) in enumerate(o)][:12]);print('flat',[(y+1,round(b),round(r),round(b-r)) for y,(b,r) in enumerate(run(hg=0)[1])][:11]);print('-2',[(y+1,round(b),round(r)) for y,(b,r) in enumerate(run(hg=-.02)[1])][:18]);print('all pass')
