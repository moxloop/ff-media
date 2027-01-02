// Episode 16 helpers. Main picture: a garden path of 300 paving stones to the front door, 12 stones = 1 year, 1 stone = 1 monthly payment.
// Colours: orange = overpaying, green = interest saved, red = money lost. Blue is never used here (blue means investing).
const PALE='rgba(80,200,140,.34)',ORS='rgba(255,170,95,.55)',SND='rgba(226,196,140,.6)',PLM='rgba(190,140,160,.34)';
const CL=CARD,SAND='#E6CFA4';
const TC=(t,a,l,z=90,y=108,x=1010)=>title(t,a,l,x,y,z);
const TW={},CD=230,CS=7.6; // coin width, height of one coin
function mkTW(name,c1,c2,c3,e1,e2,ratio){const c=document.createElement('canvas');c.width=520;c.height=190;const G=c.getContext('2d'),R=208,r=.235,cx=260,cy=66,th=416*(ratio||CS/CD);const e=(y,q,f)=>{G.beginPath();G.ellipse(cx,cy+y,q,q*r,0,0,7);G.fillStyle=f;G.fill()};e(th+2,R+1,'#2e1804');const g0=G.createLinearGradient(cx-R,0,cx+R,0);g0.addColorStop(0,e2);g0.addColorStop(.35,e1);g0.addColorStop(.7,e2);g0.addColorStop(1,'#3a1d05');for(let i=th;i>0;i-=.7)e(i,R,g0);G.save();G.globalAlpha=.35;for(let i=0;i<70;i++){const a=i/70*Math.PI,x=cx+Math.cos(a)*R,y=cy+Math.sin(a)*R*r;G.fillStyle='#2e1804';G.fillRect(x-.8,y,1.6,th)}G.restore();e(0,R,'#4a2705');const g=G.createLinearGradient(cx-R,20,cx+R,110);g.addColorStop(0,c1);g.addColorStop(.5,c2);g.addColorStop(1,c3);e(-1,R-4,g);G.beginPath();G.ellipse(cx,cy-1,R*.76,R*.76*r,0,0,7);G.lineWidth=5;G.strokeStyle=c3;G.stroke();G.save();G.translate(cx,cy+2);G.scale(1,r+.03);G.font='400 210px Anton';G.textAlign='center';G.textBaseline='middle';G.fillStyle=c3;G.fillText('£',0,14);G.restore();TW[name]=c}
function coins(x,yb,n,set,z=1,o={}){const d=(o.d||CD)*z,s=(o.s||CS*(o.d||CD)/CD)*z,c=TW[set],w=d*520/416,h=w*190/520,N=Math.max(0,Math.round(n)),q=66/520*w;if(N&&!o.ns){X.save();X.globalAlpha*=.36;X.fillStyle='#1a120c';X.beginPath();X.ellipse(x+d*.05,yb-d*.02,d*.56,d*.14,0,0,7);X.fill();X.restore()}const y0=yb-d*.118-s,gl=((NOW%3.4)/3.4)*1.5-.25;for(let i=0;i<N;i++){const S0=o.k?o.k(i):set,j=JT[(i*7+Math.abs(Math.round(x)))%700][0]*d*.022;X.drawImage(TW[S0],x-w/2+j,y0-i*s-q,w,h);const g=1-Math.abs(i/Math.max(8,N)-gl)*9;if(g>0){X.save();X.globalCompositeOperation='screen';X.globalAlpha*=.5*g;X.drawImage(TW[S0],x-w/2+j,y0-i*s-q,w,h);X.restore()}}return N}
const topY=(yb,n,z=1,d=CD)=>yb-d*z*.118-n*CS*d/CD*z; // centre of the top face
const dash=(x0,y0,x1,y1,c=INK,w=5,D=[14,11])=>{X.save();X.setLineDash(D);X.lineWidth=w;X.lineCap='round';X.strokeStyle=c;X.lineDashOffset=-NOW*20;X.beginPath();X.moveTo(x0,y0);X.lineTo(x1,y1);X.stroke();X.restore()};
const stkS=(s,x,y,z,o={})=>at(x,y,()=>sticker(s,0,0,z,1,o.r||0,o.c||CARD,o.fg||INK,o.f||A,o.w||400));
let PB=[];const box=(k,x0,y0,x1,y1)=>PB.push([k,x0,y0,x1,y1]);
// the year ruler under the blocks
function ruler(x0,y,U,n,o={}){const h=o.h||52,k=o.k??1,W=n*U*k;if(k<=0)return;pc(x0+W/2,y+h/2,W+36,h,'#D9BE8E',12,7,3);box('ruler',x0-18,y,x0+W+18,y+h);X.fillStyle=INK;for(let i=0;i<=n*k+1e-6;i++){const b=i%(o.e||5)==0;X.fillRect(x0+i*U-(b?2:1),y+2,b?4:2,b?15:9);if(b)txt(''+i,x0+i*U,y+h-18,30,O,INK,'center',600)}if(o.l!==0&&k>=1)txt('YEARS',x0+W+18+58,y+h/2+1,30,O,INK,'center',600)}
const pt=(t,a,x,y,l,c=ORT,z=56,o={})=>ptag(t,a,x,y,meas(l,z)+z*.95,z*1.6,[[l,z,A,c]],o);
const yc=(t,x,y,n,s=.8,col=ORG,b=0)=>at(x,y,()=>dayCard(0,0,'YEAR',''+n,s,-.012,col),0,1+.06*b);
const grow=(p,r,n)=>p*Math.pow(1+r/100,n);
const KB={};for(const k of['st','gr'])KB[k]=im('k_'+k+'.png');
const who=(t,k,x,yb,h,o={})=>{const q=h*(SD[k][1]-48)/904;box('person',x-q*.16,yb-q,x+q*.16,yb);folk(t,k,x,yb,q,o)};
const pic=(k,x,yb,h,o={})=>{const [w,H,p]=SD[k],W=h*(w-2*p)/(H-2*p);if(o.box!==0)box(k,x-W/2,yb-h,x+W/2,yb);sprx(k,x,yb,h,{sw:.42*W/h*1.1,...o})};
// a portrait on a paper card: the figure from the waist up, arms may reach over the top edge
const PO={aw:0,ac:-54,bc:-10,bt:-10,cw:0,cs:0};
function face2(t,k,x,y,o={}){const w=172,h=196,[W0,H,p]=SD[k],s=430/904;at(x,y,()=>{pc(0,0,w,h,o.c||SAND,o.s||5,7,3);X.save();X.beginPath();X.rect(-w/2-22,-h/2-70,w+44,h+66);X.clip();X.translate(0,-h/2+16+PO[k]);X.rotate(.010*Math.sin(t*1.9+x+y));X.scale(s,s);sh(10,5,'#2a1f1455');X.drawImage(S[k],-W0/2,-p);X.restore()},0,1+.05*(o.b||0));box('person',x-w/2,y-h/2,x+w/2,y+h/2)}
// ---- stones, cut from a photographed slab
const q0=s=>{const r=rnd(s+11);r();r();return r()};
function slab(p,s,k='st',lw=2.5){const [a,b,d,e]=p,x0=Math.min(a[0],e[0]),x1=Math.max(b[0],d[0]),y0=Math.min(d[1],e[1]),y1=Math.max(a[1],b[1]),w=x1-x0,h=y1-y0,q=q0(s),m=Math.max(w,h),sc=Math.min(1,130/m),sw=w*sc*.9,shh=h*sc*.9;
 X.save();X.beginPath();X.moveTo(...a);X.lineTo(...b);X.lineTo(...d);X.lineTo(...e);X.closePath();X.clip();X.drawImage(KB[k],q*(160-sw),q0(s+500)*(160-shh),sw,shh,x0,y0,w,h);X.fillStyle=q>.5?`rgba(255,250,235,${(q-.5)*.42})`:`rgba(50,32,12,${(.5-q)*.42})`;X.fillRect(x0,y0,w,h);
 X.lineWidth=lw;X.strokeStyle='#ffffff88';X.beginPath();X.moveTo(a[0]+1,a[1]);X.lineTo(e[0]+1,e[1]+1);X.lineTo(d[0],d[1]+1);X.stroke();X.strokeStyle='#2a1c1077';X.beginPath();X.moveTo(a[0],a[1]-1);X.lineTo(b[0]-1,b[1]-1);X.lineTo(d[0]-1,d[1]);X.stroke();X.restore()}
