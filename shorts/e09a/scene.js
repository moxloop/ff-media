// Episode 9 Short A. Ten years of £200 a month is a snowball. It is let go at 35 and grows by itself to 65.
// Everything is a function of time: frame(t) draws any moment. Ball AREA is to scale: R(v)=RM*sqrt(v/F.end).
const G=1130,RM=230,PX=170,S2=.55,ROUND=Math.round;
if(F.paid!==24000||F.end!==138752||F.growth!==114752||F.val.length!==481||ROUND(F.val[480])!==F.end||ROUND(F.val[120])!==31056)throw 'figures';
const IM={ball:im('s_ball.png'),push:im('s_push.png'),stand:im('s_stand.png'),tree:im('s_tree.png'),b:im('s_pB.png')};
const GOLD='#B4520A',GRN='#1F7A4F',gbp=n=>'£'+ROUND(n).toLocaleString('en-GB');
const C={q24:cue('twenty-four'),q138:cue('one'),from:cue('from'),two:cue('two'),at:cue('at'),no:cue('no'),but:cue('but'),big:cue('bigger'),picks:cue('picks'),thats:cue("that's"),gr:cue('growth'),five:cue('five'),by:cue('by'),s65:cue('sixty-five'),small:cue('small'),paid:cue('paid'),rest:cue('rest'),now:cue('now'),same:cue('same'),only:cue('only'),has:cue('has'),top:cue('top'),head:cue("that's",2),hs:cue('head'),full:cue('see')-.18};
const R=v=>RM*Math.sqrt(v/F.end),val=a=>F.val[Math.floor(clamp((a-25)*12+1e-6,0,480))],vs=a=>{const m=clamp((a-25)*12,0,480),i=Math.min(479,Math.floor(m));return mix(F.val[i],F.val[i+1],m-i)},paid=a=>200*Math.floor(clamp((a-25)*12+1e-6,0,120));
// ---- time: age, distance, slope
const RW=[C.from-.42,C.from+.45],GO=C.but-.05,END=C.s65-.05;
function age(t){if(t<RW[0])return 65;if(t<RW[1])return 65-40*io(P(t,RW[0],RW[1]-RW[0]));if(t<C.at)return 25+10*P(t,RW[1],C.at-RW[1]);return 35}
// 35 to 65: speeds up, rolls, slows down
const AT=(()=>{const n=600,s=[0];for(let i=0;i<n;i++){const k=(i+.5)/n;s.push(s[i]+Math.min(1,k/.14,(1-k)/.22))}return s.map(x=>x/s[n])})();
const age2=t=>t>=GO?35+30*(()=>{const k=P(t,GO,END-GO)*600,i=Math.min(599,Math.floor(k));return mix(AT[i],AT[i+1],k-i)})():age(t);
const TH=(()=>{const a=[0];for(let m=0;m<480;m++)a.push(a[m]+PX/12/Math.max(26,R(F.val[m+1])));return a})(),theta=a=>{const m=clamp((a-25)*12,0,480),i=Math.min(479,Math.floor(m));return mix(TH[i],TH[i+1],m-i)-TH[480]};
const slope=a=>.115*io(P(a,35.2,2.6))*(1-io(P(a,58,6.6))),bxOf=t=>t<RW[1]?mix(612,560,io(P(t,RW[0],RW[1]-RW[0]))):mix(560,540,P(age2(t),35,30));
// ---- baked pieces
function off(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const Q=X,g=GP;X=c.getContext('2d');GP=null;f();X=Q;GP=g;return c}
const GW=2160;let BG,HILL,MT,BALLS=[],TREE,PUSH,STAND,PB;
function bake(){
 BG=off(1080,1920,()=>{X.drawImage(paper,0,0);const b=(x,y,rx,ry,c)=>{X.beginPath();for(let i=0;i<=60;i++){const g=i/60*6.2832,r=1+.017*Math.sin(g*5)+.012*Math.sin(g*11);X.lineTo(x+Math.cos(g)*r*rx,y+Math.sin(g)*r*ry)}X.fillStyle=c;X.fill()};b(500,880,470,330,'#8FB9D6')});
 const strip=(H,base,amp,f,cols,edge,sd)=>off(GW+4,H,()=>{cols.forEach(([y0,c],n)=>{const q=js(sd+n*17),ys=[];for(let i=0;i<=72;i++)ys.push(q());ys[72]=ys[0];const yy=(x,i)=>y0+base+amp*(Math.sin(x/GW*6.2832*f+n*2)+.5*Math.sin(x/GW*6.2832*(2*f+1)+n))+ys[i]*(n?16:edge);
  const path=d=>{X.beginPath();X.moveTo(-20,H+20);for(let i=0;i<=72;i++){const x=i*30;X.lineTo(x,yy(x,i)-d)}X.lineTo(GW+20,H+20);X.closePath()};
  X.save();sh(14,-4,'#0f2a4044');path(7);X.fillStyle='#fff';X.fill();X.restore();path(0);X.fillStyle=c;X.fill();tex()})});
 HILL=strip(960,20,0,1,[[0,'#E9F0F4'],[262,'#CFDEE8'],[470,'#B2C9D8'],[640,'#93B1C5']],7,3);
 MT=strip(700,170,34,3,[[0,'#6F9DBB'],[95,'#A9C6D8']],70,41);
 const cutImg=(i,w,e)=>{const h=w*i.height/i.width;return off(w+e*4,h+e*4,()=>{X.save();X.filter=`drop-shadow(${e}px 0 0 #fff) drop-shadow(${-e}px 0 0 #fff) drop-shadow(0 ${e}px 0 #fff) drop-shadow(0 ${-e}px 0 #fff) drop-shadow(5px 7px 7px #10203055)`;X.drawImage(i,e*2,e*2,w,h);X.restore()})};
 TREE=cutImg(IM.tree,230,4);PUSH=cutImg(IM.push,330,4);STAND=cutImg(IM.stand,330*IM.stand.width/IM.stand.height,4);PB=cutImg(IM.b,330*IM.b.width/IM.b.height,3);
 for(const r of[230,115,58,29])BALLS.push([r,off(2*r+4,2*r+4,()=>X.drawImage(IM.ball,2,2,2*r,2*r))])}
