// Episode 14 Short B. The same house, twice, each holding up a pair of scales. Left pan: what the buyer would walk away with. Right pan: what the
// renter would have. 1 coin = £1,000, counted. The heavier side goes down. Top: prices +2% a year, tips in year 3. Below: prices flat, tips in year 10.
// Everything is a function of time: frame(t) draws any moment.
const HOUSE=im('s_house.png'),BEAM=im('s_beam.png'),PAN=im('s_pan.png');
const S={A:{x:540,y:556,g:838,R:F.A,end:3},B:{x:540,y:890,g:1172,R:F.B,end:10}},ARM=214,CORD=150,PW=216,HW=166,HH=284,GRN='#1F7A4F';
const C={here:cue("here's"),twice:cue('twice'),each:cue('each'),buyer:cue('buyer'),renter:cue('renter'),starts:cue('starts'),now:cue('now'),change:cue('change'),top:cue('top'),two:cue('two'),below:cue('below'),stand:cue('stand'),y1:cue('one',2),y2:cue('two',2),yr3:cue('three',2),scale:cue('scale',2),tips:cue('tips'),w1:cue('year',4),w2:cue('year',5),w3:cue('year',6),w10:cue('year',9),top2:cue('top',2),ahead2:cue('buyer',2),flat:cue('flat'),until:cue('until',2),ten:cue('ten',2),home:cue('same',2),mort:cue('mortgage'),rent:cue('rent'),only:cue('only'),changed:cue('changed'),so:cue('so'),guess:cue('guess'),price:cue('price'),full:cue('full')-.12};
if(F.mid!==5||F.A[3].cb!==48||F.A[3].cr!==46||F.B[10].cb!==74||F.B[10].cr!==72)throw 'figures';
// ---- the years: when each one's coins start to land, and when they have all landed
const REW=[C.here-.05,C.here+.95],YR=[null,...[C.w1,C.w2,C.w3].map(w=>[w-.38,w+.06])],TIP={A:C.top2,B:C.ten};
{const a=C.flat-.1,b=C.w10-.45;for(let i=0;i<6;i++){const s=mix(a,b,i/6);YR.push([s,s+(b-a)/6*.6])}YR.push([C.w10-.38,C.w10+.06])}
const yearOf=t=>{let y=0;for(let i=1;i<=10;i++)if(t>=YR[i][1])y=i;return y};      // the last full year whose coins have all landed
const clockY=t=>{if(t<REW[0])return 10;if(t<REW[1])return mix(10,0,io(P(t,REW[0],.95)));let y=0;for(let i=1;i<=10;i++)y=mix(y,i,io(P(t,YR[i][0],YR[i][1]-YR[i][0])));return y};
const st=(k,t)=>{const s=S[k];if(t<REW[0])return s.end;return t<REW[1]?0:Math.min(s.end,yearOf(t))};
function coins(k,t){const s=S[k],R=s.R;if(t<REW[0])return[R[s.end].cb,R[s.end].cr];if(t<REW[1]){const q=io(P(t,REW[0],.95));return[mix(R[s.end].cb,20,q),mix(R[s.end].cr,30,q)]}
 let i=0;for(let y=1;y<=s.end;y++)if(t>=YR[y][0])i=y;if(!i)return[R[0].cb,R[0].cr];const q=P(t,...[YR[i][0],YR[i][1]-YR[i][0]]);return[mix(R[i-1].cb,R[i].cb,q),mix(R[i-1].cr,R[i].cr,q)]}
