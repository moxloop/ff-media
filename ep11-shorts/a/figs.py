"""Every figure in E11 Short A, worked out from the source rates. Writes figs.js."""
import json
BILL=1800        # example, same as Episode 11
JSA=95.55        # gov.uk, New Style Jobseeker's Allowance, 25 or over, a week, up to 182 days (read 28 Dec 2026)
jm=JSA*52/12;left=BILL-jm
assert round(jm,2)==414.05 and round(jm)==414
assert round(left)==1386 and round(jm)+round(left)==BILL
assert .20<jm/BILL<.25            # "less than a quarter": 23.0%
assert round(3*left)==4158==3*round(left)
assert 3<=182/7*12/52             # three months sits inside the 182-day limit
open('figs.js','w').write('const F='+json.dumps(dict(bill=BILL,jsa=round(jm),left=round(left),share=jm/BILL,three=round(3*left)))+';')
print(jm,left,jm/BILL,3*left)
