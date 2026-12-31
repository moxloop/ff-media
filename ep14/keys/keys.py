# Key pictures and the contact sheet of the big moments: python3 keys.py OUT
import base64,sys,cv2,numpy as np
from playwright.sync_api import sync_playwright
K=[(23.4,'the_buyer_edges_ahead_in_year_3'),(27.9,'flat_prices_ten_years'),(73.9,'two_drains_to_scale'),(111.4,'the_monthly_gap_in_notes'),(145,'year_1_renter_ahead'),(164.9,'year_3_break_even'),(202.4,'the_30000_lever'),(235.6,'dial_year_2_to_17')]
O=sys.argv[1];ims=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.goto('file:///home/claude/e14/film.html');g.evaluate('boot2()')
    for i,(t,n) in enumerate(K):
        im=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate(f'frame({t},.97)')),np.uint8),1);cv2.imwrite(f'{O}/E14_key_{i+1}_{n}.jpg',im,[1,92])
        s=cv2.copyMakeBorder(cv2.resize(im,(960,540),interpolation=cv2.INTER_AREA),14,14,14,14,cv2.BORDER_CONSTANT,value=(24,18,15));cv2.putText(s,f'{int(t//60)}:{int(t%60):02}',(885,52),0,.95,(24,18,15),3);ims.append(s)
cv2.imwrite(f'{O}/E14_contact_sheet.jpg',np.vstack([np.hstack(ims[i:i+2]) for i in range(0,8,2)]),[1,90])