// a snowball: the snow turns, the light stays where it is
function ball(x,y,r,th=0,a=1){if(r<1)return;const e=Math.min(8,2+r*.05),b=(BALLS.slice().reverse().find(q=>q[0]>=r*.98)||BALLS[0])[1];at(x,y,()=>{X.globalAlpha*=a;X.save();sh(Math.min(22,6+r*.1),Math.min(9,3+r*.04),'#10203077');X.beginPath();X.arc(0,0,r+e,0,7);X.fillStyle='#fff';X.fill();X.restore();
 X.save();X.beginPath();X.arc(0,0,r,0,7);X.clip();X.rotate(th);X.drawImage(b,-r,-r,2*r,2*r);X.rotate(-th);const g=X.createRadialGradient(-r*.38,-r*.42,r*.1,-r*.1,-r*.1,r*1.12);g.addColorStop(0,'#ffffff66');g.addColorStop(.45,'#cfe0ec22');g.addColorStop(.8,'#5d86a366');g.addColorStop(1,'#2f5a7a99');X.fillStyle=g;X.fillRect(-r,-r,2*r,2*r);X.restore()})}
function lab(x,y,w,h,r,k,L,seed=5,c=CARD){if(k<=0)return;at(x,y,()=>{pc(0,0,w,h,c,seed,6,4);for(const[s,yy,z,f,col,wt]of L)txt(s,0,yy,z,f,col,'center',wt||400)},r,k)}
const shadow=(x,y,rx,a=.28)=>{X.fillStyle=`rgba(24,52,74,${a})`;X.beginPath();X.ellipse(x,y,rx,Math.max(3,rx*.1),0,0,7);X.fill()};
function person(i,x,y,h,rot=0){const w=h*i.width/i.height;at(x,y,()=>X.drawImage(i,-w/2,-h,w,h),rot)}
// ---- the hill
function world(t,a,bx){const d=(a-25)*PX,sl=slope(a),yAt=x=>G+Math.tan(sl)*(x-bx),mod=(v,m)=>((v%m)+m)%m;
 {const o=mod(d*.07,GW);for(const k of[0,1])X.drawImage(MT,k*GW-o,680)}
 {const q=js(5),sp=430,o=d*.42,i0=Math.floor((o-300)/sp);for(let i=i0;i<i0+5;i++){const z=js(i*7+11),x=i*sp+150+z()*170-o,h=(330+z()*170);if(x>-160&&x<1240)person(TREE,x,yAt(x)+34,h)}}
 // light snowfall keeps the picture alive
 X.fillStyle='#ffffffcc';for(let i=0;i<34;i++){const z=js(i*11+2),u=z(),v=z()+.5,w=z()+.5,y=560+((v*640+t*(38+w*40))%640),x=mod((u+.5)*1160-d*.2+16*Math.sin(t*(.7+w)+i),1160)-40;alpha(clamp((y-560)/60),()=>{X.beginPath();X.arc(x,y,2.6+w*3.4,0,7);X.fill()})}
 X.save();X.translate(bx,G);X.rotate(sl);{const o=mod(d,GW);for(let k=-1;k<3;k++){const x=k*GW-o-bx;if(x<1500&&x>-GW-900)X.drawImage(HILL,x,-20)}}
 // the track the ball leaves, and the ages it passes
 X.fillStyle='#A9C2D2aa';if(t>RW[0])X.fillRect(-1200,3,1200,Math.max(5,R(vs(a))*.05));
 X.restore();
 const tk=1-P(t,C.now-.1,.35);if(tk>0)for(let y=25;y<=65;y++){const x=bx+(y-a)*PX;if(x<60||x>1020)continue;const yy=yAt(x);alpha(tk,()=>{X.fillStyle='#5F88A2';X.fillRect(x-2.5,yy+16,5,y%5?14:26)});if(y%5===0){const f=clamp((x-180)/40)*clamp((800-x)/40)*tk;alpha(f,()=>at(x,yy+72,()=>{pc(0,0,y==65?120:112,50,CARD,y,4,3);txt('age '+y,0,1,28,O,INK,'center',600)}))}}
 return yAt}
