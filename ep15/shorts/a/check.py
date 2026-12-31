"""Every frame: heights, price labels, coins and calendar against figures worked out here; year 20 and 27 land with the voice; every word inside the limits; no word over another word, and no headline on a balloon."""
import re,os
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));R=lambda x:int(x+.5)
def val(r,n):
    v=100.
    for _ in range(n):v+=v*r/100
    return v
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);g=b.new_page();g.goto(f'file://{H}/short.html');I=g.evaluate('boot()');W=g.evaluate('W')
    geo=g.evaluate('({G0,PX,OH,EH,EW,BX,full:C.full})')
    Fr=g.evaluate("""()=>{const T=txt,B=balloon,JC=jarCoins,o=[];let L=[],Q=[],N=[];txt=function(s,x,y,z,f=A,c=INK,al='center',w=400){const k=T(s,x,y,z,f,c,al,w),m=X.getTransform(),l=al=='center'?x-k/2:al=='right'?x-k:x;const cx=l+k/2,sx=Math.hypot(m.a,m.b);L.push([String(s),m.a*cx+m.c*y+m.e,m.b*cx+m.d*y+m.f,k*sx,z*sx,X.globalAlpha,f]);return k};
     const im0=X.drawImage.bind(X);let cur=null;X.drawImage=function(i,...a){if(BAL.includes(i)&&a.length==4){const m=X.getTransform();Q.push([BAL.indexOf(i),m.e,m.f])}return im0(i,...a)};
     jarCoins=function(n){N.push(n);return JC(n)};
     for(let f=0;f<Math.round(DUR*30);f++){L=[];Q=[];N=[];draw(f/30);o.push([f/30,Y(f/30),L,Q,N])}return o}""")
ext={};bad=set();seen={0:set(),1:set()}
for t,y,L,Q,N in Fr:
    n=int(y+1e-6)
    live=t<geo['full']-.16
    if live:
        for j,x,by in Q:
            true=100*(1+(3.6,2.68)[j]/100)**y;assert abs((geo['G0']-by)/geo['PX']+100-true)<.02,(t,j)   # height is to scale
        T=[l[0] for l in L];assert f'£{R(val(3.6,n))}' in T and f'£{R(val(2.68,n))}' in T and str(n) in T,(t,n,T)
        assert N==[R(val(2.68,n))//10];seen[1].add(N[0])
    else:assert all(q==20 for q in N)
    rc=[]
    for s,x,yy,w,z,a,f in L:
        if a<.2 or s in('General information, not financial advice',):continue
        l,r,top,bot=x-w/2,x+w/2,yy-z*.44,yy+z*.44
        for k,v,m in(('left',l,min),('right',r,max),('top',top,min),('bottom',bot,max)):
            if k not in ext or m(v,ext[k][0])!=ext[k][0]:ext[k]=(round(v),s,round(t,2))
        rc.append((s,l,r,top,bot,a))
    if live or t>geo['full']+.6:
        for i in range(len(rc)):
            for k in range(i):
                u,v=rc[i],rc[k];ox=min(u[2],v[2])-max(u[1],v[1]);oy=min(u[4],v[4])-max(u[3],v[3])
                if ox>2 and oy>3 and min(u[5],v[5])>.5:bad.add((u[0],v[0]))
    if live:   # headlines (Anton, above y 420) clear of both balloons: ellipse test
        for s,l,r,top,bot,a in rc:
            if bot<430 and top>290 and not any(s==q for q in('SHOPPING','SAVINGS')) and not s.startswith(('£','+')) and a>.5:
                for j,x,by in Q:
                    cy=by-geo['OH']-46-geo['EH']*.6+0;rx,ry=geo['EW']/2,geo['EH']*.42
                    px=min(max(x,l),r);py=min(max(cy,top),bot)
                    if ((px-x)/rx)**2+((py-cy)/ry)**2<1:bad.add(('headline on balloon',s,j,round(t,1)))
at=lambda w,k:[q for q in W if q[0]==w][k][1]
Yt=lambda t:Fr[round(t*30)][1]
assert Yt(.0)==0 and abs(Yt(at('twenty.',0)+.1)-20)<1e-6 and abs(Yt(at('twenty-seven.',0)+.3)-27)<1e-6 and abs(Yt(at('last.',0))-27)<1e-6 and Yt(at('This',0))==0 and abs(Yt(at('jar?',0))-20)<1e-6
print(len(Fr),'frames, length',I['DUR'],'extents',ext,'caption x',[round(q) for q in I['capX']]);print('problems:',sorted(map(str,bad)))
assert ext['left'][0]>=110 and ext['right'][0]<=870 and ext['top'][0]>=290 and ext['bottom'][0]<=1440 and not bad and I['DUR']<=45
