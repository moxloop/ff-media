"""Every frame: coins drawn, pound labels and calendar against figures worked out here; key moments land with the voice; all text inside the limits; no word over another word; no label over a jar's price."""
import os
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));R=lambda x:int(x+.5);val=lambda j,y:10000*(1.06,1.05)[j]**y
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);g=b.new_page();g.goto(f'file://{H}/short.html');I=g.evaluate('boot()');W=g.evaluate('W');mv=g.evaluate('MV');rw=g.evaluate('REW')
    Fr=g.evaluate("""()=>{const T=txt,o=[];let L=[],N=0,n=[0,0],cur=-1;txt=function(s,x,y,z,f=A,c=INK,al='center',w=400){const k=T(s,x,y,z,f,c,al,w),m=X.getTransform(),l=al=='center'?x-k/2:al=='right'?x-k:x,cx=l+k/2;L.push([String(s),m.a*cx+m.c*y+m.e,m.b*cx+m.d*y+m.f,k*Math.hypot(m.a,m.b),z*Math.hypot(m.a,m.b),X.globalAlpha,f]);return k};
     // counts the coin pictures that really reach the canvas inside each side's jars, not the scene's own tally
     const S=side,D0=CanvasRenderingContext2D.prototype.drawImage;side=function(j,...a){cur=j;S(j,...a);cur=-1};CanvasRenderingContext2D.prototype.drawImage=function(i,...a){if(i===COIN&&cur>=0&&this.globalAlpha>.99)n[cur]++;return D0.call(this,i,...a)};
     for(let f=0;f<Math.round(DUR*30);f++){L=[];n=[0,0];draw(f/30);o.push([f/30,Y(f/30),L,n])}return o}""")
full=I['C']['full'];ext={};bad={}
for t,y,L,n in Fr:
    T=[l[0] for l in L];live=t<full-.16
    if live:
        assert n==[int(val(0,y)//100+1e-9),int(val(1,y)//100+1e-9)],(t,y,n)
        assert all(f'£{R(val(j,y)):,}' in T for j in(0,1)),(t,T)
        c=f'{int(y*10+1e-6)/10:.1f}' if 12.1-1e-6<y<14.4+1e-6 else str(int(y+1e-6));assert c in T,(t,c)
    rc=[]
    for s,x,yy,w,z,a,f in L:
        if a<.2 or s=='General information, not financial advice':continue
        l,r,top,bot=x-w/2,x+w/2,yy-z*.42,yy+z*.42
        for k,v,m in(('left',l,min),('right',r,max),('top',top,min),('bottom',bot,max)):
            if k not in ext or m(v,ext[k][0])!=ext[k][0]:ext[k]=(round(v),s,round(t,2))
        rc.append((s,l,r,top,bot,a))
    if (live and not mv[0]<=t<=mv[1]) or t>full+.6:
        for i in range(len(rc)):
            for k in range(i):
                u,v=rc[i],rc[k];ox=min(u[2],v[2])-max(u[1],v[1]);oy=min(u[4],v[4])-max(u[3],v[3])
                if ox>2 and oy>3 and min(u[5],v[5])>.5:bad.setdefault((u[0],v[0]),round(t,2))
at=lambda w,k:[q for q in W if q[0]==w][k][1]
Yt=lambda t:Fr[round(t*30)][1]
assert Yt(0)==12 and abs(Yt(at('years',0)+.15)-14.4)<1e-6 and Yt(at('Ten',0))==0 and abs(Yt(at('twelve.',0)+.05)-12)<1e-6 and abs(Yt(at('four',0)+.2)-14.4)<1e-6 and abs(Yt(at('fifty-seven',0))-30)<1e-6 and 12<Yt(at('Still',0))<14.4
for y,n in((12,[201,179]),(14.4,[231,201]),(30,[574,432])):assert any(abs(q[1]-y)<1e-6 and q[3]==n for q in Fr),y
print(len(Fr),'frames, length',I['DUR'],'extents',ext,'caption x',[round(q) for q in I['capX']]);print('overlaps:',bad)
assert ext['left'][0]>=110 and ext['right'][0]<=870 and ext['top'][0]>=290 and ext['bottom'][0]<=1440 and not bad and I['DUR']<=45
print('ALL PASS')
