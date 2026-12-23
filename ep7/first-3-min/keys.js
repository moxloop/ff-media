// Episode 7 key pictures. Main picture: a heap of 3,000 coins (1 coin = £1) and the tool that empties it.
const gbp=n=>'£'+Math.round(n).toLocaleString('en-GB'),p2=n=>'£'+n.toFixed(2);
const VAR={};
function tint(name,col,mode,a){VAR[name]=CN.map(s=>{const c=document.createElement('canvas');c.width=c.height=120;const G=c.getContext('2d');G.drawImage(s,0,0);G.globalCompositeOperation=mode;G.globalAlpha=a;G.fillStyle=col;G.fillRect(0,0,120,120);G.globalAlpha=1;G.globalCompositeOperation='destination-in';G.drawImage(s,0,0);return c})}
const cset=(set,x,y,d,v)=>X.drawImage(set[v],x-d*.6,y-d*.6,d*1.2,d*1.2);
// ---- the heap: coin i sits on shell i^(1/3), so heap(n) is always the first n coins and the outer coins leave first
const HP=[];function mkHeap(){const r=rnd(207);r();for(let i=0;i<3000;i++){const f=Math.cbrt((i+.5)/3000),h=1-Math.sqrt(r()),a=r()*6.2832,q=1-h,hh=h*(1-.12*h);HP.push({i,x:q*Math.cos(a)*f,z:q*Math.sin(a)*f,y:hh*f,v:Math.floor(r()*8),j:r()})}HP.sort((a,b)=>(a.z*.55-a.y*1.0)-(b.z*.55-b.y*1.0)||a.i-b.i)
 HP.sort((a,b)=>a.z+a.y*.35-(b.z+b.y*.35))}
let COUNT={};
function heap(x,yb,n,R,H,d,key){let k=0;const D=R*.2;if(n>0){const f=Math.cbrt(n/3000);X.save();X.globalAlpha=.34;X.filter='blur(14px)';X.fillStyle='#2a1f14';X.beginPath();X.ellipse(x+14,yb+8,R*f*1.06,D*f*1.25+8,0,0,7);X.fill();X.restore()}
 for(const c of HP){if(c.i>=n)continue;const px=x+c.x*R,py=yb+c.z*D-c.y*H;const s=c.x*.9+c.z*-.1-c.y*.5+(c.j-.5)*.5;cset(s>.33?VAR.dk2:s>.05?VAR.dk1:CN,px,py,d,c.v);k++}COUNT[key||'heap']=k}
function ghost(x,yb,R,H){X.save();X.setLineDash([16,13]);X.lineWidth=5;X.strokeStyle='#8a775c';X.lineCap='round';X.lineJoin='round';const a=yb-H*.95;X.beginPath();X.moveTo(x-R*1.05,yb+2);X.lineTo(x-R*.12,a+22);X.quadraticCurveTo(x,a-14,x+R*.12,a+22);X.lineTo(x+R*1.05,yb+2);X.stroke();X.beginPath();X.ellipse(x,yb+2,R*1.05,R*.22,0,0,Math.PI);X.stroke();X.restore()}
// ---- tools: bowl centre (in the picture's own pixels) and how wide its load may be
const TL={shovel:[250,322,1],scoop:[300,235,1],spoon:[192,262,1],tea:[165,258,1]};
function tool(k,x,y,s,n,d,o={}){const [cx,cy]=TL[k],[w,h]=SD[k];at(x,y,()=>{X.save();if(o.shadow!==0)sh(18,11);X.drawImage(S[k],-cx*s,-cy*s,w*s,h*s);X.restore();
  const f=Math.cbrt(n/86),R=(o.R||150)*f,H=(o.H||105)*f,r=rnd(31+n);r();const L=[];for(let i=0;i<n;i++){const g=Math.cbrt((i+.5)/n),hh=(1-Math.sqrt(r()))*.95,a=r()*6.2832;L.push([(1-hh)*Math.cos(a)*g*R,(1-hh)*Math.sin(a)*g*R*(o.sq||.42),hh*g*H,Math.floor(r()*8)])}
  L.sort((a,b)=>a[1]+a[2]*.3-(b[1]+b[2]*.3));let c=0;for(const q of L){cset(q[0]>R*.35?VAR.dk1:CN,q[0],q[1]-q[2],d,q[3]);c++}COUNT[k+n]=c},o.r||0)}
