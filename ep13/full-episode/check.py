# Reads what is drawn 10 times a second: counts and labels against figures worked out here, and every text against its card and the frame.
import json
from playwright.sync_api import sync_playwright
JS='''()=>{window.TX=[];const pt=tag,ps=sticker,pn=note2,pf=title,ph=hand,pg=flag;const fr=(w,h,k)=>{const m=X.getTransform();const c=[[-w/2,-h/2],[w/2,-h/2],[-w/2,h/2],[w/2,h/2]].map(q=>[m.a*q[0]+m.c*q[1]+m.e,m.b*q[0]+m.d*q[1]+m.f]);return [Math.min(...c.map(q=>q[0])),Math.min(...c.map(q=>q[1])),Math.max(...c.map(q=>q[0])),Math.max(...c.map(q=>q[1]))]};
tag=(x,y,w,h,l,o)=>{const m=Math.max(...l.map(q=>meas(q[0],q[1],q[2]||A,q[2]==V?700:q[2]==O||q[2]==I?600:400))),tot=l.reduce((a,q)=>a+q[1]*1.16,0);X.save();X.translate(x,y);TX.push(['tag',l[0][0],w-m,h-tot,fr(w,h)]);X.restore();pt(x,y,w,h,l,o)};
sticker=(s,x,y,z,k,r,c,g,f,w,p)=>{if(k>0){X.save();X.translate(x,y);TX.push(['stk',s,99,99,fr(meas(s,z,f||A,w||400)+z,z*1.42)]);X.restore()}ps(s,x,y,z,k,r,c,g,f,w,p)};
title=(t,a,l,x,y,z,c)=>{l.forEach((q,i)=>{const s=typeof q=='string'?q:q[0];if(t>=a+i*.12){X.save();X.translate(x,y+i*z*1.13);TX.push(['ttl',s,99,99,fr(meas(s,z)+z*.34,z)]);X.restore()}});pf(t,a,l,x,y,z,c)};
hand=(s,x,y,z,k,r,c,al)=>{if(k>0){X.save();X.translate(x,y);TX.push(['hnd',s,99,99,fr(meas(s,z,V,700),z*.8)]);X.restore()}ph(s,x,y,z,k,r,c,al)};
flag=(t,a,age,l,o={})=>{if(P(t,a,.4)>=1&&(o.al??1)>.9){const z=o.z||74,W1=meas(l,z),W2=o.sub?meas(o.sub,27,O,600):0,w=Math.max(W1,W2)+44,H=z*1.22+(o.sub?38:8),h=o.h||430;X.save();X.translate((o.x??AX(age))+w/2+2,h+H/2);TX.push(['flg',l+(o.sub||''),w-Math.max(W1,W2),99,fr(w,H)]);X.restore()}pg(t,a,age,l,o)};
note2=L=>{TX.push(['note',L[0],99,99,[48,1066-16-34*L.length,48+Math.max(...L.map(s=>meas(s,26,I,600)))+50,1066]]);pn(L)}}'''
import re
from figs import run
W=json.load(open('cues_all.json'))
def cu(s,w,n=1):return [q[1] for q in W[str(s)] if re.sub("[^a-z'-]",'',q[0].lower())==w][n-1]
K=lambda x:int(x/1000+.5)
R={15:run(15000)[1],20:run(20000)[1],12:run(12500)[1],10:run(10000,g=.03)[1]};BAD=run(15000,[-.2,-.1])[1];LATE=run(15000,[.05]*15+[-.2,-.1])[1]
inc=lambda r:[K(q['inc']) for q in r if q['paid']]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/e13/film.html');I=g.evaluate('boot2()');g.evaluate(JS);RUN=[r[0] for r in I['RUN']]
    L=[g.evaluate(f'(()=>{{TX=[];const r=check({i/10});r.tx=TX;return r}})()') for i in range(int(I['DUR']*10))]
    J=g.evaluate('({bad:BADK.map(outAge),r:[outAge(R15),outAge(R20),outAge(R12),outAge(R10)],p80:PAID80,pall:PAIDALL,lanes:LANE.map(l=>l.e.map((e,g)=>outAge(run(l.w,[],[.03,.05,.07][g]))==e))})')
bad=[];seen=set()
def T(ok,l,w):
    if not ok:bad.append((l['t'],w,{k:v for k,v in l.items() if k not in('prev','tx')}))
