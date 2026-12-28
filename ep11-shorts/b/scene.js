// Episode 11 Short B. A 3-month gap: savings cover one month, a card bridges two. The 12 payments, laid end to end, run past what was borrowed.
// Everything is a function of time: frame(t) draws any moment. x scale: U pixels = £1,800, so planks, card and payments are all to scale.
const Y=812,DK=128,GOLD='#B4520A',gbp=n=>'£'+n.toLocaleString('en-GB');
if(F.bill!==1800||F.total!==3*F.bill||F.borrow!==2*F.bill||F.pay*12!==F.back||F.back-F.borrow!==F.extra)throw 'figures';
const T={};for(const k of ['w1','w3','big','post','rock'])T[k]=im('t_'+k+'.jpg');const MAN=im('s_pA.png'),MW=376,MH=1135;
const C={bills:cue('bills'),sav:cue('savings'),one:cue('one'),oth:cue('other'),card:cue('card'),amt:cue('thirty-six'),bor:cue('borrowed'),gets:cue('gets'),gap:cue('gap'),but:cue('but'),paid:cue('paid'),over:cue('over'),tw:cue('twelve'),pay:cue('three',2),lay:cue('lay'),run:cue('run'),past:cue('past'),ext:cue('extra'),int:cue('interest'),four:cue('four'),so:cue('so'),two:cue('two',3),q:cue('quarter'),full:cue('full')-.12};
function off(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const Q=X,g=GP;X=c.getContext('2d');GP=null;f();X=Q;GP=g;return c}
let BG,RAV,BL,BR,WD;
function rock(o,e,side){const DEP=150,Y0=Y-10,yf=Y0+DEP,q=js(side*7+31),edge=[];for(let yy=yf;yy<3000;yy+=34)edge.push([e-side*(Math.min(60,(yy-yf)*.08)+Math.abs(q())*24),yy]);
 const face=p=>{X.beginPath();X.moveTo(o,yf);X.lineTo(e+side*p,yf);edge.forEach(a=>X.lineTo(a[0]+side*p,a[1]));X.lineTo(o,3000);X.closePath()};
 X.save();sh(26,8,'#0a0f14aa');face(8);X.fillStyle=CARD;X.fill();X.restore();X.save();face(0);X.clip();const l=Math.min(o,e)-60;for(let i=0;i<4;i++){X.save();X.translate(l,yf-10+i*700+(i%2?700:0));X.scale(1,i%2?-1:1);X.drawImage(T.rock,0,0);X.restore()}
 let g=X.createLinearGradient(0,yf,0,yf+60);g.addColorStop(0,'#1a120c99');g.addColorStop(1,'#1a120c00');X.fillStyle=g;X.fillRect(l,yf,2100,60);g=X.createLinearGradient(0,yf+150,0,yf+1100);g.addColorStop(0,'#141c2500');g.addColorStop(1,'#141c25cc');X.fillStyle=g;X.fillRect(l,yf,2100,2600);X.restore();
 const top=(p,j)=>{const z=js(side+91);X.beginPath();X.moveTo(o,Y0-p);for(let i=0;i<=20;i++)X.lineTo(o+(e-o)*i/20,Y0-p+z()*j);for(let i=1;i<6;i++)X.lineTo(e+side*p+z()*9,Y0+DEP*i/6);for(let i=20;i>=0;i--)X.lineTo(o+(e-o)*i/20,yf+p*1.3+z()*j);X.closePath()};
 X.save();sh(12,6);top(8,7);X.fillStyle=CARD;X.fill();X.restore();top(0,5);X.fillStyle='#D3B88A';X.fill();tex()}