// torn paper tag with a string hole; lines = [text,size,font,colour]
function tag(x,y,w,h,lines,o={}){at(x,y,()=>{pc(0,0,w,h,o.c||CARD,o.s||21,8,4);let yy=-h/2+(o.top||0);const tot=lines.reduce((a,l)=>a+l[1]*1.16,0);yy=-tot/2;for(const l of lines){if(l[4])hl(0,yy+l[1]*.58,meas(l[0],l[1],l[2]||A,l[2]==O||l[2]==I?600:400)+l[1]*.4,l[1]*1.02,1,l[4]);txt(l[0],0,yy+l[1]*(lines.length>1?.6:.665),l[1],l[2]||A,l[3]||INK,'center',l[2]==V?700:l[2]==O||l[2]==I?600:400);yy+=l[1]*1.16}},o.r||0)}
const RULE='Example: £3,000 at 25.09% a year. Minimum = interest + 1% of balance, at least £5. No new spending.';
const first=MIN[0],LAST=MIN.length;
const ym=n=>[Math.floor(n/12),n%12];
// ================= 1 the heap and the first shovel =================
function k1(){X.drawImage(paper,0,0);blob(1400,500,455,SKY,1);ground(845);
 heap(1330,900,3000,520,470,38,'k1');
 at(1010,905,()=>card(0,0,300,-.1));
 tag(1650,936,350,128,[['£3,000 OWED',56],['3,000 coins: 1 coin = £1',25,I,'#2c2e34']],{r:.03});
 tool('shovel',345,735,.86,86,38,{R:128,H:150});
 tag(330,932,480,112,[['FIRST MINIMUM £86.49',47]],{r:-.025,s:33});
 title(9,0,['EVERY MINIMUM PAID.'],640,170,84);title(9,0,[['28 YEARS 5 MONTHS',HLO]],640,300,138);
 hand('and that’s the slow end: many cards ask for more',640,418,50,1,-.015);
 brand();example(RULE)}
// ================= 2 where the first £86.49 goes =================
function tray(x,y,cols,n,col,set,d,w,h){pc(x,y,w,h,col,n,11,4);const gx=(w-54)/cols,gy=d*1.08,rows=Math.ceil(n/cols),y0=y-(rows-1)*gy/2;let c=0;for(let i=0;i<n;i++){const q=i%cols,r=Math.floor(i/cols);X.save();sh(5,4,'#0006');X.drawImage(set,x-(cols-1)*gx/2+q*gx-d*.6,y0+r*gy-d*.6,d*1.2,d*1.2);X.restore();c++}return c}
function k2(){X.drawImage(paper,0,0);blob(560,560,430,'rgba(198,58,43,.20)',1);blob(1480,560,360,'rgba(80,200,140,.36)',1,2);ground(960);
 title(9,0,['THE FIRST £86.49, COUNTED'],1035,108,92);
 const a=tray(640,560,10,56,'#7d2319',FACE.red,70,890,500),b=tray(1510,560,6,30,'#17583a',FACE.grn,70,560,440);COUNT.k2=[a,b];
 tool('shovel',1660,150,.29,0,36);tag(640,258,620,100,[['INTEREST £56.49',66,A,RED]],{r:-.015});
 tag(1510,288,560,100,[['OFF THE DEBT £30.00',58,A,DGRN]],{r:.015,s:8});
 // the odd 49p, as a small coin after the 56
 at(640+246,752,()=>{X.save();sh(5,4,'#0006');X.drawImage(FACE.p49,-34,-34,68,68);X.restore()});
 sticker('+49p',640+330,752,30,1,.03,CARD,INK,O,600);
 hand('56 of the 86 coins only cover this month’s interest',640,882,50,1,-.012);
 hand('30 make the heap smaller',1510,842,56,1,.012);
 brand();example('Example: £3,000 at 25.09% a year, first month. 1 coin = £1.')}