// tilt: a damped spring towards the heavier side, worked out once for the whole film. Which side is down is exact; how far is only for show
const TILT={A:[],B:[]};function springs(){for(const k in S){const tg=t=>{const c=coins(k,t),d=t>=YR[S[k].end][0]&&t<TIP[k]?0:Math.floor(c[0]+1e-6)-Math.floor(c[1]+1e-6);return d?-Math.sign(d)*(4.6+4.2*Math.min(1,Math.abs(d)/12))*Math.PI/180:0};let a=tg(0),v=0;for(let i=0;i<=DUR*240+9;i++){TILT[k].push(a);v+=((tg(i/240)-a)*62-v*8)/240;a+=v/240}}}
const tilt=(k,t)=>TILT[k][Math.max(0,Math.min(TILT[k].length-1,Math.round(t*240)))];      // positive = right side down
let BG;function off(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const Q=X,g=GP;X=c.getContext('2d');GP=null;f();X=Q;GP=g;return c}
let COIN,LEAD;
function bake(){BG=off(1080,1920,()=>{X.drawImage(paper,0,0);for(const[y,c]of[[694,'rgba(160,228,190,.40)'],[1028,'rgba(150,202,255,.40)']]){X.beginPath();for(let i=0;i<=60;i++){const g=i/60*6.2832,r=1+.02*Math.sin(g*5)+.012*Math.sin(g*11);X.lineTo(540+Math.cos(g)*r*385,y+Math.sin(g)*r*(y<800?168:150))}X.fillStyle=c;X.fill()}
 const q=js(8),top=p=>{X.beginPath();X.moveTo(-20,1960);for(let x=-20;x<=1110;x+=30)X.lineTo(x,S.B.g-p+q()*7);X.lineTo(1110,1960);X.closePath()};X.save();sh(16,-4);top(9);X.fillStyle=CARD;X.fill();X.restore();top(0);X.fillStyle='#B8935F';X.fill();tex();
 pc(540,S.A.g+8,800,22,'#B8935F',21,6,4)});
 const mk=(c,top,ed)=>off(26,18,()=>{X.translate(1,1);X.beginPath();X.ellipse(12,11,11.4,3.6,0,0,Math.PI);X.lineTo(.6,4.6);X.ellipse(12,4.6,11.4,3.6,0,Math.PI,0,true);X.closePath();X.fillStyle=lg(1,0,23,0,c);X.fill();X.lineWidth=1.2;X.strokeStyle=ed;X.stroke();X.beginPath();X.ellipse(12,4.6,11.4,3.6,0,0,7);X.fillStyle=top;X.fill();X.stroke()});
 COIN=mk(['#A87614','#F0C24A','#D79E26','#8A5C0E'],'#F6D36B','#5F3F08');LEAD=mk(['#1B6B45','#4FC98B','#2FA46C','#145236'],'#8DEBB9','#0C3D27')}
// n coins on a pan: up to eight piles of 10 side by side, so every coin shows. The last `lead` coins, the ones the other side hasn't got, are green
const TK=7.4,CWP=24.4;
function pile(n,lead=0){const N=Math.floor(n+1e-6),f=n-N,put=(i,dy)=>{const q=Math.floor(i/10);X.drawImage(i>=N-lead&&i<N?LEAD:COIN,(q-3.5)*CWP-13,-13-(i%10)*TK-dy)};for(let i=0;i<N;i++)put(i,0);if(f>1e-6)put(N,(1-f)*(1-f)*46)}
const gbp=v=>'£'+Math.round(v).toLocaleString('en-GB');
function pan(k,side,px,py,n,t,o,m){const buyer=side<0,row=S[k].R[st(k,t)],v=buyer?row.buy:row.rent,ry=py+CORD,w=PW/2;
 X.lineCap='round';const cord=(dx,dy)=>{X.beginPath();X.moveTo(px,py);X.lineTo(px+dx,ry+dy);X.stroke()};X.strokeStyle='#6b4d1d';X.lineWidth=2.5;cord(0,-9);
 X.save();sh(10,6);const pw=PW*904/858;X.drawImage(PAN,px-pw/2,ry-22,pw,pw*PAN.height/PAN.width);X.restore();
 at(px,ry,()=>pile(n,Math.max(0,Math.floor(n+1e-6)-Math.floor(m+1e-6))));X.strokeStyle='#8A6424';X.lineWidth=3.5;cord(-w+5,0);cord(w-5,0);X.fillStyle='#8A6424';X.beginPath();X.arc(px,py,6,0,7);X.fill();
 const lk=o.lab==null?1:o.lab;if(lk>0)at(px,ry+(buyer?66:62),()=>{pc(0,0,176,buyer?84:72,buyer?ORG:BLU,buyer?4:5,5,3);const c=buyer?INK:'#fff',u=buyer?-8:0;txt(buyer?'BUYER HAS':'RENTER HAS',0,-21+u,20,O,c,'center',600);txt(gbp(v),0,13+u,35,A,c);if(buyer)txt('after selling costs',0,33,18.5,I,c,'center',700)},0,lk)}
