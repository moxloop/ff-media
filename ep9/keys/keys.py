import base64,cv2,numpy as np
from playwright.sync_api import sync_playwright
N={29.7:'1_two_piles_and_the_gap',101.9:'2_lift_out_the_first_ten_years',123.8:'3_24_bundles_become_139',162.7:'4_start_a_year_later_lose_the_last_year',201.6:'5_paid_10_years_or_30',219.8:'6_catching_up_note_by_note'}
R=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.goto('file:///home/claude/e09/film.html');g.evaluate('boot2()')
    for t,n in N.items():
        im=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate(f'frame({t},.98)')),np.uint8),1);cv2.imwrite(f'keys/E09_key_{n}.png',im);R.append(cv2.resize(im,(1160,652),interpolation=cv2.INTER_AREA))
G=30;S=np.full((3*652+4*G,2*1160+3*G,3),(24,18,15),np.uint8)
for i,im in enumerate(R):y=G+i//2*(652+G);x=G+i%2*(1160+G);S[y:y+652,x:x+1160]=im
cv2.imwrite('keys/E09_contact_sheet.png',S);cv2.imwrite('/tmp/v/k.jpg',cv2.resize(S,None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA))
