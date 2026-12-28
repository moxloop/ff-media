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
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/e11/film.html');I=g.evaluate('boot2()');g.evaluate(JS);RUN=[r[0] for r in I['RUN']]
    L=[]
    for i in range(int(I['DUR']*10)):
        l=g.evaluate(f'(()=>{{TX=[];const r=check({i/10});r.tx=TX;return r}})()');L.append(l)
bad=[];seen=set()
def T(ok,l,w):
    if not ok:bad.append((l['t'],w,{k:v for k,v in l.items() if k not in('prev','tx')}))
from collections import Counter;C=Counter()
for l in L:
    s=l.get('sc');C[s]+=1;sl=any(0<=l['t']-r<.55 for r in RUN)
    if s=='A':T(l['l']+l['r']+l['tr']==100,l,'100 people')
    if s=='A' and l['t']>cu(1,'stop'):T(l['l']==42 and l['r']==58,l,'42/58')
    if s=='B1' and l['t']>cu(2,'debts')+.4:T(l['c']==5,l,'five bills')
    if s=='B2':
        for n,k_,m in l['lg']:T(k_<=n and m<=9*n,l,'planks')
        if l['t']>cu(2,'years',2)+.4:T(l['lg']==[[1,1,9],[3,3,27],[6,6,54]],l,'months')
    if s=='C':T(l['h']==l['n']<=456,l,'heap');T(l['t']<cu(3,'interest')+.7 or l['h']==456,l,'456')
    if s=='D':T(l['t']<cu(4,'here')+1.4 or l['c']==[55,17,28],l,'100 out of work');T(l['t']<cu(4,'six',2)+.9 or l['n']==6,l,'6 planks')
    if s=='E':T(abs(l['j']-95.55*52/12/1800)<1e-4,l,'jsa scale')
    if s=='E2':T(3<=l['m']<=3.9,l,'stretch')
    if s=='F':T(l['on']<=145 and l['off']<=49,l,'coins');T(l['t']<cu(6,'ninety-four')+.6 or (l['on'],l['off'])==(145,49),l,'145+49')
    if s=='F2':T(l['a']==l['n']<=456 and l['b']==l['m']<=50,l,'two piles');T(l['t']<cu(6,'fifty',2)+.7 or (l['n'],l['m'])==(456,50),l,'456/50')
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
