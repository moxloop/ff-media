# Reads what is drawn 10 times a second after 2:39 and tests it against figures worked out here, not taken from the page.
import json
from playwright.sync_api import sync_playwright
from figs import run
r=lambda x:int(x+.5);M=run();H=run(held=86.49);P=run(pct=.025)
bal=[3000]+[x[3] for x in M];hb=[3000]+[x[3] for x in H];tot=lambda a,j,n=None:sum(x[j] for x in a[:n])
W=json.load(open('cues_all.json'));A=W['s6'][0];B=W['end'][1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();err=[];g.on('pageerror',lambda e:err.append(str(e)));g.goto('file:///home/claude/e07/full.html');g.evaluate('boot3()')
    L=[g.evaluate(f'check2({A+i/10})') for i in range(int((B-A)*10))]
    K=g.evaluate('({NB,NHI,N25,T18,p25:P25[0][0],c:(3000+NB),d:NB-NHI})')
bad=[]
def T(ok,l,w):
    if not ok:bad.append((l['t'],w,{k:v for k,v in l.items() if k!='prev'}))
for l in L:
    s=l['sc']
    if s=='G':T(l['sl']==l['m'],l,'slips');T(l['cn']==l['m']//12 or not l['ck'],l,'candles')
    if s=='H':T(l['b'] in(None,3000),l,'borrowed');T(l['i']==l['n'],l,'interest coins')
    if s=='I':T(l['a']==l['la']==r(bal[l['m']]) and l['h']==l['lh']==r(hb[l['m']]),l,'heaps');m=max(1,l['m']);T(l['pL']==M[m-1][0] and l['pR']==H[m-1][0],l,'pays');T(l['tl'] in(None,r(l['pL'])),l,'load')
    if s=='J':T(l['a']==r(tot(M,1)) and l['b']==l['n'],l,'interest heaps')
    if s=='K':T(l['a']==l['nT'] and l['b']==l['nB'],l,'rows')
    if s=='L':T(l['a']==l['nA'] and l['b'] in(0,l['nB']),l,'candles')
    if s=='M':T(all(v[0]==v[1] and v[2]==v[3] for v in l['r'].values()),l,'trays')
    if s=='Q':T(l['c']==l['n']==r(bal[l['m']]) and l['ld']==r(M[l['m']-1][0])==r(l['pay']),l,'recap')
print(len(L),'moments,',len(bad),'faults, page errors',err);[print(x) for x in bad[:8]]
def at(sec,word,n=1):
    for a,b,c in W[str(sec)]:
        if a.lower().strip('.,?:')==word:
            n-=1
            if n==0:return c
def S(t):return L[min(int((t-A)*10)+2,len(L)-1)]
def E(lab,ok):print('OK ' if ok else 'BAD',lab)
E('341 payments',len(M)==341 and S(at(6,'payments'))['m']==341 and S(at(6,'payments'))['cn']==28)
E('28 before the last',340/12>28);E('5433 when said',S(at(6,'it'))['n']==r(tot(M,1))==5433);E('8433 paid',K['c']==r(tot(M,0))==8433)
for w,n,m in(('year',1,12),('three',1,36),('fifty-seven',1,57)):
    l=S(at(7,w,n)+(.9 if w=='three' else .25));E(f'month {m} when said',l['m']==m);print('    ',l['la'],l['lh'],l['pL'],l['pR'])
E('1692 left at 57',r(bal[57])==1692 and hb[57]==0);E('over 23 years to go',23*12<341-57<24*12);E('57 = 4y9m',len(H)==4*12+9)
E('1909, 3524 less',K['NHI']==r(tot(H,1))==1909 and K['d']==r(tot(M,1)-tot(H,1))==3524)
E('1909 on screen when said',S(at(7,'pounds',3))['n']==1909)
E('2.5%: 13y4m, 2210, first 131.49',len(P)==160 and K['N25']==r(tot(P,1))==2210 and K['p25']==131.49)
E('18 months 935/496 921/636',[r(tot(M,1,18)),r(tot(M,2,18)),r(tot(H,1,18)),r(tot(H,2,18))]==[935,496,921,636]==[K['T18'][k] for k in('mi','mo','hi','ho')])
q=S(at(8,'thirty-six'))['r'];E('trays full when said',[q['11'][0],q['11'][2],q['12'][0],q['12'][2]]==[935,496,921,636])
E('recap ends at 341',S(at(9,'years'))['m']==341 and S(at(9,'years'))['n']==0)
E('end card 12 s',abs(W['end'][1]-W['end'][0]-12)<1e-6)
