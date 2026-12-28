// Episode 11 key pictures. Main picture: a plank bridge over a gap in pay. One plank = one month of essential bills.
const T={};for(const k of ['w0','w1','w2','w3','w4','w5','big','post','rock'])T[k]=im('t_'+k+'.jpg');
const CNT={};
const FOOT='#2c2e34';
// the drop: dark layered paper behind the bridge
function ravine(x0,x1,y){X.save();X.beginPath();X.rect(x0-60,y,x1-x0+120,1080-y);X.clip();const g=X.createLinearGradient(0,y,0,1080);g.addColorStop(0,'#7f95a1');g.addColorStop(.45,'#3d5160');g.addColorStop(1,'#141c25');X.fillStyle=g;X.fillRect(x0-60,y,x1-x0+120,1080-y);
 for(let L=0;L<3;L++){const q=js(60+L),yy=y+90+L*105;X.save();sh(16,-5,'#0a0f1480');X.beginPath();X.moveTo(x0-80,1090);for(let x=x0-80;x<=x1+80;x+=38)X.lineTo(x,yy+Math.sin(x*.011+L*2)*26+q()*22);X.lineTo(x1+80,1090);X.fillStyle=['#5d7482','#3f5361','#26343f'][L];X.fill();X.restore()}
 X.beginPath();X.rect(x0-60,y,x1-x0+120,1080-y);tex();X.restore()}
// a bank: flat top (seen a little from above) and a rock face. side=1: the gap is on its right
function bank(x0,x1,y,dep,side){const yf=y+dep,q=js(side*7+31+Math.round(x0)),e=side>0?x1:x0,o=side>0?x0-40:x1+40,edge=[];
 for(let yy=yf;yy<1120;yy+=34)edge.push([e-side*((yy-yf)*.10+Math.abs(q())*30),yy]);
 const face=(p)=>{X.beginPath();X.moveTo(o,yf);X.lineTo(e+side*p,yf);edge.forEach(a=>X.lineTo(a[0]+side*p,a[1]));X.lineTo(o,1120);X.closePath()};
 X.save();sh(26,8,'#0a0f14aa');face(7);X.fillStyle=CARD;X.fill();X.restore();X.save();face(0);X.clip();X.drawImage(T.rock,Math.min(o,e)-(side>0?120:300),yf-10);const g=X.createLinearGradient(0,yf,0,yf+60);g.addColorStop(0,'#1a120c99');g.addColorStop(1,'#1a120c00');X.fillStyle=g;X.fillRect(-50,yf,2020,60);X.restore();
 const top=(p,j)=>{const z=js(side+91);X.beginPath();X.moveTo(o,y-p);for(let i=0;i<=20;i++)X.lineTo(o+(e-o)*i/20,y-p+z()*j);for(let i=1;i<6;i++)X.lineTo(e+side*p+z()*10,y+dep*i/6);for(let i=20;i>=0;i--)X.lineTo(o+(e-o)*i/20,yf+p*1.3+z()*j);X.closePath()};
 X.save();sh(12,6);top(8,8);X.fillStyle=CARD;X.fill();X.restore();top(0,6);X.fillStyle='#D3B88A';X.fill();tex();
 X.save();top(0,6);X.clip();const g2=X.createLinearGradient(0,y,0,yf);g2.addColorStop(0,'#fff6');g2.addColorStop(.5,'#fff0');g2.addColorStop(1,'#6b4a2033');X.fillStyle=g2;X.fillRect(-50,y,2020,dep);X.restore()}
