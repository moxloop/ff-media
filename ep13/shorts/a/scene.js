// Episode 13 Short A. One pot, three incomes. Water height = the money left at that age, to scale (full = £250,000). Water stream width and tap opening = the yearly income, 20 : 15 : 12.5.
// Everything is a function of time: frame(t) draws any moment.
const JX=[250,494,738],JW=228,JP=15,TP=14,JAR=im('s_jar.png'),TAP=im('s_tap.png'),SHELF=918,FLOOR=903,FULLH=278,NM=['£20,000','£15,000','£12,500'],COL=['#B4520A',INK,'#0F62B8'],PIN=[ORG,'#22304F','#178AFD'];
if(F.out.join()!=='79,85,91'||F.inc.join()!=='20000,15000,12500'||F.pot.some(p=>p[0]!==250000))throw 'figures';
const C={first:cue('first'),last:cue('last'),each:cue('each'),two:cue('two'),pot65:cue('sixty-five'),tap:cue('tap'),inc:cue('income'),i0:cue('twenty'),i1:cue('fifteen'),i2:cue('twelve',2),ex:cue('in'),grows:cue('grows'),five:cue('five'),so:cue('so'),on:cue('on'),big:cue('biggest'),a0:cue('seventy-nine'),mid:cue('middle'),a1:cue('eighty-five'),small:cue('smallest'),a2:cue('ninety-one'),same:cue('same',2),sm:cue('smaller'),tw:cue('twelve',3),full:cue('full')-.12};
// ---- the clock: [start, end, age from, age to]; taps run whenever the age is rising
const RUN=[[0,C.first+.75,65,F.dry[0]],[C.first+.75,C.last-.45,F.dry[0],F.dry[1]],[C.last-.45,C.last+.4,F.dry[1],F.dry[2]],[C.on+.05,C.a0+.3,65,F.dry[0]],[C.a0+.3,C.a1+.2,F.dry[0],F.dry[1]],[C.a1+.2,C.a2+.25,F.dry[1],F.dry[2]]];
const RE=[C.each-.35,C.each+.75],second=t=>t>=C.on+.05;            // the refill between the two runs
const age=t=>{let a=65;for(const[s,e,p,q]of RUN)if(t>=s)a=mix(p,q,P(t,s,e-s));if(t>=RE[0]&&!second(t))a=65;return a};
const flowing=t=>RUN.some(([s,e])=>t>=s&&t<e);
const potAt=(j,a)=>{const A=F.pot[j],n=A.length-1,m=a-65;if(m>=n)return A[n]*(1-clamp((m-n)/(F.dry[j]-F.out[j])));const i=Math.floor(m);return mix(A[i],A[i+1],m-i)};
const pot=(j,t)=>t>=RE[0]&&!second(t)?mix(potAt(j,F.dry[2]),250000,io(P(t,RE[0],RE[1]-RE[0]))):potAt(j,age(t));
const lvl=v=>FULLH*v/250000;
let BG;function off(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const Q=X,g=GP;X=c.getContext('2d');GP=null;f();X=Q;GP=g;return c}
function bake(){BG=off(1080,1920,()=>{X.drawImage(paper,0,0);X.beginPath();for(let i=0;i<=60;i++){const g=i/60*6.2832,r=1+.017*Math.sin(g*5)+.012*Math.sin(g*11);X.lineTo(494+Math.cos(g)*r*412,770+Math.sin(g)*r*270)}X.fillStyle='rgba(255,188,104,.34)';X.fill();
 X.fillStyle='#CDB086';X.save();sh(18,-3);X.fillRect(-30,SHELF+36,1140,1040);X.restore();X.beginPath();X.rect(-30,SHELF+36,1140,1040);tex();X.fillStyle=lg(0,SHELF+36,0,SHELF+110,['#3d2a1466','#3d2a1400']);X.fillRect(0,SHELF+36,1080,74);
 pc(540,SHELF+13,1160,50,'#8E6337',12,9,4);X.save();X.globalAlpha=.25;X.strokeStyle='#4c3015';X.lineWidth=2;for(const y of[-4,8,20]){X.beginPath();for(let x=-10;x<=1090;x+=30)X.lineTo(x,SHELF+y+Math.sin(x*.011+y)*3);X.stroke()}X.restore()})}
