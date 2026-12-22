import json,math
from playwright.sync_api import sync_playwright
CH='freeMaster match year tankMaster jobGoes oneMonth tank growMaster sits replay limits advice recap floor nextUp'.split()
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);pg=br.new_page();pg.goto('file:///home/claude/e06/page.html')
    R=pg.evaluate('RUN.map(r=>[r[0],r[1].name,r[2]])')
S=[]
for i,(a,n,d) in enumerate(R):
    if n in CH:
        s=math.floor(a*30);e=math.ceil((R[i+1][0]+R[i+1][2])*30)+1
        if S and s<=S[-1][1]:S[-1][1]=max(e,S[-1][1])
        else:S.append([s,e])
json.dump(S,open('segs.json','w'));print(S,sum(b-a for a,b in S))
