// Episode 7 thumbnails, drawn from the episode's own pictures and kit (lib.js, keys.js). Master 1920x1080, upload 1280x720.
const CREAM='#F7F3EA';
function bg(gx,gy,gr){X.fillStyle=INK;X.fillRect(0,0,1920,1080);const g=X.createRadialGradient(gx,gy,40,gx,gy,gr);g.addColorStop(0,'rgba(255,138,31,.42)');g.addColorStop(1,'rgba(255,138,31,0)');X.fillStyle=g;X.fillRect(0,0,1920,1080)}
function big(s,x,y,z,c,d){txt(s,x+d,y+d,z,A,'#000','left');txt(s,x,y,z,A,c,'left')}
function fmark(){const h=130,w=h*mark.naturalWidth/mark.naturalHeight;X.drawImage(mark,1850-w,70,w,h)}
function stamp(s,x,y,z,r){const w=meas(s,z)+z*.8,h=z*1.5;at(x+w/2,y,()=>{X.lineWidth=9;X.strokeStyle=CREAM;X.beginPath();X.roundRect(-w/2,-h/2,w,h,14);X.stroke();txt(s,0,z*.04,z,A,CREAM)},r)}
// the cake from key picture 4: 28 candles, one for each full year
function cake28(cx,cyb,s){at(cx,cyb,()=>{sprite('cake',0,0,556*s);const ey=-(604-24-168)*s,L=[];for(let i=0;i<28;i++){const a=(i+.5)/28*6.2832;L.push([Math.cos(a)*205*s,Math.sin(a)*70*s,i])}L.sort((a,b)=>a[1]-b[1]);const u=s/.7;
 for(const [x,y0,i] of L){const h=66*u,y=ey+y0;X.fillStyle=['#FF8A1F','#C63A2B','#1F7A4F'][i%3];X.fillRect(x-5*u,y-h,10*u,h);X.fillStyle='#ffffff99';X.fillRect(x-3.5*u,y-h,3*u,h);const g=X.createRadialGradient(x,y-h-12*u,1,x,y-h-12*u,13*u);g.addColorStop(0,'#fff7c9');g.addColorStop(.55,'#ffc23c');g.addColorStop(1,'#f0781a');X.fillStyle=g;X.beginPath();X.moveTo(x,y-h-27*u);X.quadraticCurveTo(x+9*u,y-h-9*u,x,y-h-2*u);X.quadraticCurveTo(x-9*u,y-h-9*u,x,y-h-27*u);X.fill()}COUNT.candles=L.length})}
const NOTE='Example: £3,000 at 25.09%. Minimum = interest + 1%, at least £5. No new spending.';
const FIRST=MIN[0][0],FLOOR=MIN[LAST-2][0];
function tA(){bg(1500,600,800);big('£3,000 CARD DEBT',110,160,136,CREAM,6);big('28 YEARS',104,440,312,ORG,14);
 stamp('PAYING ONLY THE MINIMUM',112,750,86,-.035);big('And that’s the slow end',112,912,78,CREAM,4);txt(NOTE,112,1016,29,I,'#d6d2c8','left',500);
 heap(1560,892,3000,285,125,32,'A');cake28(1560,835,.82);fmark()}
function bigArrow(x0,x1,y,c){const f=d=>{X.beginPath();X.moveTo(x0+d,y-17+d);X.lineTo(x1-70+d,y-17+d);X.lineTo(x1-70+d,y-58+d);X.lineTo(x1+d,y+d);X.lineTo(x1-70+d,y+58+d);X.lineTo(x1-70+d,y+17+d);X.lineTo(x0+d,y+17+d);X.closePath();X.fill()};X.fillStyle='#000';f(9);X.fillStyle=c;f(0)}
function tB(){bg(1330,520,900);big('MINIMUM PAYMENTS SHRINK',110,158,134,CREAM,6);
 big('£'+Math.floor(FIRST),104,422,290,ORG,14);bigArrow(700,1010,422,CREAM);big('£'+FLOOR,1150,422,290,ORG,14);
 tool('shovel',330,765,.74,86,38,{R:128,H:146});tool('tea',1255,698,.62,5,46,{R:118,H:120,sq:.4});
 stamp('28 YEARS TO CLEAR',880,838,70,-.025);big('£3,000, at the slow end',884,958,58,CREAM,4);txt(NOTE,112,1036,29,I,'#d6d2c8','left',500);fmark()}
async function bootT(){await boot();return LAST}
function thumb(k,w){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;({A:tA,B:tB})[k]();if(w==1920)return cv.toDataURL('image/png');const c=document.createElement('canvas');c.width=w;c.height=w*9/16;const G=c.getContext('2d',{alpha:false});G.imageSmoothingQuality='high';G.drawImage(cv,0,0,c.width,c.height);return c.toDataURL('image/png')}