function bake(){BG=off(1080,1920,()=>{X.drawImage(paper,0,0);X.beginPath();for(let i=0;i<=60;i++){const g=i/60*6.2832,r=1+.017*Math.sin(g*5)+.012*Math.sin(g*11);X.lineTo(490+Math.cos(g)*r*360,790+Math.sin(g)*r*290)}X.fillStyle='rgba(243,160,140,.42)';X.fill()});
 RAV=off(1080,1130,()=>{const g=X.createLinearGradient(0,0,0,1130);['#7f95a1','#4b6070','#263542','#141c25','#10171f'].forEach((c,i)=>g.addColorStop(i/4,c));X.fillStyle=g;X.fillRect(0,0,1080,1130);
  for(let L=0;L<4;L++){const q=js(60+L),yy=95+L*115;X.save();sh(16,-5,'#0a0f1480');X.beginPath();X.moveTo(-20,1140);for(let x=-20;x<=1110;x+=38)X.lineTo(x,yy+Math.sin(x*.011+L*2)*26+q()*22);X.lineTo(1110,1140);X.fillStyle=['#5d7482','#3f5361','#2a3a47','#1a2530'][L];X.fill();X.restore()}X.beginPath();X.rect(0,0,1080,1130);tex()});
 BL=off(500,2300,()=>{X.translate(400,-780);rock(-420,0,1)});BR=off(1300,2300,()=>{X.translate(100,-780);rock(1240,0,-1)});
 WD=off(320,DK+60,()=>{X.fillStyle='#3a1f0c';X.fillRect(0,0,320,DK+20);X.drawImage(T.big,0,0,T.big.width,T.big.height,0,0,320,DK);X.drawImage(T.big,0,0,T.big.width,30,0,DK,320,20);X.globalCompositeOperation='multiply';X.fillStyle='#ffe0ad';X.fillRect(0,0,320,DK+20);X.globalCompositeOperation='source-over';X.fillStyle='#1a0d0480';X.fillRect(0,DK,320,20)})}
// ---- camera: first the whole gap, then the two borrowed months
const zk=t=>io(P(t,C.but-.1,1.1)),U=t=>mix(203,284,zk(t)),OX=t=>mix(152,132-284,zk(t)),mx=(t,m)=>OX(t)+U(t)*m;
const fall=(t,a)=>{const k=P(t,a-.32,.32);return t<a?-270*(1-k*k):-9*Math.abs(Math.sin((t-a)*13))*Math.exp(-(t-a)*8)};
function dash(x,w,c,a){if(a<=0)return;alpha(a,()=>{X.setLineDash([16,11]);X.lineWidth=6;X.lineCap='round';X.strokeStyle='#0f1218aa';X.strokeRect(x+7,Y+9,w-14,DK-12);X.strokeStyle=c;X.strokeRect(x+7,Y+6,w-14,DK-12);X.setLineDash([])})}
function post(x,a){alpha(a,()=>{X.save();sh(10,5,'#0a0f1488');X.drawImage(T.post,x-13,Y+DK*.5,26,1100);X.restore();const g=X.createLinearGradient(0,Y+260,0,Y+900);g.addColorStop(0,'#141c2500');g.addColorStop(1,'#141c25');X.fillStyle=g;X.fillRect(x-14,Y+200,28,1000)})}
function wood(x,w,t,a){if(t<a-.32)return;const al=X.globalAlpha;X.globalAlpha*=P(t,a-.32,.12);at(x,Y+fall(t,a),()=>{X.save();sh(20,14,'#0a0f1488');X.fillStyle='#3a1f0c';X.fillRect(1,0,w-2,DK+20);X.restore();X.drawImage(WD,0,0,320,DK+20,1,0,w-2,DK+20);for(const q of[15,w-15])for(const y of[.2,.8]){X.fillStyle='#1d120a';X.beginPath();X.arc(q,DK*y,5,0,7);X.fill()}});X.globalAlpha=al}
function creditCard(x,w,t,a,lk=1){if(t<a-.32)return;const al=X.globalAlpha;X.globalAlpha*=P(t,a-.32,.12);at(x,Y+fall(t,a),()=>{X.save();sh(22,14,'#0a0f1499');X.fillStyle=CARD;X.beginPath();X.roundRect(0,-4,w,DK+22,20);X.fill();X.restore();X.beginPath();X.roundRect(7,3,w-14,DK+8,15);X.fillStyle=lg(0,0,w,DK,['#c8402f','#a92f22']);X.fill();X.beginPath();X.roundRect(7,3,w-14,DK+8,15);tex();X.fillStyle='#2a0f0a';X.fillRect(7,18,w-14,24);
 alpha(lk,()=>{X.fillStyle='#e6c067';X.beginPath();X.roundRect(34,62,58,42,7);X.fill();X.strokeStyle='#8a6a20';X.lineWidth=2;X.strokeRect(46,62,34,42);txt('CREDIT CARD',w-34,86,34,O,'#fbe9e2','right',600)})});X.globalAlpha=al}
