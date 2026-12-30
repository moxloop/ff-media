// Episode 13 Short B. Two candles are two pension pots: wax height = money left, to scale (£250,000 = TH px). A storm cloud is a bad year;
// the wax it knocks off is the money lost in the fall, at the same scale. A candle goes out at the first age the pot can't pay the full year.
// Everything is a function of time: frame(t) draws any moment.
const TH=400,PX=TH/250000,CWD=122,RY=14,BY=17,BASE=1078,GR0=1112,XA=246,XB=616,SA=414,SB=784;
if(F.steady!==85||F.first!==78||F.second!==84||Math.round(F.la[0])!==47000||Math.floor(F.la[0]+F.la[1])!==64262||Math.round(F.lb[0]+F.lb[1])!==25972)throw 'figures';
const CAP=im('s_cap.png'),WAX=im('s_wax.png'),DISH=im('s_dish.png'),DISHF=im('s_dishf.png'),CLOUD=im('s_cloud.png');
const C={here:cue('here'),pots:cue('pots'),amt:cue('sixty-five'),pay:cue('paying'),inc:cue('fifteen'),first:cue('first'),strt:cue('straight'),down:cue('down'),tw:cue('twenty'),down2:cue('down',2),ten:cue('ten'),falls:cue('falls'),s64:cue('sixty-four'),r1:cue('runs'),o78:cue('seventy-eight',2),second:cue('second'),same:cue('same',2),eighty:cue('eighty'),small:cue('smaller'),so:cue('so'),take:cue('take',2),s26:cue('twenty-six'),r2:cue('runs',2),o84:cue('eighty-four',2),nob:cue('with',2),o85:cue('eighty-five'),seven:cue('seven'),one:cue('one'),sf:cue('same',3),diff:cue('different'),full:cue('full')-.12};
// ---- the clock: [start, end, age from, age to]
const REW=[C.here-.05,C.here+.95];
const LEGS=[[C.down-.1,C.down2-.1,65,66],[C.down2-.1,C.falls-.15,66,67],[C.falls-.05,C.o78,67,78],[C.second+.1,C.eighty,78,80],[C.small-.3,C.so-.1,80,81],[C.so-.1,C.s26+.3,81,82],[C.s26+.45,C.o84,82,84],[C.nob,C.o85,84,85]];
const HIT=[[C.tw+.05,C.ten-.05],[C.small+.15,C.take]];     // when each fall lands
const age=t=>{if(t<REW[1])return t<REW[0]?78:mix(78,65,io(P(t,...[REW[0],REW[1]-REW[0]])));let a=65;for(const[s,e,p,q]of LEGS)if(t>=s)a=mix(p,q,P(t,s,e-s));return a};
const ROW={A:F.A,B:F.B},END={A:78,B:84};
function pot(k,t){const R=ROW[k],a=age(t);if(a>=END[k])return R[R.length-1].pot;const i=Math.min(Math.floor(a-65+1e-9),R.length-2),f=a-65-i,r=R[i];
 if(r.r>=0)return mix(r.pot,r.end,f);
 const n=i-(k=='A'?0:15),h=HIT[k=='A'?0:1][n],live=t>=REW[1];
 return mix(r.pot,r.after,clamp(f/.35))-(r.after-r.end)*(live?io(P(t,h,.22)):P(f,.5,.3))}
const lit=(k,t)=>age(t)<END[k]&&(t<REW[0]?1:t<REW[1]?0:t>=C.pay-.05);
let BG;function off(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const Q=X,g=GP;X=c.getContext('2d');GP=null;f();X=Q;GP=g;return c}
function bake(){BG=off(1080,1920,()=>{X.drawImage(paper,0,0);X.beginPath();for(let i=0;i<=60;i++){const g=i/60*6.2832,r=1+.017*Math.sin(g*5)+.012*Math.sin(g*11);X.lineTo(490+Math.cos(g)*r*395,850+Math.sin(g)*r*330)}X.fillStyle='rgba(150,202,255,.42)';X.fill();
 const q=js(8),top=p=>{X.beginPath();X.moveTo(-20,1960);for(let x=-20;x<=1110;x+=30)X.lineTo(x,GR0-p+q()*8);X.lineTo(1110,1960);X.closePath()};X.save();sh(16,-4);top(9);X.fillStyle=CARD;X.fill();X.restore();top(0);X.fillStyle='#B8935F';X.fill();tex()})}
