"""Every figure in E13 Short C. Example: £15,000 a year at 65, rising 2.5% a year with prices, so 15 rises by 80. Writes figs.js."""
import json
from decimal import Decimal as D
inc=[15000.]
for _ in range(15):inc.append(inc[-1]*1.025)          # year by year, 65..80
assert abs(inc[15]-15000*1.025**15)<1e-6 and abs(float(D(15000)*D('1.025')**15)-inc[15])<1e-6   # by formula, twice
assert len(inc)==16 and round(inc[15])==21724 and round(inc[15]-15000)==6724
assert 6.7<(inc[15]-15000)/1000<6.75                   # "nearly seven more" coins of £1,000
assert inc[14]<21500<inc[15]                           # 80 is the first age needing more than 21.5 coins
steps=[b-a for a,b in zip(inc,inc[1:])];assert steps==sorted(steps) and round(steps[0])==375 and round(steps[-1])==530   # each rise is bigger than the last
AMT=[['twenty-one thousand seven hundred and twenty-four pounds','£21,724'],['fifteen thousand pounds','£15,000'],['a thousand pounds','£1,000'],['two and a half per cent','2.5 per cent'],['sixty-five','65'],['eighty','80']]
open('figs.js','w').write('const F='+json.dumps(dict(inc=inc,more=6724))+',AMT='+json.dumps([[a.split(),b] for a,b in AMT],ensure_ascii=False)+';')
if __name__=='__main__':print([round(x) for x in inc],[round(s) for s in steps])
