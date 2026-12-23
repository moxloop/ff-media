"""Steps through every frame: calendars on the stack, the year and the total must agree. python3 check.py"""
import os
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);g=b.new_page();g.goto(f'file://{H}/short.html');g.evaluate('boot()')
    R=g.evaluate("""()=>{const T=txt,K=cal,o=[];let L=[],S=[],E=[540,540];txt=function(s,x,y,z,f=A,c=INK,al='center',w=400){L.push(String(s));const k=T(s,x,y,z,f,c,al,w),m=X.getTransform(),q=al=='center'?[x-k/2,x+k/2]:[x,x+k];for(const u of q){const v=m.a*u+m.c*y+m.e;if(v>0&&v<1080&&m.f<1000){E[0]=Math.min(E[0],v);E[1]=Math.max(E[1],v)}}return k};cal=(x,y,k,t)=>{if(t!==1)S.push(k);K(x,y,k,t)};
     for(let f=0;f<Math.round(DUR*30);f++){L=[];S=[];const t=f/30;draw(t);if(t>C.now+.4&&t<C.full-.17){const tot=L.filter(s=>/^£\\d+$/.test(s)),lab=L.find(s=>/^(after \\d|at the start)/.test(s));o.push([f,S.length,tot,lab||'',L.find(s=>/^YEAR/.test(s))||''])}}return{o,E}}""")
n=0;P=lambda k:'£%d'%round(100*1.0268**k)
for f,k,tot,lab,yr in R['o']:
    assert P(k) in tot,(f,k,tot)
    if lab:assert lab==('at the start' if k==0 else 'after 1 year' if k==1 else f'after {k} years'),(f,k,lab)
    assert yr==('' if k==0 else f'YEAR {k}'),(f,k,yr);n+=1
assert max(r[1] for r in R['o'])==26
print(n,'frames agree; seen',sorted({r[1] for r in R['o']}));print('text left/right limits (all frames):',R['E'])
