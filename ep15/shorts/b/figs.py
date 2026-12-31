"""Episode 15 Short B figures: formula and year by year. Writes figs.js."""
import json,math
R=lambda x:int(x+.5)
def grow(gain,charge,n):   # charge taken as 1% points off the growth: 6% less 1% leaves 5%
    v=10000.
    for _ in range(n):v=v+v*gain/100-v*charge/100
    assert abs(v-10000*(1+(gain-charge)/100)**n)<1e-6;return v
at=lambda r,y:10000*(1+r/100)**y
assert round(72/6,1)==12.0 and round(72/5,1)==14.4 and round(72/5-72/6,1)==2.4                          # the rule: "about", "over two years"
ex=lambda r:math.log(2)/math.log(1+r/100)
assert round(ex(6),1)==11.9 and round(ex(5),1)==14.2 and 2<ex(5)-ex(6)<2.4                                # exact: still over two years
assert all(2*k<k*(ex(5)-ex(6)) for k in range(1,6))                                                       # and so for every doubling
assert (R(grow(6,0,12)),R(grow(6,1,12)))==(20122,17959) and (R(at(6,14.4)),R(at(5,14.4)))==(23142,20190)
A30,B30=grow(6,0,30),grow(6,1,30);assert (R(A30),R(B30))==(57435,43219) and R(A30-B30)==14215 and round(A30-B30,-3)==14000 and round(A30-B30,-2)==14200
assert (int(A30//100),int(B30//100))==(574,432) and (int(at(6,12)//100),int(at(5,14.4)//100))==(201,201)  # coins: a full jar is 200
AMT=[['six per cent','6 per cent'],['one per cent','1 per cent'],['ten thousand pounds','£10,000'],['fourteen point four','14.4'],['thirty years','30 years'],['fifty-seven thousand pounds','£57,000'],['forty-three thousand pounds','£43,000'],['fourteen thousand pounds','£14,000'],['twelve','12']]
open('figs.js','w').write('const F='+json.dumps(dict(ra=6,rb=5,a30=R(A30),b30=R(B30),less=14200))+',AMT='+json.dumps([[a.split(),b] for a,b in AMT])+';')
if __name__=='__main__':print('figures pass')