const rslab=(x,y,w,h,s,k)=>slab([[x-w/2,y+h/2],[x+w/2,y+h/2],[x+w/2,y-h/2],[x-w/2,y-h/2]],s,k);
// path geometry: 25 columns (years), 12 rows (months) going back; the sides lean in
const geo=(x0,x1,yf,H)=>{const f=i=>(1-Math.pow(.915,i))/(1-Math.pow(.915,12)),vx=(x0+x1)/2;return {x0,x1,yf,H,pt:(c,i)=>{const v=f(i),x=x0+(x1-x0)*c/25;return [vx+(x-vx)*(1-.07*v),yf-H*v]}}};
const quad=(G,n,g=3)=>{const c=Math.floor(n/12),i=n%12,A=G.pt(c,i),B=G.pt(c+1,i),D=G.pt(c+1,i+1),E=G.pt(c,i+1);return [[A[0]+g,A[1]-g*.5],[B[0]-g,B[1]-g*.5],[D[0]-g,D[1]+g*.4],[E[0]+g,E[1]+g*.4]]};
const mid=(G,n)=>{const q=quad(G,n);return [(q[0][0]+q[1][0]+q[2][0]+q[3][0])/4,(q[0][1]+q[2][1])/2]};
// N stones laid out of 300; the empty places at the end show as green dashed slots when slots is set
function path(G,N,slots,nbox){const key=['p',G.x0,G.x1,G.yf,G.H,N,slots?1:0].join(),pad=40,c=layer(key,G.x1-G.x0+2*pad,G.H+2*pad,()=>{X.translate(pad-G.x0,pad-(G.yf-G.H));
  X.save();sh(20,11);X.beginPath();X.moveTo(...G.pt(0,0));X.lineTo(...G.pt(25,0));X.lineTo(...G.pt(25,12));X.lineTo(...G.pt(0,12));X.closePath();X.fillStyle='#5d4630';X.fill();X.restore();tex();
  for(let i=11;i>=0;i--)for(let k=0;k<25;k++){const n=k*12+i,p=quad(G,n);if(n<N)slab(p,n,'st',2);else if(slots){X.save();X.beginPath();p.forEach((q,j)=>j?X.lineTo(...q):X.moveTo(...q));X.closePath();X.fillStyle='#3a2a1c';X.fill();X.setLineDash([7,5]);X.lineWidth=2.5;X.strokeStyle='#8fe0b6';X.stroke();X.restore()}}
  for(let k=0;k<25;k++)if(k*12<N){const A=G.pt(k,0),B=G.pt(k+1,0);X.fillStyle='#7c7264';X.fillRect(A[0]+3,A[1]-2,B[0]-A[0]-6,10)}});
 X.drawImage(c,G.x0-pad,G.yf-G.H-pad);if(nbox!==0)box('path',G.x0,G.yf-G.H,G.x1,G.yf);
 const gl=((NOW%4)/4)*34-4;X.save();X.globalCompositeOperation='screen';for(let k=0;k<25;k++){const g=1-Math.abs(k-gl)/1.8;if(g<=0||k*12>=N)continue;const a=G.pt(k,0),b=G.pt(k+1,0),d=G.pt(k+1,12),e=G.pt(k,12);X.fillStyle=`rgba(255,236,190,${.30*g})`;X.beginPath();X.moveTo(...a);X.lineTo(...b);X.lineTo(...d);X.lineTo(...e);X.fill()}X.restore();return N}
