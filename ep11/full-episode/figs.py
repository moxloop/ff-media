# Episode 11: every figure on the key pictures, worked out from the source rates (all re-checked 28 Dec 2026).
import json
BILL,SAVE=1800,200
CARD=25.09   # Bank of England IUMCCTL, 30 Nov 2026
SAV=2.68     # Moneyfacts average easy access, start of Dec 2026
CPI=3.6      # ONS, 12 months to Nov 2026
JSA=95.55    # gov.uk, New Style JSA, 25 or over, a week, up to 182 days
U=dict(all=1687,upto6=921,six12=290,over12=476) # ONS MGSC, YBWF, YBWG, YBWH, Aug-Oct 2026, thousands
SHORT=42     # FCA Financial Lives 2024
assert U['upto6']+U['six12']+U['over12']==U['all']
p=[round(100*U[k]/U['all']) for k in('upto6','six12','over12')];assert p==[55,17,28] and sum(p)==100
r=(1+CARD/100)**(1/12)-1;L=2*BILL;pay=L*r/(1-(1+r)**-12);intr=12*pay-L
b=L
for i in range(12): b=b*(1+r)-pay
assert abs(b)<1e-6 and round(pay)==338 and round(intr)==456
jm=JSA*52/12;assert round(jm)==414
sp=3*BILL;earn=sp*SAV/100;need=sp*CPI/100;assert (round(earn),round(need))==(145,194)
F=dict(bill=BILL,short=SHORT,split=p,loan=L,pay=round(pay),interest=round(intr),jsa=jm,jsaShare=jm/BILL,left=round(BILL-jm),spare=sp,earn=round(earn),need=round(need),
  lasts=[round(min(n*BILL/(BILL-jm),(n*BILL+JSA*26)/BILL),1) for n in(1,3,6)]  # JSA stops after 26 weeks
  ,save=[n*BILL/SAVE for n in(1,3,6)])
assert F['lasts']==[1.3,3.9,7.4] and F['save']==[9,27,54]
print(F,'pay %.2f interest %.2f earn %.2f need %.2f gap %.2f real %.2f'%(pay,intr,earn,need,need-earn,sp-sp*(1+SAV/100)/(1+CPI/100)))
open('figs.js','w').write('const F='+json.dumps(F)+';')
