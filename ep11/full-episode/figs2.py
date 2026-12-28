# Extra figures for the full film, worked out separately from figs.py. Writes figs2.js
import json
P=[9,14,19,15,34,8]           # FCA Financial Lives 2024, AT4: under a week, to 1 month, to 3 months, to 6 months, longer, don't know
assert sum(P[:3])==42 and sum(P[3:5])==49 and P[5]==8 and sum(P)==99   # published bands are rounded
r=1.2509**(1/12)-1;pay=3600*r/(1-(1+r)**-12);assert round(12*pay-3600)==456 and round(pay)==338
assert round(95.55*52/12)==414 and round(1800-95.55*52/12)==1386 and .229<95.55*52/12/1800<.231
gap=5400*.036-5400*.0268;assert 45<gap<55 and round(5400*.036)==194 and round(5400*.0268)==145   # "about £50"
assert 5400/(1800-95.55*52/12)>3.89 and 5400/(1800-95.55*52/12)<3.9+.005 and 5400/(1800-414.05)*30.44<182   # help still running at 3.9 months
assert [1800*n/200/12 for n in(1,3,6)]==[.75,2.25,4.5]
F2=dict(could=49,dk=8,gap=50,stretch=round(5400/(1800-95.55*52/12),1));print(F2,round(gap,2));open('figs2.js','w').write('const F2='+json.dumps(F2)+';')
