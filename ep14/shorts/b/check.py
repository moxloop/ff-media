"""Every frame: only the checked amounts, coins counted, the right side down, and all text inside the limits."""
import re,os
from playwright.sync_api import sync_playwright
import json
H=os.path.dirname(os.path.abspath(__file__));_s=open(H+'/figs.js').read();_F=json.loads(_s[8:_s.index(',AMT=')]);FA,FB=_F['A'],_F['B'];OK={'£250,000','£1,000'}|{'£{:,}'.format(round(v)) for v in sum([[d['buy'],d['rent'],d['val']] for d in FA+FB],[])}|{'£{:,}'.format(abs(round(d['buy'])-round(d['rent']))) for d in FA+FB}|{'£1,300'}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);g=b.new_page();g.goto(f'file://{H}/short.html');g.evaluate('boot()')
    # at every settled moment: whole coins match the yearly figures, the heavier side is down, and each scale tips in its own year
    j=g.evaluate("""(()=>{const o={n:0,bad:[],tip:{}};for(let f=Math.ceil(REW[1]*30)+20;f<DUR*30;f++){const t=f/30;for(const k in S){const c=coins(k,t),d=Math.round(c[0])-Math.round(c[1]),r=S[k].R[st(k,t)],a=tilt(k,t);
      if(Number.isInteger(c[0])&&Number.isInteger(c[1])){o.n++;if(c[0]!==Math.floor(r.buy/1000+.5)||c[1]!==Math.floor(r.rent/1000+.5))o.bad.push([k,t])}
      if(a<-.04&&!(k in o.tip))o.tip[k]=[t,clockY(t)];if(a>0&&k in o.tip)o.bad.push([k,t,'back'])}}
     o.hook=[tilt('A',0)<0,tilt('B',0)<0];return o})()""");print(j);assert not j['bad'] and j['n']>900 and j['hook']==[True,True] and 2<j['tip']['A'][1]<=3 and 9<j['tip']['B'][1]<=10
    # the figures for a year are up when the voice says that year
    assert g.evaluate("[C.w1,C.w2,C.w3,C.w10].map(w=>yearOf(w+.1))")==[1,2,3,10]
    # every coin drawn is counted
    n=g.evaluate("""(()=>{const Q=X,o=[];for(const n of[20,48,46,74,72]){let k=0;X={drawImage(){k++}};pile(n,2);o.push([n,k])}X=Q;return o})()""");assert all(a==b for a,b in n)
    R=g.evaluate("""()=>{const T=txt,o=[];let L=[];txt=function(s,x,y,z,f=A,c=INK,al='center',w=400){const k=T(s,x,y,z,f,c,al,w),m=X.getTransform(),l=al=='center'?x-k/2:al=='right'?x-k:x;L.push([String(s),m.a*l+m.c*y+m.e,m.a*(l+k)+m.c*y+m.e,m.b*x+m.d*y+m.f,X.globalAlpha,z*m.a]);return k};
     for(let f=0;f<Math.round(DUR*30);f++){L=[];draw(f/30);o.push([f/30,L])}return o}""")
E={};seen=set();nums=set()
for t,L in R:
    for s,l,r_,y,a,z in L:
        if a<.2:continue
        seen|={q.rstrip(',') for q in re.findall(r'£[\d,]+',s)};nums|=set(re.findall(r'\d+',s))
        for k,v,f in(('left',l,min),('right',r_,max),('top',y-z*.52 if y>280 else 999,min),('bottom',y+z*.6,max)):
            if k not in E or f(v,E[k][0])!=E[k][0]:E[k]=(round(v),s,round(t,2))
print(len(R),'frames',seen,sorted(nums),E)
assert seen==OK,seen^OK
assert E['left'][0]>=110 and E['right'][0]<=870 and E['top'][0]>=290 and E['bottom'][0]<=1440
