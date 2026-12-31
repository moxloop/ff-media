// Episode 15 helpers. Main picture: 72 wooden blocks on a year ruler. Height of a stack = the yearly rate, width = years, so 72 blocks always end at the doubling year.
const BL='#96CAFF',PALE='rgba(80,200,140,.34)',ORS='rgba(255,170,95,.55)',GRY='rgba(120,130,140,.28)';
const TC=(t,a,l,z=90,y=108,x=1010)=>title(t,a,l,x,y,z);
// ---- big flat coins for the towers
const TW={},CD=230,CS=7.6; // coin width, height of one coin
function mkTW(name,c1,c2,c3,e1,e2,ratio){const c=document.createElement('canvas');c.width=520;c.height=190;const G=c.getContext('2d'),R=208,r=.235,cx=260,cy=66,th=416*(ratio||CS/CD);const e=(y,q,f)=>{G.beginPath();G.ellipse(cx,cy+y,q,q*r,0,0,7);G.fillStyle=f;G.fill()};e(th+2,R+1,'#2e1804');const g0=G.createLinearGradient(cx-R,0,cx+R,0);g0.addColorStop(0,e2);g0.addColorStop(.35,e1);g0.addColorStop(.7,e2);g0.addColorStop(1,'#3a1d05');for(let i=th;i>0;i-=.7)e(i,R,g0);G.save();G.globalAlpha=.35;for(let i=0;i<70;i++){const a=i/70*Math.PI,x=cx+Math.cos(a)*R,y=cy+Math.sin(a)*R*r;G.fillStyle='#2e1804';G.fillRect(x-.8,y,1.6,th)}G.restore();e(0,R,'#4a2705');const g=G.createLinearGradient(cx-R,20,cx+R,110);g.addColorStop(0,c1);g.addColorStop(.5,c2);g.addColorStop(1,c3);e(-1,R-4,g);G.beginPath();G.ellipse(cx,cy-1,R*.76,R*.76*r,0,0,7);G.lineWidth=5;G.strokeStyle=c3;G.stroke();G.save();G.translate(cx,cy+2);G.scale(1,r+.03);G.font='400 210px Anton';G.textAlign='center';G.textBaseline='middle';G.fillStyle=c3;G.fillText('£',0,14);G.restore();TW[name]=c}
// a counted tower: n coins at scale z. o.up lifts the top coins that are still landing
function coins(x,yb,n,set,z=1,o={}){const d=(o.d||CD)*z,s=(o.s||CS*(o.d||CD)/CD)*z,c=TW[set],w=d*520/416,h=w*190/520,N=Math.max(0,Math.round(n)),q=66/520*w;if(N&&!o.ns){X.save();X.globalAlpha*=.36;X.fillStyle='#1a120c';X.beginPath();X.ellipse(x+d*.05,yb-d*.02,d*.56,d*.14,0,0,7);X.fill();X.restore()}const y0=yb-d*.118-s,gl=((NOW%3.4)/3.4)*1.5-.25;for(let i=0;i<N;i++){const S0=o.k?o.k(i):set,j=JT[(i*7+Math.abs(Math.round(x)))%700][0]*d*.022;X.drawImage(TW[S0],x-w/2+j,y0-i*s-q,w,h);const g=1-Math.abs(i/Math.max(8,N)-gl)*9;if(g>0){X.save();X.globalCompositeOperation='screen';X.globalAlpha*=.5*g;X.drawImage(TW[S0],x-w/2+j,y0-i*s-q,w,h);X.restore()}}return N}
const topY=(yb,n,z=1,d=CD)=>yb-d*z*.118-n*CS*d/CD*z; // centre of the top face
// ---- people: wk wt wc = woman (stands, thinks, cheers), mk mt mc = man (stands, puzzled, points left)
const PH={wk:808,wt:805,wc:842,mk:828,mt:814,mc:830};
const who=(t,k,x,yb,h,o={})=>folk(t,k,x,yb,h*PH[k]/815,o);
const dash=(x0,y0,x1,y1,c=INK,w=5,D=[14,11])=>{X.save();X.setLineDash(D);X.lineWidth=w;X.lineCap='round';X.strokeStyle=c;X.lineDashOffset=-NOW*20;X.beginPath();X.moveTo(x0,y0);X.lineTo(x1,y1);X.stroke();X.restore()};
const stkS=(s,x,y,z,o={})=>at(x,y,()=>sticker(s,0,0,z,1,o.r||0,o.c||CARD,o.fg||INK,o.f||A,o.w||400));
const tag2=(x,l,v,c,w=330)=>at(x,931,()=>tag(0,0,w,94,[[l,24,O,FOOT],[v,50,A,c]],{s:Math.round(x)%9+3}));
const NS=46.5,NW=112,NH=170;
function note50(x,y,col,o={}){at(x,y,()=>{pc(0,0,NW,NH,col[0],o.s||5,5,2);X.lineWidth=2.5;X.strokeStyle=col[1];X.strokeRect(-NW/2+6,-NH/2+6,NW-12,NH-12);X.beginPath();X.ellipse(10,8,26,40,0,0,7);X.stroke();txt('£50',-NW/2+25,-NH/2+26,22,A,col[1]);txt('£50',NW/2-27,NH/2-24,22,A,col[1])},o.r||0,o.k??1)}
const NO=['#FFC48A','#7a3300'],NU=['#F0D9B4','#6b4a1a'],NB=['#B4D8FF','#0b3a70'],NG=['#A0E4BE','#14533a'];
// ---- blocks. U = pixels for one year and for one per cent, so a block is a square
const KB={};for(const k of['wo','or','bl','gr','rd','gy'])KB[k]=im('k_'+k+'.png');
let PB=[];const box=(k,x0,y0,x1,y1)=>PB.push([k,x0,y0,x1,y1]);
const blk=(x,y,w,h,k,fw=1,fh=1)=>X.drawImage(KB[k],0,132*(1-fh),132*fw,132*fh,x,y,w,h);
const blkSh=(x,y,w,h)=>{X.save();sh(16,9);X.fillStyle='#7a5a34';X.fillRect(x,y,w,h);X.restore()};
// the settled shape: rate r high, 72/r wide; o.n = years laid so far, o.k(col,row) = colour. Returns the area drawn, in blocks
function rect72(x0,yb,r,U,set,o={}){const W=o.W??72/r,n=Math.min(W,o.n??W);let a=0;if(n<=0)return 0;blkSh(x0,yb-r*U,n*U,r*U);const gl=((NOW%3.2)/3.2)*(W+8)-4;for(let c=0;c<n;c++)for(let j=0;j<r;j++){const w=Math.min(1,n-c),h=Math.min(1,r-j),k=o.k?o.k(c,j):set;if(!k)continue;const x=x0+c*U,y=yb-(j+h)*U;blk(x,y,w*U,h*U,k,w,h);a+=w*h;const g=1-Math.abs(c+j*.5-gl)/1.6;if(g>0){X.save();X.globalCompositeOperation='screen';X.globalAlpha*=.55*g;blk(x,y,w*U,h*U,k,w,h);X.restore()}}X.lineWidth=1.5;X.strokeStyle='#2a1a0c66';for(let c=1;c<n;c++){X.beginPath();X.moveTo(x0+c*U,yb-r*U);X.lineTo(x0+c*U,yb);X.stroke()}return a}
const pose=(x0,yb,r,U,set)=>({x0,yb,r,U,set});
const cell=(p,k)=>{const c=Math.floor((k+.5)/p.r),j=(k+.5)-c*p.r;return [p.x0+(c+.5)*p.U,p.yb-j*p.U]};
// 72 blocks fly from one shape to the next
function morph(t,a,d,A1,B1){const K0=P(t,a,d);if(K0<=0)return rect72(A1.x0,A1.yb,A1.r,A1.U,A1.set);if(K0>=1)return rect72(B1.x0,B1.yb,B1.r,B1.U,B1.set);for(let k=0;k<72;k++){const u=io(clamp((K0*1.5-k/72*.5))),p=cell(A1,k),q=cell(B1,k),U=mix(A1.U,B1.U,u),x=mix(p[0],q[0],u),y=mix(p[1],q[1],u)-Math.sin(u*Math.PI)*90;at(x,y,()=>{blk(-U/2,-U/2,U,U,u<.5?A1.set:B1.set)},Math.sin(u*Math.PI)*.5*(k%2?1:-1))}return 72}
// the year ruler under the blocks
function ruler(x0,y,U,n,o={}){const h=o.h||52,k=o.k??1,W=n*U*k;if(k<=0)return;pc(x0+W/2,y+h/2,W+36,h,'#D9BE8E',12,7,3);box('ruler',x0-18,y,x0+W+18,y+h);X.fillStyle=INK;for(let i=0;i<=n*k+1e-6;i++){const b=i%(o.e||5)==0;X.fillRect(x0+i*U-(b?2:1),y+2,b?4:2,b?15:9);if(b)txt(''+i,x0+i*U,y+h-18,30,O,INK,'center',600)}if(o.l!==0&&k>=1)txt('YEARS',x0+W+18+58,y+h/2+1,30,O,INK,'center',600)}
// a flag on the ruler. s = side it flies to
function flag(t,x,yb,h,l,o={}){const k=o.k??1;if(k<=0)return;at(x,yb,()=>{const H=h*clamp(k);X.save();sh(6,4);X.fillStyle=INK;X.fillRect(-4,-H,8,H);X.restore();const z=o.z||52,w=meas(l,z)+z*.8,L=o.s||1;if(k>.3)at(L*6,-h+z*.68,()=>{sticker(l,L*w/2,0,z,1,0,o.c||ORG,o.fg||INK,A,400,.4)},.01*Math.sin(t*2.4),clamp(k,0,1.12))})}
// the bracket that shows how high a stack is, with its rate
function brk(t,x,yb,r,U,l,o={}){const k=o.k??1;if(k<=0)return;alpha(clamp(k),()=>{const y=yb-r*U;X.fillStyle=o.c||ORT;X.fillRect(x-24,y,7,r*U);X.fillRect(x-24,y,18,6);X.fillRect(x-24,yb-6,18,6);const z=o.z||50,w=meas(l,z)+z;at(x-38-w/2,(y+yb)/2+(o.dy||0),()=>sticker(l,0,0,z,1,0,CARD,o.c||ORT),0,k)})}
// a price tag tied to a picture
const pt=(t,a,x,y,l,c=ORT,z=56,o={})=>ptag(t,a,x,y,meas(l,z)+z*.95,z*1.6,[[l,z,A,c]],o);
const JC=[];{const r=rnd(31);r();for(let i=0;i<90;i++)JC.push([(r()*2-1),i/90,Math.floor(r()*8)])}
const pic=(k,x,yb,h,o={})=>{const [w,H,p]=SD[k],W=h*(w-2*p)/(H-2*p);box(k,x-W/2,yb-h,x+W/2,yb);sprx(k,x,yb,h,{sw:.42*W/h*1.1,...o});if(k=='jar'){const u=h/560;for(const [a,b,v]of JC)coin(x+a*140*u,yb-(38+b*150)*u,70*u,v);X.save();X.globalAlpha=.42;sprite(k,x,yb,h,{shadow:0,...o});X.restore()}};
const yc=(t,x,y,n,s=.8,col=ORG,b=0)=>at(x,y,()=>dayCard(0,0,'YEAR',''+n,s,-.012,col),0,1+.06*b);
const grow=(p,r,n)=>p*Math.pow(1+r/100,n);
// the sum as three cards: 72 / rate = years
function sum(t,x,y,a,r,b,l,o={}){const z=o.z||92,W=[190,o.wr||230,o.wy||360],g=62;let xx=x-(W[0]+W[1]+W[2]+2*g)/2;const cs=['wo',INK,INK];[['72','BLOCKS'],[r,o.rl||'A YEAR'],[b,l]].forEach((q,i)=>{const ta=a[i];ptag(t,ta,xx+W[i]/2,y,W[i],z*1.72,[[q[0],z,A,i==0?'#7a4a16':i==1?ORT:DGRN],[q[1],30,O,FOOT]],{s:i*4+3,p:ta+.4});if(i<2)pop(t,a[i+1]-.12,k=>at(xx+W[i]+g/2,y,()=>txt(i?'=':'÷',0,0,74,A,INK),0,k));xx+=W[i]+g})}
const _boot=boot;boot=async function(){await _boot();await Promise.all(Object.values(KB).map(i=>i.decode()));const M=(n,...a)=>mkTW(n,...a);M('gd','#ffe9a3','#f4b63c','#a9690f','#e0a03a','#8a5410');M('or','#ffd2a0','#ff9a3c','#a04400','#ffa14a','#b34e00');M('bl','#cfe7ff','#4aa3f7','#0b4a92','#5aaefc','#0d56a5');M('gr','#d2f7e0','#50c88c','#14633f','#5ad49a','#1b7a4e');M('rd','#ffc0b5','#d9543f','#7a1c10','#e0604b','#8f2617');for(const k of['gd','or','bl','gr','rd'])TW[k+'T']=null;return 1};
// towers whose coins are thicker than usual need a thicker picture: coinsT(x,yb,n,set,d,s)
const TK_={};function coinsT(x,yb,n,set,d,s,o={}){const key=set+'_'+d+'_'+s;if(!TW[key]){const C={gd:['#ffe9a3','#f4b63c','#a9690f','#e0a03a','#8a5410'],or:['#ffd2a0','#ff9a3c','#a04400','#ffa14a','#b34e00'],bl:['#cfe7ff','#4aa3f7','#0b4a92','#5aaefc','#0d56a5'],gr:['#d2f7e0','#50c88c','#14633f','#5ad49a','#1b7a4e'],rd:['#ffc0b5','#d9543f','#7a1c10','#e0604b','#8f2617'],gy:['#f4efe2','#cfc6b2','#7b725f','#c4baa4','#6e675a']}[set];mkTW(key,...C,s/d)}const N=Math.round(n);if(N>0)box('coins',x-d/2,yb-N*s-d*.23,x+d/2,yb);return coins(x,yb,N,key,1,{...o,d,s})}
const tTop=(yb,n,d,s)=>yb-d*.118-n*s;