function trestle(x,y,dep){for(const [dy,s,a] of [[dep*.2,.8,.72],[dep*.72,1,1]]){X.save();sh(10,5,'#0a0f1488');X.drawImage(T.post,x-13*s,y+dy,26*s,1100-y-dy);X.restore();if(a<1){X.fillStyle='#141c2566';X.fillRect(x-13*s,y+dy,26*s,1100-y-dy)}}}
function board(img,x,y,w,d,th,r=0){at(x+w/2,y+d/2,()=>{X.save();sh(22,16,'#0a0f1488');X.fillStyle='#3a1f0c';X.fillRect(-w/2,-d/2,w,d+th);X.restore();X.drawImage(img,-w/2,d/2,w,th);X.fillStyle='#2a140699';X.fillRect(-w/2,d/2,w,th);X.drawImage(img,-w/2,-d/2,w,d);X.fillStyle='#fff5';X.fillRect(-w/2,d/2-2,w,2);
 for(const a of[-1,1])for(const b of[-.27,.27]){const nx=a*(w/2-15),ny=b*d;X.fillStyle='#1d120a';X.beginPath();X.ellipse(nx,ny,4.6,3.2,0,0,7);X.fill();X.fillStyle='#fff9';X.beginPath();X.ellipse(nx-1.3,ny-1,1.5,1,0,0,7);X.fill()}},r)}
function plankN(i,x,y,w,dep){board(T['w'+i%6],x+2,y+dep*.18,w-4,dep*.6,22,[.004,-.005,.003,-.003,.005,-.004][i%6])}
function ghostP(x,y,w,dep,c='#FBF8F0'){X.save();X.setLineDash([15,11]);X.lineWidth=5;X.lineCap='round';X.strokeStyle='#0f1218aa';X.strokeRect(x+7,y+dep*.18+3,w-14,dep*.6);X.strokeStyle=c;X.strokeRect(x+7,y+dep*.18,w-14,dep*.6);X.restore()}
function person(k,x,y,h,flip){const [w,H]=SD[k],s=h/H;X.save();X.globalAlpha*=.35;X.fillStyle='#1a120c';X.beginPath();X.ellipse(x+h*.05,y-h*.012,h*.17,h*.035,0,0,7);X.fill();X.restore();X.save();X.translate(x,y);X.scale(flip?-s:s,s);X.drawImage(S[k],-w/2,-H);X.restore()}
// n people in rows, back row first; returns how many were drawn
function crowd(n,rows,x0,x1,yb,dy,h,kinds,sd){const r=rnd(sd);r();let c=0;const base=Math.floor(n/rows),ex=n%rows;for(let j=0;j<rows;j++){const m=base+(j<ex?1:0),sp=(x1-x0)/m,off=(j%2?.25:-.25)*Math.min(sp,40);for(let i=0;i<m;i++){person(kinds[Math.floor(r()*kinds.length)],x0+sp*(i+.5)+off+(r()-.5)*sp*.18,yb-(rows-1-j)*dy+(r()-.5)*5,h*(.95+r()*.1),r()>.5);c++}}return c}
const SRC1='Source: FCA Financial Lives survey, 2024. 100 figures = all UK adults.',EX='Example: essential bills of £1,800 a month.';
// ================= 1 who can't get across =================
function k1(){X.drawImage(paper,0,0);blob(960,330,430,SKY,1);const y=590,d=215,a=670,w=193,b=a+3*w;ravine(a,b,y+40);bank(-10,a,y,d,1);bank(b,1930,y,d,-1);
 for(const i of[1,2])trestle(a+i*w,y,d);for(let i=0;i<3;i++){if(i<2)plankN(i,a+i*w-(i?0:14),y,w+(i?0:14),d);else ghostP(a+i*w,y,w,d);sticker('MONTH '+(i+1),a+(i+.5)*w,y+d*.78+58,30,1,[.02,-.02,.015][i],CARD,INK,O,600,.4)}
 const L=crowd(F.short,6,20,650,y+d-14,34,128,['pAo','pBo'],5),R=crowd(100-F.short,6,b+24,1905,y+d-14,34,128,['pA','pB'],8);CNT.k1=[L,R];
 title(9,0,[['42 IN 100',HLO]],1000,140,170);title(9,0,['COULDN’T COVER 3 MONTHS'],1000,300,80);hand('if the household’s main income stopped',1000,386,54,1,-.012);
 tag(330,915,470,104,[['42 STOP SHORT',64,A,'#B4520A']],{r:-.02});tag(1590,915,470,104,[['THE OTHER 58',64]],{r:.018,s:8});
 brand();example(SRC1)}
