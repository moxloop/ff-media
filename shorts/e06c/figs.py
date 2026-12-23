"""Episode 6 Short C: re-runs every figure. python3 figs.py"""
from math import log
R=.0268   # Moneyfacts average easy access, start Dec 2026
p=100*(1+R)**26;print('GBP 100 after 26 years:',round(p,2));print('Years to double exactly:',round(log(2)/log(1+R),2));print('Interest:',round(p-100,2),' short of 200 by',round(200-p,2))
print('Full match, one payday:',100+100)
assert round(p)==199 and round(p-100)==99 and round(200-p)==1 and 26<log(2)/log(1+R)<27
