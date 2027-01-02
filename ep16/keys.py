# Key pictures and contact sheet: python3 keys.py OUT
import base64,sys,os,cv2,numpy as np
from playwright.sync_api import sync_playwright
K=[('main','main_picture_300_stone_path'),('three','same_6000_three_arrival_times'),('pound','one_pound_counted_in_pennies'),('fair','fair_check_gap_halves'),('allow','over_the_allowance_line'),('term','shorter_path_or_cheaper_stones')]
O=sys.argv[1];ims=[];here=os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+here+'/page.html');g.wait_for_load_state('networkidle');g.evaluate('document.fonts.ready.then(()=>boot())')
    for f in('Anton','Oswald','Caveat','Inter'):g.evaluate(f"document.fonts.load('40px {f}')")
    for i,(k,n) in enumerate(K):
        im=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate(f"key('{k}')")),np.uint8),1);cv2.imwrite(f'{O}/E16_key_{i+1}_{n}.jpg',im,[1,92])
        ims.append(cv2.copyMakeBorder(cv2.resize(im,(960,540),interpolation=cv2.INTER_AREA),14,14,14,14,cv2.BORDER_CONSTANT,value=(24,18,15)))
cv2.imwrite(f'{O}/E16_contact_sheet.jpg',np.vstack([np.hstack(ims[i:i+2]) for i in range(0,6,2)]),[1,90])
