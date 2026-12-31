"""Every frame: text inside the limits, needle angles match the amounts, every pound amount on screen is expected, and the captions are complete."""
import re,os,math
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__))
FIX={'£1,300','£1,450','£1,658','£208','£150','£358','£500','£1,000','£250,000','£25,000','£225,000'}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);g=b.new_page();g.goto(f'file://{H}/short.html');g.evaluate('boot()')
    HIT,DUR,C=g.evaluate('[HIT,DUR,C]')
    R=g.evaluate("""()=>{const T=txt,o=[];let L=[];txt=function(s,x,y,z,f=A,c=INK,al='center',w=400){const k=T(s,x,y,z,f,c,al,w),m=X.getTransform(),l=al=='center'?x-k/2:al=='right'?x-k:x;L.push([String(s),m.a*l+m.c*y+m.e,m.a*(l+k)+m.c*y+m.e,m.b*x+m.d*y+m.f,X.globalAlpha,z*m.a]);return k};
     for(let f=0;f<Math.round(DUR*30);f++){L=[];draw(f/30);o.push([f/30,L,amount(f/30,-1),amount(f/30,1),ang(amount(f/30,1))*180/Math.PI])}return o}""")
E={};seen=set()
for t,L,l,r,a in R:
    assert abs(a-(-150+r/2000*300))<1e-6
    if 1.6<t<HIT:assert round(l)==1300 and round(r)==1450,(t,l,r)
    if t>HIT+2.2:assert r==1658
    moving=HIT<=t<=HIT+.45
    for s,x0,x1,y,al,z in L:
        if al<.2 or z<2:continue
        for m in re.findall(r'£[\d,]*\d',s):
            seen.add(m) if m in FIX else None
            assert m in FIX or moving and 1450<=int(m[1:].replace(',',''))<=1658,(t,s)
        if y>280:
            for k,v,f in(('left',x0,min),('right',x1,max),('top',y-z*.52,min),('bottom',y+z*.6,max)):
                if k not in E or f(v,E[k][0])!=E[k][0]:E[k]=(round(v),s,round(t,2))
assert seen>=FIX,FIX-seen
print(len(R),'frames, length',DUR,'hit',HIT,sorted(seen),E)
assert E['left'][0]>=110 and E['right'][0]<=870 and E['top'][0]>=290 and E['bottom'][0]<=1440 and DUR<=45