// wax: a block of height h standing at y (centre of its bottom edge); cap = melted rim and wick, else a flat cut face
function body(x,y,h){const w=CWD/2;X.beginPath();X.moveTo(x-w,y-h);X.ellipse(x,y-h,w,RY,0,Math.PI,0);X.lineTo(x+w,y);X.ellipse(x,y,w,BY,0,0,Math.PI);X.closePath()}
function wax(x,y,h,cap,wick=1){const w=CWD/2,s=CWD/CAP.width,top=y-h;X.save();sh(14,7);body(x,y,h);X.lineJoin='round';X.lineWidth=13;X.strokeStyle=CARD;X.stroke();X.restore();
 X.save();X.beginPath();X.rect(x-w-20,top-90,CWD+40,h+90);X.ellipse(x,y,w,BY,0,0,Math.PI);X.clip();
 X.save();body(x,y,h);X.clip();const y1=cap?top+(CAP.height-68)*s:top;X.drawImage(WAX,x-w-1,y1-2,CWD+2,TH+60);if(!cap){X.beginPath();X.ellipse(x,top,w,RY,0,0,7);X.fillStyle='#FBF0D2';X.fill();X.lineWidth=2;X.strokeStyle='#D9C08F';X.stroke()}
 X.restore();if(cap)X.drawImage(CAP,x-w,top-68*s,CWD,CAP.height*s);
 const s0=Math.max(top+RY,y-46);body(x,y,h);X.clip();X.fillStyle=lg(0,s0,0,y+BY,['rgba(120,82,30,0)','rgba(120,82,30,.34)']);X.fillRect(x-w,s0,CWD,80);X.restore()}
const WKX=8*CWD/364,WKY=-46*CWD/364;       // wick tip, from the rim centre
function flame(x,y,t,k,low){if(k<=0)return;const f=1+.07*Math.sin(t*17)+.05*Math.sin(t*29+x),b=Math.sin(t*9+x)*2+low*13*Math.sin(t*22);at(x,y+7,()=>{const g=X.createRadialGradient(0,-26,4,0,-26,92);g.addColorStop(0,'rgba(255,196,80,.55)');g.addColorStop(1,'rgba(255,196,80,0)');X.fillStyle=g;X.fillRect(-95,-120,190,190);
 const p=(w,h)=>{X.beginPath();X.moveTo(0,0);X.bezierCurveTo(-w*1.25,-h*.28,-w*.75,-h*.62,b,-h);X.bezierCurveTo(w*.75,-h*.62,w*1.25,-h*.28,0,0);X.closePath()},H=66*f*(1-.45*low);p(17,H);X.lineJoin='round';X.lineWidth=9;X.strokeStyle=CARD;X.stroke();X.fillStyle=lg(0,-H,0,0,['#FF6A1A','#FFA526','#FFD45A']);X.fill();X.translate(0,-4);p(8,H*.5);X.fillStyle='#FFF6CF';X.fill()},0,k)}
function smoke(x,y,t,k){if(k<=0)return;X.save();X.lineCap='round';X.lineWidth=7;for(let j=0;j<2;j++){X.beginPath();for(let i=0;i<=24;i++){const q=i/24,yy=y-q*(112-j*30),xx=x+Math.sin(q*7-t*3+j*2)*q*(15+j*7)+j*8;i?X.lineTo(xx,yy):X.moveTo(xx,yy)}X.strokeStyle=lg(0,y-112,0,y,['rgba(80,84,98,0)','rgba(80,84,98,'+(.6*k-j*.2*k)+')']);X.stroke()}X.restore()}
function dish(x,front){const s=190/577,I=front?DISHF:DISH;X.save();X.translate(x,BASE);X.scale(-1,1);if(!front)sh(12,6);X.drawImage(I,(-289-23)*s,(-162-23)*s,I.width*s,I.height*s);X.restore()}
function lab(x,y,w,h,r,k,L,seed=5,col=CARD){if(k<=0)return;at(x,y,()=>{pc(0,0,w,h,col,seed,7,4);for(const[s,yy,z,f,c,wt]of L)txt(s,0,yy,z,f,c,'center',wt||400)},r,k)}
// the pieces a fall knocks off: they slide off the top and land in a stack beside the candle, to scale
function pieces(k,t){const L=k=='A'?F.la:F.lb,x=k=='A'?XA:XB,s=k=='A'?SA:SB,Y=GR0-24;let y=Y;
 const old=k=='A'&&t<REW[1]?1-P(t,REW[0],.5):0,H=HIT[k=='A'?0:1];
 for(let i=0;i<2;i++){const h=L[i]*PX;if(old>0)alpha(old,()=>wax(s,y,h,0));else if(t>=H[i]&&t>=REW[1]){const q=P(t,H[i],.55),r=ROW[k].find(z=>z.r<0&&Math.abs(z.after-z.end-L[i])<1e-6),y0=BASE-(r.end)*PX;
   const u=out(clamp(q/.55)),v=clamp((q-.3)/.7),yy=mix(y0,y,v*v);at(mix(x,s,u),yy,()=>wax(0,0,h,0),Math.sin(q*Math.PI)*.18)}
  y-=h}}
