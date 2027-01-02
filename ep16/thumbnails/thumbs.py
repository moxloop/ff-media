# Episode 16 thumbnails A, B and C: 1920x1080 masters and 1280x720 uploads. Run from the build folder: python3 thumbs.py OUT
import sys,base64,cv2,numpy as np
from playwright.sync_api import sync_playwright
O=sys.argv[1]
JS='''
function outl(name,w,h,e){return layer(['O',name,w,h,e].join(),w+4*e,h+4*e,()=>{const i=S[name],c=document.createElement('canvas');c.width=w+4*e;c.height=h+4*e;const G=c.getContext('2d');for(let k=0;k<40;k++){const a=k/40*6.2832;G.drawImage(i,2*e+Math.cos(a)*e,2*e+Math.sin(a)*e,w,h)}G.globalCompositeOperation='source-in';G.fillStyle='#FFFDF6';G.fillRect(0,0,c.width,c.height);X.drawImage(c,0,0)})}
function cut(n,x,yb,h,flip){const [W0,H0,p]=SD[n],k=h/(H0-2*p),w=Math.round(W0*k),H=Math.round(H0*k),e=9;X.save();X.translate(x,yb+p*k);if(flip)X.scale(-1,1);X.save();sh(46,20,'#0a0f14aa');X.drawImage(outl(n,w,H,e),-w/2-2*e,-H-2*e);X.restore();X.filter='contrast(1.15) brightness(1.05)';X.drawImage(S[n],-w/2,-H,w,H);X.filter='none';X.restore()}
function big(s,x,y,z,c=INK,al='left'){X.font='400 '+z+'px Anton';X.textAlign=al;X.textBaseline='alphabetic';X.lineJoin='round';X.save();sh(24,10,'#0a0f14aa');X.lineWidth=z*.085;X.strokeStyle='#FFFDF6';X.strokeText(s,x,y);X.restore();X.fillStyle=c;X.fillText(s,x,y)}
function slip(L,x,y,z=30){const w=Math.max(...L.map(s=>meas(s,z,I,600)))+40,h=L.length*z*1.32+22;pc(x+w/2,y+h/2,w,h,CARD,7,6,3);L.forEach((s,i)=>txt(s,x+20,y+11+z*1.32*(i+.5),z,I,'#22252b','left',600))}
function mk(){const c0=document.createElement('canvas');c0.width=mark.width;c0.height=mark.height;const g0=c0.getContext('2d');g0.drawImage(mark,0,0);const d=g0.getImageData(0,0,c0.width,c0.height).data;let x0=1e9,y0=1e9,x1=0,y1=0;for(let y=0;y<c0.height;y++)for(let x=0;x<c0.width;x++)if(d[(y*c0.width+x)*4+3]>60){x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}const sw=x1-x0+1,sh0=y1-y0+1,h=130,w=sw*h/sh0,L=1920-70-w,T=70,dr=(G,a,b)=>G.drawImage(mark,x0,y0,sw,sh0,a,b,w,h);const c=document.createElement('canvas');c.width=w+40;c.height=h+40;const G=c.getContext('2d');for(let k=0;k<40;k++){const a=k/40*6.2832;dr(G,20+Math.cos(a)*8,20+Math.sin(a)*8)}G.globalCompositeOperation='source-in';G.fillStyle='#FFFDF6';G.fillRect(0,0,999,999);X.save();sh(16,6);X.drawImage(c,L-20,T-20);X.restore();dr(X,L,T);window.MK=[L,T,w,h]}

function hs(n,x,yb,h){const [W0,H0,p]=SD[n],k=h/(H0-2*p),w=Math.round(W0*k),H=Math.round(H0*k),e=8;X.save();X.translate(x,yb+p*k);X.save();sh(40,18,'#0a0f14aa');X.drawImage(outl(n,w,H,e),-w/2-2*e,-H-2*e);X.restore();X.filter='contrast(1.2) saturate(1.35) brightness(1.08)';X.drawImage(S[n],-w/2,-H,w,H);X.filter='none';X.restore()}
function stamp(s,x,y,z,r,c){at(x,y,()=>{const w=meas(s,z)+z*.6,h=z*1.35;X.fillStyle='#FFFDF6f2';X.fillRect(-w/2,-h/2,w,h);X.lineWidth=z*.085;X.strokeStyle=c;X.strokeRect(-w/2,-h/2,w,h);txt(s,0,z*.04,z,A,c)},r)}
function lab(s,x,y,z){at(x+(meas(s,z)+z*.7)/2,y,()=>sticker(s,0,0,z,1,-.012,INK,'#fff',A,400,.35))}
function twr(x,n,set,z,yb=985){X.save();X.filter='contrast(1.1) saturate(1.25)';coinsT(x,yb,n,set,250*z,10.6*z);X.filter='none';X.restore();return yb-250*z*.118-n*10.6*z}
// A: the choice. Towers are the real savings, 1 coin = £500: 28 against 24
function tA(){NOW=100;X.drawImage(paper,0,0);blob(1370,600,600,'#54c98f',2);ground(925);const T=(x,n)=>{X.save();X.filter='contrast(1.1) saturate(1.2)';coinsT(x,985,n,'gr',330,19);X.filter='none';X.restore()};T(1150,28);T(1590,24);
 lab('£6,000 EXTRA ON THE MORTGAGE',56,104,78);big('ALL AT',50,372,215);big('ONCE',50,600,215,'#FF7A00');big('OR',490,600,150);big('MONTHLY?',50,815,205);
 stamp('SAVES £14,108',1150,322,66,-.03,'#14633f');stamp('SAVES £11,903',1590,398,66,.03,'#14633f');slip(['Interest saved. £200,000 over 25 years,','5% example rate. 1 coin = £500'],60,880,33);mk()}
// B: the path, with its last 17 stones lifted off by the door
function tB(){NOW=100;X.drawImage(paper,0,0);blob(560,560,560,'#ff9c3d',3);ground(560);const G=geo(60,1395,905,330);X.save();X.filter='contrast(1.2) brightness(1.06)';path(G,283,1);X.filter='none';X.restore();
 hs('cot',1640,905,440);for(let k=0;k<17;k++){const n=299-k,p=mid(G,n),r=k%5,c=Math.floor(k/5);at(1150+r*56+c*20,500-c*64-r*16,()=>rslab(0,0,62,44,n,'gr'),-.25+.1*r)}
 lab('£6,000 EXTRA ON THE MORTGAGE',56,104,78);big('17 MONTHS',50,365,205,'#FF7A00');big('GONE',50,538,160);slip(['£6,000 paid in month 1. £200,000 over 25 years,','5% example rate. 1 stone = 1 monthly payment'],60,930,31);mk()}
// C: the catch. 25 coins of £1,000 against a line at 20
function tC(){NOW=100;X.drawImage(paper,0,0);blob(1330,560,600,'#f0907c',2);ground(925);const x=1330,D=470,s=27,yb=1000,L=tTop(yb,20,D,s);coinsT(x,yb,1,'rd',D,s);X.save();X.filter='contrast(1.1) saturate(1.2)';coinsT(x,yb,25,'or',D,s,{k:i=>(i>=20?'rd':'or')+'_'+D+'_'+s});X.filter='none';X.restore();
 X.save();X.lineCap='round';X.setLineDash([34,24]);for(const [w,c] of[[26,'#FFFDF6'],[14,INK]]){X.lineWidth=w;X.strokeStyle=c;X.beginPath();X.ellipse(x,L,D/2,D*.118,0,0,Math.PI);X.stroke();X.beginPath();X.moveTo(x+D/2+20,L);X.lineTo(1880,L);X.stroke()}X.restore();
 lab('£25,000 EXTRA ON THE MORTGAGE',56,104,78);big('OVER THE',50,385,225);big('LIMIT?',50,655,290,'#D22F1E');stamp('£150 CHARGE',450,790,112,-.04,'#B3261E');slip(['Example: 10% yearly limit on £200,000,','3% charge on the £5,000 over'],60,880,33);mk()}
function th(f){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;f();return cv.toDataURL('image/png').split(',')[1]}
'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/e16c/film.html');g.evaluate('boot2()');g.add_script_tag(content=JS)
    for n in (sys.argv[2] if len(sys.argv)>2 else 'ABC'):
        im=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate(f'th(t{n})')),np.uint8),1);v=cv2.GaussianBlur(im,(0,0),1.2);im=cv2.addWeighted(im,1.3,v,-.3,0)
        cv2.imwrite(f'{O}/E16_thumbnail_{n}_master.png',im);cv2.imwrite(f'{O}/E16_thumbnail_{n}_1280.png',cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA))
