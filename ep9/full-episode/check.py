# Reads what is drawn 10 times a second: counts and labels against figures worked out here, and every text against its card and the frame.
import json
from playwright.sync_api import sync_playwright
JS='''()=>{window.TX=[];const pt=tag,ps=sticker,pn=note2,pf=title,ph=hand;const fr=(w,h,k)=>{const m=X.getTransform();const c=[[-w/2,-h/2],[w/2,-h/2],[-w/2,h/2],[w/2,h/2]].map(q=>[m.a*q[0]+m.c*q[1]+m.e,m.b*q[0]+m.d*q[1]+m.f]);return [Math.min(...c.map(q=>q[0])),Math.min(...c.map(q=>q[1])),Math.max(...c.map(q=>q[0])),Math.max(...c.map(q=>q[1]))]};
tag=(x,y,w,h,l,o)=>{const m=Math.max(...l.map(q=>meas(q[0],q[1],q[2]||A,q[2]==V?700:q[2]==O||q[2]==I?600:400))),tot=l.reduce((a,q)=>a+q[1]*1.16,0);X.save();X.translate(x,y);TX.push(['tag',l[0][0],w-m,h-tot,fr(w,h)]);X.restore();pt(x,y,w,h,l,o)};
sticker=(s,x,y,z,k,r,c,g,f,w,p)=>{if(k>0){X.save();X.translate(x,y);TX.push(['stk',s,99,99,fr(meas(s,z,f||A,w||400)+z,z*1.42)]);X.restore()}ps(s,x,y,z,k,r,c,g,f,w,p)};
title=(t,a,l,x,y,z,c)=>{l.forEach((q,i)=>{const s=typeof q=='string'?q:q[0];if(t>=a+i*.12){X.save();X.translate(x,y+i*z*1.13);TX.push(['ttl',s,99,99,fr(meas(s,z)+z*.34,z)]);X.restore()}});pf(t,a,l,x,y,z,c)};
hand=(s,x,y,z,k,r,c,al)=>{if(k>0){X.save();X.translate(x,y);TX.push(['hnd',s,99,99,fr(meas(s,z,V,700),z*.8)]);X.restore()}ph(s,x,y,z,k,r,c,al)};
note2=L=>{TX.push(['note',L[0],99,99,[48,1066-16-34*L.length,48+Math.max(...L.map(s=>meas(s,26,I,600)))+50,1066]]);pn(L)}}'''
W=json.load(open('cues_all.json'))
import re
def cu(s,w,n=1):return [q[1] for q in W[str(s)] if re.sub("[^a-z'-]",'',q[0].lower())==w][n-1]
FG=json.load(open('figs.json'));Y=[200*((1+.05/12)**(12*k)-1)/(.05/12) for k in range(41)]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/e09/film.html');I=g.evaluate('boot2()');g.evaluate(JS);RUN=[r[0] for r in I['RUN']]
    L=[]
    for i in range(int(I['DUR']*10)):
        l=g.evaluate(f'(()=>{{TX=[];const r=check({i/10});r.tx=TX;return r}})()');L.append(l)
bad=[];seen=set()
def T(ok,l,w):
    if not ok:bad.append((l['t'],w,{k:v for k,v in l.items() if k not in('prev','tx')}))
from collections import Counter;C=Counter()
for l in L:
    s=l.get('sc');C[s]+=1;t=l['t'];sl=any(0<=t-r<.55 for r in RUN);c=l.get('c')
    if s=='A' and t>5.5:T(c[0]['bb']==305 and c[1]['bb']==166,l,'305/166')
    if s=='A' and t>cu(1,'more')+1:T(c[2]==24,l,'24 extra')
    if s=='B1' and cu(2,'five')+1.4<t<cu(2,'make'):T(l['n']==5,l,'5 slips')
    if s=='B3':
        k=(l['a']-25)
        if abs(k-round(k))<1e-6:
            k=round(k);T(c[0].get('bb',0)==round(Y[k]/1000) and c[1].get('bb',0)==(round(Y[k-10]/1000) if k>10 else 0),l,'race piles')
    if s=='C':T(c['l']==166 and c['r']==166 and (c['o']==139 or t<cu(3,'orange')),l,'166/166/139')
    if s=='C2' and t>cu(3,'thirty-nine')+.7:T(c==[24,31,51,84,139],l,'24 31 51 84 139')
    if s=='D1' and t>cu(4,'fifty-six')+.7:T(l['n']==56,l,'56 coins')
    if s=='D2' and t>cu(4,'fourteen')+.3:T(l['n']==40 and round(l['v'])==round(Y[40]-Y[39]-2400),l,'40 years')
    if s=='E' and cu(5,'full')+1<t<cu(5,'sixty-five')-.3:T((c['e'],c['l'])==(24,72),l,'24/72')
    if s=='E' and l['k']>=1:T((c['e'],c['l'])==(139,166),l,'139/166')
    if s=='H4':T(t>cu(8,'thirty-eight')+1.5,l,'jar scene too early')
    if s=='F' and t>cu(6,'sixty-seven')+2:T((l['a'],l['b'])==(10,20),l,'notes')
    if s=='F2' and t>cu(6,'thirty-two')+.6:T((l['a'],l['b'])==(96,132),l,'96/132')
    if s=='G2':y=65-l['s'];T(c['b']==round(Y[y-10]/1000) and c['b']+c['o']==round(Y[y]/1000),l,'start age pile')
    if s=='H2' and t>cu(8,'pattern'):T(c==[69,139,281],l,'gap piles')
    if s=='H3' and l['k']>=1:T(l['n']==138,l,'138')
    if s=='I2' and t>cu(9,'twenty-four'):T((c['l'],c['r'],c['o'])==(166,166,139),l,'recap')
assert 10*20==200 and 18*20+5+2==367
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
