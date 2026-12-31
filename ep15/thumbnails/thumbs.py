# Episode 15 thumbnails A and B: 1920x1080 masters and 1280x720 uploads. Run from the build folder: python3 thumbs.py OUT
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
// A: the race. Coins are the real year-20 amounts, 41 and 34 (1 coin = £5)
function tA(){NOW=100;X.drawImage(paper,0,0);blob(1400,600,600,'#59b6f0',2);ground(925);const a=twr(1210,41,'or',1),b=twr(1600,34,'bl',1);hs('basket',1210,a+10,215);hs('jar',1600,b+10,215);lab('PRICES vs SAVINGS',56,104,84);big('WHICH DOUBLES',56,330,150);big('FIRST?',50,600,262,'#FF7A00');stamp('20 YEARS OR 27?',470,760,112,-.045,'#0F4E8C');slip(['If 3.6% prices and 2.68% average','savings both held. 1 coin = £5'],60,890,33);mk()}
// B: the one number, on its real 72 blocks, 6 high and 12 long
function tB(){NOW=100;X.drawImage(paper,0,0);blob(1400,600,600,'#ff9c3d',3);ground(925);const U=66;rect72(1060,985,6,U,'or');X.save();X.filter='contrast(1.1) saturate(1.25)';coinsT(1230,985-6*U+6,10,'gd',230,19);coinsT(1530,985-6*U+6,10,'gr',230,19);X.filter='none';X.restore();lab('WHEN DOES MONEY DOUBLE?',56,104,84);big('72',40,640,500,'#FF7A00');stamp('ONE NUMBER TELLS YOU',500,765,96,-.04,'#0F4E8C');slip(['72 ÷ a yearly rate = years, roughly.','Drawn: 6% a year, 12 years'],60,890,33);mk()}
function th(f){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;f();return cv.toDataURL('image/png').split(',')[1]}
'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/e15/film.html');g.evaluate('boot2()');g.add_script_tag(content=JS)
    for n in (sys.argv[2] if len(sys.argv)>2 else 'AB'):
        im=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate(f'th(t{n})')),np.uint8),1);v=cv2.GaussianBlur(im,(0,0),1.2);im=cv2.addWeighted(im,1.3,v,-.3,0)
        cv2.imwrite(f'{O}/E15_thumbnail_{n}_master.png',im);cv2.imwrite(f'{O}/E15_thumbnail_{n}_1280.png',cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA))