// ---- the board: age, paid in, worth
function board(t,a,k){if(k<=0)return;alpha(k,()=>{const y=478;at(190,y,()=>{pc(0,8,146,146,CARD,4,7,4);pc(0,-46,146,42,ORG,8,3,3);txt('AGE',0,-45,28,O,INK,'center',600);txt(String(Math.floor(a+1e-6)),0,27,84,A,INK)},-.02);
 const off35=a>=35-1e-6&&t>RW[1];at(410,y,()=>{pc(0,0,250,142,off35?'#4A5063':INK,12,7,4);txt('PAID IN',0,-43,28,O,'#fff','center',500);txt(gbp(paid(a)),0,18,66,A,'#FFB45E')});
 at(706,y,()=>{pc(0,0,316,142,INK,13,7,4);txt('THE BALL IS WORTH',0,-43,28,O,'#fff','center',500);txt(gbp(val(a)),0,18,76,A,'#fff')})})}
function title(t,a,b,s,h,z=80){const e=P(t,b-.16,.16),k=out(P(t,a,.24));if(t<a||e>=1)return;z=Math.min(z,690/(meas(s,100)/100+.3));alpha(k*(1-e),()=>{if(h!=null)hl(CX-50,338,meas(s,z)+z*.36,z*1.02,'#FFBC68',out(P(t,h,.35)));txt(s,CX-50,340+(1-k)*16,z)})}
function example(){pc(490,1300,756,84,CARD,9,4,3);txt('Example: 5% a year after fees, added monthly.',490,1283,27,I,'#22242a','center',600);txt('Not a forecast. Investments can fall. Ball areas to scale.',490,1318,25,I,'#22242a','center',600)}
// ---- main pieces
function rolling(t){const a=age2(t),bx=bxOf(t),r=R(vs(a)),yAt=world(t,a,bx),sl=slope(a),sway=15*Math.sin(t*2.1)*(1-P(t,RW[0]-.2,.2)),cx=bx+sway+Math.sin(sl)*r,cy=G-Math.cos(sl)*r,hook=1-P(t,RW[0]-.12,.12);
 // the small ball from the opening stays at 65, so it slides away as the years run back
 {const x=bx-(612-228)+(65-a)*PX;if(t<RW[1]&&x<1300){const q=R(F.paid);shadow(x,G+4,q*.8);ball(x,G-q,q,.4+.16*Math.sin(t*2.1));alpha(hook,()=>lab(x,G-q,172,96,-.02,1+.07*pulse(t,C.q24,.8),[['£24,000',-15,50,A,GOLD],['paid in',26,26,I,INK,600]],7))}}
 // the person pushes, lets go at 35, and is left behind
 if(t>RW[0]+.3&&a<44){const rel=t>=C.at,x0=bx-(a>35?(a-35)*PX:0),r0=R(vs(Math.min(a,35))),step=rel?0:Math.sin(t*9);
  if(!rel)person(PUSH,x0-Math.max(r0*.93,26)-150+4*step,G+8-Math.abs(step)*7,345,.10*(1-r0/110)+step*.014);
  else{const k=out(P(t,C.at,.3));const x=x0-r0-150-24*k;shadow(x,yAt(x)+4,60,.2);person(STAND,x,yAt(x)+8,345*(1+.02*pulse(t,C.at,.4)))}}
 shadow(bx+sway+4,G+4,r*.82+3);ball(cx,cy,r,theta(a)+sway/r);
 // £200 slips go in every beat, only until 35
 if(t>=RW[1]-.1&&t<C.at+.1)for(let i=0;i<12;i++){const s=C.two-.35+i*.33,k=P(t,s,.55);if(k<=0||k>=1||s+.5>C.at)continue;const x=mix(300,cx,k),y=mix(730,cy,k*k)-70*Math.sin(k*Math.PI);at(x,y,()=>{pc(0,0,122,62,'#A9D3B4',i+2,5,3);X.strokeStyle=GRN;X.lineWidth=2;X.strokeRect(-53,-24,106,48);txt('£200',0,2,38,A,'#14432C')},.25*Math.sin(i*2+t*3),k>.75?1-(k-.75)*2.6:1)}
 // snow it picks up: the bigger the ball, the more pieces
 if(a>35.2&&a<64.6){const n=ROUND(3+r/11);for(let i=0;i<n;i++){const z=js(i*13+3),k=((t*1.9+z()+.5)%1),ph=z()*1.2,g=mix(1.25,.05+ph*.6,k),q=(z()+.6)*(5+r*.045);const x=cx+Math.cos(g)*r*(1.0+.55*(1-k)),y=Math.min(cy+Math.sin(g)*r*(1.02+.1*(1-k)),yAt(x)-2);alpha(Math.min(1,k*5,(1-k)*4),()=>{X.fillStyle='#fff';X.beginPath();X.arc(x,y,q,0,7);X.fill();X.strokeStyle='#7FA3BB';X.lineWidth=1.6;X.stroke()})}}
 alpha(hook,()=>lab(cx,cy,300,146,.012,1+.06*pulse(t,C.q138,1),[['£138,752',-20,80,A,INK],['at age 65',42,32,I,INK,600]],9));
 return[cx,cy,r]}
