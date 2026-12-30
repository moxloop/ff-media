"""Every frame: text stays inside the limits, stack heights match the figures, and every pound amount on screen is an expected one."""
import re
from playwright.sync_api import sync_playwright
from figs import P,add
f=lambda n:f'£{round(n):,}'
FIX={'£17,191','£2,456','£2,400','£56','£200'};POTS={25+y:f(P[y]) for y in range(1,41)}
def scale(g):
    H,co,nc,cn=g.evaluate('[H,CO,NC,CN.length]');assert len(H)==40 and nc==cn==86
    for h,a in zip(H,add):assert abs(h/co*200-a)<.02
    print('40 stacks to scale, 86 coins fall')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);g=b.new_page();g.goto('file:///home/claude/e09c/build/short.html');g.evaluate('boot()');scale(g)
    R=g.evaluate("""()=>{const T=txt,o=[];let L=[];txt=function(s,x,y,z,f=A,c=INK,al='center',w=400){const k=T(s,x,y,z,f,c,al,w),m=X.getTransform(),l=al=='center'?x-k/2:al=='right'?x-k:x;L.push([String(s),m.a*l+m.c*y+m.e,m.a*(l+k)+m.c*y+m.e,m.b*x+m.d*y+m.f,X.globalAlpha,z*m.a]);return k};
     for(let f=0;f<Math.round(DUR*30);f++){L=[];draw(f/30);o.push([f/30,L])}return o}""")
E={};seen=set();nums=set()
for t,L in R:
    V=[q for q in L if q[4]>=.02 and q[5]>1]
    has=lambda x:[q for q in V if q[0]==x]
    assert not(has('start at 26') and has('£305,204')) and not(has('start at 25') and has('£288,013') and has('pot at 65')),('tag and pot disagree',t)
    for a in has('age 65'):
        for q in V:
            if q[0] in('£17,191','gone: the last year','the last year adds'):assert q[3]-q[5]*.6>a[3]+22 or q[3]+q[5]*.6<a[3]-22,('labels overlap',t,q)
    assert not has('General information, not financial advice') or t>33.9 or has('1 coin = £200. Investments can fall.')
    age=[int(q[0][7:]) for q in L if q[0].startswith('pot at ')]
    for q in L:
        for m in re.findall(r'£[\d,]*\d',q[0]):
            ok=m in FIX or (age and m==POTS[age[0]]) or (age==[65] and m==f(P[39]) and any(x[0]=='£2,400 less paid in' for x in L));assert ok,(t,q)
for t,L in R:
    for s,l,r_,y,a,z in L:
        if a<.2:continue
        seen|=set(re.findall(r'£[\d,]+(?:\.\d+)?',s));nums|=set(re.findall(r'\d+',s))
        for k,v,f in(('left',l,min),('right',r_,max),('top',y-z*.52 if y>280 else 999,min),('bottom',y+z*.6,max)):
            if k not in E or f(v,E[k][0])!=E[k][0]:E[k]=(round(v),s,round(t,2))
print(len(R),'frames',seen,sorted(nums),E);assert E['left'][0]>=110 and E['right'][0]<=870 and E['top'][0]>=290 and E['bottom'][0]<=1440
