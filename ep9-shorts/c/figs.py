"""Every figure in E09 Short C. Example: 200 pounds a month, paid at each month end, 5% a year after fees (5%/12 added monthly), to 65. Writes figs.js."""
import json
R=.05/12
def pot(months):
    b=0.
    for _ in range(months):b=b*(1+R)+200
    return b
closed=lambda n:200*((1+R)**n-1)/R
P=[pot(12*y) for y in range(41)]
assert all(abs(P[y]-closed(12*y))<1e-6 for y in range(41))
add=[P[y+1]-P[y] for y in range(40)]          # what each year adds: year 1 = age 25 to 26 ... year 40 = age 64 to 65
e,l=P[40],P[39]
assert round(e)==305204 and round(l)==288013 and round(e-l)==17191==round(e)-round(l)
assert abs(add[-1]-(e-l))<1e-6 and round(add[0])==2456
assert abs(sum(add[:39])-l)<1e-6              # moving every stack along one year and losing the last = starting at 26
assert add==sorted(add) and 480*200-468*200==2400
AMT=[['seventeen thousand one hundred and ninety-one pounds','£17,191'],['two hundred pounds','£200'],['two thousand four hundred pounds','£2,400'],['sixty-five','65'],['twenty-five','25'],['twenty-six','26'],['ten','10']]
open('figs.js','w').write('const F='+json.dumps(dict(add=add,early=305204,late=288013,less=17191,first=2456,paidless=2400))+',AMT='+json.dumps([[a.split(),b] for a,b in AMT],ensure_ascii=False)+';')
print(round(e),round(l),round(e-l),[round(a) for a in add])
assert round(add[0]-2400)==56 and round(add[-1]/200)==86      # year 1: 12 payments of 200 plus 56 of growth; one coin = 200
