import base64,sys,json,numpy as np,cv2
from playwright.sync_api import sync_playwright
o=sys.argv[1];cols=int(sys.argv[2]);w=int(sys.argv[3]);ts=[]
for a in sys.argv[4:]:
    if ':' in a:
        p,q,r=map(float,a.split(':'));ts+=list(np.arange(p,q,r))
    else:ts.append(float(a))
ims=[]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-background-networking','--disable-component-update','--disable-sync','--no-first-run','--allow-file-access-from-files']);pg=br.new_page();pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto('file:///home/claude/e16b/film.html');json.dump(pg.evaluate('boot2()'),open('info.json','w'))
    for t in ts:
        im=cv2.imdecode(np.frombuffer(base64.b64decode(pg.evaluate(f'frame({t})')),np.uint8),1)
        if w<1920:im=cv2.resize(im,(w,w*9//16),interpolation=cv2.INTER_AREA)
        cv2.putText(im,f'{t:.2f}',(4,w*9//16-5),0,.5,(0,0,255),2);ims.append(im)
while len(ims)%cols:ims.append(ims[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)]),[1,88])