// ================= 3 the shovel turns into a teaspoon =================
function k3(){X.drawImage(paper,0,0);blob(980,560,450,WARM,1);ground(815);
 title(9,0,['AS THE DEBT SHRINKS,',['SO DOES THE PAYMENT',HLO]],1040,122,104);hand('each one holds that month’s payment: 1 coin = £1',1130,366,50,1,-.012);
 const st=[['shovel',275,.68,1,'MONTH 1',86],['scoop',765,.56,60,'YEAR 5',48],['spoon',1215,.62,120,'YEAR 10',26],['tea',1640,.46,300,'YEAR 25',5]],Y=655,d=36;
 const ox={shovel:-105,scoop:-20,spoon:-75,tea:-55};
 for(const [k,x,s,m,l,n] of st){const p=MIN[m-1];tool(k,x+ox[k],Y,s,n,d,{R:122,H:142,sq:.4});
  tag(x,870,330,196,[[l,38,O,'#6b5636'],[p2(p[0]),84,A,INK],[gbp(p[3])+' still owed',29,I,'#2c2e34']],{r:(m%7-2)*.006,s:m+3})}
 for(const x of [518,988,1426])arrow(x-26,868,x+30,868,1,ORG,0);
 brand();example(RULE)}
// ================= 4 every payment, laid in a row =================
function k4(){X.drawImage(paper,0,0);blob(1330,440,390,SKY,1);
 const x0=112,W=1700,yb=895,sc=6.6,w=W/LAST;ground(yb+4);let tot=[0,0,0];
 X.save();sh(16,9);X.fillStyle=CARD;X.beginPath();X.moveTo(x0-10,yb+6);for(let i=0;i<LAST;i++){X.lineTo(x0+i*w-(i?0:10),yb-MIN[i][0]*sc-9)}X.lineTo(x0+W+10,yb-22);X.lineTo(x0+W+10,yb+6);X.fill();X.restore();
 for(let i=0;i<LAST;i++){const [p,int,off]=MIN[i],x=x0+i*w,g=i%2;X.fillStyle=g?'#C63A2B':'#a92d20';X.fillRect(x,yb-int*sc,w-.9,int*sc);X.fillStyle=g?'#2a9a66':'#1F7A4F';X.fillRect(x,yb-p*sc,w-.9,off*sc);tot[0]+=p;tot[1]+=int;tot[2]++}COUNT.k4=tot;
 X.beginPath();X.rect(x0,yb-600,W,600);X.save();X.beginPath();X.moveTo(x0,yb);for(let i=0;i<LAST;i++)X.lineTo(x0+i*w,yb-MIN[i][0]*sc);X.lineTo(x0+W,yb);X.closePath();tex();X.restore();
 for(const [m,l] of [[1,'MONTH 1'],[60,'YEAR 5'],[120,'YEAR 10'],[240,'YEAR 20'],[341,'341st']]){const x=x0+(m-.5)*w;X.fillStyle=INK;X.fillRect(x-2,yb+2,4,18);sticker(l,clamp(x,112,1790),yb+46,27,1,0,CARD,INK,O,600,.45)}
 // cake with 28 candles, one for each full year
 const cx=1560,cyb=742,s=.70;pc(cx,cyb+14,470,40,'#A98A5C',6,10,4);at(cx,cyb,()=>{sprite('cake',0,0,556*s);const ex=0,ey=-(604-24-168)*s,L=[];for(let i=0;i<28;i++){const a=(i+.5)/28*6.2832;L.push([Math.cos(a)*205*s,Math.sin(a)*70*s,i])}L.sort((a,b)=>a[1]-b[1]);const cc=[ORG,'#178AFD0'.slice(0,0)||RED,CARD,'#1F7A4F'];
  for(const [x,y,i] of L){const h=66,X0=ex+x,Y0=ey+y;X.save();sh(4,3,'#2a1f1455');X.fillStyle=['#FF8A1F','#C63A2B','#1F7A4F'][i%3];X.fillRect(X0-4.5,Y0-h,9,h);X.restore();X.fillStyle='#ffffff99';X.fillRect(X0-3,Y0-h,2.5,h);const g=X.createRadialGradient(X0,Y0-h-12,1,X0,Y0-h-12,13);g.addColorStop(0,'#fff7c9');g.addColorStop(.55,'#ffc23c');g.addColorStop(1,'#f0781a');X.fillStyle=g;X.beginPath();X.moveTo(X0,Y0-h-27);X.quadraticCurveTo(X0+9,Y0-h-9,X0,Y0-h-2);X.quadraticCurveTo(X0-9,Y0-h-9,X0,Y0-h-27);X.fill()}COUNT.candles=L.length});
 title(9,0,['341 PAYMENTS'],800,150,116);title(9,0,[['28 YEARS 5 MONTHS',HLO]],800,285,104);
 hand('A baby born at the start turns 28 before it is paid off.',830,392,46,1,-.012);
 tag(960,500,560,106,[['INTEREST PAID £5,433',56,A,RED]],{r:-.012,s:4});
 sticker('INTEREST',330,790,40,1,-.02,CARD,RED);sticker('OFF THE DEBT',650,606,40,1,.02,CARD,DGRN);arrow(524,622,452,654,1,INK,-8);
 hand('on £3,000 borrowed',960,588,44,1,-.012);
 brand();example(RULE)}
