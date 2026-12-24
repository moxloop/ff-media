"""Steps through every frame of the drawn scene and tests ages, debts, payments and text limits against figures worked out here, separately."""
import re
from decimal import Decimal as D,ROUND_HALF_UP
from playwright.sync_api import sync_playwright
r=(D('1.2509')**(D(1)/12))-1;q=lambda x:x.quantize(D('.01'),ROUND_HALF_UP)
def go(held=None):
    b=D(3000);o=[(None,b)]
    while b>0:
        i=q(b*r);p=held or max(q(i+b/100),D(5));p=min(p,b+i);b=q(b+i-p);o.append((p,b))
    return o
M,H=go(),go(D('86.49'));assert len(M)-1==341 and len(H)-1==57
yr=lambda L:{('under 1' if a==0 else f'age {a}'):{f'£{int(L[k][1].quantize(D(1),ROUND_HALF_UP)):,}' for k in range(a*12,min(a*12+12,len(L)))} for a in range(29)}
YM,YH=yr(M),yr(H);PM={a:{f'£{M[max(k,1)][0]:.2f}' for k in range(a*12,min(a*12+12,len(M)))} for a in range(29)}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);g=b.new_page();g.goto('file:///home/claude/s7a/short.html');g.evaluate('boot()')
    R=g.evaluate("""()=>{const T=txt,o=[];let L=[];txt=function(s,x,y,z,f=A,c=INK,al='center',w=400){const k=T(s,x,y,z,f,c,al,w),m=X.getTransform(),l=al=='center'?x-k/2:x;L.push([String(s),m.a*l+m.c*y+m.e,m.a*(l+k)+m.c*y+m.e,m.b*x+m.d*y+m.f,X.globalAlpha,Math.abs(m.b)<.2?z*m.a:z]);return k};
     for(let f=0;f<Math.round(DUR*30);f++){L=[];draw(f/30);o.push([f/30,L])}return o}""")
n=0;E={}
for t,L in R:
    S=[x for x in L if x[4]>.2]
    for s,l,rr,y,a,z in S:
        for k,v,f in(('left',l,min),('right',rr,max),('top',y-z*.6 if y>280 else 999,min),('bottom',y+z*.6,max)):
            if k not in E or f(v,E[k][0])!=E[k][0]:E[k]=(round(v),s,round(t,2))
    if t>=34.5:continue
    for i,(s,l,rr,y,a,z) in enumerate(S):
        m=re.match(r'(£[\d,]+) owed$',s)
        if m and i and (S[i-1][0]=='born' or S[i-1][0].startswith(('age','under'))):
            lab=S[i-1][0];left=l<300
            assert (m[1]=='£3,000' if lab=='born' else m[1] in(YH if left else YM)[lab]),(t,lab,s);n+=1
        if s.startswith('minimum now: '):
            a0=int(S[i-1][0][4:]);assert s[13:] in PM[a0],(t,S[i-1][0],s);n+=1
        if re.fullmatch(r'£\d+\.\d\d',s) and l>450:assert s in set().union(*PM.values());n+=1
print(n,'labels agree over',len(R),'frames');print(E)