function scale(k,t,o={}){const s=S[k],a=tilt(k,t),[nb,nr]=coins(k,t),{x,y,g}=s,ca=Math.cos(a),sa=Math.sin(a),price=priceAt(k,t);
 X.save();sh(14,7);const hw=HW*1023/963,hh=HH*1568/1508;X.drawImage(HOUSE,x-hw/2,g-HH-(hh-HH)/2,hw,hh);X.restore();
 // the pans hang from the ends of the beam, so they stay level
 pan(k,-1,x-ARM*ca,y-ARM*sa+3,nb,t,o,nr);pan(k,1,x+ARM*ca,y+ARM*sa+3,nr,t,o,nb);
 at(x,y,()=>{const w=ARM*2/1062*1172,h=w*BEAM.height/BEAM.width;sh(8,5);X.drawImage(BEAM,-w/2,-h*.5,w,h)},a);
 // who is ahead: the side that is down
 const d=Math.floor(nb+1e-6)-Math.floor(nr+1e-6),done=st(k,t)==s.end,ak=o.ahead==null?1:o.ahead;if(ak>0&&t<DUR){const sd=a<0?-1:1,q=clamp(Math.abs(a)/.07);if(d&&Math.sign(d)==-sd&&q>0&&!(t>=YR[s.end][0]&&t<TIP[k])){const px=x+sd*ARM*ca,py=y+sd*ARM*sa+3;const w=s.R[st(k,t)],by=Math.abs(Math.round(w.buy)-Math.round(w.rent));at(px,py+20,()=>{pc(0,0,196,40,GRN,6,4,3);txt('AHEAD BY '+gbp(by),0,2,27,A,'#fff')},-.03,ak*back(q))}}
 // the house price, and what it does each year
 const pk=o.price==null?1:o.price,gk=o.grow==null?1:o.grow;
 if(pk>0)at(x,g-38,()=>{pc(0,0,150,62,CARD,12,5,3);txt('HOUSE PRICE',0,-18,17,I,INK,'center',700);txt(gbp(price),0,12,31,A,INK)},0,pk);
 if(gk>0)at(x,g-92,()=>{const up=k=='A';pc(0,0,up?176:170,44,up?'#A0E4BE':'#D9D4C6',14,5,3);txt(up?'+2% A YEAR':'NO CHANGE',0,2,31,A,INK)},k=='A'?-.03:.02,gk*(o.gp||1));
 if(done&&o.stamp!==0){const q=t<REW[0]?1:back(P(t,TIP[k]+.3,.3));if(q>0)at(x,g-160,()=>{pc(0,0,s.end>9?178:156,66,GRN,16,8,3);txt('YEAR '+s.end,0,2,52,A,'#fff')},-.05,q*(1+.1*pulse(t,k=='A'?C.ahead2:C.ten+.4,.6)+.1*pulse(t,k=='A'?C.so+.4:C.so+.9,.6)))}}
