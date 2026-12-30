# Episode 9 thumbnails A and B: 1920x1080 masters and 1280x720 uploads. Run from the build folder: python3 thumbs.py OUT
import sys,base64,cv2,numpy as np
from playwright.sync_api import sync_playwright
O=sys.argv[1]
JS='''
function outl(name,w,h,e){return layer(['O',name,w,h,e].join(),w+4*e,h+4*e,()=>{const i=S[name],c=document.createElement('canvas');c.width=w+4*e;c.height=h+4*e;const G=c.getContext('2d');for(let k=0;k<40;k++){const a=k/40*6.2832;G.drawImage(i,2*e+Math.cos(a)*e,2*e+Math.sin(a)*e,w,h)}G.globalCompositeOperation='source-in';G.fillStyle='#FFFDF6';G.fillRect(0,0,c.width,c.height);X.drawImage(c,0,0)})}
function cut(n,x,yb,h,flip){const [W0,H0,p]=SD[n],k=h/(H0-2*p),w=Math.round(W0*k),H=Math.round(H0*k),e=9;X.save();X.translate(x,yb+p*k);if(flip)X.scale(-1,1);X.save();sh(46,20,'#0a0f14aa');X.drawImage(outl(n,w,H,e),-w/2-2*e,-H-2*e);X.restore();X.filter='contrast(1.22) brightness(1.05)';X.drawImage(S[n],-w/2,-H,w,H);X.filter='none';X.restore()}
function big(s,x,y,z,c=INK,al='left'){X.font='400 '+z+'px Anton';X.textAlign=al;X.textBaseline='alphabetic';X.lineJoin='round';X.save();sh(24,10,'#0a0f14aa');X.lineWidth=z*.085;X.strokeStyle='#FFFDF6';X.strokeText(s,x,y);X.restore();X.fillStyle=c;X.fillText(s,x,y)}
function slip(L,x,y,z=30){const w=Math.max(...L.map(s=>meas(s,z,I,600)))+40,h=L.length*z*1.32+22;pc(x+w/2,y+h/2,w,h,CARD,7,6,3);L.forEach((s,i)=>txt(s,x+20,y+11+z*1.32*(i+.5),z,I,'#22252b','left',600))}
function mk(){const h=104,w=mark.width*h/mark.height;X.save();sh(16,6);X.fillStyle='#FFFDF6';X.shadowColor='#0006';const c=document.createElement('canvas');c.width=w+40;c.height=h+40;const G=c.getContext('2d');for(let k=0;k<40;k++){const a=k/40*6.2832;G.drawImage(mark,20+Math.cos(a)*7,20+Math.sin(a)*7,w,h)}G.globalCompositeOperation='source-in';G.fillStyle='#FFFDF6';G.fillRect(0,0,999,999);X.drawImage(c,1920-56-w-20,24);X.restore();X.drawImage(mark,1920-56-w,44,w,h)}
// a tower of big bundles, 2 to a row, with a white paper edge
function tower(x,yb,rows,k,w=236,r=0){at(x,yb,()=>{const h=w*ST;X.save();sh(50,24,'#0a0f14aa');X.fillStyle='#FFFDF6';X.fillRect(-w-14,-rows*h-w*(BR-ST)+4,2*w+28,rows*h+w*(BR-ST)+8);X.restore();X.filter='contrast(1.18) saturate(1.25)';for(let i=0;i<rows;i++)for(const c of[-1,0]){const j=JT[i*2+c+1+7][0]*7;X.drawImage(S[k(i)],4,4,732,305,c*w+j,-(i+1)*h-w*(BR-ST),w,w*BR)}X.filter='none'},r)}
function A1(){X.drawImage(paper,0,0);blob(1440,560,620,'#59b6f0',2);ground(930);tower(1500,990,6,()=>'bb');tower(1476,990-6*236*ST-84,5,()=>'bo',236,-.045);cut('f25',1075,1010,700);
 at(355,130,()=>sticker('10-YEAR HEAD START',0,0,66,1,-.02,INK,'#fff'));big('£138,752',60,420,232,'#FF7A00');big('MORE AT 65',64,625,170);slip(['for paying in £24,000 more. Example:','£200 a month from 25, not 35, at 5% a','year after fees, added monthly'],66,680,32);mk()}
function B1(){X.drawImage(paper,0,0);blob(620,600,520,'#59b6f0',3);blob(1330,640,480,'#ff9c3d',4);ground(930);tower(680,985,11,()=>'bb',214);tower(1245,985,6,()=>'bb',214);cut('f25',255,1010,660);cut('m35',1660,1010,660,1);
 at(680,680,()=>sticker('FROM 25',0,0,92,1,-.03,GRN));at(1245,850,()=>sticker('FROM 35',0,0,92,1,.03,ORG));big('SAME £200 A MONTH',60,225,196);slip(['Example: until 65, 5% a year after fees, added monthly'],560,1008,29);mk()}
function th(f){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;f();return cv.toDataURL('image/png').split(',')[1]}
'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/e09/film.html');g.evaluate('boot2()');g.add_script_tag(content=JS)
    for n in 'AB':
        im=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate(f'th({n}1)')),np.uint8),1);v=cv2.GaussianBlur(im,(0,0),1.2);im=cv2.addWeighted(im,1.3,v,-.3,0)
        cv2.imwrite(f'{O}/E09_thumbnail_{n}_master.png',im);cv2.imwrite(f'{O}/E09_thumbnail_{n}_1280.png',cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA))
