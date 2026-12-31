// Episode 14 helpers. Main picture: the same house twice, each standing on the money its side would walk away with. 1 coin = £1,000, counted. Buyer = orange, renter = blue.
const K=n=>Math.floor(n/1000+.5),BL='#96CAFF',PALE='rgba(80,200,140,.34)',ORS='rgba(255,170,95,.55)';
// the sum itself, as in figs.py: H[y] = [buyer, renter] at the end of year y (y = 0 is moving-in day)
function sim(o={}){const {hg=.02,rate=.06,rent0=1300,price=250000,dep=25000,costs=5000,rg=.03,sav=.04,upkeep=.01,sell=.02,years=25}=o,L=price-dep,r=rate/12,pm=L*r/(1-Math.pow(1+r,-300));let bal=L,val=price,rent=rent0,rs=dep+costs,bs=0;const H=[[price*(1-sell)-L,rs]];for(let m=1;m<=years*12;m++){if(m>1&&(m-1)%12==0){rent*=1+rg;val*=1+hg}const d=pm+val*upkeep/12-rent;bal+=bal*r-pm;rs=rs*(1+sav/12)+Math.max(d,0);bs=bs*(1+sav/12)+Math.max(-d,0);if(m%12==0)H.push([val*(1+hg)*(1-sell)-bal+bs,rs])}return H}
const be=H=>{for(let y=1;y<H.length;y++)if(H[y][0]>H[y][1])return y;return null};
const H2=sim(),H0=sim({hg:0});
// ---- big flat coins for the towers
const TW={},CD=230,CS=7.6; // coin width, height of one coin
function mkTW(name,c1,c2,c3,e1,e2,ratio){const c=document.createElement('canvas');c.width=520;c.height=190;const G=c.getContext('2d'),R=208,r=.235,cx=260,cy=66,th=416*(ratio||CS/CD);const e=(y,q,f)=>{G.beginPath();G.ellipse(cx,cy+y,q,q*r,0,0,7);G.fillStyle=f;G.fill()};e(th+2,R+1,'#2e1804');const g0=G.createLinearGradient(cx-R,0,cx+R,0);g0.addColorStop(0,e2);g0.addColorStop(.35,e1);g0.addColorStop(.7,e2);g0.addColorStop(1,'#3a1d05');for(let i=th;i>0;i-=.7)e(i,R,g0);G.save();G.globalAlpha=.35;for(let i=0;i<70;i++){const a=i/70*Math.PI,x=cx+Math.cos(a)*R,y=cy+Math.sin(a)*R*r;G.fillStyle='#2e1804';G.fillRect(x-.8,y,1.6,th)}G.restore();e(0,R,'#4a2705');const g=G.createLinearGradient(cx-R,20,cx+R,110);g.addColorStop(0,c1);g.addColorStop(.5,c2);g.addColorStop(1,c3);e(-1,R-4,g);G.beginPath();G.ellipse(cx,cy-1,R*.76,R*.76*r,0,0,7);G.lineWidth=5;G.strokeStyle=c3;G.stroke();G.save();G.translate(cx,cy+2);G.scale(1,r+.03);G.font='400 210px Anton';G.textAlign='center';G.textBaseline='middle';G.fillStyle=c3;G.fillText('£',0,14);G.restore();TW[name]=c}
// a counted tower: n coins at scale z. o.up lifts the top coins that are still landing
function coins(x,yb,n,set,z=1,o={}){const d=(o.d||CD)*z,s=(o.s||CS*(o.d||CD)/CD)*z,c=TW[set],w=d*520/416,h=w*190/520,N=Math.max(0,Math.round(n)),q=66/520*w;if(N&&!o.ns){X.save();X.globalAlpha*=.36;X.fillStyle='#1a120c';X.beginPath();X.ellipse(x+d*.05,yb-d*.02,d*.56,d*.14,0,0,7);X.fill();X.restore()}const y0=yb-d*.118-s,gl=((NOW%3.4)/3.4)*1.5-.25;for(let i=0;i<N;i++){const S0=o.k?o.k(i):set,j=JT[(i*7+Math.abs(Math.round(x)))%700][0]*d*.022;X.drawImage(TW[S0],x-w/2+j,y0-i*s-q,w,h);const g=1-Math.abs(i/Math.max(8,N)-gl)*9;if(g>0){X.save();X.globalCompositeOperation='screen';X.globalAlpha*=.5*g;X.drawImage(TW[S0],x-w/2+j,y0-i*s-q,w,h);X.restore()}}return N}
const topY=(yb,n,z=1,d=CD)=>yb-d*z*.118-n*CS*d/CD*z; // centre of the top face
// ---- people
const PH={bk:1179,bc:1301,bp:1151,rk:1206,rc:1284,rp:1188};
const who=(t,k,x,yb,h,o={})=>folk(t,k,x,yb,h*PH[k]/1190,o);
function penn(t,x,y,s,l='AHEAD',c=GRN){at(x,y,()=>{X.fillStyle=INK;X.fillRect(-3,-78,6,80);X.save();sh(6,4);X.beginPath();const w=10*Math.sin(t*4),W0=meas(l,34)+44;X.moveTo(3,-78);X.quadraticCurveTo(W0*.5,-84+w*.5,W0,-76);X.lineTo(W0-16,-53);X.lineTo(W0,-30);X.quadraticCurveTo(W0*.5,-38+w*.5,3,-32);X.closePath();X.fillStyle=c;X.fill();X.restore();txt(l,W0/2-6,-54,34,A,INK)},0,s)}
const XB=610,XR=1310,YB=890;
const dash=(x0,y0,x1,y1,c=INK,w=5,D=[14,11])=>{X.save();X.setLineDash(D);X.lineWidth=w;X.lineCap='round';X.strokeStyle=c;X.lineDashOffset=-NOW*20;X.beginPath();X.moveTo(x0,y0);X.lineTo(x1,y1);X.stroke();X.restore()};
// steps through years: keys = [time, year]; the coins roll from one year-end to the next in dur seconds
function step(t,keys,H,dur=.55){let i=keys.length-1;while(i>0&&t<keys[i][0])i--;const y=keys[i][1],p=i?keys[i-1][1]:y,k=i?out(P(t,keys[i][0],keys[i][2]||dur)):1;return {y,k,b:mix(H[p][0],H[y][0],k),r:mix(H[p][1],H[y][1],k)}}
// the main picture. ONE scale for the whole film: every coin is MS px high, so a taller stack is always more money
const MD=170,MS=3.7,HH=150,mTop=n=>YB-MD*.118-n*MS;
// a lens on the two coin tops, 13 px a coin, so a gap of two coins can be seen
function lens(t,nb,nr,x=960,y=612){const d=Math.abs(nb-nr),al=clamp((17-d)/3),r=122,U=13;if(al<=0)return;alpha(al,()=>{X.save();sh(16,8);X.beginPath();X.arc(x,y,r+9,0,7);X.fillStyle=INK;X.fill();X.restore();X.save();X.beginPath();X.arc(x,y,r,0,7);X.clip();X.fillStyle='#efe7d6';X.fillRect(x-r,y-r,2*r,2*r);const mid=(nb+nr)/2,ty=n=>y-(n-mid)*U;for(const[n,s,xx]of[[nb,'orT',x-59],[nr,'blT',x+59]])coins(xx,ty(n)+110*.118+22*U,22,s,1,{d:110,s:U,ns:1});if(nb!==nr){const hi=Math.max(nb,nr);dash(x-r,ty(hi)-1,x+r,ty(hi)-1,'#1F7A4F',4,[9,8])}X.restore();X.beginPath();X.arc(x,y,r,0,7);X.lineWidth=5;X.strokeStyle='#FBF8F0';X.stroke();stkS('CLOSE-UP',x,y-r-4,24,{f:O,w:600})})}
function mainT(t,q,o={}){const nb=K(q.b),nr=K(q.r),tb=mTop(nb),tr=mTop(nr),set=q.k>=1,lead=q.b>q.r?'b':'r',c={b:nb,r:nr,y:q.y,lb:Math.round(q.b),lr:Math.round(q.r),lead,set,H:o.H??2,pb:YB-MD*.118-tb,pr:YB-MD*.118-tr};
 if(o.gap!==0&&set){const lo=lead=='b'?XR:XB,hi=lead=='b'?XB:XR,yl=lead=='b'?tb:tr,ys=lead=='b'?tr:tb,s=lead=='b'?-1:1,xe=lo+s*(MD/2+34);dash(hi+(lead=='b'?1:-1)*(MD/2+8),yl,xe-s*22,yl,'#1F7A4F');if(ys-yl>5){X.fillStyle='#1F7A4F';X.fillRect(xe-6,yl,12,ys-yl);X.fillRect(xe-18,yl-3,36,6);X.fillRect(xe-18,ys-3,36,6)}}
 coins(XB,YB,nb,'or',1,{d:MD,s:MS});coins(XR,YB,nr,'bl',1,{d:MD,s:MS});
 const bob=j=>(1-q.k)*10*Math.sin(t*22+j);sprite('hb',XB+bob(0)*.3,tb+4,HH,{});sprite('hr',XR+bob(2)*.3,tr+4,HH,{});
 if(o.ppl!==0){const w=set&&o.lead!==0;who(t,w&&lead=='b'?'bc':w?'bp':'bk',235,YB+2,o.ph||370);who(t,w&&lead=='r'?'rc':w?'rp':'rk',1690,YB+2,o.ph||370)}
 if(set&&o.lead!==0)penn(t,(lead=='b'?XB:XR)+24,(lead=='b'?tb:tr)-HH+6,.75);
 if(o.tags!==0){tag2(XB,'BUYER',comma(q.b),ORT);tag2(XR,'RENTER',comma(q.r),BLT)}
 if(o.card!==0)at(960,365,()=>dayCard(0,0,'YEAR',''+q.y,.75,-.015,o.cc||ORG),0,1+.06*(1-q.k));
 lens(t,nb,nr);if(o.chip)stkS(o.chip,960,774,34,{c:INK,fg:'#fff'});
 if(set&&o.gapl!==0)stkS((lead=='b'?'BUYER':'RENTER')+' AHEAD BY '+comma(Math.abs(Math.round(q.b)-Math.round(q.r))),960,836,o.gz||42,{c:GRN});return c}