function priceAt(k,t){const s=S[k];return s.R[st(k,t)].val}
const TX=y=>mix(250,840,y/10);
function line(t){const y=1228,a=clockY(t);X.save();X.lineCap='round';X.lineWidth=8;X.strokeStyle='#6d5230';X.beginPath();X.moveTo(TX(0),y);X.lineTo(TX(10),y);X.stroke();X.strokeStyle=INK;X.beginPath();X.moveTo(TX(0),y);X.lineTo(TX(a)+.1,y);X.stroke();for(let i=0;i<=10;i++){X.fillStyle=INK;X.beginPath();X.arc(TX(i),y,6,0,7);X.fill()}X.restore();
 txt('YEAR',176,y+1,34,A,INK);const hook=1-P(t,REW[0],.2),n=t<REW[0]?10:t<REW[1]?Math.round(a):yearOf(t);
 const fl=(q,yr,pct)=>{if(q>0){at(TX(yr),y,()=>{pc(0,0,46,42,GRN,yr,3,2);txt(''+yr,0,2,30,A,'#fff')},0,q);alpha(clamp(q),()=>txt(pct,TX(yr),y-36,25,O,INK,'center',600))}};
 if(t>=REW[0]&&t<TIP.B+.3)at(TX(a),y,()=>{pc(0,0,46,42,ORG,4,4,2);txt(''+n,0,2,30,A,INK)});
 fl(t<REW[0]+.2?hook:back(P(t,TIP.A+.3,.3)),3,'+2%');fl(t<REW[0]+.2?hook:back(P(t,TIP.B+.3,.3)),10,'0%');
 fl(back(P(t,C.so-.05,.3))*(1+.25*pulse(t,C.so+.3,.7)),5,'+1.1%')}
const EX=['Example: first-time buyer, £250,000 home, 6% mortgage.','Rent £1,300, up 3% a year. Renter saves the difference at 4%.','1 coin = £1,000 left if they moved out. Not a forecast.'];
function example(){pc(CX,1308,690,92,CARD,9,4,3);EX.forEach((s,i)=>txt(s,CX,1281+i*27,21.4,I,'#22242a','center',600))}
function endCard(t){const e=t-C.full,u=out(P(e,0,.25));if(u<=0)return;X.save();X.globalAlpha=u;X.translate(CX,790);X.scale(.95+.05*u,.95+.05*u);X.translate(-CX,-790);
 pc(CX,800,660,1010,CARD,31,10);at(CX,297,()=>{X.fillStyle='#E9DFA8cc';X.fillRect(-80,-16,160,34)},-.04);
 at(CX,404,()=>{pc(0,0,540,134,INK,3);X.drawImage(logo,-230,-46.7,460,93.4)},-.014);
 txt('RENT OR BUY:',CX,552,76);const z='THE BREAK-EVEN YEAR';hl(CX,650,meas(z,72)+22,82,'#FFBC68',out(P(e,.3,.35)));txt(z,CX,652,72);
 sticker('WATCH THE FULL EPISODE',CX,762,46,back(P(e,.6,.35)),-.015);
 const q=back(P(e,.2,.35));if(q>0)at(CX,1190,()=>{X.translate(-540,-S.A.g);scale('A',t,{lab:0,ahead:0,price:0,grow:0,stamp:0})},0,q*.94);
 txt('The narration is an AI-generated voice.',CX,1234,25,I,INK,'center',600);txt('General information only, not financial advice.',CX,1272,25,I,INK,'center',600);X.restore()}