// ================= 5 same first payment, held =================
function k5(){X.drawImage(paper,0,0);blob(480,560,380,'rgba(198,58,43,.17)',1);blob(1440,560,380,'rgba(80,200,140,.36)',1,3);ground(770);
 const m=HELD.length,a=MIN[m-1],R=365,H=330,d=27,yb=805;
 title(9,0,['SAME FIRST PAYMENT: £86.49'],1010,100,84);
 ghost(470,yb,R,H);heap(470,yb,Math.round(a[3]),R,H,d,'k5L');ghost(1450,yb,R,H);
 tool('scoop',165,600,.42,49,d*.9,{R:84,H:96});
 tool('shovel',1385,700,.62,0,d);
 dayCard(960,400,'MONTH',''+m,1);
 tag(470,268,500,92,[['LEFT TO SHRINK',56]],{r:-.015});tag(1450,268,560,92,[['HELD AT £86.49',56]],{r:.015,s:6});
 tag(470,912,640,150,[[gbp(a[3])+' STILL OWED',62,A,RED],['28 years 5 months in all, £5,433 interest',29,I,'#2c2e34']],{r:-.008,s:9});
 tag(1450,912,640,150,[['CLEARED',62,A,DGRN],['4 years 9 months in all, £1,909 interest',29,I,'#2c2e34']],{r:.008,s:12});
 hand('dotted line:',960,612,44,1);hand('the £3,000',960,660,44,1);hand('at the start',960,708,44,1);
 brand();example('Example: £3,000 at 25.09%. Left: interest + 1%, at least £5. A comparison, not a suggestion.')}
const FACE={};
function face(name,c1,c2,c3,t){const c=document.createElement('canvas');c.width=c.height=160;const G=c.getContext('2d');G.translate(80,80);const e=(y,r,f)=>{G.beginPath();G.arc(0,y,r,0,7);G.fillStyle=f;G.fill()};e(4,66,c3);e(0,66,c2);const g=G.createLinearGradient(-55,-55,55,55);g.addColorStop(0,'#ffe9a3');g.addColorStop(.5,'#f4b63c');g.addColorStop(1,'#cf861a');const g2=G.createLinearGradient(-55,-55,55,55);g2.addColorStop(0,'#fff');g2.addColorStop(1,c1);e(0,61,t?g2:g);G.beginPath();G.arc(0,0,49,0,7);G.lineWidth=3;G.strokeStyle=t?'#7d868d':'#a9690f';G.stroke();for(let i=0;i<40;i++){G.save();G.rotate(i/40*6.2832);G.fillStyle='#0002';G.fillRect(55,-1.5,6,3);G.restore()}G.font=`400 ${t?46:64}px Anton`;G.textAlign='center';G.textBaseline='middle';G.fillStyle='#fff7';G.fillText(t||'£',1.5,6.5);G.fillStyle=t?'#4b545b':'#94590c';G.fillText(t||'£',0,5);FACE[name]=c}
async function boot(){await document.fonts.load('40px Anton');await Promise.all(['40px Anton','600 40px Oswald','700 40px Caveat','600 40px Inter'].map(f=>document.fonts.load(f)));await Promise.all([paper,grain,logo,mark,...Object.values(S)].map(i=>i.decode()));X.imageSmoothingQuality='high';mkCoins();tint('dk1','#5a2f08','source-atop',.2);tint('dk2','#3f1f06','source-atop',.38);mkHeap();face('red','#fff','#a9670f','#5b3206');FACE.grn=FACE.red;face('p49','#a9b4bb','#8a949b','#4b545b','p');return 1}
function shot(i){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;[k1,k2,k3,k4,k5][i-1]();return cv.toDataURL('image/png')}
