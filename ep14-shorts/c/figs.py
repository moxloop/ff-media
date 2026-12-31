"""Every figure in E14 Short C, from the hub tab "Brief: E14 rent or buy". Year 1 of the example. Writes figs.js."""
import json
price,dep,rate,term,rent,up=250000,25000,.06,25,1300,.01
L=price-dep;r=rate/12;n=term*12
pm=L*r/(1-(1+r)**-n)
b=L
for _ in range(n):b=b*(1+r)-pm
assert L==225000 and abs(b)<1e-4                     # the payment clears the loan in 25 years
keep=price*up/12;own=pm+keep
assert round(pm,2)==1449.68 and price*up==2500 and round(keep,2)==208.33 and round(own,2)==1658.01
M,U,T,R=round(pm),round(keep),round(own),rent
assert (M,U,T,R)==(1450,208,1658,1300) and M+U==T
g0,g1=round(pm-rent),round(own-rent)
assert (g0,g1)==(150,358) and M-R==g0 and T-R==g1 and g0+U==g1   # rounded figures add up on screen
AMT=[['thirteen hundred pounds','£1,300'],['fourteen hundred and fifty','£1,450'],['a hundred and fifty pounds','£150'],['a hundred and fifty','£150'],['two hundred and eight pounds','£208'],['sixteen hundred and fifty-eight','£1,658'],['three hundred and fifty-eight','£358']]
open('figs.js','w').write('const F='+json.dumps(dict(rent=R,mort=M,up=U,own=T,gap0=g0,gap1=g1))+',AMT='+json.dumps([[a.split(),b] for a,b in AMT],ensure_ascii=False)+';')
print(pm,keep,own,g0,g1)
