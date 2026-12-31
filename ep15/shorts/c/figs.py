"""Episode 15 Short C figures: formula and year by year. Writes figs.js."""
import json,math
R=lambda x:int(x+.5);r=21.48
v=[1000.];add=[]
for n in range(1,5):
    i=v[-1]*r/100;add.append(i);v.append(v[-1]+i);assert abs(v[-1]-1000*(1+r/100)**n)<1e-9   # nothing repaid, no fees, nothing bought
assert [R(x) for x in v]==[1000,1215,1476,1793,2178] and [R(x) for x in add]==[215,261,317,385]
assert all(R(v[n])+R(add[n])==R(v[n+1]) for n in range(4))                                    # the rounded figures on screen add up
ex=math.log(2)/math.log(1+r/100);assert 3<ex<4 and round(ex,1)==3.6 and round(72/r,1)==3.4       # "under four years", exact and by the rule of 72
assert v[3]<2000<v[4] and R(v[4]-1000)==1178 and v[4]-1000>1000                               # interest alone is more than the first debt
at=lambda y:1000*(1+r/100)**y;assert R(at(3.6))==2015
# "this shows the interest alone", "interest on the interest": year 2 adds more than year 1 by exactly 21.48% of year 1's interest
assert abs(add[1]-add[0]-add[0]*r/100)<1e-9
AMT=[['twenty-one point four eight per cent','21.48 per cent'],['one thousand pounds','£1,000'],['two hundred and fifteen pounds','£215'],['two thousand one hundred and seventy-eight pounds','£2,178'],['four years','4 years'],['year one','Year 1'],['year two','Year 2'],['year three','Year 3'],['year four','year 4']]
open('figs.js','w').write('const F='+json.dumps(dict(r=r,tot=[R(x) for x in v],add=[R(x) for x in add]))+',AMT='+json.dumps([[a.split(),b] for a,b in AMT])+';')
if __name__=='__main__':print('figures pass',[round(x,2) for x in v],[round(x,2) for x in add],round(ex,2))
