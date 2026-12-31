"""Every frame: the bill's length, its red share on the finished picture, pound labels and year against figures worked out here; key moments land with the voice; all text inside the limits; no word over another word or over the bill."""
import os
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));R=lambda x:int(x+.5);val=lambda y:1000*1.2148**y
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);g=b.new_page();g.goto(f'file://{H}/short.html');I=g.evaluate('boot()');W=g.evaluate('W');K=g.evaluate('({SL,U,PX,PW,DY,add:F.add})')
    Fr=g.evaluate("""()=>{const T=txt,o=[];let L=[];txt=function(s,x,y,z,f=A,c=INK,al='center',w=400){const k=T(s,x,y,z,f,c,al,w),m=X.getTransform(),l=al=='center'?x-k/2:al=='right'?x-k:x,cx=l+k/2;L.push([String(s),m.a*cx+m.c*y+m.e,m.b*cx+m.d*y+m.f,k*Math.hypot(m.a,m.b),z*Math.hypot(m.a,m.b),X.globalAlpha,f]);return k};
     for(let f=0;f<Math.round(DUR*30);f++){L=[];const t=f/30;draw(t);let red=0,on=0;
      if(t<C.full-.16){const y0=Math.round(SL)-3,d=X.getImageData(PX-PW/2+7,y0-660,1,660).data;for(let i=0;i<660;i++){const q=d[(659-i)*4]-d[(659-i)*4+2];if(q>45)red++;else break}red+=3}
      o.push([t,Y(t),L,DRAWN,red])}return o}""")
full=I['C']['full'];ext={};bad={};worst=0;bill=(K['PX']-K['PW']/2,K['PX']+K['PW']/2)
for t,y,L,top,red in Fr:
    T=[l[0] for l in L];live=t<full-.16
    if live:
        assert abs((K['SL']-top)/K['U']-val(y))<1e-6,(t,y)                        # length to scale
        d=abs(red-(val(y)-1000)*K['U']);worst=max(worst,d);assert d<=4,(t,y,red,(val(y)-1000)*K['U'])   # red rows counted on the picture itself
        v=R(val(y));assert f'£{v:,}' in T,(t,T)
        assert (f'£1,000 debt + £{v-1000:,} interest' if v>1000 else '£1,000 debt, no interest yet') in T,(t,T)
        assert (f'{int(y*10+1e-6)/10:.1f}' if 3+1e-6<y<4-1e-6 else str(int(y+1e-6))) in T,(t,y)
        assert ('PAST DOUBLE' in T)==(val(y)>=2000)==(top<=K['DY']),(t,y)
        assert {'NOTHING','PAID BACK','21.48% A YEAR'}<=set(T)
    rc=[]
    for s,x,yy,w,z,a,f in L:
        if a<.2 or s=='General information, not financial advice':continue
        l,r,tp,bot=x-w/2,x+w/2,yy-z*.42,yy+z*.42
        for k,v,m in(('left',l,min),('right',r,max),('top',tp,min),('bottom',bot,max)):
            if k not in ext or m(v,ext[k][0])!=ext[k][0]:ext[k]=(round(v),s,round(t,2))
        rc.append((s,l,r,tp,bot,a))
        if live and l<bill[1] and r>bill[0] and bot>top-8 and tp<K['SL']:bad.setdefault((s,'over the bill'),round(t,2))
    if live or t>full+.6:
        for i in range(len(rc)):
            for k in range(i):
                u,v=rc[i],rc[k];ox=min(u[2],v[2])-max(u[1],v[1]);oy=min(u[4],v[4])-max(u[3],v[3])
                if ox>2 and oy>3 and min(u[5],v[5])>.5:bad.setdefault((u[0],v[0]),round(t,2))
at=lambda w,k:[q for q in W if q[0]==w][k][1]
Yt=lambda t:Fr[round(t*30)][1];near=lambda a,b:abs(a-b)<1e-6
assert near(Yt(0),0) and near(Yt(at('years.',0)+.1),3.6) and near(Yt(at('one',0)),0) and near(Yt(at('paid',1)),0)
assert near(Yt(at('pounds.',1)+.05),1) and near(Yt(at('interest',1)),2) and near(Yt(at('again.',0)+.3),3) and 3<Yt(at('over,',0))<3.6 and val(Yt(at('doubled.',0)+.1))>=2000 and near(Yt(at('two',2)+.1),4) and near(Yt(at('alone.',0)),4)
assert K['add'][1:]==[215,261,317,385]
print(len(Fr),'frames, length',I['DUR'],'extents',ext,'caption x',[round(q) for q in I['capX']],'worst red-length gap px',round(worst,1));print('overlaps:',bad)
assert ext['left'][0]>=110 and ext['right'][0]<=870 and ext['top'][0]>=290 and ext['bottom'][0]<=1440 and not bad and I['DUR']<=45
print('ALL PASS')
