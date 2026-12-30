"""Every frame: text inside the limits, only expected amounts and ages, and the wax drawn to scale with the figures."""
import re,os
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));OK={'£250,000','£15,000','£64,262','£47,000','£25,972','£20,142','£64,000','£26,000'}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);g=b.new_page();g.goto(f'file://{H}/short.html');g.evaluate('boot()')
    # candle heights at whole ages match the yearly figures; candles only shrink after the rewind; each goes out at its age
    j=g.evaluate("""(()=>{const o={bad:0,out:{},n:0};let pa=1e9,pb=1e9;for(let f=Math.ceil(REW[1]*30);f<DUR*30;f++){const t=f/30,a=pot('A',t),b=pot('B',t);if(a>pa+1e-6||b>pb+1e-6)o.bad++;pa=a;pb=b;for(const k of'AB')if(t>C.pay&&!lit(k,t)&&!(k in o.out))o.out[k]=[t,age(t)]}
     for(const[s,e,p,q]of LEGS)for(let a=p;a<q;a++){const t=mix(s,e,(a-p)/(q-p))+1e-7;for(const k of'AB'){const r=F[k][a-65];if(r&&a<END[k]){o.n++;if(Math.abs(pot(k,t)-r.pot)>60){o.bad++;console.log(k,a)}}}}
     o.end=[pot('A',40),pot('B',40)];return o})()""");print(j);assert j['bad']==0 and j['n']>=30 and abs(j['out']['A'][1]-78)<.35 and abs(j['out']['B'][1]-84)<.1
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
