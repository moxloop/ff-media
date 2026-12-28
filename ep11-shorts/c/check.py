"""Every frame: text stays inside the limits, 100 people drawn, 55, 17 and 28 on their steps, counts on screen are expected ones."""
import re
from playwright.sync_api import sync_playwright
SPEC=dict(ok=set(),n=0)
def scale(g):
    j=g.evaluate('[PEO.length,...[0,1,2].map(q=>PEO.filter(p=>p.g===q).length),new Set(PEO.map(p=>Math.round(p.x1/4)+"/"+Math.round(p.y1/8))).size]');assert j[:4]==[100,round(92100/1687),round(29000/1687),round(47600/1687)] and j[4]>=95;print('people',j)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);g=b.new_page();g.goto('file:///home/claude/s11c/short.html');g.evaluate('boot()');scale(g)
    R=g.evaluate("""()=>{const T=txt,o=[];let L=[];txt=function(s,x,y,z,f=A,c=INK,al='center',w=400){const k=T(s,x,y,z,f,c,al,w),m=X.getTransform(),l=al=='center'?x-k/2:al=='right'?x-k:x;L.push([String(s),m.a*l+m.c*y+m.e,m.a*(l+k)+m.c*y+m.e,m.b*x+m.d*y+m.f,X.globalAlpha,z*m.a]);return k};
     for(let f=0;f<Math.round(DUR*30);f++){L=[];draw(f/30);o.push([f/30,L])}return o}""")
E={};seen=set();nums=set()
for t,L in R:
    for s,l,r_,y,a,z in L:
        if a<.2:continue
        seen|=set(re.findall(r'£[\d,]+(?:\.\d+)?',s));nums|=set(re.findall(r'\d+',s))
        for k,v,f in(('left',l,min),('right',r_,max),('top',y-z*.52 if y>280 else 999,min),('bottom',y+z*.6,max)):
            if k not in E or f(v,E[k][0])!=E[k][0]:E[k]=(round(v),s,round(t,2))
assert seen<=SPEC['ok'] and len(seen)==SPEC['n'],seen
print(len(R),'frames',seen,sorted(nums),E);assert E['left'][0]>=110 and E['right'][0]<=870 and E['top'][0]>=290 and E['bottom'][0]<=1440