const topOf=k=>GR0-24-(k=='A'?F.la[0]+F.la[1]:F.lb[0]+F.lb[1])*PX;
function cloud(x,t,a,b,H,L){if(t<a||t>b+.4)return;const e=out(P(t,a,.45)),g=io(P(t,b,.4)),n=t<H[1]-.32?0:1;alpha(Math.min(e,1-g),()=>at(x+(1-e)*-120+g*120,570,()=>{const w=232,h=w*CLOUD.height/CLOUD.width,near=H.some(q=>t>q-.15&&t<q+.35);
 X.strokeStyle='#1277DB';X.lineWidth=5;X.lineCap='round';for(let i=0;i<9;i++){const f=(t*2.4+i*.37)%1,dx=-84+i*21,yy=mix(34,150,f);X.globalAlpha*=1;X.beginPath();X.moveTo(dx,yy);X.lineTo(dx-5,yy+19);X.stroke()}
 X.save();sh(12,6);X.drawImage(CLOUD,-w/2,-h/2,w,h);X.restore();if(near){X.fillStyle='rgba(255,255,255,.0)'}
 const k=back(P(t,(n?H[1]:H[0])-.3,.28));if(k>0)at(0,14,()=>{pc(0,0,116,56,RED,12+n,4,3);txt(n?'-10%':'-20%',0,2,42,A,'#fff')},-.03,k)}))}
const AX=a=>mix(176,804,(a-65)/20);
function clock(t){const a=age(t),y=1254;X.save();X.lineCap='round';X.lineWidth=9;X.strokeStyle='#5d4526';X.beginPath();X.moveTo(AX(65),y);X.lineTo(AX(85),y);X.stroke();X.strokeStyle=INK;X.beginPath();X.moveTo(AX(65),y);X.lineTo(AX(a)+.1,y);X.stroke();for(const q of[65,70,75,80,85]){X.fillStyle=INK;X.beginPath();X.arc(AX(q),y,8,0,7);X.fill()}
 X.restore();at(AX(a),y,()=>{pc(0,0,132,48,ORG,4,5,3);txt('AGE '+Math.floor(a+1e-6),0,2,34,A,INK)})}
const EX=['Example: £250,000 at 65, £15,000 a year rising 2.5%.','Growth 5% a year, except the bad years. Not a forecast.'];
function example(){pc(CX-50,1318,690,70,CARD,9,4,3);EX.forEach((s,i)=>txt(s,CX-50,1303+i*31,24.5,I,'#22242a','center',600))}
function endCard(t){const e=t-C.full,u=out(P(e,0,.25));if(u<=0)return;X.save();X.globalAlpha=u;X.translate(CX,790);X.scale(.95+.05*u,.95+.05*u);X.translate(-CX,-790);
 pc(CX,790,660,1040,CARD,31,10);at(CX,272,()=>{X.fillStyle='#E9DFA8cc';X.fillRect(-80,-16,160,34)},-.04);
 at(CX,392,()=>{pc(0,0,540,134,INK,3);X.drawImage(logo,-230,-46.7,460,93.4)},-.014);
 txt('HOW A PENSION POT',CX,548,72);const z='BECOMES AN INCOME';hl(CX,646,meas(z,74)+22,82,'#FFBC68',out(P(e,.3,.35)));txt(z,CX,648,74);
 sticker('WATCH THE FULL EPISODE',CX,762,46,back(P(e,.6,.35)),-.015);
 const q=back(P(e,.2,.35));if(q>0)at(CX,1150,()=>{X.scale(.64,.64);X.translate(-430,-GR0);candle(XA,60000*PX,0,t);candle(XB,190000*PX,1,t)},0,q);
 txt('The narration is an AI-generated voice.',CX,1210,25,I,INK,'center',600);txt('General information only, not financial advice.',CX,1250,25,I,INK,'center',600);X.restore()}
