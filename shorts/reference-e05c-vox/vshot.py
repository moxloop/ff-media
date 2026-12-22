import sys,base64,json,cv2,numpy as np,time
from playwright.sync_api import sync_playwright
ts=[float(a) for a in sys.argv[2:]]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);pg=b.new_page()
    pg.on('pageerror',lambda e:print('ERR',e));pg.on('console',lambda m:print(m.text))
    pg.goto('file:///home/claude/new/vox.html');i=pg.evaluate('boot()');json.dump(i,open('info.json','w'));print(i['DUR'],i['C'])
    ims=[];t0=time.time()
    for t in ts: ims.append(cv2.imdecode(np.frombuffer(base64.b64decode(pg.evaluate(f'frame({t})')),np.uint8),1))
    print((time.time()-t0)/len(ts),'s/frame')
s=int(sys.argv[1]);ims=[cv2.resize(x,None,fx=s/1080,fy=s/1080,interpolation=cv2.INTER_AREA) for x in ims]
c=6 if s<500 else 3
while len(ims)%c: ims.append(np.zeros_like(ims[0]))
[cv2.imwrite(f'st_{n}.png',q) for n,q in enumerate(ims)];cv2.imwrite('sheet.jpg',np.vstack([np.hstack(ims[i:i+c]) for i in range(0,len(ims),c)]))
