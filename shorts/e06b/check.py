"""Steps through every frame: needle, total and month must agree; assumptions show whenever figures do; text stays in the safe area. python3 check.py"""
import os,re,json
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));i=(1.2509)**(1/12)-1;PAY=1500*i/(1-(1+i)**-12)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);g=b.new_page();g.goto(f'file://{H}/short.html');I=g.evaluate('boot()')
    R=g.evaluate("""()=>{const T=txt,o=[],bad={};let L=[];txt=function(s,x,y,z,f=A,c=INK,al='center',w=400){const k=T(s,x,y,z,f,c,al,w),m=X.getTransform(),q=al=='center'?[x-k/2,x+k/2]:[x,x+k];const Y=m.b*x+m.d*y+m.f,l=m.a*q[0]+m.c*y+m.e,r=m.a*q[1]+m.c*y+m.e;L.push([String(s),+X.globalAlpha.toFixed(2),Math.hypot(m.a,m.b)*z]);if(l<110||r>870||Y>1440||(Y<290&&Y>240)){const e=bad[s]=bad[s]||[draw.t,draw.t,l,r,Y];e[1]=draw.t;e[2]=Math.min(e[2],l);e[3]=Math.max(e[3],r)}return k};
      for(let f=0;f<Math.round(DUR*30);f++){L=[];const t=draw.t=f/30;draw(t);o.push([f,NEEDLE,L])}return{o,bad,ST,SW,end:C.end}}""")
n=0;seen=set();first=None;gap=[]
for f,v,L in R['o']:
    t=f/30
    if t>=R['end']-.17:continue
    S=[l[0] for l in L];tot='£{:,}'.format(int(v+.5));assert tot in S,(f,v,S)
    m=[int(s[6:]) for s in S if re.fullmatch(r'MONTH \d+',s)]
    if m:m=m[0];seen.add(m);assert PAY*(m-1)-1e-6<=v<=PAY*m+1e-6,(f,m,v)
    if '£1,690' in S or '£1,690 ON A CARD' in S:first=first or t
    e=[l for l in L if l[0].startswith('Example')];assert e and e[0][2]>=33,(f,e)
    if e[0][1]<.99:gap.append(f)
    n+=1
assert seen==set(range(1,13)) and first>=R['ST'][11]
ticks=[e[1] for e in I['EV'] if e[0]=='tick'];assert max(t for t in ticks if t<15)<R['SW'][1]
print(n,'frames agree; months seen',sorted(seen),'; first £1,690 at',round(first,2),'s, last payment starts',round(R['ST'][11],2));print('assumption changeover frames:',len(gap));print('outside safe area:',json.dumps(R['bad'],ensure_ascii=False));print('caption width',I['capX'])