// ================= 2 the bridge that is too short =================
function flatCard(x,y,w,d){const s=w/500;X.save();sh(22,18,'#0a0f1499');X.beginPath();X.roundRect(x,y,w,d+9,20);X.fillStyle='#d9d3c4';X.fill();X.restore();X.save();X.translate(x+w/2,y+d/2);X.scale(1,d/(314*s));card(0,0,w,0);X.restore()}
function k2(){X.drawImage(paper,0,0);blob(1520,480,380,'rgba(198,58,43,.18)',1);const y=640,d=200,a=300,w=255,b=a+3*w;ravine(a,b,y+40);bank(-10,a,y,d,1);bank(b,1930,y,d,-1);
 trestle(a+w,y,d);plankN(1,a-16,y,w+20,d);
 flatCard(a+w-20,y+d*.17,2*w+50,d*.62);
 person('pB',a+w*.55,y+d*.52,330);
 tag(a+w*.44,y+d*.78+78,226,78,[['£1,800',52]],{r:-.03,s:3});tag(a+2*w,y+d*.78+90,410,130,[['£3,600 BORROWED',52,A,RED],['two planks that aren’t there',27,I,FOOT]],{r:.012,s:14});
 heap(1560,775,F.interest,520,470,38,'k2');
 tag(1560,900,540,128,[['£456 INTEREST',66,A,RED],['456 coins: 1 coin = £1',27,I,FOOT]],{r:-.015,s:5});
 title(9,0,['A 3-MONTH GAP. ONE PLANK.'],1060,112,96);title(9,0,[['£456 EXTRA TO CROSS',HLO]],1060,240,104);hand('12 payments of £338 on a card',1060,346,54,1,-.012);
 brand();example('Example: £3,600 on a card at 25.09%, repaid in 12 equal payments.')}
// ================= 3 how wide can the gap be =================
function k3(){X.drawImage(paper,0,0);const y=610,d=185,a=110,m=101,x=i=>a+i*m;ravine(a,1980,y+40);bank(-10,a,y,d,1);
 for(let i=1;i<=6;i++)trestle(x(i)-(i==6?10:0),y,d);for(let i=0;i<6;i++)plankN(i,x(i)-(i?0:10),y,m+(i?0:10),d);
 for(let i=6;i<18;i++)ghostP(x(i),y,m,d);
 const f=y+d*.70,c=[crowd(F.split[0],4,x(0)+4,x(6)-14,f,26,132,['pA','pB'],3),crowd(F.split[1],4,x(6)+40,x(12)-40,f,26,132,['pAo','pBo'],6),crowd(F.split[2],4,x(12)+30,1895,f,26,132,['pAr','pBr'],9)];CNT.k3=c;
 for(const i of[6,12]){X.fillStyle=ORG;X.fillRect(x(i)-3,y-128,6,128+d*.78+70)}
 tag((x(0)+x(6))/2,898,440,134,[['55',74],['up to 6 months',32,I,FOOT]],{r:-.015});tag((x(6)+x(12))/2,898,440,134,[['17',74,A,'#B4520A'],['6 to 12 months',32,I,FOOT]],{r:.012,s:5});tag((x(12)+1900)/2,898,440,134,[['28',74,A,RED],['over a year',32,I,FOOT]],{r:-.01,s:9});
 title(9,0,['100 UNEMPLOYED PEOPLE'],1010,112,100);title(9,0,[['28 PAST A YEAR',HLO]],1010,240,112);hand('time out of work so far. Six planks reach the first orange line.',1010,350,50,1,-.01);
 brand();example('Source: ONS, Aug to Oct 2026. Shows time so far, not how long any one gap will last.')}
