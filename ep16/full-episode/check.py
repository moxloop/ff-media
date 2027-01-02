# Reads what is drawn 10 times a second: counts and labels against figures worked out here, and every text against its card and the frame.
import json
from playwright.sync_api import sync_playwright
JS='''()=>{window.TX=[];const pt=tag,ps=sticker,pn=note2,pf=title,ph=hand;const fr=(w,h,k)=>{const m=X.getTransform();const c=[[-w/2,-h/2],[w/2,-h/2],[-w/2,h/2],[w/2,h/2]].map(q=>[m.a*q[0]+m.c*q[1]+m.e,m.b*q[0]+m.d*q[1]+m.f]);return [Math.min(...c.map(q=>q[0])),Math.min(...c.map(q=>q[1])),Math.max(...c.map(q=>q[0])),Math.max(...c.map(q=>q[1]))]};
tag=(x,y,w,h,l,o)=>{const m=Math.max(...l.map(q=>meas(q[0],q[1],q[2]||A,q[2]==V?700:q[2]==O||q[2]==I?600:400))),tot=l.reduce((a,q)=>a+q[1]*1.16,0);X.save();X.translate(x,y);TX.push(['tag',l[0][0],w-m,h-tot,fr(w,h)]);X.restore();pt(x,y,w,h,l,o)};
sticker=(s,x,y,z,k,r,c,g,f,w,p)=>{if(k>0){X.save();X.translate(x,y);TX.push(['stk',s,99,99,fr(meas(s,z,f||A,w||400)+z,z*1.42)]);X.restore()}ps(s,x,y,z,k,r,c,g,f,w,p)};
title=(t,a,l,x,y,z,c)=>{l.forEach((q,i)=>{const s=typeof q=='string'?q:q[0];if(t>=a+i*.12){X.save();X.translate(x,y+i*z*1.13);TX.push(['ttl',s,99,99,fr(meas(s,z)+z*.34,z)]);X.restore()}});pf(t,a,l,x,y,z,c)};
hand=(s,x,y,z,k,r,c,al)=>{if(k>0){X.save();X.translate(x,y);TX.push(['hnd',s,99,99,fr(meas(s,z,V,700),z*.8)]);X.restore()}ph(s,x,y,z,k,r,c,al)};
note2=L=>{TX.push(['note',L[0],99,99,[48,1066-16-34*L.length,48+Math.max(...L.map(s=>meas(s,26,I,600)))+50,1066]]);pn(L)}}'''
import re,math
from figs import saved,run,at,drip,F,PAT,gaps,AT6,low,PAY
GONE=[300-run(f)[0] for f in F];SV=[saved(f) for f in F]
W=json.load(open('cues_all.json'))
def cu(s,w,n=1):return [q[1] for q in W[str(s)] if re.sub("[^a-z'-]",'',q[0].lower())==w][n-1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-background-networking','--disable-component-update','--disable-sync','--no-first-run','--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/e16c/film.html');I=g.evaluate('boot2()');g.evaluate(JS);RUN=[r[0] for r in I['RUN']]
    L=[g.evaluate(f'(()=>{{TX=[];const r=check({i/10});r.tx=TX;return r}})()') for i in range(int(I['DUR']*10))]
from collections import defaultdict
class DD(defaultdict):
    def __init__(s,d,v):super().__init__(lambda:d,v)
json.dump(L,open('/tmp/L.json','w'))
bad=[];seen=set()
from collections import Counter;C=Counter();done=Counter()
def TT(ok,l,w):
    done[w]+=1
    if not ok:bad.append((l['t'],w,l.get('c')))
for l in L:
    s=l.get('sc');C[s]+=1;t=l['t'];c=DD(-1,l.get('c') or {})
    if s=='A':
        if t>cu(1,'thirteen')+.6:TT(c['gone']==GONE==[17,15,13],l,'stones gone 17, 15, 13')
        if t>cu(1,'nine',2)+1.6:TT(c['sv']==SV,l,'saved figures')
        if t>cu(1,'lot')+.3:TT(c['coin']==[12,12,12],l,'12 coins of 500 each')
    if s=='B':
        if cu(2,'stones')+.3<t<cu(2,'twelve')-.2:TT(c['n']==300,l,'300 stones')
        if t>cu(2,'months')+.2:TT(c['n']==283 and c['pile']==17,l,'283 left, 17 in the pile')
        if t>cu(2,'start'):TT(c['coin']==12,l,'12 coins')
    if s=='C2':
        if t>cu(3,'thirty-five',2)+.4:TT(c['a']==235==round(SV[0]/60),l,'235 pennies')
        if t>cu(3,'pennies',2)+.1:TT(c['b']==164==round(SV[2]/60),l,'164 pennies')
        if t>cu(3,'seventy-one')+.4:TT(c['miss']==71,l,'71 missing')
    if s=='C1' and t>cu(3,'end')+.4:TT(c['mm']==300,l,'month 300')
    if s=='D1':
        TT(c['a']==60,l,'60 coins of 100')
        if t>cu(4,'payday')+.8:TT(c['b']==7,l,'7 paydays')
    if s=='D2':
        if t>cu(4,'month')+.5:TT(c['na']==60,l,'60 coins on 60 stones')
        if t>cu(4,'payment')+.6:TT(c['nb']==60 and c['pour']==60,l,'60 in the tin, then out')
        if t>cu(4,'wins')+1.3:TT(300-c['a']==GONE[1] and 300-c['b']==GONE[2],l,'15 and 13 stones')
    if s=='D3' and t>cu(4,'mortgage',2)+1:TT((c['a'],c['b'])==(round(SV[1]/500),round(SV[2]/500)),l,'24 and 20 coins')
    if s=='D4' and t>cu(4,'arrives')+1:TT(c['p']==[round(v/500) for v in PAT],l,'pattern towers')
    if s=='E1' and cu(5,'thirteen')+.5<t<cu(5,'now')-.2:TT(c['m']==60 and c['it']==4==round((gaps(.0268)[0]-6000)/100) and c['pot']==gaps(.0268)[0]==6413,l,'60 coins + 4 interest, 6,413')
    if s=='E2':
        if cu(5,'two',2)<t<cu(5,'interest')-.1:TT(c['m']==round((SV[1]-SV[2])/100)==20,l,'lead 20')
        if t>cu(5,'ninety')+.2:TT(c['m']==round(gaps(.0268)[2]/100)==10,l,'lead falls to 10')
        if cu(5,'two',3)<t<cu(5,'shrinks')-.2:TT(c['o']==round((SV[0]-SV[1])/100)==22,l,'other lead 22')
        if t>cu(5,'seventy')+.2:TT(c['o']==round(gaps(.0268)[1]/100)==11,l,'other lead falls to 11')
    if s=='E3':
        if t>cu(5,'five',2)+.8:TT(c['a']==500,l,'500 pennies')
        if cu(5,'sixty-eight')+.9<t<cu(5,'push')-.1:TT(c['b']==268,l,'268 pennies')
        if cu(5,'nine',2)+.4<t<cu(5,'rates',2)-.2:TT(c['b']==459,l,'459 pennies')
        if t>cu(5,'matched')+.3:TT(c['b']==500,l,'500 matched')
    if s=='F1' and t>cu(6,'ten'):TT(c['tw']==10 and 10*20*1000==200000,l,'ten towers of 20')
    if s=='F2':
        if cu(6,'six')+.6<t<cu(6,'but')-.4:TT(c['six']==6,l,'6 coins')
        if t>cu(6,'once')+.5:TT(c['n']==25,l,'25 coins, 5 over')
    if s=='F3' and t>cu(6,'fifty'):TT(c['up']*10==150,l,'15 coins of 10 lifted')
    if s=='F4':
        if cu(6,'count')+.8<t:TT(c['n']*400==1200,l,'1,200 of 20,000')
        if t>cu(6,'charge')+1.3:TT(c['bar']==round(3*saved(at(25000,1))/150),l,'bar to scale')
    if s=='G1':
        if cu(7,'them')+.6<t<cu(7,'keep')-.3:TT(c['n']==283,l,'283 stones')
        if t>cu(7,'stones')+.4:TT(c['n']==300,l,'300 stones again')
    if s=='G2':TT(c['cut']==round(PAY-low),l,'35 px of 1,169')
    if s=='G3':
        if t>cu(7,'saving')+.6:TT((c['a'],c['b'])==(round(SV[0]/500),round(4521/500)) and 3*c['b']<c['a'],l,'28 and 9, three times 9 is less')
    if s=='H1' and t>cu(8,'real')+1:TT(abs(c['h']-1)<1e-6,l,'60 of 300 shaded')
    if s=='H2' and t>cu(8,'bigger')+.9:TT([c['v0'],c['v1'],c['v2']]==AT6 and c['n']==[round(v/500) for v in AT6],l,'the 6% results')
    if s=='H3' and t>cu(8,'lender')+.9:TT([c['t0'],c['t1'],c['t2']]==[2,6,10],l,'50, 150, 250')
    if s=='J2' and t>cu(9,'saves')+.3:TT(c['p']==[round(v/500) for v in PAT],l,'pattern again')
    if s=='J3' and t>cu(9,'monthly',2)+.3:TT(c['a']==12 and c['n']==60 and c['b']==285,l,'12 coins, 60 coins, 15 off')
    if s=='J4' and t>cu(9,'gap')+.2:TT(c['n']==10,l,'lead halved')
    if s=='J4' and t>cu(9,'rules'):TT(c['l']==25,l,'25 against 20')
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
        # text over a picture, or half over one (short paper labels on the poster boards are allowed)
        OK=set()
        for k,x,f in B:
            if k=='ttl' and 0:continue
            for q in l.get('pb',[]):
                ox=min(f[2],q[3])-max(f[0],q[1]);oy=min(f[3],q[4])-max(f[1],q[2]);key=('p',s,x,q[0])
                if ox>5 and oy>5 and key not in seen and (q[0],x) not in OK:seen.add(key);bad.append((l['t'],s,'TEXT ON PICTURE',x,q[0],round(ox),round(oy)))
print(dict(C));print(len(L),'moments,',len(bad),'faults');[print(q) for q in bad[:70]]