function core(t,x,y,s,k){if(k<=0)return;const q=R(F.paid)*s*back(k);at(x,y,()=>{X.save();sh(12,4,'#10203088');X.beginPath();X.arc(0,0,q+5,0,7);X.fillStyle='#fff';X.fill();X.restore();X.beginPath();X.arc(0,0,q,0,7);X.fillStyle=ORG;X.fill();X.beginPath();X.arc(0,0,q,0,7);tex();if(k>.5){txt('£24,000',0,-10,52*s*back(k),A,INK);txt('paid in',0,34*s,27*s,I,INK,'center',600)}})}
const LX=338,RX=712,RL=R(F.late)*S2,RT=RM*S2;
function finale(t){const a=65,z=io(P(t,C.now-.1,.8)),land=C.top-.02;world(t,a,540);
 // everything here clears as the end card comes in, so nothing is left half covered
 alpha(1-P(t,C.full-.12,.2),()=>{
 const rl=io(P(t,C.now+.1,.95)),xl=mix(-220,LX,rl),xr=mix(1300,RX,rl),yB=G-RL;
 if(rl>0){shadow(xl,G+4,RL*.82);ball(xl,yB,RL,(xl-LX)/RL);shadow(xr,G+4,RL*.82);ball(xr,yB,RL,(xr-RX)/RL)}
 const pk=out(P(t,C.now+.45,.4));if(pk>0){alpha(pk,()=>{shadow(150,G+4,34,.2);shadow(524,G+4,34,.2);person(STAND,150,G+8+(1-pk)*30,236);person(PB,524,G+8+(1-pk)*30,236)})}
 // this ball lifts, waits, and drops on top
 const hy=G-2*RL-RT-70,ty=G-2*RL-RT+10,k=P(t,land-.3,.3),y=k>0?mix(hy,ty,k*k)-(t>land?9*Math.abs(Math.sin((t-land)*12))*Math.exp(-(t-land)*7):0):hy+5*Math.sin(t*3.2),x=mix(540,mix(525,LX,io(P(t,C.has-.1,Math.max(.2,land-.32-C.has+.1)))),z),yy=mix(G-RM,y,z),s=mix(1,S2,z);
 if(z<.5)shadow(540,G+4,RM*.8*(1-z*2),.28*(1-z*2));ball(x,yy,RM*s,mix(0,-.25,z));alpha(1-P(t,C.now-.1,.25),()=>{core(t,x,yy,1,1)});
 lab(x,yy,mix(260,196,z),mix(110,124,z),-.015,back(P(t,C.now+.1,.35))*(1+.07*pulse(t,C.hs,.8)),[['£138,752',-28,52,A,GOLD],['from the first',14,24,I,INK,600],['10 years',42,24,I,INK,600]],9);
 const lk=back(P(t,C.same-.1,.35));for(const q of[LX,RX])lab(q,yB+6,206,92,.012,lk,[['SAME SAVINGS',-15,36,A,INK],['from 35 to 65',24,25,I,INK,600]],6);
 const sk=back(P(t,C.now+.8,.3));lab(276,G+74,300,62,-.012,sk,[['STARTED AT 25',2,40,A,INK]],4,'#FFBC68');lab(652,G+74,300,62,.012,sk,[['STARTED AT 35',2,40,A,INK]],8)})}
