"""Episode 15 Short A figures: formula and year by year. Writes figs.js."""
import json,math
R=lambda x:int(x+.5)
def grow(r):
    v=[100.]
    for n in range(1,31):v.append(v[-1]*(1+r/100));assert abs(v[-1]-100*(1+r/100)**n)<1e-9
    return v
SH,JA=grow(3.6),grow(2.68)
assert round(72/3.6,1)==20 and round(72/2.68,1)==26.9                                          # "about twenty", "about twenty-seven" by the rule
assert round(math.log(2)/math.log(1.036),1)==19.6 and round(math.log(2)/math.log(1.0268),1)==26.2 # exact
assert next(n for n in range(31) if SH[n]>=200)==20 and next(n for n in range(31) if JA[n]>=200)==27 # first whole year at or past double
assert (R(SH[20]),R(JA[20]),R(SH[27]),R(JA[27]))==(203,170,260,204) and R(SH[27]-JA[27])==56==260-204
assert JA[27]/SH[27]<1 and round(JA[27]/SH[27]*100)==79   # doubled savings buy 79% of the shopping they bought at the start
AMT=[['two point six eight per cent','2.68 per cent'],['three point six per cent','3.6 per cent'],['a hundred and seventy pounds','£170'],['a hundred pounds','£100'],['two hundred and sixty pounds','£260'],['twenty years','20 years'],['twenty-seven','27'],['twenty','20']]
open('figs.js','w').write('const F='+json.dumps(dict(rs=3.6,rj=2.68,s20=R(SH[20]),j20=R(JA[20]),s27=R(SH[27]),j27=R(JA[27])))+',AMT='+json.dumps([[a.split(),b] for a,b in AMT])+';')
if __name__=='__main__':print('figures pass',[R(x) for x in SH[::1]][:28],[R(x) for x in JA][:28])
