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
 const L1='INVESTING £200 A MONTH',zz=90;at(56+(meas(L1,zz)+zz*.7)/2,106,()=>sticker(L1,0,0,zz,1,-.012,INK,'#fff',A,400,.35));big('10-YEAR HEAD START',64,295,103);big('£138,752',60,532,220,'#FF7A00');big('MORE AT 65',64,720,148);slip(['for paying in £24,000 more. Example:','from 25, not 35, until 65, at 5% a','year after fees, added monthly'],66,762,32);mk()}
function B1(){X.drawImage(paper,0,0);blob(620,600,520,'#59b6f0',3);blob(1330,640,480,'#ff9c3d',4);ground(925);tower(680,945,11,()=>'bb',196);tower(1245,945,6,()=>'bb',196);cut('f25',255,985,630);cut('m35',1660,985,630,1);
 at(680,338,()=>sticker('FROM 25',0,0,76,1,-.02,GRN));at(1245,555,()=>sticker('FROM 35',0,0,84,1,.02,ORG));big('SAME £200 A MONTH',60,225,190);slip(['Example: until 65, 5% a year after fees, added monthly'],560,985,29);mk()}
// C: flat vector, no people. Ink, orange glow, one hourglass of coins
function C1(){X.fillStyle=INK;X.fillRect(0,0,1920,1080);const g=X.createRadialGradient(1440,590,60,1440,590,640);g.addColorStop(0,'#FF8A1Faa');g.addColorStop(.5,'#FF8A1F44');g.addColorStop(1,'#FF8A1F00');X.fillStyle=g;X.fillRect(0,0,1920,1080);
 at(1440,610,()=>{X.lineJoin='round';X.lineCap='round';const ol=(f,lw=13)=>{X.fillStyle=f;X.fill();X.lineWidth=lw;X.strokeStyle='#070a10';X.stroke()};
  for(const d of[-1,1]){X.beginPath();X.roundRect(d*212-17,-330,34,660,14);ol('#178AFD')}
  const bulb=()=>{X.beginPath();X.moveTo(-158,-318);X.bezierCurveTo(-165,-120,-24,-70,-20,0);X.bezierCurveTo(-24,70,-165,120,-158,318);X.lineTo(158,318);X.bezierCurveTo(165,120,24,70,20,0);X.bezierCurveTo(24,-70,165,-120,158,-318);X.closePath()};
  bulb();ol('#FBF8F0',15);X.save();bulb();X.clip();X.fillStyle='#96CAFF';X.fillRect(-200,-330,400,660);X.fillStyle='#FF8A1F';X.beginPath();X.moveTo(-200,-178);X.quadraticCurveTo(0,-140,200,-178);X.lineTo(200,-60);X.lineTo(8,0);X.lineTo(-8,0);X.lineTo(-200,-60);X.fill();X.fillRect(-7,-10,14,230);
  X.beginPath();X.moveTo(-200,330);X.lineTo(-200,250);X.quadraticCurveTo(-60,205,0,118);X.quadraticCurveTo(60,205,200,250);X.lineTo(200,330);X.fill();X.fillStyle='#ffffff66';X.beginPath();X.ellipse(-104,-225,13,60,.12,0,7);X.fill();X.beginPath();X.ellipse(-112,215,12,44,-.25,0,7);X.fill();X.restore();bulb();X.lineWidth=15;X.strokeStyle='#070a10';X.stroke();
  const c=(x,y,r)=>{X.beginPath();X.arc(x,y,r,0,7);ol('#FFC24A',9);X.beginPath();X.arc(x,y,r*.7,0,7);X.lineWidth=5;X.strokeStyle='#B4520A';X.stroke();txt('£',x,y+2,r*1.05,A,'#7a3605')};c(-62,268,36);c(64,272,36);c(0,216,38);c(-46,-190,30);c(38,-186,30);
  for(const y of[-358,358]){X.beginPath();X.roundRect(-262,y-34,524,68,18);ol('#FBF8F0');X.fillStyle='#E9DFCB';X.fillRect(-250,y+8,500,18)}},.07);
 const T_=(s,x,y,z,c,sh=9)=>{X.font='400 '+z+'px Anton';X.textAlign='left';X.textBaseline='alphabetic';X.fillStyle='#000';X.fillText(s,x+sh,y+sh);X.fillStyle=c;X.fillText(s,x,y)};
 T_('START AT 25 OR 35?',72,210,128,'#FBF8F0');at(300,312,()=>{X.fillStyle='#FBF8F0';X.fillRect(-228,-52,456,104);txt('£24,000 MORE IN',0,3,62,A,INK)});
 X.save();X.shadowColor='#FF8A1F88';X.shadowBlur=60;T_('£138,752',66,640,262,'#FF8A1F',13);X.restore();T_('£138,752',66,640,262,'#FF8A1F',13);
 at(450,770,()=>{X.strokeStyle='#96CAFF';X.lineWidth=8;X.beginPath();X.roundRect(-355,-66,710,132,14);X.stroke();X.lineWidth=3;X.beginPath();X.roundRect(-341,-52,682,104,8);X.stroke();txt('MORE OUT AT 65',0,4,82,A,'#96CAFF')},-.035);
 X.fillStyle='#FBF8F0';txt('Example: £200 a month to 65, 5% a year',74,930,34,I,'#FBF8F0','left',600);txt('after fees, added monthly',74,976,34,I,'#FBF8F0','left',600);const h=130;X.drawImage(mark,1920-70-mark.width*h/mark.height,50,mark.width*h/mark.height,h)}
function th(f){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;f();return cv.toDataURL('image/png').split(',')[1]}
'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/e09/film.html');g.evaluate('boot2()');g.add_script_tag(content=JS)
    for n in (sys.argv[2] if len(sys.argv)>2 else 'ABC'):
        im=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate(f'th({n}1)')),np.uint8),1);v=cv2.GaussianBlur(im,(0,0),1.2);im=cv2.addWeighted(im,1.3,v,-.3,0)
        cv2.imwrite(f'{O}/E09_thumbnail_{n}_master.png',im);cv2.imwrite(f'{O}/E09_thumbnail_{n}_1280.png',cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA))