function water(x,v,t,mv){const h=lvl(v);if(h<1)return;const w=JW/2-13,y=FLOOR-h,e=13,wv=mv?Math.sin(t*9+x)*1.6:0;X.save();X.globalCompositeOperation='multiply';X.beginPath();X.moveTo(x-w,y);X.lineTo(x-w,FLOOR-8);X.ellipse(x,FLOOR-8,w,Math.min(e,h),0,Math.PI,0,true);X.lineTo(x+w,y);X.ellipse(x,y,w,e,0,0,Math.PI);X.closePath();X.fillStyle=lg(x-w,0,x+w,0,['#4FA6F2','#9CD0FC','#7DBEF8','#4498EA']);X.fill();X.restore();
 X.save();X.beginPath();X.ellipse(x,y+wv*.5,w,e,0,0,7);X.fillStyle='#BFE2FFdd';X.fill();X.lineWidth=2.5;X.strokeStyle='#2C86D6aa';X.stroke();X.restore()}
const TK=j=>Math.sqrt(F.inc[j]/15000),SPOUT=j=>862+64*TK(j);
function tap(j,t,z=1){const k=TK(j)*z,h=152*k,s=h/(TAP.height-2*TP);at(JX[j],862-12*k,()=>{X.save();sh(10,5);X.drawImage(TAP,-TAP.width*s/2,-TAP.height*s/2,TAP.width*s,TAP.height*s);X.restore()},0)}
function stream(j,t,k,q){if(k<=0)return;const x=JX[j],w=30*F.inc[j]/20000*k,y0=SPOUT(j)-5,y1=mix(y0,1046,q);X.save();X.fillStyle=lg(x-w/2,0,x+w/2,0,['#2E8BE0','#9CD0FC','#3E97E8']);X.beginPath();X.moveTo(x-w/2,y0);for(let y=y0;y<=y1;y+=12)X.lineTo(x-w/2+Math.sin(y*.09-t*26)*1.4,y);for(let y=y1;y>=y0;y-=12)X.lineTo(x+w/2+Math.sin(y*.08-t*24+1)*1.4,y);X.fill();
 if(q>=1){X.fillStyle='#4DA3EE';for(let i=0;i<6;i++){const f=(t*2.6+i/6)%1,d=i%2?1:-1;X.beginPath();X.arc(x+d*(w/2+f*26+i*2),1040-Math.sin(f*Math.PI)*(12+i*3),4*(1-f*.5),0,7);X.fill()}}X.restore()}
function drips(j,t,k){if(k<=0)return;const y1=FLOOR-lvl(pot(j,t)),n=5;alpha(k,()=>{X.fillStyle='#1F9A5F';for(let i=0;i<n;i++){const f=(t*1.5+i/n+j*.13)%1,y=mix(520,y1-6,f*f);X.beginPath();X.ellipse(JX[j]+((i*31)%23-11)*1.8,y,5,9,0,0,7);X.fill()}})}
function jar(x){const w=JW,s=w/(JAR.width-2*JP),h=(JAR.height-2*JP)*s;X.save();sh(14,7);X.drawImage(JAR,x-w/2-JP*s,SHELF+6-h-JP*s,JAR.width*s,JAR.height*s);X.restore()}
function lab(x,y,w,h,r,k,L,seed=5,bg=CARD){if(k<=0)return;at(x,y,()=>{pc(0,0,w,h,bg,seed,7,4);for(const[s,yy,z,f,c,wt]of L)txt(s,0,yy,z,f,c,'center',wt||400)},r,k)}
const AX=a=>mix(170,820,(a-65)/30),RY=1218;
function ruler(t){const a=age(t);X.save();X.lineCap='round';X.lineWidth=9;X.strokeStyle='#5d4526';X.beginPath();X.moveTo(AX(65),RY);X.lineTo(AX(95),RY);X.stroke();X.lineWidth=4;for(let q=65;q<=95;q+=5){X.beginPath();X.moveTo(AX(q),RY-11);X.lineTo(AX(q),RY+11);X.stroke()}X.lineWidth=9;X.strokeStyle=INK;if(a>65){X.beginPath();X.moveTo(AX(65),RY);X.lineTo(AX(a),RY);X.stroke()}X.restore();
 const br=out(P(t,C.tw-.1,.45));if(br>0){X.save();X.lineCap='round';X.lineWidth=17;X.strokeStyle=ORG;X.beginPath();X.moveTo(AX(79),RY);X.lineTo(AX(mix(79,91,br)),RY);X.stroke();X.restore()}
 for(let j=0;j<3;j++){const k=back(P(t,DRY(j,t),.3));if(k>0)at(AX(F.out[j]),RY,()=>{X.save();sh(6,3);X.fillStyle=CARD;X.beginPath();X.arc(0,0,27,0,7);X.fill();X.restore();X.fillStyle=PIN[j];X.beginPath();X.arc(0,0,23,0,7);X.fill();txt(String(F.out[j]),0,1,27,A,j?'#fff':INK)},0,k)}
 const ck=1-P(t,C.tw-.3,.2);if(ck>0)alpha(ck,()=>at(AX(a),RY-49,()=>{X.fillStyle=INK;X.beginPath();X.moveTo(-9,20);X.lineTo(9,20);X.lineTo(0,34);X.fill();pc(0,0,128,46,INK,4,5,3);txt('AGE '+Math.floor(a+1e-6),0,2,33,A,'#fff')}));
 if(br>0)sticker('12 YEARS',AX(85),RY-52,38,back(P(t,C.tw-.05,.35)),-.02)}
