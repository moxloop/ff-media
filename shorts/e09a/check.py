"""Every frame: text stays inside the limits, every amount shown is an expected one, balls are drawn to scale."""
import re,os
from playwright.sync_api import sync_playwright
r=.05/12;v=0;val=[0]
for m in range(480):v=v*(1+r)+(200 if m<120 else 0);val.append(v)
gb=lambda x:f'£{round(x):,}';WORTH={gb(x) for x in val};FIX={'£24,000','£138,752','£114,752','£200'};PAID={gb(200*m) for m in range(121)}
H=os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);g=b.new_page();g.goto(f'file://{H}/short.html');g.evaluate('boot()')
    q=g.evaluate('[R(F.paid),R(F.end),RL/S2,R(F.val[120])]');A=[x*x for x in q]
    for a,m in zip(A,(24000,val[480],200*((1+r)**360-1)/r,val[120])):assert abs(a/A[1]-m/val[480])<1e-4
    print('radii',q)
    R=g.evaluate("""()=>{const T=txt,o=[];let L=[];txt=function(s,x,y,z,f=A,c=INK,al='center',w=400){const k=T(s,x,y,z,f,c,al,w),m=X.getTransform(),l=al=='center'?x-k/2:x;L.push([String(s),m.a*l+m.c*y+m.e,m.a*(l+k)+m.c*y+m.e,m.b*x+m.d*y+m.f,X.globalAlpha,z*Math.hypot(m.a,m.b)]);return k};
     for(let f=0;f<Math.round(DUR*30);f++){L=[];draw(f/30);const a=age2(f/30);o.push([f/30,L,a,val(a),paid(a)])}return o}""")
E={};seen=set();mv=None
for t,L,a,wv,pd in R:
    if t>7.04 and t<28:
        assert mv is None or a>=mv-1e-9;mv=a
    for s,l,rr,y,al,z in L:
        if al<.2:continue
        for m in re.findall(r'£[\d,]+',s):
            m=m.rstrip(',');seen.add(m);assert m in FIX or m in (gb(wv),gb(pd)),(t,m)
        if len(s)<4 and s.isdigit():assert 25<=int(s)<=65
        for k,vv,f in(('left',l,min),('right',rr,max),('top',y-z*.52 if y>280 else 999,min),('bottom',y+z*.6,max)):
            if k not in E or f(vv,E[k][0])!=E[k][0]:E[k]=(round(vv),s,round(t,2))
print(len(R),'frames',len(seen),'amounts; all expected',E);assert seen<=FIX|WORTH|PAID and E['left'][0]>=110 and E['right'][0]<=870 and E['top'][0]>=290 and E['bottom'][0]<=1440
