"""Every figure in E11 Short C. ONS, UK, 16 and over, seasonally adjusted, Aug to Oct 2026, released 15 Dec 2026 (thousands). Writes figs.js."""
import json
ALL,SIX,YEAR=1687,921,476    # total; up to 6 months (YBWF); over 12 months (YBWH)
MID=ALL-SIX-YEAR             # over 6 and up to 12 months, by subtraction
g=[round(100*n/ALL) for n in(SIX,MID,YEAR)]
assert MID==290 and g==[55,17,28] and sum(g)==100
assert round(100*(MID+YEAR)/ALL)==45==g[1]+g[2]
AMT=[['fifty-five','55'],['seventeen','17'],['twenty-eight','28'],['forty-five','45']]
open('figs.js','w').write('const F='+json.dumps(dict(g=g,past=g[1]+g[2]))+',AMT='+json.dumps([[a.split(),b] for a,b in AMT])+';')
print(g,[n/ALL*100 for n in(SIX,MID,YEAR)])
