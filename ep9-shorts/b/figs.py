"""Every figure in E09 Short B, worked out month by month. Writes figs.js."""
import json
R=.05/12                          # example: 5% a year after fees, added monthly; payments at each month end
def run(p,a,b=65):
    v=0;o=[0]
    for _ in range((b-a)*12):v=v*(1+R)+p;o.append(v)
    return o
early=run(200,25);late=run(200,35)
need=early[-1]/(((1+R)**360-1)/R);match=run(need,35)
assert round(early[-1])==305204 and round(late[-1])==166452 and f'{need:.2f}'=='366.72' and round(need)==367
assert abs(match[-1]-early[-1])<1e-4 and round(need-200)==167==367-200
assert .5<late[-1]/early[-1]<.56   # "just over halfway": 54.5%
assert 1.8<need/200<1.9            # "nearly twice as much a month": 1.83
assert round(need*360)==132018 and 200*480==96000
AMT=[['three hundred and five thousand pounds','£305,000'],['three hundred and sixty-seven pounds','£367'],['two hundred pounds','£200'],['a hundred and sixty-seven pounds','£167']]
open('figs.js','w').write('const F='+json.dumps(dict(early=[round(x,2) for x in early],late=[round(x,2) for x in late],match=[round(x,2) for x in match],need=need))+',AMT='+json.dumps([[a.split(),b] for a,b in AMT])+';')
print(need,early[-1],late[-1],late[-1]/early[-1],match[-1])
