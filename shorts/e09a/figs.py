"""Every figure in E09 Short A, worked out from the example. Writes figs.js (including the month-by-month value)."""
import json
PM,RATE=200,.05/12          # £200 at each month end; example 5% a year after fees, added monthly (rate/12)
v=0;val=[0]
for m in range(1,481):
    v=v*(1+RATE)+(PM if m<=120 else 0);val.append(v)      # paid 25 to 35, then nothing
fv=lambda n:PM*((1+RATE)**n-1)/RATE
early,late=fv(480),fv(360);end=val[480]
assert PM*120==24000 and round(end)==138752 and round(val[120])==31056
assert round(early)==305204 and round(late)==166452 and round(early-late)==138752   # two people who save the same from 35 differ by exactly this ball
growth=round(end)-24000;assert growth==114752
open('figs.js','w').write('const F='+json.dumps(dict(paid=24000,end=round(end),growth=growth,late=late,val=[round(x,4) for x in val]))+';')
print(end,val[120],late,growth)
