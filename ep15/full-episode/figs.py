"""Episode 15 figures, each worked out two ways (formula, and year by year). Every number voiced or shown is asserted here."""
import math
ex=lambda r:math.log(2)/math.log(1+r/100)
def grow(p,r,n):
    x=p
    for _ in range(n):x+=x*r/100
    assert abs(x-p*(1+r/100)**n)<1e-6*x;return x
first=lambda r:next(n for n in range(1,99) if grow(1,r,n)>=2)
R=lambda x:int(x+.5)
# the rule and the exact answer
assert [round(72/r,1) for r in(2,2.68,3,3.6,4.59,5,6,7.2,9,12,21.48,72)]==[36,26.9,24,20,15.7,14.4,12,10,8,6,3.4,1]
E={r:round(ex(r),1) for r in(2,2.68,3,3.6,4.59,5,6,7.2,9,12,21.48,72)};print(E,'3% to two places',round(ex(3),2))
assert (E[3],E[6],E[9],E[12],E[72])==(23.4,11.9,8.0,6.1,1.3) and 23.4<ex(3)<23.5 and 3.3<72/21.48<3.5<ex(21.48)<3.6
# the hook: £100 each, year by year
assert first(3.6)==20 and first(2.68)==27 and R(grow(100,3.6,20))==203 and R(grow(100,2.68,20))==170 and R(grow(100,2.68,27))==204
# £10,000 at 6%
assert [R(grow(10000,6,n)) for n in(12,24,36)]==[20122,40489,81473]
# the 1% charge
assert R(grow(10000,6,30))==57435 and R(grow(10000,5,30))==43219 and round(14.4-12,1)==2.4
# prices: what £1,000 buys, in £100 baskets
b=1000/grow(100,3.6,20);assert round(b,2)==4.93
# debt
assert [R(grow(1000,21.48,n)) for n in(1,2,3,4)]==[1215,1476,1793,2178]
assert R(grow(10000,72,1))==17200 and round((2**.1-1)*100,2)==7.18
assert 68.9<100*math.log(2)<69.4 and all(72%k==0 for k in(2,3,4,6,8,9,12))
if __name__=='__main__':print('all pass')
