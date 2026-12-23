"""Episode 6 Short A: re-runs every figure. python3 figs.py"""
SAV,CARD=.0268,.2509   # Moneyfacts average easy access, start Dec 2026 / Bank of England IUMCCTL, 30 Nov 2026
m=(1+CARD)**(1/12)-1;card=3000*m*12;sav=3000*SAV
print('Savings interest, £3,000 for a year:',round(sav,2));print('Card interest, £3,000 owed all year, interest paid monthly:',round(card,2));print('Card / savings:',round(card/sav,2))
print('Nothing paid on the card instead (not used in the Short):',round(3000*CARD,2))
assert round(sav)==80 and round(card)==678 and card/sav>8