// moment jar j runs dry in the current run
const DRY=(j,t)=>second(t)?RUN[3+j][1]:t<RE[0]?RUN[j][1]:1e9;
const EX=['Example: the pot grows 5% a year after fees, and','incomes rise 2.5% a year. Before tax. Not a forecast.'];
function example(){pc(490,1296,700,76,CARD,9,4,3);EX.forEach((s,i)=>txt(s,490,1280+i*32,25,I,'#22242a','center',600))}
function jars(t,o={}){const fl=flowing(t);for(let j=0;j<3;j++){const v=pot(j,t),dry=t>=DRY(j,t);jar(JX[j]);water(JX[j],v,t,fl||(t>RE[0]&&t<RE[1]));
  const tr=[C.i0,C.i1,C.i2][j],spurt=t>=tr&&t<tr+.75?Math.min(P(t,tr,.12),1-P(t,tr+.5,.25)):0;
  if(!o.still){const s0=second(t)?RUN[3][0]:-1,run=fl&&!dry?1:t>=DRY(j,t)&&t<DRY(j,t)+.15&&!spurt?1-P(t,DRY(j,t),.15):0;stream(j,t,Math.max(run,spurt),run?P(t,s0,.18):P(t,tr,.18));drips(j,t,fl&&!dry?1:t>=C.grows-.1&&t<C.on?Math.min(P(t,C.grows-.1,.3),1-P(t,C.on-.3,.25)):0)}
  tap(j,t,1+.13*pulse(t,C.tap+j*.1,.5)+.13*pulse(t,tr,.5))}}
function endCard(t){const e=t-C.full,u=out(P(e,0,.25));if(u<=0)return;X.save();X.globalAlpha=u;X.translate(CX,790);X.scale(.95+.05*u,.95+.05*u);X.translate(-CX,-790);
 pc(CX,790,660,1040,CARD,31,10);at(CX,272,()=>{X.fillStyle='#E9DFA8cc';X.fillRect(-80,-16,160,34)},-.04);
 at(CX,392,()=>{pc(0,0,540,134,INK,3);X.drawImage(logo,-230,-46.7,460,93.4)},-.014);
 txt('SAME POT, SMALLER TAP:',CX,548,62);hl(CX,646,meas('12 MORE YEARS',86)+22,92,'#FFBC68',out(P(e,.3,.35)));txt('12 MORE YEARS',CX,648,86);
 sticker('WATCH THE FULL EPISODE',CX,762,46,back(P(e,.6,.35)),-.015);
 const q=back(P(e,.2,.35));if(q>0)at(CX,1122,()=>{X.scale(.66,.66);X.translate(-494,-1000);jars(0,{still:1});for(let j=0;j<3;j++)lab(JX[j],1010,232,128,0,1,[['RUNS OUT AT',-37,40,A,INK],[String(F.out[j]),24,66,A,COL[j]]],5+j)},0,q);
 txt('The narration is an AI-generated voice.',CX,1210,25,I,INK,'center',600);txt('General information only, not financial advice.',CX,1250,25,I,INK,'center',600);X.restore()}