function candle(x,h,on,t,low=0,sm=1){dish(x,0);wax(x,BASE,h,1);dish(x,1);if(on)flame(x+WKX,BASE-h+WKY,t,1,low);else if(sm>0)smoke(x+WKX,BASE-h+WKY-6,t,sm)}
function draw(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(BG,0,0);const gone=P(t,C.full-.16,.15),op=1-P(t,REW[0],.15);
 if(gone<1)alpha(1-gone,()=>{
  const wetA=t>C.strt&&t<C.falls,wetB=t>C.same&&t<C.r2-.2;
  for(const[k,x]of[['A',XA],['B',XB]]){const l=lit(k,t),wet=k=='A'?wetA:wetB;candle(x,pot(k,t)*PX,l,t,wet?.8:0,l?0:t<REW[0]?1:t<REW[1]+.1?0:t<C.pay?0:1)}
  cloud(XA,t,C.strt-.25,C.falls-.1,HIT[0]);cloud(XB,t,C.same-.1,C.s26+.1,HIT[1]);
  // the pots at the start
  const pk=t>=C.pots-.05&&t<C.first?1-P(t,C.first-.25,.2):0;for(const x of[XA,XB])lab(x,900,214,84,x<500?-.02:.02,pk*back(P(t,C.pots-.05+(x>500?.12:0),.3)),[['£250,000',-11,42,A,INK],['pension pot at 65',26,21,I,INK,600]],7);
  // what the falls took
  const la=t<REW[0]+.15?op:t>=C.ten-.12&&t<C.ten+.5?1-P(t,C.ten-.12,.12):t>=C.ten+.5?back(P(t,C.ten+.5,.25)):t>=C.tw+.4?back(P(t,C.tw+.45,.3)):0,two=t<REW[1]||t>=C.ten+.5;lab(SA,topOf('A')-58,166,76,-.02,la,[[two?'-£64,262':'-£47,000',-10,38,A,RED],['lost in the falls',22,19,I,INK,600]],8);
  if(t>=C.small){const b2=t>=C.take+.5;lab(SB,topOf('B')-58,166,76,.02,b2?back(P(t,C.take+.5,.25)):t>=C.take-.08?1-P(t,C.take-.08,.12):back(P(t,C.small+.6,.3)),[[b2?'-£25,972':'-£20,142',-10,38,A,RED],['lost in the falls',22,19,I,INK,600]],9)}
  pieces('A',t);if(t>=REW[1])pieces('B',t);
  // when each one goes out
  const outTag=(x,a,n,k,y,p)=>lab(x,y,226,n&&t>=C.seven-.1?166:128,x<500?-.025:.02,k*p,t>=C.seven-.1?[['RUNS OUT AT AGE',-54,30,A,'#fff'],[a,0,66,A,'#fff'],[n,57,30,A,'#FFD08A']]:[['RUNS OUT AT AGE',-36,31,A,'#fff'],[a,21,68,A,'#fff']],10,x<500?RED:INK);
  outTag(XA+16,'78','7 YEARS SOONER',t<REW[0]+.15?op:back(P(t,C.o78,.3)),720,1+.06*pulse(t,C.seven,.6));
  outTag(XB+16,'84','1 YEAR SOONER',t<REW[0]+.15?op:back(P(t,C.o84,.3)),t<REW[0]+.2?600:720,1+.06*pulse(t,C.one,.6));
  lab(300,1178,340,72,-.008,1+.07*pulse(t,C.first,.6),[['BAD YEARS AT 65',2,42,A,INK]],5);
  lab(670,1178,340,72,.008,1+.07*pulse(t,C.second,.6),[['BAD YEARS AT 80',2,42,A,INK]],6);
  clock(t);example();
 });
 strip();if(gone<1)alpha(1-gone,()=>{tag();const o={z:84};
 head(t,-1,C.here-.1,'SAME PENSION, SAME FALLS:','OUT AT 78, OR AT 84',{...o,a1:-1,a2:-1,h2:.5});
 head(t,C.here-.05,C.pay-.1,'TWO PENSION POTS,','£250,000 EACH AT 65',{...o,a2:C.pots+.2,h2:C.pots+.5});
 head(t,C.pay-.05,C.first-.15,'BOTH PAY OUT £15,000','A YEAR, RISING',{...o,a2:C.inc+.5,h2:C.inc+.8});
 head(t,C.first-.1,C.falls-.1,'POT 1: BAD YEARS','STRAIGHT AWAY',{...o,a2:C.strt-.1,h2:C.strt+.1});
 head(t,C.falls-.05,C.second-.15,'THE FALLS TAKE £64,262','IT RUNS OUT AT 78',{...o,a2:C.r1-.1,h2:C.o78});
 head(t,C.second-.1,C.small-.15,'POT 2: SAME FALLS,','BUT AT 80',{...o,a2:C.eighty-.25,h2:C.eighty});
 head(t,C.small-.1,C.r2-.2,'SMALLER POT BY THEN,','SO A SMALLER LOSS',{...o,a2:C.so,h2:C.take});
 head(t,C.r2-.15,C.nob-.1,'THE FALLS TAKE £25,972','IT RUNS OUT AT 84',{...o,a1:C.r2-.15,a2:C.r2,h2:C.o84});
 head(t,C.nob-.05,C.seven-.45,'WITH NO BAD YEARS,','IT RUNS OUT AT 85',{...o,a2:C.o85-.25,h2:C.o85+.1});
 head(t,C.seven-.4,C.sf-.1,'7 YEARS LOST,','OR JUST 1',{...o,a2:C.one-.15,h2:C.one});
 head(t,C.sf-.05,C.full+.5,'SAME FALLS,','DIFFERENT TIMING',{...o,a2:C.diff-.1,h2:C.diff+.2})});
 if(t>=C.full)endCard(t);captions(t)}
