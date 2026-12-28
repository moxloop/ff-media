import base64,sys,json,cv2,numpy as np
from playwright.sync_api import sync_playwright
O='/mnt/user-data/outputs/e11_keys/'
N={1:'1_42_in_100_stop_short',2:'2_bridge_too_short',3:'3_how_wide_the_gap',4:'4_what_else_holds_it_up',5:'5_bridge_too_long'}
w=[int(a) for a in sys.argv[1:]] or [1,2,3,4,5]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e))
    g.goto('file:///home/claude/e11/page.html');g.evaluate('boot()')
    for i in w:open(f'{O}E11_key_{N[i]}.png','wb').write(base64.b64decode(g.evaluate(f'shot({i})').split(',')[1]))
    c=g.evaluate('({...CNT,...COUNT})');print(c)
f=json.loads(open('figs.js').read()[8:-1])
if len(w)==5:
    assert c['k1']==[42,58] and c['k3']==f['split'] and c['k2']==f['interest'] and c['k5']==[145,49] and abs(c['k4'][0]-414.05/1800)<1e-4;print('drawn counts match figs.py')
W,H,G=1160,652,30;S=np.full((3*H+4*G,2*W+3*G,3),(24,18,15),np.uint8)
for k in range(5):
    im=cv2.imread(f'{O}E11_key_{N[k+1]}.png')
    if im is None:continue
    y=G+(k//2)*(H+G);x=G+(k%2)*(W+G) if k<4 else (S.shape[1]-W)//2;S[y:y+H,x:x+W]=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA)
cv2.imwrite(O+'E11_contact_sheet.png',S)