function endCard(t){const e=t-C.full,u=out(P(e,0,.25));if(u<=0)return;X.save();X.globalAlpha=u;X.translate(CX,790);X.scale(.95+.05*u,.95+.05*u);X.translate(-CX,-790);
 pc(CX,790,660,1040,CARD,31,10);at(CX,272,()=>{X.fillStyle='#E9DFA8cc';X.fillRect(-80,-16,160,34)},-.04);at(CX,392,()=>{pc(0,0,540,134,INK,3);X.drawImage(logo,-230,-46.7,460,93.4)},-.014);
 txt('STARTING AT 25',CX,548,80);hl(CX,646,meas('OR STARTING AT 35?',78)+22,86,'#FFBC68',out(P(e,.3,.35)));txt('OR STARTING AT 35?',CX,648,78);sticker('WATCH THE FULL EPISODE',CX,762,46,back(P(e,.6,.35)),-.015);
 const q=back(P(e,.15,.35)),s=.26,g=1150,l=R(F.late)*s,m=RM*s;if(q>0)at(CX,g,()=>{pc(0,8,520,16,'#CFDEE8',3,2,3);shadow(-100,2,l*.8);ball(-100,-l,l);ball(-100,-2*l-m+6,m,-.25);shadow(130,2,l*.8);ball(130,-l,l);person(STAND,-205,4,118);person(PB,30,4,118)},0,q);
 txt('The narration is an AI-generated voice.',CX,1212,25,I,INK,'center',600);txt('General information only, not financial advice.',CX,1250,25,I,INK,'center',600);X.restore()}
