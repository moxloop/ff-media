# Reads what is drawn 10 times a second and tests it against figures worked out here, not taken from the page.
import json
from playwright.sync_api import sync_playwright
import sys;sys.path.insert(0,'/home/claude/e07')
from figs import run
M=run();rnd=lambda x:int(x+.5);bal=[3000]+[r[3] for r in M];ci=[0];cp=[0]
for r in M:ci.append(ci[-1]+r[1]);cp.append(cp[-1]+r[0])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/e07/film.html');I=g.evaluate('boot2()')
    L=[g.evaluate(f'check({i/10})') for i in range(int(I['DUR']*10))]
bad=[];lerp=lambda a,m:a[int(m)]+(a[min(int(m)+1,len(a)-1)]-a[int(m)])*(m-int(m))
def T(ok,l,w):
    if not ok:bad.append((l['t'],w,{k:v for k,v in l.items() if k!='prev'}))
pm=0
for l in L:
    s=l.get('sc')
    if s=='A':
        T(l['heap']==rnd(bal[l['m']]),l,'heap');T(l['owed'] is None or l['owed']==l['heap'],l,'label');T(l['m']>=pm,l,'back');pm=l['m'];T('clock' not in l or l['clock']==l['m'],l,'clock');T(l['tool'] in(None,86),l,'load')
    if s=='B2':T(l['a'] in(0,56) and l['b'] in(0,30) and l['c']<=5,l,'piles')
    if s=='C':T(l['load']+l['air']+l['na']+l['nb']==86,l,'86');T(l['la']==(('£%d'%l['na']) if l['la']!='£56.49' else '£56.49') and (l['la']!='£56.49' or l['na']==56),l,'la');T(l['lb']=='£%d'%l['nb'] or(l['nb']==30 and l['lb']=='£30.00'),l,'lb')
    if s=='D':T(l['paid']<=cp[l['cal']]+1 and l['paid']>=cp[l['cal']-1]-1,l,'calendar');T(l['heap']==l['owed'] and abs(l['owed']-lerp(bal,l['m']))<=.51,l,'owed');T(l['pile']==l['intl'] and abs(l['intl']-lerp(ci,l['m']))<=.51,l,'int');T(l['paid']==l['intl']+3000-l['owed'] and abs(l['paid']-lerp(cp,l['m']))<=1.01,l,'paid')
    if s=='E':T(l['heap']==l['owed']==rnd(bal[l['m']]),l,'owed');T(l['pay']=='%.2f'%M[l['m']-1][0] and l['load']==rnd(M[l['m']-1][0]),l,'pay');T(not l['half'] or l['m']==69,l,'half')
    if s=='F':T(all(a==b for a,b in l['cs']),l,'four')
print(len(L),'moments,',len(bad),'faults');[print(b) for b in bad[:12]]
W=json.loads(open('cues.js').read()[8:-1])
def at(sec,word,n=1):
    for a,b,c in W[str(sec)]:
        if a.lower().strip('.,?')==word:
            n-=1
            if n==0:return c
def S(t):return L[min(int(t*10)+1,len(L)-1)]
for lab,t,k,v in [('5 yrs',at(1,'years'),'m',60),('Ten',at(1,'ten'),'m',120),('Twenty',at(1,'twenty'),'m',240),('28y5m',at(1,'clear'),'m',341),('56.49',at(3,'interest')+.6,'la','£56.49'),('30',at(3,'smaller'),'lb','£30.00'),('2970',at(3,'seventy'),'owed',2970),('983',at(4,'all'),'paid',983),('642',at(4,'interest'),'intl',642),('341 off',at(4,'smaller'),'owed',2659),('47.80',at(5,'forty-seven'),'pay','47.80'),('scoop',at(5,'scoop'),'tool','scoop'),('half',at(5,'half'),'half',True),('26.15',at(5,'twenty-six'),'pay','26.15'),('spoon',at(5,'spoon'),'tool','spoon'),('5',at(5,'five',3),'pay','5.00'),('teaspoon',at(5,'teaspoon'),'tool','tea')]:
    print('OK ' if S(t).get(k)==v else 'BAD',lab,round(t,2),k,S(t).get(k))
