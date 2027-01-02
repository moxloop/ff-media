// Episode 16. Main picture: a path of 300 paving stones to the front door, 12 stones = 1 year, 1 stone = 1 monthly payment.
// path(): stones are numbered 0..299 in payment order, 12 to a column (front to back), so the last ones are at the house.
const q0=(s)=>{const r=rnd(s+11);r();r();return r()};
function slab(p,s,c,o={}){const [a,b,d,e]=p,sh0=q0(s)-.5;X.beginPath();X.moveTo(...a);X.lineTo(...b);X.lineTo(...d);X.lineTo(...e);X.closePath();
 const g=X.createLinearGradient(a[0],e[1],b[0],a[1]),L=(h,k)=>{const n=parseInt(h.slice(1),16);return 'rgb('+[n>>16,n>>8&255,n&255].map(v=>Math.round(clamp(v+k,0,255))).join()+')'};
 g.addColorStop(0,L(c,26+sh0*34));g.addColorStop(.55,L(c,sh0*34));g.addColorStop(1,L(c,-26+sh0*34));X.fillStyle=g;X.fill();
 X.save();X.clip();const r=rnd(s*7+3);r();for(let i=0;i<9;i++){X.fillStyle=r()>.5?'#fff3':'#0002';X.beginPath();X.ellipse(mix(a[0],b[0],r()),mix(e[1],a[1],r()),1+r()*3,.6+r()*1.4,0,0,7);X.fill()}
 X.lineWidth=3;X.strokeStyle='#ffffff66';X.beginPath();X.moveTo(a[0]+1,a[1]);X.lineTo(e[0]+1,e[1]+1);X.lineTo(d[0],d[1]+1);X.stroke();X.strokeStyle='#2a1c1055';X.beginPath();X.moveTo(a[0],a[1]-1);X.lineTo(b[0]-1,b[1]-1);X.lineTo(d[0]-1,d[1]);X.stroke();X.restore()}
const STN='#B9AD9A',GST='#63C793',BST='#8FBCE6';
// geometry: front edge x0..x1 at yf, 12 rows going back, each a little shorter; the sides lean in
const geo=(x0,x1,yf,H)=>{const f=i=>{const u=i/12;return (1-Math.pow(.915,i))/(1-Math.pow(.915,12))},vx=(x0+x1)/2;return {x0,x1,yf,H,pt:(c,i)=>{const v=f(i),x=x0+(x1-x0)*c/25;return [vx+(x-vx)*(1-.07*v),yf-H*v]}}};
function path(G,o={}){const gone=o.gone||0,N=300-gone,g=3;
 X.save();sh(22,12);X.beginPath();X.moveTo(...G.pt(0,0));X.lineTo(...G.pt(25,0));X.lineTo(...G.pt(25,12));X.lineTo(...G.pt(0,12));X.closePath();X.fillStyle='#5d4630';X.fill();X.restore();tex();
 for(let i=11;i>=0;i--)for(let c=0;c<25;c++){const n=c*12+i,A=G.pt(c,i),B=G.pt(c+1,i),D=G.pt(c+1,i+1),E=G.pt(c,i+1),p=[[A[0]+g,A[1]-g*.6],[B[0]-g,B[1]-g*.6],[D[0]-g,D[1]+g*.5],[E[0]+g,E[1]+g*.5]];
  if(n<N)slab(p,n,o.col?o.col(n):STN);
  else{X.save();X.beginPath();p.forEach((q,j)=>j?X.lineTo(...q):X.moveTo(...q));X.closePath();X.fillStyle='#3a2a1c';X.fill();X.setLineDash([7,5]);X.lineWidth=2.5;X.strokeStyle='#8fe0b6';X.stroke();X.restore()}}
 // thickness of the front edge
 for(let c=0;c<25;c++)if(c*12<N){const A=G.pt(c,0),B=G.pt(c+1,0);X.fillStyle=o.col?'#00000055':'#7c7264';X.fillRect(A[0]+g,A[1]-g*.6,B[0]-A[0]-2*g,11)}}
