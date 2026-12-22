"""Episode 6: re-runs every figure in the full video. python3 figs_full.py"""
import math
SAV,CARD=.0268,.2509          # Moneyfacts, Dec 2026 / Bank of England IUMCCTL, 30 Nov 2026
m=(1+CARD)**(1/12)-1;s=0
for k in range(12): s=s*(1+SAV/12)+200
o=[(3000-200*k)*m for k in range(15)];p=1500*m/(1-(1+m)**-12)
def show(a,b): print(f'{a:<62}{b}')
print('OPENING (approved)')
show('£200 a month saved for a year earns',round(s-2400,2));show('£3,000 card, interest in a year',round(3000*m*12,2))
show('£1,000 for a year: savings / 5% mortgage / card / match',(1000*SAV,1000*.05,1000*CARD,1000))
show('£1,500 repair on a card: monthly, total',(round(p,2),round(12*p,2)));show('Leak in month 1 / month 12',(round(o[0]),round(o[11])))
show('First-year interest paying £200 off a month',round(sum(o[:12]),2));show('Buffer months / card months',(math.ceil(1500/200),3000//200))
print('REST OF THE EPISODE')
show('Years for £100 to double at 2.68%',round(math.log(2)/math.log(1+SAV),2))
show('£100 at 2.68% after 1, 2, 5, 10, 26 years',[round(100*(1+SAV)**n) for n in(1,2,5,10,26)])
show('£100 a month for a year, then matched',(100*12,100*12*2));show('Essentials: 3 and 6 months at £1,500',(4500,9000))
show('Months from one month of essentials to three',(4500-1500)/200);show('Month the buffer, card and three-month fund are done',(8,8+15,8+15+15))
show('£1,000 off a 5% mortgage, a year',1000*.05);show('Coins out per coin in, 25.09 against 2.68',round(25.09/2.68,2))
for fl in(5,10,25):
    b=3000;n=0
    while b>.01: i=b*m;b=b+i-min(b+i,max(fl,i+.01*b));n+=1
    show(f'"Can take decades": years at 1% + interest, £{fl} floor',round(n/12,1))
print('MONEY SAVED, AS DRAWN (the buffer is month one of the tank, so its £1,500 moves in; it is never counted twice)')
for mo in(8,23,24,38,44):
    b=1500 if mo<=23 else 0; t=0 if mo<=23 else 1500+200*(mo-23)
    show(f'Month {mo}: bucket / tank / total / months of essentials',(b,t,b+t,round((b+t)/1500,2)))