// ================= 4 what else holds it up =================
function k4(){X.drawImage(paper,0,0);blob(1330,520,330,'rgba(80,200,140,.34)',1);const y=640,d=190,a=170,W=1580,b=a+W,j=W*F.jsaShare;CNT.k4=[j/W];ravine(a,b,y+40);bank(-10,a,y,d,1);bank(b,1930,y,d,-1);
 ghostP(a,y,W,d);trestle(a+j-24,y,d);X.save();X.beginPath();X.rect(a-20,0,j+20,1080);X.clip();board(T.big,a-20,y+d*.18,W+20,d*.6,24);X.restore();
 X.fillStyle='#8a5a2a';X.fillRect(a+j-3,y+d*.18,5,d*.6+24);
 person('pA',a+j*.52,y+d*.5,330);
 tag(a+j/2+6,y+d*.78+92,390,128,[['£414 A MONTH',58,A,DGRN],['drawn to scale',27,I,FOOT]],{r:-.02});
 tag(a+j+(W-j)/2,y+d*.78+92,560,128,[['£1,386 STILL TO FIND',58,A,RED],['one plank = £1,800 of bills',27,I,FOOT]],{r:.012,s:7});
 title(9,0,['NEW STYLE JOBSEEKER’S ALLOWANCE'],1090,112,84);title(9,0,[['ABOUT A QUARTER OF A PLANK',HLG]],1090,236,100);
 hand('for up to 6 months, and many people will not qualify',1130,346,52,1,-.01);
 tag(1330,520,640,128,[['3 PLANKS LAST 3.9 MONTHS',52],['with this help, instead of 3',29,I,FOOT]],{r:-.012,s:12});
 brand();example('Example: age 25 or over, qualifies, £95.55 a week. Bills £1,800 a month.')}
// ================= 5 the bridge that is too long =================
function k5(){X.drawImage(paper,0,0);const y=690,d=180,a=150,w=205,b=a+3*w;ravine(a,b,y+40);bank(-10,a,y,d,1);bank(b,1930,y,d,-1);
 for(const i of[1,2])trestle(a+i*w,y,d);for(let i=0;i<6;i++)plankN(i,a+i*w-(i?0:12),y-(i>2?5:0),w+(i?0:12),d);
 tag(a+1.5*w,y+d*.78+74,440,92,[['3 PLANKS CROSS IT',52]],{r:-.015});tag(b+1.5*w,y+d*.78+74,480,92,[['3 SPARE: £5,400',52,A,'#B4520A']],{r:.012,s:6});
 // 194 places: what keeping up with prices needs. 145 are filled by interest.
 const cols=28,g=35,n=F.need,rows=Math.ceil(n/cols),cx=1310,cy=533,tw=cols*g+44,th=rows*g+40;pc(cx,cy,tw,th,'#17583a',5,11,4);let on=0,off=0;for(let i=0;i<n;i++){const px=cx-(cols-1)*g/2+(i%cols)*g,py=cy-(rows-1)*g/2+Math.floor(i/cols)*g;if(i<F.earn){X.save();sh(4,3,'#0006');X.drawImage(FACE.grn,px-19,py-19,38,38);X.restore();on++}else{X.beginPath();X.arc(px,py,13,0,7);X.fillStyle='#0b3320';X.fill();X.lineWidth=2.5;X.setLineDash([5,4]);X.strokeStyle='#FFBC68';X.stroke();X.setLineDash([]);off++}}CNT.k5=[on,off];
 tag(480,466,540,118,[['EARNS £145',62,A,DGRN],['a year, at 2.68%',27,I,FOOT]],{r:-.015,s:4});tag(480,600,540,118,[['NEEDS £194',62],['to keep up with 3.6% price rises',27,I,FOOT]],{r:.012,s:10});
 title(9,0,['TOO LONG HAS A PRICE TOO'],1060,112,96);title(9,0,[['ABOUT £50 A YEAR',HLO]],1060,238,108);
 hand('empty places = buying power lost',1310,344,48,1,0);
 brand();example('Example: a 3-month gap, six planks saved. 1 coin = £1. If the gap ran longer, the spare planks would be used.')}
async function boot(){await Promise.all(['40px Anton','600 40px Oswald','700 40px Caveat','600 40px Inter','400 40px Inter'].map(f=>document.fonts.load(f)));await Promise.all([paper,grain,logo,mark,...Object.values(S),...Object.values(T)].map(i=>i.decode()));X.imageSmoothingQuality='high';mkCoins();tint('dk1','#5a2f08','source-atop',.2);tint('dk2','#3f1f06','source-atop',.38);mkHeap();face('grn','#fff','#a9670f','#5b3206');return 1}
function shot(i){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;[k1,k2,k3,k4,k5][i-1]();return cv.toDataURL('image/png')}
