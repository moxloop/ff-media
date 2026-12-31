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
from figs import grow,ex
W=json.load(open('cues_all.json'))
def cu(s,w,n=1):return [q[1] for q in W[str(s)] if re.sub("[^a-z'-]",'',q[0].lower())==w][n-1]
R=lambda x:int(x+.5)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/e15/film.html');I=g.evaluate('boot2()');g.evaluate(JS);RUN=[r[0] for r in I['RUN']]
    L=[g.evaluate(f'(()=>{{TX=[];const r=check({i/10});r.tx=TX;return r}})()') for i in range(int(I['DUR']*10))]
bad=[];seen=set()
from collections import Counter;C=Counter();done=Counter()
def TT(ok,l,w):
    done[w]+=1
    if not ok:bad.append((l['t'],w,{k:v for k,v in l.items() if k not in('prev','tx','pb')}))
for l in L:
    s=l.get('sc');C[s]+=1;t=l['t'];c=l.get('c') or {}
    # any settled set of blocks is 72 blocks: rate high, 72/rate wide
    if s in('B4','C1','D3','J2','H1') or(s=='F1') :
        if c.get('ar') is not None:TT(abs(c['ar']-72)<.01,l,'72 blocks')
    if s=='A':
        y=c['y'];TT(c['a']==R(grow(100,3.6,min(y,20))/5) and c['b']==R(grow(100,2.68,y)/5),l,'race coins = figures')
        if t>cu(1,'shopping',2)+.1 and t<cu(1,'need'):TT(y==20 and R(c['pr'])==203 and R(c['sv'])==170,l,'year 20: 203, 170')
        if t>cu(1,'twenty-seven')+.4:TT(y==27 and R(c['sv'])==204,l,'year 27: 204')
    if s=='B1' and t>cu(2,'twelve')-.02:TT(c['laid']==72 and c['tray']==0,l,'72 blocks laid by year 12')
    if s=='B1' and cu(2,'blocks')+.5<t<cu(2,'blocks',2)-.2:TT(c['tray']==72,l,'72 blocks in the tray')
    if s=='B2' and t>cu(2,'twenty')+.5:TT((c['a'],c['b'],c['c'])==(10,10,10),l,'10 becomes 10+10')
    if s=='B3':
        TT(abs(c['ar']-6*c['n'])<.01,l,'6 blocks a year')
        if t>cu(2,'eighty')+.35:TT(c['t']==[10,20,40,80] and c['n']==36,l,'10,20,40,80')
    if s=='C1':TT(c['y']*c['r']==72 and abs(c['ex']-ex(c['r']))<1e-9,l,'rule and exact')
    if s=='D1' and 'ar' not in c:TT(c['stay']==60,l,'60 stay, 12 move')
    if s=='D1' and 'ar' in c:TT(abs(c['ar']-72)<.01,l,'72 blocks in fives')
    if s=='D2':
        TT(c['na']==R(grow(10000,6,c['y'])/1000) and c['nb']==R(grow(10000,5,c['y'])/1000),l,'30-year coins')
        if t>cu(4,'fifty-seven'):TT(c['y']==30 and (c['na'],c['nb'])==(57,43),l,'57 and 43')
    if s=='E1' and 'n' in c:
        TT(abs(c['ar']-3.6*c['n'])<.01,l,'3.6 a year')
        if t>cu(5,'twenty')+.1:TT(c['n']==20,l,'20 years')
    if s=='E2':
        TT(abs(c['m']-1000/grow(100,3.6,c['y']))<1e-6,l,'baskets')
        if t>cu(5,'five'):TT(c['y']==20 and round(c['m'],2)==4.93,l,'4.93 baskets')
    if s=='E3' and t>cu(5,'twenty-seven')+.4:TT(abs(c['a1']-72)<.01 and abs(c['a2']-72)<.01,l,'both rows 72')
    if s=='H2' and t>cu(8,'cent',2)+.3:TT(abs(c['a1']-72)<.01 and abs(c['a2']-72)<.01,l,'both rows 72')
    if s=='F2' and t>cu(6,'four')+.5:TT(c['n']==[20,24,30,36,44],l,'card coins')
    if s=='G1' and t>cu(7,'seven')+.1:TT(abs(c['ar']-72)<.01,l,'10 x 7.2')
    if s=='G2' and t>cu(7,'hundred')+.05:TT((c['n'],c['a'],c['b'])==(72,50,86),l,'72 high, 50 to 86')
    if s=='K' and t>cu(9,'month')+.5:TT(c['a']==c['b']==24,l,'same 24 coins')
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
        OK={('board','2.68%'),('board','SAVINGS'),('board','DOUBLES IN ABOUT')}
        for k,x,f in B:
            if k=='ttl' and 0:continue
            for q in l.get('pb',[]):
                ox=min(f[2],q[3])-max(f[0],q[1]);oy=min(f[3],q[4])-max(f[1],q[2]);key=('p',s,x,q[0])
                if ox>5 and oy>5 and key not in seen and (q[0],x) not in OK:seen.add(key);bad.append((l['t'],s,'TEXT ON PICTURE',x,q[0],round(ox),round(oy)))
print(dict(C));print(len(L),'moments,',len(bad),'faults');[print(q) for q in bad[:70]]
