import re
s=open('/home/claude/e06/sprites.py').read()
head=s[:s.index("names='tap")].replace('sheet.png','sheet2.png').replace('>1530','>1600')
fn=s[s.index("rng=np"):s.index("for nm,s in zip")].replace("if nm=='tree'","if nm=='seed'").replace("nm!='tree'","nm!='seed'").replace('.665','.405')
names='lock house phone box bag bulb bus seed'.split()
exec(head)
H=dict(lock=600,house=600,phone=520,box=600,bag=620,bulb=560,bus=440,seed=560)
hx=lambda s:np.array([int(s[i:i+2],16) for i in(5,3,1)],float)
C=dict(lock=('#3a2408','#ffd98a'),house=('#4a1f14','#f6cfae'),phone=('#123c2b','#a9e0bf'),box=('#4f3215','#f0cf9d'),bag=('#54371b','#f1d3a4'),bulb=('#6a4a10','#fff3c4'),bus=('#4d120c','#f39a86'),seed=('#12331f','#8fcf7d'))
exec(fn)
for nm,st_ in zip(names,b):cut(nm,st_,H[nm],nm)
import json
old=json.loads(open('spr_opening.js').read()[9:-1]);old.update(out)
open('spr.js','w').write('const SD='+json.dumps(old)+';')