function draw(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(BG,0,0);const gone=P(t,C.full-.16,.15);
 if(gone<1)alpha(1-gone,()=>{jars(t);
  for(let j=0;j<3;j++){const tr=[C.i0,C.i1,C.i2][j],x=JX[j];
   // what each jar holds, then what happened to it
   const f0=t<C.each?1-P(t,.9,.25):t<C.on?back(P(t,C.two-.1+j*.12,.3)):1-P(t,C.on,.2);
   lab(x,700,196,88,[-.02,.015,-.012][j],t<C.each?(f0>0?1:0):f0,[['£250,000',-12,45,A,INK],['pot at 65',28,24,I,INK,600]],7+j);
   if(second(t)){const k=back(P(t,DRY(j,t),.32));lab(x,700,200,120,[-.03,.02,-.025][j],k*(1+.06*pulse(t,j==0?C.same:j==2?C.sm:1e9,.6)),[['RUNS OUT AT',-37,31,A,j?'#fff':INK],[String(F.out[j]),20,64,A,j?'#fff':INK]],14+j,PIN[j])}
   const m=1+.09*pulse(t,tr,.6)+.07*pulse(t,C.inc+j*.08,.5);lab(x,1086,216,92,[-.012,.01,-.008][j],m,[[NM[j],-13,50,A,COL[j]],['income a year',27,24,I,INK,600]],20+j)}
  const g=t>=C.five-.1&&t<C.on+.1?Math.min(back(P(t,C.five-.1,.3)),1-P(t,C.on-.1,.2)):0;for(let j=0;j<3;j++)if(g>0)sticker('+5%',JX[j],536,34,g,[-.05,.04,-.03][j],'#A0E4BE');
  ruler(t);example()});
 strip();if(gone<1)alpha(1-gone,()=>{tag();const z={z:84};
 head(t,-1,C.each-.1,'£250,000 PENSION POT:','HOW LONG DOES IT LAST?',{...z,a1:-1,a2:-1,h2:.5});
 head(t,C.each-.05,C.tap-.25,'EVERY JAR STARTS FULL:','£250,000 AT 65',{...z,a2:C.two-.1,h2:C.two+.2});
 head(t,C.tap-.2,C.ex-.1,'THE TAP','IS THE YEARLY INCOME',{...z,a2:C.inc-.3,h2:C.inc});
 head(t,C.ex-.05,C.so-.1,"WHAT'S LEFT GROWS",'5% A YEAR',{...z,a2:C.five-.15,h2:C.five});
 head(t,C.so-.05,C.a0-.25,'TAPS ON: WHICH JAR','RUNS OUT FIRST?',{...z,a2:C.on-.1,h2:C.on+.3});
 head(t,C.a0-.2,C.mid-.1,'£20,000 A YEAR','RUNS OUT AT 79',{...z,a2:C.a0,h2:C.a0+.2});
 head(t,C.mid-.05,C.small-.1,'£15,000 A YEAR','RUNS OUT AT 85',{...z,a2:C.a1,h2:C.a1+.2});
 head(t,C.small-.05,C.same-.1,'£12,500 A YEAR','RUNS OUT AT 91',{...z,a2:C.a2,h2:C.a2+.2});
 head(t,C.same-.05,C.full+.5,'SAME POT, SMALLER TAP:','12 MORE YEARS',{...z,a2:C.tw-.1,h2:C.tw+.15})});
 if(t>=C.full)endCard(t);captions(t)}
const EV=[['pour',0,C.last+.4],['pop',.5,.5],['thud',RUN[0][1],.5],['thud',RUN[1][1],.5],['thud',RUN[2][1],.6],['whoosh',RE[0],.9],['pop',C.two,.6],['pop',C.two+.14,.5],['pop',C.two+.28,.5],['pop',C.tap,.5],['pop',C.i0,.7],['pop',C.i1,.7],['pop',C.i2,.7],['chime',C.five,.4],['pour',RUN[3][0],RUN[5][1]-RUN[3][0]],['thud',RUN[3][1],.9],['thud',RUN[4][1],.9],['thud',RUN[5][1],.9],['sting',C.tw,.5],['whoosh',C.full,.9],['pop',C.full+.6,.7],['chime',C.full+1.1,.5]];
for(const[s,e,p,q]of RUN.slice(3))for(let k=Math.ceil(p/2)*2;k<=q;k+=2)EV.push(['tick',mix(s,e,(k-p)/(q-p)),.8]);
async function boot(){await Promise.all([paper,grain,logo,JAR,TAP].map(i=>i.decode()).concat(['400 20px Anton','500 20px Oswald','600 20px Oswald','700 20px Caveat','600 20px Inter'].map(f=>document.fonts.load(f))));X.imageSmoothingQuality='high';bake();
 const box=CAPS.map(c=>c[2].reduce((a,q)=>a+meas(q[0],50,O,500)+13,-13)+38),lb=LAST.map(l=>meas(l[0],33,O,500)+38);
 return{DUR,C,EV:EV.sort((a,b)=>a[1]-b[1]),caps:CAPS.map(c=>[c[0],c[1],c[2].map(q=>q[0]).join(' ')]).concat(LAST.map(l=>[l[1],l[2],l[0]])),capX:[540-Math.max(...box,...lb)/2,540+Math.max(...box,...lb)/2]}}
function frame(t){draw(t);return cv.toDataURL('image/jpeg',.93).slice(23)}
