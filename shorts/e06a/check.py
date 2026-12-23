"""Steps through every frame of the year: card month, coins landed and both totals must agree. python3 check.py"""
import os
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);g=b.new_page();g.goto(f'file://{H}/short.html');g.evaluate('boot()')
    R=g.evaluate("""()=>{const o=[];for(let f=0;f<Math.round(DUR*30);f++){const t=f/30,air=s=>HP[s].filter(q=>t<q.t&&t>q.t-FL);o.push([f,month(t),landed('L',t),landed('R',t),air('L').length,air('R').length,HP.L.filter(q=>t>=q.t).length,HP.R.filter(q=>t>=q.t).length])}return o}""")
    C=g.evaluate("[...Array(13)].map((_,k)=>[CUM.L(k),CUM.R(k)])")
    D=g.evaluate("""()=>{X.font='700 46px Caveat';X.textBaseline='middle';const a=X.measureText('interest earned').actualBoundingBoxDescent,b=X.measureText('interest charged').actualBoundingBoxDescent;return{earnedBottom:740+a,firstCoinTopL:788-18,chargedBottom:655+b,firstCoinTopR:703-18}}""")
for k in range(13):
    q=[r for r in R if r[1]==k];hold=[r for r in q if r[2]==C[k][0] and r[3]==C[k][1] and not r[4] and not r[5]]
    assert all((r[6],r[7])==(r[2],r[3]) for r in q),'heap differs from total'
    assert all(C[max(0,k-1)][0]<=r[2]<=C[k][0] and C[max(0,k-1)][1]<=r[3]<=C[k][1] for r in q),k
    assert len(hold)>=2,(k,len(hold))
    print(f'card {k:>2}: frames {q[0][0]}-{q[-1][0]}, opens at {q[0][2]}/{q[0][3]}, settles at £{C[k][0]} / £{C[k][1]} for {len(hold)} frames')
print(D);assert D['earnedBottom']<=D['firstCoinTopL'] and D['chargedBottom']<=D['firstCoinTopR']