// a month's saving, £358, as one strapped bundle; n bundles in the tin, all of them in view
function bundle(x,y,o={}){at(x,y,()=>{pc(0,0,130,38,'#7fcfa2',o.s||4,5,2);X.strokeStyle='#14533a88';X.lineWidth=1.5;for(const d of[-11,-4,4,11]){X.beginPath();X.moveTo(-62,d);X.lineTo(62,d);X.stroke()}pc(0,0,66,40,CARD,(o.s||4)+2,2,1);txt('£358',0,2,28,A,DGRN)},o.r||0)}
function tinB(n){for(let i=0;i<n;i++)bundle(870+(i%3)*140,756-Math.floor(i/3)*40,{s:i%6+2,r:JT[i+3][0]*.04})}
const stkS=(s,x,y,z,o={})=>at(x,y,()=>sticker(s,0,0,z,1,o.r||0,o.c||CARD,o.fg||INK,o.f||A,o.w||400));
const tag2=(x,l,v,c,w=330)=>at(x,931,()=>tag(0,0,w,94,[[l,24,O,FOOT],[v,50,A,c]],{s:Math.round(x)%9+3}));
// ---- notes: £50 each, drawn to scale along a lane
const NS=46.5,NW=112,NH=170;
function note50(x,y,col,o={}){at(x,y,()=>{pc(0,0,NW,NH,col[0],o.s||5,5,2);X.lineWidth=2.5;X.strokeStyle=col[1];X.strokeRect(-NW/2+6,-NH/2+6,NW-12,NH-12);X.beginPath();X.ellipse(10,8,26,40,0,0,7);X.stroke();txt('£50',-NW/2+25,-NH/2+26,22,A,col[1]);txt('£50',NW/2-27,NH/2-24,22,A,col[1])},o.r||0,o.k??1)}
const NO=['#FFC48A','#7a3300'],NU=['#F0D9B4','#6b4a1a'],NB=['#B4D8FF','#0b3a70'],NG=['#A0E4BE','#14533a'];
const two=(x,y,d)=>X.drawImage(FACE.two,x-d/2,y-d/2,d,d);
// ---- a row of years 1-20, a small house on each in the colour of whoever is ahead
const RX=y=>124+(y-1)*88;
function yrow(t,H,o={}){const yb=o.y||808,n=20,c=[];const B=be(H);pc((RX(1)+RX(n))/2,yb+34,RX(n)-RX(1)+104,60,'#D9BE8E',12,8,3);for(let y=1;y<=n;y++){const b=H[y][0]>H[y][1],k=o.app===undefined?1:back(clamp(o.app*n-(y-1)));c.push(b?1:0);if(k>0){const g=.5+.5*Math.sin(t*2.6-y*.6);sprite(b?'hb':'hr',RX(y),yb+2,(74+g*5)*k,{shadow:0})}txt(''+y,RX(y),yb+36,32,O,INK,'center',600)}return {c,B}}
function yflag(t,x,yb,l,o={}){const h=o.h||150;at(x,yb,()=>{X.save();sh(6,4);X.fillStyle=INK;X.fillRect(-4,-h,8,h);X.restore();const w=meas(l,60)+44,L=x>1500||Math.abs(x-RX(10))<5?-1:1;at(L*(w/2+2),-h+34,()=>{pc(0,0,w,82,o.c||ORG,l.length+7,6,3);txt(l,0,3,60,A)},.01*Math.sin(t*2.4))},0,o.k||1)}
// ---- price dial
const GA=v=>-Math.PI/2+v/4*2.15; // needle angle for v per cent a year
function dial(t,x,y,h,v,o={}){sprite('gauge',x,y+h*.5,h,{});const [w0,h0,p]=SD.gauge,s=h/(h0-2*p),R=218*s*1.0,cy=y-h*.5+ (o.cy||.392)*h;at(x,cy,()=>{for(const m of[-3,-2,-1,0,1,2,3]){const a=GA(m);X.strokeStyle=INK;X.lineWidth=5;X.beginPath();X.moveTo(Math.cos(a)*R*.98,Math.sin(a)*R*.98);X.lineTo(Math.cos(a)*R*.86,Math.sin(a)*R*.86);X.stroke();txt((m>0?'+':m<0?'−':'')+Math.abs(m)+'%',Math.cos(a)*R*.68,Math.sin(a)*R*.68,R*.17,O,m<0?RED:m>0?DGRN:INK,'center',600)}
 const tv=Math.round(v*10)/10,vs=(tv>0?'+':tv<0?'−':'')+Math.abs(tv)+'%';txt(vs,0,R*.5,R*.36,A,tv<0?RED:tv>0?DGRN:INK);txt('PRICES A YEAR',0,R*.78,R*.115,O,FOOT,'center',600);const a=GA(v)+.012*Math.sin(t*9);X.save();X.rotate(a);sh(5,3);X.fillStyle='#C63A2B';X.beginPath();X.moveTo(-R*.16,-R*.035);X.lineTo(R*.52,-3);X.lineTo(R*.52,3);X.lineTo(-R*.16,R*.035);X.fill();X.restore();X.beginPath();X.arc(0,0,R*.085,0,7);X.fillStyle=INK;X.fill()})}
const _boot=boot;boot=async function(){await _boot();tint('gr','#1fa866','source-atop',.5);mkTW('gd','#ffe9a3','#f4b63c','#a9690f','#e0a03a','#8a5410');mkTW('or','#ffd2a0','#ff9a3c','#a04400','#ffa14a','#b34e00');mkTW('bl','#cfe7ff','#4aa3f7','#0b4a92','#5aaefc','#0d56a5');mkTW('orT','#ffd2a0','#ff9a3c','#a04400','#ffa14a','#b34e00',.118);mkTW('blT','#cfe7ff','#4aa3f7','#0b4a92','#5aaefc','#0d56a5',.118);mkTW('gr','#d2f7e0','#50c88c','#14633f','#5ad49a','#1b7a4e');mkTW('br','#f0d9b4','#c79a5a','#6b4a1a','#d0a566','#7a5520');mkTW('rd','#ffc0b5','#d9543f','#7a1c10','#e0604b','#8f2617');face('two','#fff','#c3cad0','#5b6268','£2');return 1};