// ---- the 12 payments, each £338 wide
const PT=i=>i<10?C.tw-.05+i*.33:[C.run,C.past+.02][i-10];
function pays(t){const u=U(t),w=u*F.payEx/F.bill,x0=mx(t,1);for(let i=0;i<12;i++){const a=PT(i);if(t<a-.3)continue;const k=P(t,a-.3,.3),y=Y+68-(t<a?330*(1-k*k):7*Math.abs(Math.sin((t-a)*14))*Math.exp(-(t-a)*9)),x=x0+i*w,H=84,al=X.globalAlpha;X.globalAlpha*=P(t,a-.3,.12);
 X.save();sh(12,8,'#0a0f1488');X.fillStyle='#5b2f08';X.fillRect(x+1,y,w-2,H+12);X.restore();const f=(xa,xb,c,fg)=>{if(xb<=xa)return;X.save();X.beginPath();X.rect(xa,y-2,xb-xa,H+16);X.clip();X.fillStyle=c;X.fillRect(x+1,y,w-2,H);X.fillStyle='#0004';X.fillRect(x+1,y+H,w-2,12);X.fillStyle='#fff6';X.fillRect(x+1,y,w-2,3);txt(String(i+1),x+w/2,y+H/2+2,36,A,fg);X.restore()};
 f(x,x+w,'#FFA548',INK);X.beginPath();X.rect(x+1,y,w-2,H+12);tex();X.globalAlpha=al}}
function lab(x,y,w,h,r,k,L,seed=5){if(k<=0)return;at(x,y,()=>{pc(0,0,w,h,CARD,seed,7,4);for(const[s,yy,z,f,c,wt]of L)txt(s,0,yy,z,f,c,'center',wt||400)},r,k)}
function man(t){const L=[[C.sav-.1,112,mx(t,.5),.9],[C.gets-.1,mx(t,.5),832,2]];let x=112,st=0;for(const[a,p,q,d]of L)if(t>=a){const k=P(t,a,d),e=k<.5?2*k*k:1-2*(1-k)*(1-k);x=mix(p,q,e);st=k<1?Math.sin((t-a)*11):0}
 const h=300,w=h*MW/MH;X.save();X.translate(x,Y+66-Math.abs(st)*7);X.fillStyle='#1a120c55';X.beginPath();X.ellipse(3,-2,w*.42,9,0,0,7);X.fill();X.rotate(st*.018);sh(14,7);X.drawImage(MAN,-w/2,-h,w,h);X.restore()}
const EX=['Example: bills of £1,800 a month, no other income. Card at','25.09% a year, repaid in 12 equal monthly payments.'];
function example(){pc(490,1300,756,84,CARD,9,4,3);EX.forEach((s,i)=>txt(s,490,1283+i*35,25,I,'#22242a','center',600))}
function arrow(k){if(k<=0)return;X.save();X.strokeStyle=RED;X.lineWidth=8;X.lineCap='round';X.setLineDash([260*k,999]);X.beginPath();X.moveTo(612,706);X.quadraticCurveTo(672,790,722,838);X.stroke();X.setLineDash([]);if(k>=1){X.beginPath();X.moveTo(693,834);X.lineTo(725,841);X.lineTo(722,808);X.stroke()}X.restore()}
function endCard(t){const e=t-C.full,u=out(P(e,0,.25));if(u<=0)return;X.save();X.globalAlpha=u;X.translate(CX,790);X.scale(.95+.05*u,.95+.05*u);X.translate(-CX,-790);
 pc(CX,790,660,1040,CARD,31,10);at(CX,272,()=>{X.fillStyle='#E9DFA8cc';X.fillRect(-80,-16,160,34)},-.04);
 at(CX,392,()=>{pc(0,0,540,134,INK,3);X.drawImage(logo,-230,-46.7,460,93.4)},-.014);
 txt('HOW BIG SHOULD AN',CX,548,78);hl(CX,646,meas('EMERGENCY FUND BE?',74)+22,82,'#FFBC68',out(P(e,.3,.35)));txt('EMERGENCY FUND BE?',CX,648,74);
 sticker('WATCH THE FULL EPISODE',CX,762,46,back(P(e,.6,.35)),-.015);
 const q=back(P(e,.2,.35));if(q>0)at(CX,985,()=>{const s=.86;X.scale(s,s);X.translate(-300,-Y);wood(0,200,99,0);creditCard(200,400,99,0);X.save();sh(12,6);X.drawImage(MAN,60,Y+60-215,215*MW/MH,215);X.restore()},0,q);
 txt('The narration is an AI-generated voice.',CX,1204,25,I,INK,'center',600);txt('General information only, not financial advice.',CX,1244,25,I,INK,'center',600);X.restore()}
