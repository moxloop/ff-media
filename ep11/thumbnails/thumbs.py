# Episode 11 thumbnails A, B, C (1920x1080 masters, 1280x720 uploads). Fresh pictures drawn at full size: thick planks, a deep drop, the house people.
# Run from ep11/build: python3 ../thumbnails/thumbs.py OUT
import sys,os,base64,cv2,numpy as np
H=os.path.dirname(os.path.abspath(__file__));B=sys.argv[2] if len(sys.argv)>2 else '/home/claude/e11';O=sys.argv[1] if len(sys.argv)>1 else H
src=open(B+'/tex.py').read().split("for i in range(6)")[0].replace('default_rng(11)','default_rng(29)');exec(src)
os.makedirs(H+'/tx',exist_ok=True)
for i in range(6):cv2.imwrite(f'{H}/tx/p{i}.jpg',tint(np.clip((wood(1500,420,30)-.5)*1.25+.56,0,1),'#5a2a08','#ffd08a',.05),[1,95])
cv2.imwrite(H+'/tx/edge.jpg',tint(np.clip(wood(1500,110,13)*.9,0,1),'#3d1b06','#c98a45',.05),[1,95])
HTML='''<meta charset=utf8><canvas id=c width=1920 height=1080></canvas><script src="B/figs.js"></script><script src="B/spr.js"></script><script src="B/lib.js"></script><script src="B/kit7.js"></script><script src="B/keys.js"></script><script>
const PX=[0,1,2,3,4,5].map(i=>{const q=new Image();q.src='H/tx/p'+i+'.jpg';return q}),ED=new Image();ED.src='H/tx/edge.jpg';
const BIG={};for(const k of['personA','personB']){BIG[k]=new Image();BIG[k].src='B/'+k+'.png'}
function outline(img,w,h,e){const c=document.createElement('canvas');c.width=w+4*e;c.height=h+4*e;const G=c.getContext('2d');for(let i=0;i<48;i++){const a=i/48*6.2832;G.drawImage(img,2*e+Math.cos(a)*e,2*e+Math.sin(a)*e,w,h)}G.globalCompositeOperation='source-in';G.fillStyle='#FFFDF6';G.fillRect(0,0,c.width,c.height);return c}
function cut(img,x,yb,h,flip,e=11){const w=img.width*h/img.height;const q=outline(img,w,h,e);X.save();X.translate(x,yb);if(flip)X.scale(-1,1);X.save();sh(46,20,'#0a0f14aa');X.drawImage(q,-w/2-2*e,-h-2*e);X.restore();X.filter='contrast(1.18) brightness(1.06)';X.drawImage(img,-w/2,-h,w,h);X.filter='none';X.restore()}
// a thick plank seen from a little above: top face d deep, front edge th high. ragged = snapped right end
function slab(i,x,y,w,d,th,r=0,rag=0){at(x+w/2,y+d/2,()=>{const q=js(i*13+5),R=[];const n=11;for(let j=0;j<=n;j++)R.push([w/2+(rag?(j%2?-1:.6)*rag*(.5+Math.abs(q())):0),-d/2+(d+th)*j/n]);
 const P=(e)=>{X.beginPath();X.moveTo(-w/2-e,-d/2-e);R.forEach(a=>X.lineTo(a[0]+e,a[1]+(a[1]<0?-e:e)));X.lineTo(-w/2-e,d/2+th+e);X.closePath()};
 X.save();sh(60,34,'#060a0fcc');P(9);X.fillStyle='#FFFDF6';X.fill();X.restore();X.save();P(0);X.clip();X.drawImage(PX[i%6],-w/2,-d/2,w+rag,d);const g=X.createLinearGradient(0,-d/2,0,d/2);g.addColorStop(0,'#fff3');g.addColorStop(.4,'#fff0');g.addColorStop(1,'#2a120033');X.fillStyle=g;X.fillRect(-w/2,-d/2,w+rag,d);
 X.drawImage(ED,-w/2,d/2,w+rag,th);const g2=X.createLinearGradient(0,d/2,0,d/2+th);g2.addColorStop(0,'#1a0a0044');g2.addColorStop(1,'#1a0a00bb');X.fillStyle=g2;X.fillRect(-w/2,d/2,w+rag,th);X.fillStyle='#ffe9b8';X.fillRect(-w/2,d/2-3,w+rag,4);X.restore();
 for(const a of rag?[-1]:[-1,1])for(const b of[-.27,.27]){X.fillStyle='#1d120a';X.beginPath();X.ellipse(a*(w/2-34),b*d,11,7.5,0,0,7);X.fill();X.fillStyle='#fffb';X.beginPath();X.ellipse(a*(w/2-34)-3,b*d-2.4,3.4,2.4,0,0,7);X.fill()}},r)}
function chasm(x0,x1,y){X.save();X.beginPath();X.rect(x0,y,x1-x0,1080-y);X.clip();const g=X.createLinearGradient(0,y,0,1080);g.addColorStop(0,'#4fa3d6');g.addColorStop(.4,'#1c5d8c');g.addColorStop(1,'#04111f');X.fillStyle=g;X.fillRect(x0,y,x1-x0,1080);for(let L=0;L<4;L++){const q=js(80+L),yy=y+50+L*95;X.save();sh(30,-8,'#02060bcc');X.beginPath();X.moveTo(x0-80,1090);for(let x=x0-80;x<=x1+80;x+=30)X.lineTo(x,yy+Math.sin(x*.009+L*2)*40+q()*30);X.lineTo(x1+80,1090);X.fillStyle=['#2f7cab','#1b557f','#0e3352','#061a2d'][L];X.fill();X.restore()}X.beginPath();X.rect(x0,y,x1-x0,1080-y);tex();X.restore()}
function big(s,x,y,z,c=INK,al='left'){X.font='400 '+z+'px Anton';X.textAlign=al;X.textBaseline='alphabetic';X.lineJoin='round';X.save();sh(24,10,'#0a0f14aa');X.lineWidth=z*.075;X.strokeStyle='#FFFDF6';X.strokeText(s,x,y);X.restore();X.fillStyle=c;X.fillText(s,x,y);return X.measureText(s).width}
function slip(L,x,y,z=29){const w=Math.max(...L.map(s=>meas(s,z,I,600)))+40,h=L.length*z*1.32+22;pc(x+w/2,y+h/2,w,h,CARD,7,6,3);L.forEach((s,i)=>txt(s,x+20,y+11+z*1.32*(i+.5),z,I,'#22252b','left',600));return [w,h]}
function mk(){const h=104,w=mark.width*h/mark.height,q=outline(mark,w,h,7);X.save();sh(16,6);X.drawImage(q,1920-56-w-14,44-14);X.restore();X.drawImage(mark,1920-56-w,44,w,h)}
const SKYB='#59b6f0';
function A1(){X.drawImage(paper,0,0);blob(1330,470,640,SKYB,2);const y=725;chasm(330,1640,y+70);bank(-60,420,y,190,1);bank(1590,1990,y,190,-1);
 slab(1,372,y+10,520,150,62);slab(2,892,y+10,430,150,62,.02,46);slab(4,1330,890,330,120,50,.62,30);
 cut(BIG.personB,1115,y+112,640,0);
 big('42',70,360,340,'#D8321F');big('IN 100',446,360,226);big('FALL SHORT',70,570,184);slip(['couldn’t cover 3 months without','their main income (FCA, 2024)'],76,602,31);mk()}
function B1(){X.drawImage(paper,0,0);blob(1000,560,700,'#ff9c3d',3);const y=640;chasm(150,1930,y+70);bank(-60,250,y,200,1);
 slab(3,205,y+10,560,170,70);X.save();X.translate(1180,y+118);X.rotate(.03);X.save();sh(60,34,'#060a0fcc');X.beginPath();X.roundRect(-500,-112,1000,258,34);X.fillStyle='#FFFDF6';X.fill();X.restore();X.beginPath();X.roundRect(-488,-100,976,234,28);X.fillStyle='#8f1d10';X.fill();X.beginPath();X.roundRect(-488,-100,976,200,28);const g=X.createLinearGradient(-488,-100,488,100);g.addColorStop(0,'#ff5a3c');g.addColorStop(1,'#c41f10');X.fillStyle=g;X.fill();tex();X.fillStyle='#24070388';X.fillRect(-488,-74,976,38);X.fillStyle='#ffd267';X.beginPath();X.roundRect(-430,-8,120,66,12);X.fill();X.fillStyle='#fffd';for(let k=0;k<4;k++)for(let i=0;i<4;i++){X.beginPath();X.ellipse(-250+k*150+i*28,24,9,6.5,0,0,7);X.fill()}txt('CREDIT CARD',430,72,38,O,'#fff','right',600);X.restore();
 cut(BIG.personA,1440,y+138,640,1);big('TOO SHORT?',70,300,258);slip(['when the emergency fund runs out','before the pay comes back'],78,352,32);mk()}
function C1(){X.drawImage(paper,0,0);blob(1400,560,640,'#50c88c',5);ground(930);
 for(let i=0;i<6;i++){const q=js(i+40)()*46;slab(i,1130+q,858-i*132,640,62,66,q*.0006);at(1450+q,858-i*132+62+33,()=>sticker('MONTH '+(i+1),0,0,41,1,q*.0006,i<3?ORG:CARD,INK))}
 cut(BIG.personB,965,990,640,0);big('3 OR 6',64,356,290);big('MONTHS?',64,578,200,'#D8321F');slip(['of essential bills, kept as cash'],70,634,32);mk()}
async function go(){await boot();await Promise.all([...PX,ED,BIG.personA,BIG.personB].map(i=>i.decode()));for(const k in BIG){const c=document.createElement('canvas'),i=BIG[k];const G=c.getContext('2d');c.width=i.width;c.height=i.height;G.drawImage(i,0,0);const D=G.getImageData(0,0,c.width,c.height).data;let a=1e9,b=0,l=1e9,r=0;for(let y=0;y<c.height;y+=2)for(let x=0;x<c.width;x+=2)if(D[(y*c.width+x)*4+3]>60){a=Math.min(a,y);b=Math.max(b,y);l=Math.min(l,x);r=Math.max(r,x)}const e=document.createElement('canvas');e.width=r-l+2;e.height=b-a+2;e.getContext('2d').drawImage(i,-l,-a);BIG[k]=e}}
function th(f){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;f();return cv.toDataURL('image/png').split(',')[1]}
</script>'''.replace('B/','file://'+B+'/').replace('H/tx','file://'+H+'/tx')
# images live in the build folder: point the kit's relative names there
HTML=HTML.replace('<meta charset=utf8>',f'<meta charset=utf8><base href="file://{B}/"><style>@font-face{{font-family:x}}</style>')
open(H+'/thumbs.html','w').write(HTML)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+H+'/thumbs.html');g.evaluate('go()')
    for n in 'ABC':
        im=cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate(f'th({n}1)')),np.uint8),1);v=cv2.GaussianBlur(im,(0,0),1.2);im=cv2.addWeighted(im,1.3,v,-.3,0)
        cv2.imwrite(f'{O}/E11_thumbnail_{n}_master.png',im);cv2.imwrite(f'{O}/E11_thumbnail_{n}_1280.png',cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA))