function draw(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(BG,0,0);const gone=P(t,C.full-.16,.15);
 if(gone<1)alpha(1-gone,()=>{
  const gone0=1-P(t,REW[0],.2),gA=t<REW[0]+.2?gone0:back(P(t,C.top,.3)),gB=t<REW[0]+.2?gone0:back(P(t,C.below,.3)),bump=1+.14*pulse(t,C.changed-.5,.8);
  const lab=t<REW[0]?1:t<REW[1]?1-P(t,REW[0],.12):back(P(t,REW[1]-.02,.25));
  scale('B',t,{lab,grow:gB,gp:bump*(1+.12*pulse(t,C.stand,.5)),ahead:t<REW[0]?1:P(t,C.starts-.1,.2)*(1)});
  scale('A',t,{lab,grow:gA,gp:bump*(1+.12*pulse(t,C.two,.5)),ahead:t<REW[0]?1:P(t,C.starts-.1,.2)});
  line(t);example()});
 strip();if(gone<1)alpha(1-gone,()=>{tag();const o={z:84},H=(a,b,l1,l2,q)=>head(t,a,b,l1,l2,{...o,...q});
 H(-1,C.here-.1,'BUYING BEATS RENTING','IN YEAR 3, OR YEAR 10',{a1:-1,a2:-1,h2:.5});
 H(C.here-.05,C.each-.25,'THE SAME HOME,','TWICE',{a2:C.twice-.1,h2:C.twice+.1});
 H(C.each-.2,C.starts-.5,'IF THEY MOVED OUT NOW,','WHO HAS MORE MONEY?',{a2:C.buyer-.1,h2:C.renter});
 H(C.starts-.45,C.now-.1,'AFTER SELLING COSTS,','RENTER STARTS AHEAD',{a2:C.starts-.1,h2:C.starts+.2});
 H(C.now-.05,C.top-.25,'JUST ONE CHANGE:','HOUSE PRICES',{a2:C.change-.1,h2:C.change+.1});
 H(C.top-.2,C.w1-.12,'TOP: PRICES UP 2% A YEAR','BELOW: PRICES STAND STILL',{a2:C.below-.05,h2:C.stand,z:74});
 H(C.w1-.02,C.w2-.12,'AFTER YEAR 1:','RENTER AHEAD ON BOTH',{a1:C.w1-.1,a2:C.w1-.1});
 H(C.w2-.02,C.w3-.12,'AFTER YEAR 2:','RENTER AHEAD ON BOTH',{a1:C.w2-.1,a2:C.w2-.1});
 H(C.w3-.02,C.flat-.3,'YEAR 3, PRICES UP 2%:','BUYER PULLS AHEAD',{a1:C.w3-.1,a2:C.top2+.1,h2:C.tips+.1});
 H(C.flat-.25,C.until-.05,'PRICES STAND STILL:','RENTER STILL AHEAD',{a2:C.flat+.6});
 H(C.until,C.mort-.15,'PRICES STAND STILL:','BUYER AHEAD IN YEAR 10',{a1:C.until-.4,a2:C.ten,h2:C.ten+.2});
 H(C.mort-.1,C.so-.15,'SAME MORTGAGE, SAME RENT,','DIFFERENT HOUSE PRICES',{a2:C.only-.05,h2:C.changed-.4});
 H(C.so-.1,C.price-.2,'AT THE UK\'S LATEST +1.1%:','BUYER AHEAD IN YEAR 5',{a2:C.so+.15,h2:C.so+.5});
 H(C.price-.15,C.full+.5,'THE BREAK-EVEN YEAR','RESTS ON A PRICE GUESS',{a2:C.price+.05,h2:C.guess})});
 if(t>=C.full)endCard(t);captions(t)}
const EV=[['pop',.5,.6],['whoosh',REW[0],.9],['pop',C.twice,.5],['pop',C.buyer,.5],['pop',C.renter,.5],['thud',C.starts+.1,.5],['pop',C.top,.8],['pop',C.below,.8],['thud',TIP.A+.25,1],['sting',TIP.A+.3,.4],['thud',TIP.B+.25,1],['chime',TIP.B+.35,.5],['pop',C.changed-.4,.6],['pop',C.so,.9],['whoosh',C.full,.9],['pop',C.full+.6,.7],['chime',C.full+1.1,.5]];
for(let y=1;y<=10;y++){const[a,b]=YR[y],n=Math.max(2,Math.min(8,Math.round((b-a)/.09)));for(let i=0;i<n;i++)EV.push(['tick',mix(a,b,(i+.8)/n),y>3?.6:.8])}
async function boot(){await Promise.all([paper,grain,logo,HOUSE,BEAM,PAN].map(i=>i.decode()).concat(['400 20px Anton','500 20px Oswald','600 20px Oswald','600 20px Inter','700 20px Inter'].map(f=>document.fonts.load(f))));X.imageSmoothingQuality='high';springs();bake();
 const box=CAPS.map(c=>c[2].reduce((a,q)=>a+meas(q[0],50,O,500)+13,-13)+38),lb=LAST.map(l=>meas(l[0],32,O,500)+38);
 return{DUR,C,EV:EV.sort((a,b)=>a[1]-b[1]),caps:CAPS.map(c=>[c[0],c[1],c[2].map(q=>q[0]).join(' ')]).concat(LAST.map(l=>[l[1],l[2],l[0]])),capX:[540-Math.max(...box,...lb)/2,540+Math.max(...box,...lb)/2]}}
function frame(t){draw(t);return cv.toDataURL('image/jpeg',.93).slice(23)}