function draw(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(BG,0,0);
 const u=U(t),x1=mx(t,1),x3=mx(t,3),x0=mx(t,0),z=zk(t),gone=P(t,C.full-.16,.15),pu=(q,a=.05)=>1+a*pulse(t,q,.6);
 X.drawImage(RAV,0,Y+30);X.drawImage(BL,x0-400,780);X.drawImage(BR,x3-100,780);
 post(x1,P(t,C.one-.05,.12));post(mx(t,2),P(t,C.card-.05,.12));
 for(let i=0;i<3;i++)dash(mx(t,i),u,i&&t>=C.oth?'#FF8F7A':CARD,1-P(t,(i?C.card:C.one)-.1,.12));
 wood(x0,u,t,C.one);creditCard(x1,2*u,t,C.card,1-P(t,C.tw-.85,.4));
 if(z<1)alpha(1-z,()=>{X.save();sh(8,4);X.drawImage(T.post,776,540,16,320);X.restore();at(778,540,()=>{pc(0,0,178,58,CARD,6,6,3);txt('PAY RESTARTS',0,1,25,O,INK,'center',600)},-.02)});
 man(t);if(gone<1)alpha(1-gone,()=>pays(t));
 strip();if(gone<1)alpha(1-gone,()=>{const a=1-P(t,C.but-.1,.25),b=back(P(t,C.but+.75,.35)),ty=1066;
 if(a>0)alpha(a,()=>{const f=1-P(t,C.sav-.1,.2);if(f>0)alpha(f,()=>{for(let i=0;i<3;i++)lab(mx(t,i+.5),ty,188,124,[-.02,.012,-.01][i],1,[['£1,800',-13,56,A,INK],['month '+(i+1)+' bills',38,25,I,INK,600]],5+i)});
  lab(mx(t,.5)-2,ty,196,124,-.018,back(P(t,C.one-.1,.3)),[['£1,800',-13,56,A,DGRN],['from savings',38,25,I,INK,600]],7);
  const m=back(P(t,C.oth-.05,.3)),g=t>=C.card;lab(mx(t,2),ty,380,124,.012,m*pu(g?C.bor:C.oth+.4,.06),[[g?'£3,600 BORROWED':'£3,600 MISSING',-13,48,A,RED],[g?'months 2 and 3, on a card':'months 2 and 3',38,26,I,INK,600]],9)});
 // two paper strips, cut to the length of what was borrowed and what was paid back
 if(b>0){const w=2*u,s=clamp(b);X.save();pc(x1+w*s/2,1034,w*s,84,CARD,21,6,3);X.restore();alpha(P(t,C.but+.95,.2),()=>txt('BORROWED  £3,600',x1+w/2,1036,50,A,INK))}
 {const n=[...Array(12).keys()].filter(i=>t>=PT(i)).length,w=u*F.payEx/F.bill;if(n){pc(x1+n*w/2,1146,n*w,84,'#FFD9A6',22,6,3);if(n>=4)txt(n<12?n+' × £338':'PAID BACK  £4,056',x1+(n<12?n*w/2:u),1148,n<12?42:50,A,INK)}}
 {const e=x1+u*F.backEx/F.bill,v=out(P(t,C.ext-.05,.3)),y=Y+48;if(v>0)alpha(v,()=>{X.strokeStyle=RED;X.lineWidth=8;X.lineCap='round';X.lineJoin='round';X.beginPath();X.moveTo(x3+3,y+12);X.lineTo(x3+3,y);X.lineTo(e-3,y);X.lineTo(e-3,y+12);X.stroke();pc((x3+e)/2,1034,e-x3,84,RED,23,6,3);if(t>=C.int-.05)txt('£456',(x3+e)/2,1036,32,A,'#fff')})}
 const q=back(P(t,C.int-.05,.35));lab(520,650,360,118,-.015,q*pu(C.four,.07),[['£456 INTEREST',2,57,A,RED]],11);arrow(P(t,C.int+.2,.3));
 example();tag();
 head(t,-1,C.sav-.1,'NO PAY FOR 3 MONTHS','£5,400 OF BILLS',{z:88,a1:-1,a2:-1,h2:C.bills-1.5});
 head(t,C.sav-.05,C.oth-.1,'THE SAVINGS COVER','1 MONTH',{z:88,a2:C.one-.2,h2:C.one});
 head(t,C.oth-.05,C.gets-.1,'THE OTHER 2 MONTHS','GO ON A CREDIT CARD',{z:84,a2:C.oth+.45,h2:C.card});
 head(t,C.gets-.05,C.but-.1,'ACROSS THE GAP',null,{z:92,h1:C.gap});
 head(t,C.but-.05,C.over-.05,'NOW THE CARD HAS','TO BE PAID BACK',{z:88,a2:C.paid-.3,h2:C.paid});
 head(t,C.over,C.lay-.1,'OVER A YEAR','12 PAYMENTS OF £338',{z:84,a2:C.tw-.1,h2:C.pay});
 head(t,C.lay-.05,C.ext-.1,'THE PAYMENTS RUN PAST','WHAT WAS BORROWED',{z:80,a2:C.past,h2:C.past+.5});
 head(t,C.ext-.05,C.so-.1,'THE EXTRA PIECE','IS £456 OF INTEREST',{z:84,a2:C.int-.2,h2:C.four});
 head(t,C.so-.05,C.full+.5,'2 MISSING MONTHS COST','ABOUT 2¼ MONTHS OF BILLS',{z:84,a2:C.two-.6,h2:C.two})});
 if(t>=C.full)endCard(t);captions(t)}
