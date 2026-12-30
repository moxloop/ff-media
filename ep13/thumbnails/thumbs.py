# Episode 13 thumbnails A, B and C: 1920x1080 masters and 1280x720 uploads. Run from the build folder: python3 thumbs.py OUT
import sys,base64,cv2,numpy as np
from playwright.sync_api import sync_playwright
O=sys.argv[1]
JS='''
function outl(name,w,h,e){return layer(['O',name,w,h,e].join(),w+4*e,h+4*e,()=>{const i=S[name],c=document.createElement('canvas');c.width=w+4*e;c.height=h+4*e;const G=c.getContext('2d');for(let k=0;k<40;k++){const a=k/40*6.2832;G.drawImage(i,2*e+Math.cos(a)*e,2*e+Math.sin(a)*e,w,h)}G.globalCompositeOperation='source-in';G.fillStyle='#FFFDF6';G.fillRect(0,0,c.width,c.height);X.drawImage(c,0,0)})}
function cut(n,x,yb,h,flip){const [W0,H0,p]=SD[n],k=h/(H0-2*p),w=Math.round(W0*k),H=Math.round(H0*k),e=9;X.save();X.translate(x,yb+p*k);if(flip)X.scale(-1,1);X.save();sh(46,20,'#0a0f14aa');X.drawImage(outl(n,w,H,e),-w/2-2*e,-H-2*e);X.restore();X.filter='contrast(1.15) brightness(1.05)';X.drawImage(S[n],-w/2,-H,w,H);X.filter='none';X.restore()}
function big(s,x,y,z,c=INK,al='left'){X.font='400 '+z+'px Anton';X.textAlign=al;X.textBaseline='alphabetic';X.lineJoin='round';X.save();sh(24,10,'#0a0f14aa');X.lineWidth=z*.085;X.strokeStyle='#FFFDF6';X.strokeText(s,x,y);X.restore();X.fillStyle=c;X.fillText(s,x,y)}
function slip(L,x,y,z=30){const w=Math.max(...L.map(s=>meas(s,z,I,600)))+40,h=L.length*z*1.32+22;pc(x+w/2,y+h/2,w,h,CARD,7,6,3);L.forEach((s,i)=>txt(s,x+20,y+11+z*1.32*(i+.5),z,I,'#22252b','left',600))}
function mk(){const h=104,w=mark.width*h/mark.height;X.save();sh(16,6);X.fillStyle='#FFFDF6';X.shadowColor='#0006';const c=document.createElement('canvas');c.width=w+40;c.height=h+40;const G=c.getContext('2d');for(let k=0;k<40;k++){const a=k/40*6.2832;G.drawImage(mark,20+Math.cos(a)*7,20+Math.sin(a)*7,w,h)}G.globalCompositeOperation='source-in';G.fillStyle='#FFFDF6';G.fillRect(0,0,999,999);X.drawImage(c,1920-56-w-20,24);X.restore();X.drawImage(mark,1920-56-w,44,w,h)}

// scene helpers: a big jar holding exactly n coins, and a white paper edge
function jarT(x,yb,k,n,lab){X.save();X.filter='contrast(1.12) saturate(1.2)';pot(1.1,x,yb,k,n,{lab,lw:290,lz:58});X.filter='none';X.restore()}
function A1(){X.drawImage(paper,0,0);blob(1330,600,640,'#59b6f0',2);ground(930);jarT(1205,985,1.5,24);cut('w80',1700,1010,740);
 const L1='£250,000 PENSION POT',zz=88;at(56+(meas(L1,zz)+zz*.7)/2,106,()=>sticker(L1,0,0,zz,1,-.012,INK,'#fff',A,400,.35));big('RUNS OUT',60,370,200);big('AT 85',56,690,300,'#FF7A00');slip(['Example: £15,000 a year from 65, rising','2.5%, with steady 5% growth after fees'],62,775,32);mk()}
function B1(){X.drawImage(paper,0,0);blob(480,640,480,'#ff9c3d',3);blob(1440,640,480,'#3ccf86',4);ground(925);cut('w80',235,962,660);cut('w95',1185,962,620);
 const big2=(x,n,c)=>big(n,x,720,360,c,'center');big2(655,'79',ORT);big2(1590,'91',DGRN);at(655,840,()=>sticker('£20,000 A YEAR',0,0,76,1,-.015,ORG));at(1590,840,()=>sticker('£12,500 A YEAR',0,0,76,1,.015,GRN));txt('RUNS OUT AT',655,335,64,O,INK,'center',600);txt('RUNS OUT AT',1590,335,64,O,INK,'center',600);
 big('SAME £250,000 PENSION',60,222,170);slip(['Example: income rises 2.5% a year, steady 5% growth after fees'],480,996,29);mk()}
// C: flat vector, no people. Ink, orange glow, a pot whose level falls past three ages
function C1(){X.fillStyle=INK;X.fillRect(0,0,1920,1080);const g=X.createRadialGradient(1430,600,60,1430,600,660);g.addColorStop(0,'#FF8A1Faa');g.addColorStop(.5,'#FF8A1F44');g.addColorStop(1,'#FF8A1F00');X.fillStyle=g;X.fillRect(0,0,1920,1080);
 at(1400,1000,()=>{X.scale(1.5,1.5);X.lineJoin='round';const ol=(f,lw=9)=>{X.fillStyle=f;X.fill();X.lineWidth=lw;X.strokeStyle='#070a10';X.stroke()};potPath();ol('#96CAFF',12);X.save();potPath();X.clip();X.fillStyle='#d8ecff';X.fillRect(-230,-480,460,480);X.fillStyle='#FF8A1F';X.fillRect(-230,-72,460,80);X.fillStyle='#FFC24A';for(let r=0;r<2;r++)for(let i=0;i<8;i++){X.beginPath();X.ellipse(-196+i*56+(r%2)*28,-14-r*38,27,13,0,0,7);ol('#FFC24A',5)}
  X.restore();potPath();X.lineWidth=12;X.strokeStyle='#070a10';X.stroke();X.beginPath();X.roundRect(-164,-496,328,44,14);ol('#FBF8F0',9);
  X.fillStyle='#ffffff88';X.beginPath();X.ellipse(-150,-215,12,60,.1,0,7);X.fill();
  X.strokeStyle='#070a10';X.lineWidth=30;X.strokeStyle='#C63A2B';X.beginPath();X.moveTo(0,-350);X.lineTo(0,-190);X.stroke();X.strokeStyle='#070a10';X.beginPath();X.moveTo(-62,-200);X.lineTo(0,-112);X.lineTo(62,-200);X.closePath();X.fillStyle='#C63A2B';X.fill();X.lineWidth=8;X.stroke()},.0);
 const T_=(s,x,y,z,c,sh=9)=>{X.font='400 '+z+'px Anton';X.textAlign='left';X.textBaseline='alphabetic';X.fillStyle='#000';X.fillText(s,x+sh,y+sh);X.fillStyle=c;X.fillText(s,x,y)};
 T_('£250,000 PENSION',72,215,138,'#FBF8F0');T_('RUNS OUT AT…',72,360,112,'#FBF8F0');X.save();X.shadowColor='#FF8A1F88';X.shadowBlur=60;T_('79, 85',66,630,250,'#FF8A1F',13);X.restore();T_('79, 85',66,630,250,'#FF8A1F',13);T_('OR 91?',66,890,230,'#FF8A1F',13);
 X.fillStyle='#FBF8F0';txt('Example: £20,000, £15,000 or £12,500 a year from 65,',74,965,32,I,'#FBF8F0','left',600);txt('rising 2.5%, with steady 5% growth after fees',74,1010,32,I,'#FBF8F0','left',600);const h=130;X.drawImage(mark,1920-70-mark.width*h/mark.height,50,mark.width*h/mark.height,h)}
function th(f){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;f();return cv.toDataURL('image/png').split(',')[1]}
'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/e13/film.html');g.evaluate('boot2()');g.add_script_tag(content=JS)
    for n in (sys.argv[2] if len(sys.argv)>2 else 'ABC'):
        im=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate(f'th({n}1)')),np.uint8),1);v=cv2.GaussianBlur(im,(0,0),1.2);im=cv2.addWeighted(im,1.3,v,-.3,0)
        cv2.imwrite(f'{O}/E13_thumbnail_{n}_master.png',im);cv2.imwrite(f'{O}/E13_thumbnail_{n}_1280.png',cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA))