// one flat slab seen side on, for piles that can be counted
function pile(x,yb,n,w,h,c){for(let i=0;i<n;i++){const y=yb-i*h,j=(q0(i*13+5)-.5)*9;if(!i){X.save();sh(16,8);X.fillStyle='#333';X.fillRect(x-w/2,y-h+2,w,h-2);X.restore()}slab([[x-w/2+j,y],[x+w/2+j,y],[x+w/2+j,y-h+2.5],[x-w/2+j,y-h+2.5]],i+40,c)}}
function yrs(G,l){for(const [c,s] of l){const A=G.pt(c,0);X.fillStyle=INK;X.fillRect(A[0]-2,A[1]+13,4,14);txt(s,A[0],A[1]+45,30,O,INK,'center',600)}}
// two-line small print
function ex2(a){const z=20.5,w=Math.max(...a.map(s=>meas(s,z,I,600)))+40,h=a.length*27+16;pc(48+w/2,1060-h/2,w,h,CARD,9,4,3);a.forEach((s,i)=>txt(s,68,1060-h+21+i*27,z,I,'#2c2e34','left',600))}
const NOTE=['£200,000, 25 years, 5% example rate. Average new fixed deals were nearer 6% in December 2026.'];
// flat coins for towers
const TW={};function mkTW(name,c1,c2,c3,e1,e2){const c=document.createElement('canvas');c.width=520;c.height=190;const G=c.getContext('2d'),R=208,r=.235,cx=260,cy=66,th=44;const e=(y,q,f)=>{G.beginPath();G.ellipse(cx,cy+y,q,q*r,0,0,7);G.fillStyle=f;G.fill()};e(th+2,R+1,'#2e1804');const g0=G.createLinearGradient(cx-R,0,cx+R,0);g0.addColorStop(0,e2);g0.addColorStop(.35,e1);g0.addColorStop(.7,e2);g0.addColorStop(1,'#2a1505');for(let i=th;i>0;i-=.7)e(i,R,g0);G.save();G.globalAlpha=.35;for(let i=0;i<70;i++){const a=i/70*Math.PI,x=cx+Math.cos(a)*R,y=cy+Math.sin(a)*R*r;G.fillStyle='#2e1804';G.fillRect(x-.8,y,1.6,th)}G.restore();e(0,R,'#4a2705');const g=G.createLinearGradient(cx-R,20,cx+R,110);g.addColorStop(0,c1);g.addColorStop(.5,c2);g.addColorStop(1,c3);e(-1,R-4,g);G.beginPath();G.ellipse(cx,cy-1,R*.76,R*.76*r,0,0,7);G.lineWidth=5;G.strokeStyle=c3;G.stroke();G.save();G.translate(cx,cy+2);G.scale(1,r+.03);G.font='400 210px Anton';G.textAlign='center';G.textBaseline='middle';G.fillStyle=c3;G.fillText('£',0,14);G.restore();TW[name]=c}
// n whole coins, d wide, each s high; k(i) picks the colour. Returns the y of the top
function tower(x,yb,n,d,s,k){const w=d*520/416,h=(s/44+0)*190*1,sc=w/520;X.save();X.globalAlpha=.34;X.fillStyle='#1a120c';X.beginPath();X.ellipse(x+d*.05,yb,d*.57,d*.14,0,0,7);X.fill();X.restore();for(let i=0;i<n;i++){const j=(q0(i*7+3)-.5)*d*.03;X.drawImage(TW[typeof k=='string'?k:k(i)],x-w/2+j,yb-d*.12-(i+1)*s-66*sc,w,190*sc)}return yb-d*.12-n*s}
function penny(x,y,d){const g=X.createLinearGradient(x-d/2,y-d/2,x+d/2,y+d/2);g.addColorStop(0,'#f0b184');g.addColorStop(.5,'#bd6a3a');g.addColorStop(1,'#7c3c1c');X.beginPath();X.arc(x+1.5,y+2.5,d/2,0,7);X.fillStyle='#2a140a55';X.fill();X.beginPath();X.arc(x,y,d/2,0,7);X.fillStyle=g;X.fill();X.lineWidth=1.6;X.strokeStyle='#6b3115';X.stroke();X.beginPath();X.arc(x,y,d*.36,0,7);X.strokeStyle='#7c3c1c99';X.stroke();txt('1',x,y+1,d*.46,A,'#5c2810')}
function pound(x,y,d){X.save();sh(16,8);X.beginPath();for(let i=0;i<=12;i++){const a=i/12*6.283+.26;X.lineTo(x+Math.cos(a)*d/2,y+Math.sin(a)*d/2)}X.closePath();const g=X.createLinearGradient(x-d/2,y-d/2,x+d/2,y+d/2);g.addColorStop(0,'#ffe9a3');g.addColorStop(.5,'#e9ae3c');g.addColorStop(1,'#a9670f');X.fillStyle=g;X.fill();X.restore();X.beginPath();X.arc(x,y,d*.35,0,7);const k=X.createLinearGradient(x-d/3,y-d/3,x+d/3,y+d/3);k.addColorStop(0,'#fbfcfd');k.addColorStop(.5,'#c3cad0');k.addColorStop(1,'#8d979f');X.fillStyle=k;X.fill();X.lineWidth=3;X.strokeStyle='#8a5410';X.stroke();txt('£1',x,y+2,d*.36,A,'#3d444b')}
function note50(x,y,r=0,s=1){at(x,y,()=>{pc(0,0,210,118,'#F3B6AC',5,6,2);X.lineWidth=2.5;X.strokeStyle='#8f2618';X.strokeRect(-97,-51,194,102);X.beginPath();X.ellipse(0,0,34,40,0,0,7);X.stroke();txt('£50',-66,-30,27,A,'#8f2618');txt('£50',66,31,27,A,'#8f2618')},r,s)}
const dash=(x0,y0,x1,y1,c=INK,w=6)=>{X.save();X.setLineDash([16,11]);X.lineWidth=w;X.strokeStyle=c;X.beginPath();X.moveTo(x0,y0);X.lineTo(x1,y1);X.stroke();X.restore()};
const ST=(s,x,y,z,c=CARD,fg=INK,r=0)=>sticker(s,x,y,z,1,r,c,fg);
const HD=(l,y=92,z=88,x=1010)=>title(9,0,l,x,y,z);
function boot(){mkCoins();mkTW('gold','#ffe9a3','#f4b63c','#a9690f','#e7a93a','#7a4a10');mkTW('green','#c9f5dc','#50C88C','#1b6b45','#4fbf88','#14533a');mkTW('blue','#cfe6ff','#6fb0ee','#1c528a','#5f9fdd','#123a66');mkTW('red','#f7b8ad','#d8503f','#7d1c11','#cf4a39','#5e140b')}
