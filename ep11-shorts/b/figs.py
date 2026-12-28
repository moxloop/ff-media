"""Every figure in E11 Short B, worked out from the source rates. Writes figs.js."""
import json
BILL=1800        # example, same as Episode 11
RATE=.2509       # Bank of England quoted credit card rate IUMCCTL, as used in the Episode 11 brief
gap=3;saved=1;borrow=(gap-saved)*BILL
r=(1+RATE)**(1/12)-1;pay=borrow*r/(1-(1+r)**-12)
bal=borrow                       # month-by-month check of the payment formula
for _ in range(12):bal=bal*(1+r)-pay
assert abs(bal)<1e-6
back=12*pay;extra=back-borrow
assert gap*BILL==5400 and borrow==3600
assert round(pay)==338 and round(back)==4056==12*round(pay) and round(extra)==456==round(back)-borrow
assert abs(back/BILL-2.25)<.005  # "about two and a quarter" months of bills: 2.253
AMT=[['fifty-four hundred pounds','£5,400'],['thirty-six hundred pounds','£3,600'],['three hundred and thirty-eight pounds','£338'],['four hundred and fifty-six pounds','£456']]
open('figs.js','w').write('const F='+json.dumps(dict(bill=BILL,total=gap*BILL,borrow=borrow,pay=round(pay),back=round(back),extra=round(extra),payEx=pay,backEx=back))+',AMT='+json.dumps([[a.split(),b] for a,b in AMT])+';')
print(pay,back,extra,back/BILL)