// side-on slabs in a pile that can be counted
function pile(x,yb,n,w,h){for(let i=0;i<n;i++){const y=yb-i*h,j=(q0(i*13+5)-.5)*9;if(!i){X.save();sh(16,8);X.fillStyle='#1f5a3a';X.fillRect(x-w/2,y-h+2,w,h-2);X.restore()}slab([[x-w/2+j,y],[x+w/2+j,y],[x+w/2+j,y-h+2.5],[x-w/2+j,y-h+2.5]],i+40,'gr',2)}if(n)box('pile',x-w/2,yb-n*h,x+w/2,yb);return n}
// coins landing one by one: n coins between t=a and a+d. Returns how many have landed
function land(t,a,d,x,yb,n,set,D,s){const u=(t-a)/d*n,k=clamp(Math.floor(u),0,n);coinsT(x,yb,k,set,D,s);if(u>0&&k<n){const f=u-k,K=set+'_'+D+'_'+s;if(TW[K])coins(x,yb-k*s-(1-f*f)*130,1,K,1,{d:D,s,ns:1});}return k}
const clinks=(a,d,n,g=.8,m=14)=>{const q=Math.min(n,m);for(let i=0;i<q;i++)ev(a+(i+1)*d/q,'clink',g)};
const BASE=['£200,000 over 25 years at 5%: an example rate.','Average new fixed deals were nearer 6% in December 2026.'];
const N2=(...a)=>[...a,...BASE];
function penny(x,y,d){const g=X.createLinearGradient(x-d/2,y-d/2,x+d/2,y+d/2);g.addColorStop(0,'#f0b184');g.addColorStop(.5,'#bd6a3a');g.addColorStop(1,'#7c3c1c');X.beginPath();X.arc(x+1.5,y+2.5,d/2,0,7);X.fillStyle='#2a140a55';X.fill();X.beginPath();X.arc(x,y,d/2,0,7);X.fillStyle=g;X.fill();X.lineWidth=1.6;X.strokeStyle='#6b3115';X.stroke();X.beginPath();X.arc(x,y,d*.36,0,7);X.strokeStyle='#7c3c1c99';X.stroke();txt('1',x,y+1,d*.46,A,'#5c2810')}
function pound(x,y,d){X.save();sh(16,8);X.beginPath();for(let i=0;i<=12;i++){const a=i/12*6.283+.26;X.lineTo(x+Math.cos(a)*d/2,y+Math.sin(a)*d/2)}X.closePath();const g=X.createLinearGradient(x-d/2,y-d/2,x+d/2,y+d/2);g.addColorStop(0,'#ffe9a3');g.addColorStop(.5,'#e9ae3c');g.addColorStop(1,'#a9670f');X.fillStyle=g;X.fill();X.restore();X.beginPath();X.arc(x,y,d*.35,0,7);const k=X.createLinearGradient(x-d/3,y-d/3,x+d/3,y+d/3);k.addColorStop(0,'#fbfcfd');k.addColorStop(.5,'#c3cad0');k.addColorStop(1,'#8d979f');X.fillStyle=k;X.fill();X.lineWidth=3;X.strokeStyle='#8a5410';X.stroke();txt('£1',x,y+2,d*.36,A,'#3d444b')}
const _boot=boot;boot=async function(){await _boot();await Promise.all(Object.values(KB).map(i=>i.decode()));return 1};
// towers whose coins are thicker than usual need a thicker picture: coinsT(x,yb,n,set,d,s)
const TK_={};function coinsT(x,yb,n,set,d,s,o={}){const key=set+'_'+d+'_'+s;if(!TW[key]){const C={gd:['#ffe9a3','#f4b63c','#a9690f','#e0a03a','#8a5410'],or:['#ffd2a0','#ff9a3c','#a04400','#ffa14a','#b34e00'],bl:['#cfe7ff','#4aa3f7','#0b4a92','#5aaefc','#0d56a5'],gr:['#d2f7e0','#50c88c','#14633f','#5ad49a','#1b7a4e'],rd:['#ffc0b5','#d9543f','#7a1c10','#e0604b','#8f2617'],gy:['#f4efe2','#cfc6b2','#7b725f','#c4baa4','#6e675a']}[set];mkTW(key,...C,s/d)}const N=Math.round(n);if(N>0)box('coins',x-d/2,yb-N*s-d*.23,x+d/2,yb);return coins(x,yb,N,key,1,{...o,d,s})}
const tTop=(yb,n,d,s)=>yb-d*.118-n*s;