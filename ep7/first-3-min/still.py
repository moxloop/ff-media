import base64,sys,json,numpy as np,cv2
from playwright.sync_api import sync_playwright
O='/mnt/user-data/outputs/e07_keys/'
N={1:'1_heap_and_first_shovel',2:'2_first_payment_counted',3:'3_shovel_to_teaspoon',4:'4_341_payments',5:'5_same_payment_held'}
w=[int(a) for a in sys.argv[1:]] or [1,2,3,4,5]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e))
    g.goto('file:///home/claude/e07/page.html');g.evaluate('boot()')
    for i in w:open(f'{O}E07_key_{N[i]}.png','wb').write(base64.b64decode(g.evaluate(f'shot({i})').split(',')[1]))
    print('ms per frame',g.evaluate('(()=>{const o=[];for(let i=1;i<6;i++){const a=performance.now();for(let k=0;k<4;k++){shot(i);cv.toDataURL("image/jpeg",.95)}o.push(Math.round((performance.now()-a)/4))}return o})()'))
    print(g.evaluate('JSON.stringify(COUNT)'))