const EV=[['pop',.5,.6],['whoosh',REW[0],.9],['pop',C.pots,.6],['pop',C.pay,.6],['whoosh',C.strt-.25,.7],['thud',HIT[0][0]+.45,1],['thud',HIT[0][1]+.45,.8],['sting',C.o78,.5],['whoosh',C.same-.1,.7],['thud',HIT[1][0]+.45,.7],['thud',HIT[1][1]+.45,.5],['pop',C.o84,.9],['chime',C.o85,.45],['pop',C.seven,.7],['pop',C.one,.7],['pop',C.diff+.2,.6],['whoosh',C.full,.9],['pop',C.full+.6,.7],['chime',C.full+1.1,.5]];
for(const[s,e,p,q]of LEGS)for(let k=p+1;k<=q;k++)EV.push(['tick',mix(s,e,(k-p)/(q-p)),.9]);
async function boot(){await Promise.all([paper,grain,logo,CAP,WAX,DISH,DISHF,CLOUD].map(i=>i.decode()).concat(['400 20px Anton','500 20px Oswald','600 20px Oswald','700 20px Caveat','600 20px Inter'].map(f=>document.fonts.load(f))));X.imageSmoothingQuality='high';bake();
 const box=CAPS.map(c=>c[2].reduce((a,q)=>a+meas(q[0],50,O,500)+13,-13)+38),lb=LAST.map(l=>meas(l[0],32,O,500)+38);
 return{DUR,C,EV:EV.sort((a,b)=>a[1]-b[1]),caps:CAPS.map(c=>[c[0],c[1],c[2].map(q=>q[0]).join(' ')]).concat(LAST.map(l=>[l[1],l[2],l[0]])),capX:[540-Math.max(...box,...lb)/2,540+Math.max(...box,...lb)/2]}}
function frame(t){draw(t);return cv.toDataURL('image/jpeg',.93).slice(23)}
