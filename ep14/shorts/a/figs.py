"""Every figure in E14 Short A, from the brief's checked example. Writes figs.js."""
import json
def run(costs=5000,sell=.02,hg=.02,rate=.06,rent=1300,price=250000,dep=25000,sav=.04,up=.01,term=25,start=None):
    L=price-dep;r=rate/12;pm=L*r/(1-(1+r)**-(term*12));bal=L;rs=dep+costs if start is None else start;sv=0
    for m in range(12):bal=bal*(1+r)-pm;rs=rs*(1+sav/12)+pm+price*up/12-rent;sv+=pm+price*up/12-rent
    v=price*(1+hg);return dict(buyer=v*(1-sell)-bal,renter=rs,out=v*sell,paid=L-bal,rise=v-price,saved=sv)
r=run();R=lambda x:int(round(x,-2))
assert round(r['buyer'])==28905 and round(r['renter'])==35598          # the brief's year 1 row
assert round(r['out'])==5100 and round(r['paid'])==4005 and round(r['rise'])==5000
START,IN,OUT=30000,5000,R(r['out']);BG=R(r['paid']+r['rise']);RG=R(r['renter']-START);B,N=R(r['buyer']),R(r['renter'])
assert (BG,RG,B,N,OUT)==(9000,5600,28900,35600,5100)
assert START-IN+BG-OUT==B and START+RG==N and N-B==R(r['renter']-r['buyer'])==6700 and IN+OUT==10100   # the rounded sums still add up
# the claim "because of the costs": without them the buyer is ahead after year 1, whichever way it is worked out
z=run(costs=0,sell=0);assert z['buyer']>z['renter'];assert r['buyer']+IN+r['out']>r['renter'];assert BG>RG
SV,INT=R(r['saved']),R(r['renter']-START-r['saved']);PAID,RISE=R(r['paid']),R(r['rise']);assert (SV,INT)==(4300,1300) and SV+INT==RG and (PAID,RISE)==(4000,5000)   # the renter's gain is part saving, part interest
print('without the costs:',{k:round(v) for k,v in z.items()})
AMT=[['about six thousand seven hundred pounds','about £6,700'],['thirty thousand pounds','£30,000'],['five thousand pounds','£5,000'],['nine thousand','£9,000'],['five thousand six hundred','£5,600'],['five thousand one hundred','£5,100'],['ten thousand one hundred pounds','£10,100']]
open('figs.js','w').write('const F='+json.dumps(dict(start=START,cin=IN,out=OUT,bg=BG,rg=RG,b=B,n=N,lead=N-B,tot=IN+OUT,sv=SV,int=INT,paid=PAID,rise=RISE))+',AMT='+json.dumps([[a.split(),b] for a,b in AMT])+';')