const EV=[['pop',C.bills-1.5,.6],['thud',C.one,1.1],['pop',C.oth,.6],['thud',C.card,1.3],['pop',C.bor,.6],['chime',C.gap+.4,.7],['whoosh',C.but-.1,.9],['pop',C.but+.75,.6],['chime',C.ext,.4],['sting',C.int,.55],['pop',C.four,.6],['pop',C.two,.6],['whoosh',C.full,.9],['pop',C.full+.6,.7],['chime',C.full+1.1,.5]];
for(let k=0;k<6;k++)EV.push(['tick',C.gets+k*.3,1]);for(let i=0;i<12;i++)EV.push(['thud',PT(i),i<10?.45:.9]);
async function boot(){await Promise.all([paper,grain,logo,MAN,...Object.values(T)].map(i=>i.decode()).concat(['400 20px Anton','500 20px Oswald','600 20px Oswald','700 20px Caveat','600 20px Inter'].map(f=>document.fonts.load(f))));X.imageSmoothingQuality='high';bake();
 const box=CAPS.map(c=>c[2].reduce((a,q)=>a+meas(q[0],50,O,500)+13,-13)+38),lb=LAST.map(l=>meas(l[0],33,O,500)+38);
 return{DUR,C,EV:EV.sort((a,b)=>a[1]-b[1]),caps:CAPS.map(c=>[c[0],c[1],c[2].map(q=>q[0]).join(' ')]).concat(LAST.map(l=>[l[1],l[2],l[0]])),capX:[540-Math.max(...box,...lb)/2,540+Math.max(...box,...lb)/2]}}
function frame(t){draw(t);return cv.toDataURL('image/jpeg',.93).slice(23)}