function draw(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(BG,0,0);const gone=P(t,C.full-.16,.15),a=age2(t);
 if(t<C.now-.1){const[x,y]=rolling(t);if(t>C.small-.1){core(t,x,y,1,P(t,C.small-.08,.4));lab(x,y-163,236,96,.012,back(P(t,C.rest,.35)),[['£114,752',-16,56,A,GRN],['growth',26,28,I,INK,600]],11)}}else finale(t);
 strip();if(gone<1)alpha(1-gone,()=>{example();tag();
 head(t,-1,RW[0]+.05,'HOW DOES £24,000','BECOME £138,752?',{z:92,a1:-1,a2:-1,h2:C.q138});
 board(t,a,P(t,RW[1],.2)*(1-P(t,C.now-.15,.2)));
 title(t,RW[1]-.35,C.at-.05,'£200 A MONTH, ROLLED IN',C.two);
 title(t,C.at-.02,C.but-.05,'NO MORE MONEY GOES IN',C.no);
 title(t,C.but-.02,C.big-.1,'IT KEEPS ON ROLLING',null,88);
 title(t,C.big-.07,C.thats-.05,'BIGGER BALL, MORE SNOW',C.picks-.15);
 title(t,C.thats-.02,C.by-.05,'GROWTH EARNING GROWTH',C.gr);
 title(t,C.by-.02,C.rest-.12,'£24,000 WAS PAID IN',C.paid-.1,88);
 title(t,C.rest-.09,C.now-.08,'£114,752 IS GROWTH',C.rest+.2,88);
 title(t,C.now-.02,C.only-.05,'SAME SAVINGS FROM 35',C.same);
 title(t,C.only-.02,C.head-.05,'ONLY ONE HAS THIS TOO',C.has);
 head(t,C.head-.02,C.full+.5,'A 10-YEAR HEAD START','WORTH £138,752 AT 65',{z:88,a2:C.hs-.1,h2:C.hs+.1})});
 if(t>=C.full-.02)endCard(t);captions(t)}
const EV=[['pop',C.q138,.6],['whoosh',RW[0],1],['pop',C.at,.7],['whoosh',GO+.1,.6],['whoosh',C.big,.5],['chime',C.gr,.5],['thud',END,.9],['pop',C.small,.8],['chime',C.rest,.6],['whoosh',C.now-.1,.8],['pop',C.same,.6],['thud',C.top-.02,1.3],['sting',C.hs,.5],['whoosh',C.full,.9],['pop',C.full+.6,.7],['chime',C.full+1.1,.5]];
for(let i=0;i<12;i++){const s=C.two-.35+i*.33+.5;if(s<C.at)EV.push(['tick',s,1])}
async function boot(){await Promise.all([paper,grain,logo,...Object.values(IM)].map(i=>i.decode()).concat(['400 20px Anton','500 20px Oswald','600 20px Oswald','700 20px Caveat','600 20px Inter'].map(f=>document.fonts.load(f))));X.imageSmoothingQuality='high';bake();
 const box=CAPS.map(c=>c[2].reduce((a,q)=>a+meas(q[0],50,O,500)+13,-13)+38),lb=LAST.map(l=>meas(l[0],33,O,500)+38);
 return{DUR,C,EV:EV.sort((a,b)=>a[1]-b[1]),caps:CAPS.map(c=>[c[0],c[1],c[2].map(q=>q[0]).join(' ')]).concat(LAST.map(l=>[l[1],l[2],l[0]])),capX:[540-Math.max(...box,...lb)/2,540+Math.max(...box,...lb)/2]}}
function frame(t){draw(t);return cv.toDataURL('image/jpeg',.93).slice(23)}
