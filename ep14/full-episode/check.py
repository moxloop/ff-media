# Reads what is drawn 10 times a second: counts and labels against figures worked out here, and every text against its card and the frame.
import json
from playwright.sync_api import sync_playwright
JS='''()=>{window.TX=[];const pt=tag,ps=sticker,pn=note2,pf=title,ph=hand;const fr=(w,h,k)=>{const m=X.getTransform();const c=[[-w/2,-h/2],[w/2,-h/2],[-w/2,h/2],[w/2,h/2]].map(q=>[m.a*q[0]+m.c*q[1]+m.e,m.b*q[0]+m.d*q[1]+m.f]);return [Math.min(...c.map(q=>q[0])),Math.min(...c.map(q=>q[1])),Math.max(...c.map(q=>q[0])),Math.max(...c.map(q=>q[1]))]};
tag=(x,y,w,h,l,o)=>{const m=Math.max(...l.map(q=>meas(q[0],q[1],q[2]||A,q[2]==V?700:q[2]==O||q[2]==I?600:400))),tot=l.reduce((a,q)=>a+q[1]*1.16,0);X.save();X.translate(x,y);TX.push(['tag',l[0][0],w-m,h-tot,fr(w,h)]);X.restore();pt(x,y,w,h,l,o)};
sticker=(s,x,y,z,k,r,c,g,f,w,p)=>{if(k>0){X.save();X.translate(x,y);TX.push(['stk',s,99,99,fr(meas(s,z,f||A,w||400)+z,z*1.42)]);X.restore()}ps(s,x,y,z,k,r,c,g,f,w,p)};
title=(t,a,l,x,y,z,c)=>{l.forEach((q,i)=>{const s=typeof q=='string'?q:q[0];if(t>=a+i*.12){X.save();X.translate(x,y+i*z*1.13);TX.push(['ttl',s,99,99,fr(meas(s,z)+z*.34,z)]);X.restore()}});pf(t,a,l,x,y,z,c)};
hand=(s,x,y,z,k,r,c,al)=>{if(k>0){X.save();X.translate(x,y);TX.push(['hnd',s,99,99,fr(meas(s,z,V,700),z*.8)]);X.restore()}ph(s,x,y,z,k,r,c,al)};
note2=L=>{TX.push(['note',L[0],99,99,[48,1066-16-34*L.length,48+Math.max(...L.map(s=>meas(s,26,I,600)))+50,1066]]);pn(L)}}'''
import re
from figs import run,closed,be
W=json.load(open('cues_all.json'))
def cu(s,w,n=1):return [q[1] for q in W[str(s)] if re.sub("[^a-z'-]",'',q[0].lower())==w][n-1]
K=lambda x:int(x/1000+.5)
H={2:[(20000,30000)]+run()[1],0:[(20000,30000)]+run(hg=0)[1]}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/e14/film.html');I=g.evaluate('boot2()');g.evaluate(JS);RUN=[r[0] for r in I['RUN']]
    L=[g.evaluate(f'(()=>{{TX=[];const r=check({i/10});r.tx=TX;return r}})()') for i in range(int(I['DUR']*10))]
    J=g.evaluate('({a:sim(),z:sim({hg:0}),b:[.03,.02,.011,.01,0,-.02].map(h=>be(sim({hg:h}))),m:MV.slice(1).map(m=>be(sim(m[4])))})')
assert J['b']==[2,3,5,6,10,17] and J['m']==[2,5,4,4]
for k,q in((2,J['a']),(0,J['z'])):assert all(abs(x-y)<.01 for u,v in zip(q,H[k]) for x,y in zip(u,v))
bad=[];seen=set()
from collections import Counter;C=Counter();done=Counter()
def TT(ok,l,w):
    done[w]+=1
    if not ok:bad.append((l['t'],w,{k:v for k,v in l.items() if k not in('prev','tx')}))
for l in L:
    s=l.get('sc');C[s]+=1;t=l['t'];c=l.get('c') or {}
    if s=='E1' and 'm' in c:c=c['m']
    if 'lb' in c:
        TT(abs(c['pb']-c['b']*3.7)<.01 and abs(c['pr']-c['r']*3.7)<.01,l,'one scale: height = coins')
        TT(c['b']==K(c['lb']) and c['r']==K(c['lr']),l,'coins agree with label')
        if c['set']:
            w=H[c['H']][c['y']];TT((c['lb'],c['lr'])==(round(w[0]),round(w[1])) and c['lead']==('b' if w[0]>w[1] else 'r'),l,'tower = figures')
            tx=[x for _,x,*r in l['tx']];TT('£{:,}'.format(round(w[0])) in tx or 'BUYER' in tx,l,'label shown')
    if s=='A' and t<4.5:TT(c.get('h')==250,l,'250 coins')
    if s=='B' and t>cu(2,"that's",2)+.2:TT((c['b'],c['r'])==(42,31),l,'drains 42 and 31')
    if s=='C1' and t>cu(3,'savings')+.3 and t<W['s3'][1]:TT((c['d'],c['f'],c['tin'],c['s0'],c['s1'])==(25,5,30,0,0),l,'30 = 25+5, 30')
    if s=='C3':TT(c['tin']==c['n'],l,'tin = green months')
    if s=='H3':TT(c['tin']==c['n'],l,'limits tin = green months')
    if s=='C2' and t>cu(3,'month')+.1:TT((c['m'],c['u'],c['r'],c.get('g'))==(29,4,26,7),l,'notes 29+4, 26, gap 7')
    if s=='E1' and t>cu(5,'pounds')+.2:TT((c['i'],c['l'])==(27,8),l,'27 and 8')
    if s=='E2' and t>cu(5,'five')+.6:TT((c['p'],c['g'])==(30,5),l,'lever 30 and 5')
    if s=='F2' and 'row' in c:
        w=run(hg=c['v']/100)[1];TT(c['row']==[int(x>y) for x,y in w[:20]] and c['B']==be(w),l,'year row')
    if s=='F2' and t>cu(6,'seventeen'):TT(c['pegs']==[2,3,5,10,17] and c['B']==17,l,'pegs')
    if s=='G1' and c.get('i',-1)>0:
        kw=[None,dict(rate=.05),dict(rate=.07),dict(rent0=1200),dict(costs=8000)][c['i']];w=run(**kw)[1]
        if t>[0,cu(7,'year'),cu(7,'year',2),cu(7,'year',3),cu(7,'year',4)][c['i']]:TT(c['B']==be(w),l,'movers')
    if s=='H5' and t>cu(8,'twenty-five'):TT(c['n']==25,l,'25 deposit')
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
