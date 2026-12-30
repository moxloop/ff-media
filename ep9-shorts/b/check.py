"""Every frame: text stays inside the limits, every amount shown is an expected one, card and payments are drawn to scale."""
import re
from playwright.sync_api import sync_playwright
SPEC=dict(ok={'£200','£367','£167','£305,204','£166,452','£305,000'},n=6)
def scale(g):
    j=g.evaluate('[BIG*BIG*200,val(F.match,360)/TOP,val(F.late,360)/TOP,F.need]');assert abs(j[0]-j[3])<1e-6 and abs(j[1]-1)<1e-7 and abs(j[2]-.545379)<1e-5
    # both trees are drawn from the pot values, frame by frame, and never pass the line
    h=g.evaluate('(()=>{const o=[];for(let t=0;t<DUR;t+=1/30){const m=(age(t)-25)*12;o.push(val(F.early,m)/TOP,val(LATE(t),m-120)/TOP)}return Math.max(...o)})()');assert h<=1+1e-9
    print('can face area, monthly',j[0],'late/early',j[2])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);g=b.new_page();g.goto('file:///home/claude/e09b/s09b/short.html');g.evaluate('boot()');scale(g)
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
