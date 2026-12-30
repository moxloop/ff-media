"""Episode 13 figures. Every figure worked out two ways (year by year, and by formula). Writes figs.json, figs.js."""
import json
P0=250000.;INF=.025
def run(start,ret=None,g=.05,pot=P0,last=100):
    """income at the start of each year, the rest grows, income then rises. Returns run-out age (None = past `last`) and yearly rows"""
    ret=ret or [];age=65;w=start;i=0;rows=[]
    while age<=last:
        if pot<w-1e-9:rows.append(dict(age=age,pot=pot,inc=w,paid=0));return age,rows
        r=ret[i] if i<len(ret) else g;after=pot-w;end=after*(1+r);rows.append(dict(age=age,pot=pot,inc=w,after=after,grow=end-after,end=end,paid=1));pot=end;w*=1+INF;age+=1;i+=1
    return None,rows
def closed(start,g):
    """pot before the income at age 65+n: P(1+g)^n - W(1+g)((1+g)^n-(1+i)^n)/(g-i)"""
    for n in range(36):
        pot=P0*(1+g)**n-start*(1+g)*((1+g)**n-(1+INF)**n)/(g-INF)
        if pot<start*(1+INF)**n:return 65+n
BAD=[-.2,-.1]
grid={w:[run(w,g=g)[0] for g in(.03,.05,.07)] for w in(10000,12500,15000,20000)}
assert grid=={10000:[91,None,None],12500:[85,91,None],15000:[82,85,93],20000:[77,79,82]}
assert all(closed(w,g)==a for w in grid for g,a in zip((.03,.05,.07),grid[w]))
st,S=run(15000);e,E=run(15000,BAD);l,L=run(15000,[.05]*15+BAD);assert (st,e,l)==(85,78,84)
assert run(15000,pot=187500.)[0]==79
inc80=15000*1.025**15;assert round(inc80)==21724 and abs(S[15]['inc']-inc80)<1e-6
assert abs((250000-15000)*.05-11750)<1e-6
D=dict(grid={str(k):v for k,v in grid.items()},S=S,E=E,L=L,W20=run(20000)[1],W12=run(12500)[1],W10=run(10000,g=.03)[1],inc80=inc80,total=sum(r['inc'] for r in S if r['paid']),pot67=[S[2]['pot'],E[2]['pot']],pot82=[S[17]['pot'],L[17]['pot']])
json.dump(D,open('figs.json','w'));open('figs.js','w').write('const F='+json.dumps(D)+';')
if __name__=='__main__':
    for r in S:print({k:round(v) for k,v in r.items()})
    print('67',D['pot67'],'82',D['pot82'],'total',D['total']);print([round(r['pot']) for r in E]);print([round(r['pot']) for r in L]);print('20k total',sum(r['inc'] for r in D['W20'] if r['paid']),'12.5k',sum(r['inc'] for r in D['W12'] if r['paid']))
    # share of income already paid by 80 on the steady plan
    print('paid by 80',sum(r['inc'] for r in S[:15]),'all pass')
