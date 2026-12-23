"""Episode 6 Short B: re-runs every figure. python3 figs.py"""
P,R,N=1500,.2509,12          # Bank of England quoted card rate, series IUMCCTL, 30 Nov 2026
i=(1+R)**(1/N)-1;m=P*i/(1-(1+i)**-N);b=P
for _ in range(N):b=b*(1+i)-m
assert abs(b)<1e-6
print('Monthly rate %.4f%%, payment %.2f, total %.2f, interest %.2f'%(i*100,m,m*N,m*N-P));print('12 x 140.82 =',round(12*140.82,2))
assert round(m,2)==140.82 and round(m)==141 and round(m*N)==1690==round(12*140.82) and round(m*N-P)==190 and 10*m<P<11*m
S=.0268;j=(1+S)**(1/N)-1;leave=P*(1+S);f=0   # easy-access average, start of Dec 2026: 1,500 left alone, against taken out and refilled at 125 a month
for _ in range(N):f=f*(1+j)+125
print('Savings interest missed while refilling: %.2f'%(leave-f));assert round(leave-f)==22
