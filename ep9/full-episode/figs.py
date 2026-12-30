# Every figure in Episode 9, worked out two ways. £200 at each month end, monthly rate 5%/12, no tax. Writes figs.js
import json
def pot(n,p=200,a=.05):return p*((1+a/12)**n-1)/(a/12)
def loop(n,p=200,a=.05,x=0):
    for _ in range(n):x=x*(1+a/12)+p
    return x
Y=[pot(12*k) for k in range(41)]
for k in range(41):assert abs(Y[k]-loop(12*k))<1e-6
e,l=Y[40],Y[30];gap=e-l;assert (round(e),round(l),round(gap))==(305204,166452,138752)
alone=[loop(0,0,.05,0)]+[Y[10]*(1+.05/12)**(120*j) for j in range(4)];assert abs(alone[4]-gap)<1e-6   # the first ten years, left alone, ARE the gap
assert [round(q) for q in alone[1:]]==[31056,51150,84245,138752] and [round(Y[10*j+10]-Y[10*j]) for j in range(4)]==[31056,51150,84245,138752]
g=[Y[k]-Y[k-1]-2400 for k in range(1,41)];assert round(g[0])==56 and round(g[39])==14791 and round(Y[40]-Y[39])==17191
assert round(g[39]/g[0])==265
c=e/(pot(360)/200);assert round(c,2)==366.72 and round(c)==367 and round(360*c)==132018 and abs(loop(360,c)-e)<1e-6
assert round(Y[20])==82207 and Y[20]-Y[10]>Y[10] and 1.19<l/gap<1.21 and 5.7<gap/24000<5.8
g3=pot(480,200,.03)-pot(360,200,.03);g7=pot(480,200,.07)-pot(360,200,.07);assert (round(g3),round(g7))==(68665,280968)
real=e/1.02**40;assert round(real,-3)==138000
F=dict(Y=[round(y,2) for y in Y],g=[round(x,2) for x in g],gap=gap,alone=[24000]+alone[1:],catch=round(c,2),catchTot=360*c,g3=g3,g7=g7,real=real)
open('figs.js','w').write('const F='+json.dumps(F)+';');json.dump(F,open('figs.json','w'));print('all figures agree',round(real),c)
