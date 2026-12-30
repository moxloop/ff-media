import base64,cv2,numpy as np
from playwright.sync_api import sync_playwright
N={26.0:'1_one_pot_three_run_out_ages',109.6:'2_fifteen_out_twelve_in',138.6:'3_24_coins_left_25_needed',171.9:'4_nine_finish_lines',241.2:'5_bad_years_at_65',251.4:'6_the_same_years_at_80',266.4:'7_two_years_in',207.6:'8_years_still_to_go'}
R=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.goto('file:///home/claude/e13/film.html');g.evaluate('boot2()')
    for t,n in N.items():
        im=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate(f'frame({t},.98)')),np.uint8),1);cv2.imwrite(f'keys/E13_key_{n}.png',im);R.append(cv2.resize(im,(1160,652),interpolation=cv2.INTER_AREA))
G=30;S=np.full((4*652+5*G,2*1160+3*G,3),(24,18,15),np.uint8)
for i,im in enumerate(R):y=G+i//2*(652+G);x=G+i%2*(1160+G);S[y:y+652,x:x+1160]=im
cv2.imwrite('keys/E13_contact_sheet.png',S);cv2.imwrite('/tmp/k.jpg',cv2.resize(S,None,fx=.7,fy=.7,interpolation=cv2.INTER_AREA))
