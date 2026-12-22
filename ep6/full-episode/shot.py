import base64,sys,json,numpy as np,cv2
from playwright.sync_api import sync_playwright
o=sys.argv[1];cols=int(sys.argv[2]);ts=[float(x) for x in sys.argv[3:]];ims=[]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);pg=br.new_page();pg.on('pageerror',lambda e:print('ERR',e));pg.on('console',lambda m:print(m.text) if m.type=='error' else 0)
    pg.goto('file:///home/claude/e06/page.html');json.dump(pg.evaluate('boot()'),open('info.json','w'))
    for t in ts:
        im=cv2.imdecode(np.frombuffer(base64.b64decode(pg.evaluate(f'frame({t})')),np.uint8),1)
        if len(ts)>1:im=cv2.resize(im,(960,540),interpolation=cv2.INTER_AREA);cv2.putText(im,f'{t:g}',(8,532),0,.6,(0,0,255),2)
        ims.append(im)
while len(ims)%cols:ims.append(ims[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)]),[1,88])