S=sum(q['inc'] for q in R[15] if q['paid']);S80=sum(q['inc'] for q in R[15][:15])
for k in range(16):assert J['bad'][k]==run(15000,[.05]*k+[-.2,-.1])[0]
assert J['r']==[85,79,91,91] and round(J['p80'])==round(S80)==268979 and round(J['pall'])==round(S)==383170 and all(all(q) for q in J['lanes'])
assert round(R[15][-1]['pot'])==24075 and round(R[15][-1]['inc'])==24579 and round(R[15][-1]['inc']-R[15][-1]['pot'])==504 and round(R[15][2]['pot']-BAD[2]['pot'])==87581 and round(R[15][2]['pot'])==242944 and int(BAD[2]['pot']+.5)==155363
from collections import Counter;C=Counter();done=Counter()
def TT(ok,l,w):done[w]+=1;T(ok,l,w)
for l in L:
    s=l.get('sc');C[s]+=1;t=l['t'];c=l.get('c') or {}
    if s=='A' and l['u']==int(l['u']) and l['u']>0:TT(c['pot']==K(R[l['R']][int(l['u'])]['pot']) and c['st']==inc(R[l['R']])[:int(l['u'])],l,'hook pot and stacks')
    if s=='A' and 3<t<cu(1,'take'):TT(c['pot']==250,l,'250 coins')
    if s=='B3' and cu(2,'tax-free')+.3<t<cu(2,'our'):TT((c['pot'],c['q'])==(188,62),l,'quarter')
    if s=='C1' and cu(3,'come')+.9<t<cu(3,'twelve',2):TT((c['pot'],c['o'])==(235,15),l,'15 out')
    if s=='C1' and cu(3,'back')<t<cu(3,'twelve',2):TT(c['g']==12,l,'12 back')
    if s=='C1' and t>cu(3,'not')+.8:TT(c['pot']==247,l,'247')
    if s=='C2' and t>cu(3,'twenty-two')+.2:TT((c['a'],c['b'])==(15,22),l,'15 and 22')
    if s=='C3' and t>cu(3,'needs')+1:TT((c['pot'],c['a'],c['b'],c['st'])==(24,24,25,inc(R[15])),l,'85: 24 of 25')
    if s=='C3' and 'bal' in c:
        want=R[15][20]['pot'] if t>=cu(3,'eighty-five')-.15 else 250000 if t<cu(3,'more')-.1 else R[15][c['yi']]['after']
        TT(abs(c['bal']-want)<1e-6 and c['pot']==K(want),l,'pot agrees with card')
        TT(all(x!='LEFT IN THE POT' for _,x,*r in l['tx']) and sum(x=='£{:,}'.format(int(want+.5)) for _,x,*r in l['tx'])>=(0 if t<cu(3,'more')+.4 or t>cu(3,'eighty-five')-.6 else 1),l,'card text')
    if s=='D' and cu(4,'hundred')<t<cu(4,'higher')-.2:TT(c[:2]==[36,28],l,'lanes')
    if s=='D' and cu(4,'eighty-two',2)+.4<t<cu(4,'look')-.4:TT(c==[36,28,17],l,'three lanes')
    if s=='E':TT(c['st']==inc(R[15]),l,'stacks to 84')
    if s=='F2' and c.get('bad') and cu(6,'when')+.3<t<cu(6,'take')-.2:TT(c['out']==78 and c['cols']==13 and c['loss']==2,l,'78')
    if s=='F2' and t>cu(6,'eighty')+.5:TT(c['k']==15 and c['out']==84 and c['cols']==19 and c['loss']==2,l,'84')
    if s=='F3' and l['u']>=2 if s=='F3' and 'u' in l else False:TT((c['a'],c['b'],c['s1'],c['s2'])==(155,243,30,30),l,'155/243')
    if s=='F4' and t>cu(6,'most')+.3:TT(c['pot']==122 and c['st']==inc(R[15])[:15],l,'by 80')
    if s=='G2' and t>cu(7,'ninety-one'):TT(c['st']==inc(R[10]),l,'10k to 90')
    if s=='J2' and cu(10,'eighty-five')<t<cu(10,'two')-.2:TT(c['st']==inc(R[15]) and c['pot']==24,l,'recap 85')
    if s=='J2' and t>cu(10,'seventy-eight'):TT(c['st']==inc(BAD) and c['pot']==2,l,'recap 78')
print('count checks',dict(done))
for l in L:
    s=l.get('sc');sl=any(0<=l['t']-r<.55 for r in RUN)
    if not sl:
        B=[]
        for k,x,dw,dh,f in l['tx']:
            if (dw<14 or dh<0) and ('w',x) not in seen:seen.add(('w',x));bad.append((l['t'],'TEXT TIGHT ON CARD',x,round(dw),round(dh)))
            if (f[0]<10 or f[1]<4 or f[2]>1910 or f[3]>1076) and ('f',x) not in seen:seen.add(('f',x));bad.append((l['t'],'OFF FRAME',x,[round(q) for q in f]))
            B.append((k,x,f))
        B+=[('fix','logo',[39,30,290,98]),('fix','disclaimer',[1445,1019,1891,1061])] if s not in('sting','Z') else []
        for i in range(len(B)):
            for j in range(i):
                a,c=B[i][2],B[j][2];ox=min(a[2],c[2])-max(a[0],c[0]);oy=min(a[3],c[3])-max(a[1],c[1]);key=('o',B[i][1],B[j][1])
                if ox>4 and oy>6 and key not in seen and B[i][1]!=B[j][1]:seen.add(key);bad.append((l['t'],'OVERLAP',B[i][1],B[j][1],round(ox),round(oy)))
print(dict(C));print(len(L),'moments,',len(bad),'faults');[print(q) for q in bad[:40]]
