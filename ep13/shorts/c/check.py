"""Every frame: text inside the limits, only expected amounts, amount matches age, price line and coins to scale, drawn counts right."""
import re,os
from playwright.sync_api import sync_playwright
from figs import inc
H=os.path.dirname(os.path.abspath(__file__));f=lambda n:f'£{round(n):,}'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);g=b.new_page();g.goto(f'file://{H}/short.html');I=g.evaluate('boot()')
    R=g.evaluate("""()=>{const T=txt,o=[];let L=[];txt=function(s,x,y,z,f=A,c=INK,al='center',w=400){const k=T(s,x,y,z,f,c,al,w),m=X.getTransform(),l=al=='center'?x-k/2:al=='right'?x-k:x;L.push([String(s),m.a*l+m.c*y+m.e,m.a*(l+k)+m.c*y+m.e,m.b*x+m.d*y+m.f,X.globalAlpha,z*m.a]);return k};
     for(let f=0;f<Math.round(DUR*30);f++){L=[];const t=f/30;draw(t);const y=yrs(t);o.push([t,L,count(t),y,(BASE-yOf(price(y[0])))/CO*1000,C.full])}return o}""")
E={};amts=set();ages={65+i:f(v) for i,v in enumerate(inc)}
for t,L,n,(y,yi),line,full in R:
    k=int(y);want=inc[15] if k>=15 else inc[k]+(inc[k+1]-inc[k])*(y-k);assert abs(line-want)<.01,(t,line,want)   # the line is drawn at the price
    S=[q[0] for q in L]
    if t<full:
        age=[int(s[4:]) for s in S if re.fullmatch(r'AGE \d+',s)];assert age==[65+yi],(t,age)
        i=S.index('a year');assert S[i-1]==ages[age[0]],(t,S[i-1],age)                                                 # machine price = that age's amount
        if n:assert ('21.7 coins' if n==22 else f"{n} coin{'s' if n>1 else ''}") in S,(t,n)
        if '£6,724' in S:assert age==[80]
    for s,l,r,yy,a,z in L:
        if a<.2 or z<2:continue
        for m in re.findall(r'£[\d,]*\d',s):amts.add(m);assert m in set(ages.values())|{'£6,724','£1,000'},(t,s)
        for k2,v,h in(('left',l,min),('right',r,max),('top',yy-z*.52 if yy>280 else 999,min),('bottom',yy+z*.6,max)):
            if k2 not in E or h(v,E[k2][0])!=E[k2][0]:E[k2]=(round(v),s,round(t,2))
print(len(R),'frames',len(amts),'amounts',E,I['capX'],'length',I['DUR'])
assert E['left'][0]>=110 and E['right'][0]<=870 and E['top'][0]>=290 and E['bottom'][0]<=1440 and I['DUR']<=45
