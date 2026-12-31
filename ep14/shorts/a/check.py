"""Every frame: text inside the limits, every amount expected, coins on the lorry + in the air + at the gates always add up, and the sums match figs.py."""
import re,json
from playwright.sync_api import sync_playwright
F=json.loads(open('figs.js').read().split('const F=')[1].split(',AMT=')[0])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);g=b.new_page();g.goto('file:///home/claude/work-a/b/short.html');g.evaluate('boot()')
    S=g.evaluate("(()=>{const o=[];for(let f=0;f<Math.round(DUR*30);f++){const t=f/30;let air=0,gain=[0,0];for(const[j,s,h,z,k]of MOVE)z.forEach((q,i)=>{const a=t>=s+i*h,l=t>=s+i*h+FL;if(k=='pay'&&a&&!l)air+=q;if(k=='gain'&&l)gain[j]+=q});o.push([t,load(0,t),paid(0,t),load(1,t),paid(1,t),air,...gain,t<RW[0]?0:t<RW[1]?1:2])}return o})()")
    for t,l0,p0,l1,p1,air,g0,g1,ph in S:
        if t==0:assert l0==l1==30 and p0==0
        if 4.6<t and ph==0:assert abs(l0*1000-F['b'])<1 and abs(l1*1000-F['n'])<1 and abs(p0*1000-F['tot'])<1
        if ph==2:assert abs(l0+p0+air-30-g0)<1e-6 and abs(l1-30-g1)<1e-6 and p1==0,(t,l0,p0,air,g0)
    e=S[-1];assert abs(e[1]*1000-F['b'])<1 and abs(e[3]*1000-F['n'])<1 and abs(e[2]*1000-F['tot'])<1
    print(len(S),'frames: coins add up')
    R=g.evaluate("""()=>{const T=txt,o=[];let L=[];txt=function(s,x,y,z,f=A,c=INK,al='center',w=400){const k=T(s,x,y,z,f,c,al,w),m=X.getTransform(),l=al=='center'?x-k/2:al=='right'?x-k:x;L.push([String(s),m.a*l+m.c*y+m.e,m.a*(l+k)+m.c*y+m.e,m.b*x+m.d*y+m.f,X.globalAlpha,z*m.a]);return k};
     for(let f=0;f<Math.round(DUR*30);f++){L=[];draw(f/30);o.push([f/30,L])}return o}""")
BXL=797-71;E={};nums=set();small=99
for t,L in R:
    for s,l,r_,y,a,z in L:
        if a<.2:continue
        nums|={q.rstrip(',') for q in re.findall(r'£[\d,]+',s)}
        for k,v,f in(('left',l,min),('right',r_,max),('top',y-z*.52 if y>280 else 999,min),('bottom',y+z*.6,max)):
            if k not in E or f(v,E[k][0])!=E[k][0]:E[k]=(round(v),s,round(t,2))
for t,L in R:   # a tag at a gate never reaches the PAID AT THE GATES card
    for s,l,r_,y,a,z in L:
        if s in('TO GET IN','TO GET OUT') and a>.05:assert (l+r_)/2+86<=BXL+3,(t,s,l,r_,a)
fixed={'£30,000','£6,700','£5,000','£9,000','£5,600','£5,100','£10,100','£28,900','£35,600','£250,000','£1,300','£0','£25,000','£34,000','£4,000','£4,300','£1,300'}
assert fixed<=nums,fixed-nums
steps={f'£{round(l*1000):,}' for s in S for l in s[1:5]}|{f'£{k},000' for k in range(11)}
assert nums-fixed<=steps,nums-fixed-steps
print(E);print('running counts:',sorted(nums-fixed));assert E['left'][0]>=110 and E['right'][0]<=870 and E['top'][0]>=290 and E['bottom'][0]<=1440
