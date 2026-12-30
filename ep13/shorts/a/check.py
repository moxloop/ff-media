"""Every frame: text stays inside the limits, every amount shown is an expected one, card and payments are drawn to scale."""
import re
from playwright.sync_api import sync_playwright
SPEC=dict(ok={'£250,000','£20,000','£15,000','£12,500'},n=4)
import sys;sys.argv=['x']
from figs import run,INC
def scale(g):
    # the water drawn in every frame matches the pot worked out in figs.py; stream width and tap opening follow the income
    o=g.evaluate('(()=>{const o=[];for(let t=0;t<C.full;t+=1/30)if(second(t))o.push([age(t),...[0,1,2].map(j=>lvl(pot(j,t))/FULLH)]);return o})()')
    for a,*L in o:
        for w,l in zip(INC,L):
            n,R,f=run(w);m=a-65;k=len(R)-1;v=R[-1]*(1-min(1,max(0,(m-k)/f))) if m>=k else R[int(m)]+(R[int(m)+1]-R[int(m)])*(m-int(m))
            assert abs(v/250000-l)<1e-4,(a,w,v,l)
    for j,(w,n) in enumerate(zip(INC,(79,85,91))):
        t=g.evaluate(f'RUN[3+{j}][1]');assert int(g.evaluate(f'age({t}-1e-4)'))==n and g.evaluate(f'pot({j},{t})')<1
    assert abs(g.evaluate('TK(0)**2/TK(2)**2')-1.6)<1e-9
    print(len(o),'frames of water match the sums')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);g=b.new_page();g.goto('file:///home/claude/e13a/b/short.html');g.evaluate('boot()');scale(g)
    R=g.evaluate("""()=>{const T=txt,o=[];let L=[];txt=function(s,x,y,z,f=A,c=INK,al='center',w=400){const k=T(s,x,y,z,f,c,al,w),m=X.getTransform(),l=al=='center'?x-k/2:al=='right'?x-k:x;L.push([String(s),m.a*l+m.c*y+m.e,m.a*(l+k)+m.c*y+m.e,m.b*x+m.d*y+m.f,X.globalAlpha,z*m.a]);return k};
     for(let f=0;f<Math.round(DUR*30);f++){L=[];draw(f/30);o.push([f/30,L])}return o}""")
E={};seen=set();nums=set()
for t,L in R:
    for s,l,r_,y,a,z in L:
        if a<.2:continue
        seen|={q.rstrip(',') for q in re.findall(r'£[\d,]+',s)};nums|=set(re.findall(r'\d+',s))
        for k,v,f in(('left',l,min),('right',r_,max),('top',y-z*.52 if y>280 else 999,min),('bottom',y+z*.6,max)):
            if k not in E or f(v,E[k][0])!=E[k][0]:E[k]=(round(v),s,round(t,2))
assert seen<=SPEC['ok'] and len(seen)==SPEC['n'],seen
print(len(R),'frames',seen,sorted(nums),E);assert E['left'][0]>=110 and E['right'][0]<=870 and E['top'][0]>=290 and E['bottom'][0]<=1440
