"""Every frame: text stays inside the limits, every amount shown is an expected one, planks are drawn to scale."""
import re
from decimal import Decimal as D
from playwright.sync_api import sync_playwright
jm=D('95.55')*52/12;OK={'£1,800','£95.55'}|{f'£{round(v):,}' for v in(jm,1800-jm,3*(1800-jm))}
print(OK)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);g=b.new_page();g.goto('file:///home/claude/s11a/short.html');g.evaluate('boot()')
    j=g.evaluate('[J/GW,G/GW,PJ.width-80,PG.width-80,GW]');assert abs(j[0]-float(jm/1800))<5e-4 and abs(j[2]/j[4]-j[0])<.003 and abs(j[3]/j[4]-j[1])<.003;print('scale',j)
    R=g.evaluate("""()=>{const T=txt,o=[];let L=[];txt=function(s,x,y,z,f=A,c=INK,al='center',w=400){const k=T(s,x,y,z,f,c,al,w),m=X.getTransform(),l=al=='center'?x-k/2:x;L.push([String(s),m.a*l+m.c*y+m.e,m.a*(l+k)+m.c*y+m.e,m.b*x+m.d*y+m.f,X.globalAlpha,z*m.a]);return k};
     for(let f=0;f<Math.round(DUR*30);f++){L=[];draw(f/30);o.push([f/30,L])}return o}""")
E={};seen=set()
for t,L in R:
    for s,l,r,y,a,z in L:
        if a<.2:continue
        seen|=set(re.findall(r'£[\d,]+(?:\.\d+)?',s))
        for k,v,f in(('left',l,min),('right',r,max),('top',y-z*.52 if y>280 else 999,min),('bottom',y+z*.6,max)):
            if k not in E or f(v,E[k][0])!=E[k][0]:E[k]=(round(v),s,round(t,2))
assert seen<=OK and len(seen)==5,seen
print(len(R),'frames',seen,E);assert E['left'][0]>=110 and E['right'][0]<=870 and E['top'][0]>=290 and E['bottom'][0]<=1440
