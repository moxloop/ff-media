// Episode 7, first 3 minutes. frame(t) draws any moment. Uses lib.js (kit) and keys.js (heap, tools, tags).
// Every number on a label comes from the same value that sets the coin count, so they cannot disagree.
let LOG={};const EV=[];const ev=(t,k,g=1)=>EV.push([+t.toFixed(3),k,g]);
const c1=(w,n)=>cue(1,w,n),c2=(w,n)=>cue(2,w,n),c3=(w,n)=>cue(3,w,n),c4=(w,n)=>cue(4,w,n),c5=(w,n)=>cue(5,w,n);
const comma=n=>'£'+n.toLocaleString('en-GB');
const BAL=[3000,...MIN.map(r=>r[3])],PAY=[0,...MIN.map(r=>r[0])];let q0=0;const CINT=[0,...MIN.map(r=>q0+=r[1])];q0=0;const CPAY=[0,...MIN.map(r=>q0+=r[0])];
const lerpA=(a,m)=>{const i=Math.min(Math.floor(m),a.length-2);return a[i]+(a[i+1]-a[i])*(m-i)};
const span=m=>{const y=Math.floor(m/12),r=m%12;return (y?`${y} YEAR${y>1?'S':''}`:'')+(y&&r?' ':'')+(r||!y?`${r} MONTH${r==1?'':'S'}`:'')};
// ---- cached heap
const HC=new Map();function heapC(x,yb,n,R,H,d){const key=[n,R,H,d].join();let c=HC.get(key);if(!c){if(HC.size>6)HC.delete(HC.keys().next().value);c=document.createElement('canvas');c.width=2*R+160;c.height=H+R*.2+190;const o=X;X=c.getContext('2d');X.imageSmoothingQuality='high';heap(R+80,H+100,n,R,H,d,'tmp');X=o;HC.set(key,c);c.n=COUNT.tmp}X.drawImage(c,x-R-80,yb-H-100);return c.n}
const SURF=[];
function glints(t,x,yb,n,R,H,seed=1){if(n<20)return;const f=Math.cbrt(n/3000);for(let i=0;i<3;i++){const T=1.5,u=(t+i*.5)/T,k=Math.floor(u),q=u-k,r=rnd(seed*31+k*7+i*131+5);r();const h=r()*.8,s=(r()-.5)*1.5*(1-h),a=Math.sin(q*Math.PI);at(x+s*R*f,yb-h*H*f*.92-8,()=>{X.globalAlpha=a*.95;X.fillStyle='#fffbe6';X.beginPath();for(let j=0;j<8;j++){const g=j/8*6.2832,L=j%2?4:22*a;X.lineTo(Math.cos(g)*L,Math.sin(g)*L)}X.fill()},q*.6)}}
// ---- tool with a steady load: the first n of 86 fixed places
const LD=[];{const r=rnd(77);r();for(let i=0;i<86;i++){const g=Math.cbrt((i+.5)/86),h=(1-Math.sqrt(r()))*.95,a=r()*6.2832;LD.push([(1-h)*Math.cos(a)*g,(1-h)*Math.sin(a)*g,h*g,Math.floor(r()*8),i])}LD.sort((a,b)=>a[1]+a[2]*.4-b[1]-b[2]*.4)}
function toolS(k,x,y,s,n,d,o={}){const [cx,cy]=TL[k],[w,h]=SD[k],R=(o.R||128)*(o.ls||1),H=(o.H||150)*(o.ls||1);let c=0;at(x,y,()=>{X.save();sh(18,11);X.drawImage(S[k],-cx*s,-cy*s,w*s,h*s);X.restore();if(n<=8){for(const [i,u,v] of FEW)if(i<n){cset(CN,u*d,v*d-6,d,i%2?6:3);c++}}else for(const q of LD)if(q[4]<n){cset(q[0]>.35?VAR.dk1:CN,q[0]*R,q[1]*R*.42-q[2]*H,d,q[3]);c++}},o.r||0,o.k??1);return c}
const FEW=[[5,-.5,-.75],[6,.55,-.7],[7,0,-1],[0,-.85,-.25],[1,.1,-.3],[2,1,-.2],[3,-.4,.3],[4,.65,.32]];
// a loose mound of n coins
function mound(x,yb,n,R,H,d,k=1){let c=0;at(x,yb,()=>{X.save();X.globalAlpha=.3;X.fillStyle='#2a1f14';X.beginPath();X.ellipse(8,6,R*Math.cbrt(n/86)*1.1,R*.22,0,0,7);X.fill();X.restore();for(const q of LD)if(q[4]<n){cset(q[0]>.3?VAR.dk1:CN,q[0]*R,q[1]*R*.3-q[2]*H,d,q[3]);c++}},0,k);return c}
const pop=(t,a,f,d=.38)=>{const k=back(P(t,a,d));if(k>0)f(k)};
const ptag=(t,a,x,y,w,h,l,o={})=>pop(t,a,k=>at(x,y,()=>tag(0,0,w,h,l,o),0,k*(o.p?1+.06*pulse(t,o.p,.6):1)));
function note(){const L=['Example: £3,000 at 25.09% a year, no new spending.','Minimum = interest + 1% of what’s left, at least £5.'];pc(410,1024,724,84,CARD,9,5,3);L.forEach((s,i)=>txt(s,72,1008+i*34,26,I,'#22252b','left',600))}
function base(ty,b,t){X.drawImage(paper,0,0);if(b)blob(...b,t);if(ty)ground(ty)}
function cam(t,a,b,f,z=.022){const s=1+z*P(t,a,b-a);X.save();X.translate(960,560);X.scale(s,s);X.translate(-960,-560);f();X.restore()}
function lt(s,x,y,z,hc,k=1,col=INK){if(hc)hl(x+meas(s,z)/2,y-z*.02,meas(s,z)+z*.34,z*1.02,k,hc);txt(s,x,y,z,A,col,'left')}

// ================= A  the heap, the shovel and the years =================
const Q1={card:c1('credit'),thr:c1('three'),coin:c1('coin'),first:c1('first'),six:c1('eighty-six'),good:c1('good'),now:c1('now'),five:c1('five'),ten:c1('ten'),tw:c1('twenty'),it:c1('it'),five2:c1('five',2),clear:c1('clear'),slow:c1('slow'),many:c1('many'),why:c1('why'),ans:c1('answer'),sh:c1('shovel')};
const PAY1=Q1.now+.1;
const mA=t=>t<PAY1+.45?0:Math.min(341,Math.floor(lin(t,[[PAY1+.45,1],[PAY1+.95,1],[Q1.five,60],[Q1.five+1.05,60],[Q1.ten,120],[Q1.ten+.9,120],[Q1.tw,240],[Q1.tw+1.05,240],[Q1.five2+.45,341.01]])));
function sA(t){base(812,[1400,480,450,SKY],t);const m=mA(t),n=Math.round(BAL[m]);
 cam(t,0,33.8,()=>{const hx=1330,hy=862;
 if(m>0)alpha(P(t,PAY1+.5,.4),()=>ghost(hx,hy,520,470));
 const c=n?heapC(hx,hy,n,520,470,38):0;glints(t,hx,hy,n,520,470);
 // the shovel for "the answer is in the shovel"
 const s2=out(P(t,Q1.why-.1,.7));if(s2>0){const z=.86+.14*io(P(t,Q1.ans-.2,1.1));toolS('shovel',mix(2300,1060,s2),640,z,0,38,{r:-.02+.03*Math.sin((t-Q1.why)*1.6)*s2,k:1+.05*pulse(t,Q1.sh-.05,.6)})}
 {const k=out(P(t,Q1.card-.1,.5)),g=io(P(t,Q1.why-.3,.6));if(k>0&&g<1)at(1010+0,868+(1-k)*500+g*600,()=>card(0,0,290,-.1))}
 if(!(s2>0))pop(t,-1,()=>tag(1640,905,370,126,[[comma(n)+' OWED',58],['1 coin = £1',30,I,'#2c2e34']],{r:.03,s:5}));
 LOG={sc:'A',m,heap:c,owed:s2>0?null:n};
 // first payment
 const i=out(P(t,Q1.first-.15,.9)),o=io(P(t,PAY1,.75));let ld=null;
 if(i>0&&o<1){ld=toolS('shovel',mix(mix(1150,345,i),-900,o),mix(mix(760,690,i),560,o),.84,86,38,{r:-.18*(1-i)+.05*wob(t,Q1.good,7,5)});}
 const tx=mix(330,-700,o);if(o<1)ptag(t,Q1.six-.1,tx,908,480,112,[['FIRST MINIMUM £86.49',47]],{r:-.025,s:33});
 LOG.tool=ld;});
 if(t<PAY1+.2)alpha(1-P(t,PAY1-.05,.2),()=>{lt('A £3,000 CARD DEBT',110,212,136,HLO,1);});
 else{const k=out(P(t,PAY1+.2,.3));alpha(k,()=>{lt('EVERY MINIMUM PAID.',110,176,84);if(m>0){lt(span(m),110,308,138,HLO,1);LOG.clock=m}});
  pop(t,Q1.slow-.15,k=>at(620,432,()=>hand('the slow end: many cards ask for more',0,0,56,1,-.015),0,k))}
}
ev(Q1.card,'whoosh',.6);ev(Q1.coin,'clink',.8);ev(Q1.first-.1,'whoosh',.8);for(let i=0;i<7;i++)ev(Q1.first+.35+i*.09,'clink',.6);ev(Q1.six-.05,'pop');ev(Q1.good,'clink',.9);ev(Q1.good+.12,'clink',.7);ev(PAY1,'whoosh',.8);
{const add=(a,b)=>{for(let t=a;t<b-.03;t+=.105)ev(t,'clink',.42)};add(PAY1+.95,Q1.five);add(Q1.five+1.05,Q1.ten);add(Q1.ten+.9,Q1.tw);add(Q1.tw+1.05,Q1.five2+.45)}
for(const q of[Q1.five,Q1.ten,Q1.tw])ev(q,'pop',.6);ev(Q1.five2+.45,'chime',.8);ev(Q1.slow-.1,'pop',.7);ev(Q1.why-.1,'whoosh',.8);ev(Q1.why+.55,'thud',.5);
// ================= sting =================
function sting(t){const q=t-W.sting[0],e=k=>io(clamp(k));X.fillStyle=INK;X.fillRect(0,0,1920,1080);const s=1+.05*q/2.6;at(960,540,()=>{X.save();X.beginPath();X.rect(-160,-290,320*e(q/.6),330);X.clip();X.drawImage(mark,-151,-280,302,260);X.restore();const b=e((q-.5)/.6);alpha(b,()=>X.drawImage(logo,1340,0,2598,800,-292,58+30*(1-b)-34,584,180));alpha(e((q-1.1)/.6),()=>txt('Where your money is heading, drawn out.',0,262,40,I,'#B0B4BC','center',500))},0,s)}
ev(W.sting[0]+.05,'sting');
// ================= B  how the card works =================
const Q2={ex:c2('example'),rate:c2('rate'),tw:c2('twenty-five'),avg:c2('average'),no:c2('nothing'),spent:c2('spent'),and:c2('and'),two:c2('two'),mint:c2("month's"),one:c2('one'),never:c2('never'),five:c2('five'),newer:c2('newer'),low:c2('lowest')};
const TB=Q2.and-.35;
function sB1(t){base(840,[560,480,430,'rgba(198,58,43,.16)'],t);cam(t,W.s2[0],TB+.6,()=>{const k=out(P(t,W.s2[0]-.05,.6));at(560,530+(1-k)*-900,()=>card(0,0,680,-.05+.02*Math.sin(t*1.3)));
 ptag(t,Q2.tw-.12,1360,250,800,190,[['25.09% A YEAR',122,A,RED]],{r:.015,s:8});
 pop(t,Q2.avg-.1,k=>at(1360,392,()=>{hand('the average quoted for a credit card',0,0,54,1,-.01);txt('Bank of England, 30 November 2026',0,54,28,I,'#2c2e34','center',600)},0,k));
 const b=out(P(t,Q2.no-.15,.5));if(b>0){at(1190,900+(1-b)*700,()=>{sprite('bag',0,0,390)});const x=P(t,Q2.spent-.05,.3);if(x>0){X.save();X.lineCap='round';X.strokeStyle='#fbf8f0';for(const [w,c] of [[34,'#FBF8F0'],[20,RED]]){X.lineWidth=w;X.strokeStyle=c;X.beginPath();const u=Math.min(1,x*2),v=clamp(x*2-1);X.moveTo(1050,560);X.lineTo(1050+280*u,560+300*u);X.stroke();if(v>0){X.beginPath();X.moveTo(1330,560);X.lineTo(1330-280*v,560+300*v);X.stroke()}}X.restore()}}
 ptag(t,Q2.spent-.05,1600,700,440,120,[['NO NEW SPENDING',58]],{r:.03,s:17})});LOG={sc:'B1'}}
function sB2(t){base(800,[960,520,440,WARM],t);cam(t,TB,W.s3[0]+.4,()=>{
 title(t,TB+.4,['WHAT IT ASKS FOR EACH MONTH'],1010,150,92);
 let a=0,b=0,c=0;[[400,'1',Q2.two],[1060,'2',Q2.two+.35]].forEach(([x,s,q])=>pop(t,q-.1,k=>at(x,650,()=>{const g=1-P(t,s=='1'?Q2.mint-.2:Q2.one-.2,.25);if(g>0)alpha(g,()=>{X.setLineDash([16,13]);X.lineWidth=5;X.strokeStyle='#8a775c';X.beginPath();X.ellipse(0,0,175,105,0,0,7);X.stroke();X.setLineDash([]);txt(s,0,4,120,A,'#6b5636')})},0,k)));pop(t,Q2.mint-.15,k=>{a=mound(400,705,56,235,235,74,k)});ptag(t,Q2.mint-.05,400,840,560,118,[['THAT MONTH’S INTEREST',56,A,RED]],{r:-.015,s:12});
 pop(t,Q2.one-.35,k=>at(745,620,()=>txt('+',0,0,190,A),0,k));
 pop(t,Q2.one-.15,k=>{b=mound(1060,705,30,235,235,74,k)});ptag(t,Q2.one-.05,1060,840,540,118,[['1% OF WHAT’S LEFT',56,A,DGRN]],{r:.012,s:15});
 pop(t,Q2.never-.1,k=>{at(1610,560,()=>hand('but never',0,0,64,1,-.03),0,k)});
 for(let i=0;i<5;i++)pop(t,Q2.five-.15+i*.08,k=>{at(1470+i*70,672,()=>{X.save();sh(6,5,'#0005');X.drawImage(FACE.red,-41,-41,82,82);X.restore()},0,k);c++});
 ptag(t,Q2.five,1610,840,440,118,[['LESS THAN £5',58]],{r:-.012,s:18});
 LOG={sc:'B2',a,b,c}});
 pop(t,Q2.newer-.1,k=>at(960,268,()=>{pc(0,0,1260,72,CARD,31,6,4);txt('About the lowest the rules allow on cards taken out since April 2011',0,2,33,I,'#22252b','center',600)},.004,k))}
ev(W.s2[0],'whoosh',.7);ev(Q2.tw-.1,'thud',.6);ev(Q2.avg-.05,'marker');ev(Q2.no-.15,'whoosh',.6);ev(Q2.spent-.05,'marker',1.2);ev(Q2.spent+.05,'pop',.7);ev(TB,'whoosh');ev(Q2.two-.05,'pop',.6);ev(Q2.two+.3,'pop',.6);
for(const [q,n] of[[Q2.mint,6],[Q2.one,4]]){ev(q-.1,'pop',.8);for(let i=0;i<n;i++)ev(q+i*.05,'clink',.6)}for(let i=0;i<5;i++)ev(Q2.five-.1+i*.08,'clink',.9);ev(Q2.newer-.1,'paper',2);
// ================= C  the first 86.49, counted (key picture 2) =================
const Q3={take:c3('take'),first:c3('first'),six:c3('eighty-six'),count:c3('count'),f6:c3('fifty-six'),int:c3('interest'),that:c3('price'),doesnt:c3("doesn't"),leaves:c3('leaves'),th:c3('thirty'),only:c3('only'),one:c3('one',2),three:c3('three'),two:c3('two'),sev:c3('seventy')};
const FL=.42,A0=Q3.f6-.1,A1=Q3.int+.75,B0=Q3.th-.05,B1=Q3.th+1.75,TD=Q3.one-.45;
const land=(i,n,a,b)=>a+(b-a)*(i+.5)/n;// landing time of coin i
const slotA=i=>[640-9*83.6/2+(i%10)*83.6,560-5*75.6/2+Math.floor(i/10)*75.6],slotB=i=>[1510-5*84.3/2+(i%6)*84.3,560-4*75.6/2+Math.floor(i/6)*75.6];
function sC(t){base(945,null,t);blob(560,550,430,'rgba(198,58,43,.20)',t);blob(1480,550,360,'rgba(80,200,140,.36)',t,2);ground(945);
 cam(t,W.s3[0],TD+.6,()=>{
 const kt=out(P(t,Q3.count-.1,.55)),mv=io(P(t,Q3.count-.1,.8));
 if(kt>0){pc(640,560+(1-kt)*900,890,500,'#7d2319',56,11,4);pc(1510,560+(1-kt)*900,560,440,'#17583a',30,11,4)}
 let na=0,nb=0,up=0;const fly=[];
 const go=(i,n,a,b,slot,g)=>{const L=land(i,n,a,b),s=slot(i);if(t>=L){at(s[0],s[1],()=>{X.save();sh(5,4,'#0006');X.drawImage(FACE.red,-42,-42,84,84);X.restore()},0,1+.18*pulse(t,L,.18));up++;return 1}if(t>L-FL){fly.push([s,(t-L+FL)/FL]);up++}return 0};
 for(let i=0;i<56;i++)na+=go(i,56,A0,A1-.2,slotA);for(let i=0;i<30;i++)nb+=go(i,30,B0,B1,slotB);
 const pn=t>=A1;if(pn)pop(t,A1,k=>{at(886,752,()=>{X.save();sh(5,4,'#0006');X.drawImage(FACE.p49,-34,-34,68,68);X.restore()},0,k);sticker('+49p',970,752,30,k,.03,CARD,INK,O,600)});
 const bx=mix(900,1660,mv),by=mix(560,150,mv),bs=mix(.98,.29,mv),i0=out(P(t,W.s3[0]+.1,.7));
 const ld=toolS('shovel',mix(-900,bx,i0),by,bs,86-up,mix(46,14,mv),{R:mix(150,44,mv),H:mix(175,52,mv),r:-.22*io(P(t,A0-.6,.5))*(1-io(P(t,B1+.1,.5)))});
 for(const [s,q] of fly){const x=mix(1610,s[0],q),y=mix(196,s[1],q*q);at(x,y,()=>X.drawImage(FACE.red,-42,-42,84,84),q*5,mix(.35,1,q))}
 if(t<Q3.count-.15)alpha(1-P(t,Q3.count-.38,.2),()=>ptag(t,Q3.six-.1,900,850,640,130,[['FIRST PAYMENT £86.49',66]],{r:-.012,s:33}));
 const la=pn?'£56.49':'£'+na,lb=nb==30?'£30.00':'£'+nb;
 if(kt>=1||t>Q3.count+.5){ptag(t,Q3.f6-.25,640,258,620,100,[['INTEREST '+la,66,A,RED]],{r:-.015});ptag(t,Q3.leaves-.1,1510,288,560,100,[['OFF THE DEBT '+lb,58,A,DGRN]],{r:.015,s:8})}
 LOG={sc:'C',na,nb,load:ld,air:fly.length,la,lb};
 pop(t,Q3.that-.1,k=>at(640,872,()=>hand('56 of the 86 coins only cover this month’s interest',0,0,50,1,-.012),0,k));
 pop(t,Q3.only-.05,k=>at(1510,842,()=>hand('30 make the heap smaller',0,0,56,1,.012),0,k))});
 title(t,Q3.count,['THE FIRST £86.49, COUNTED'],1035,108,92)}
ev(W.s3[0]+.1,'whoosh',.7);ev(Q3.six-.1,'pop');ev(Q3.count-.1,'paper',2);ev(Q3.count,'whoosh',.6);for(let i=0;i<56;i++)ev(land(i,56,A0,A1-.2),'clink',.62);ev(A1,'pop',.7);for(let i=0;i<30;i++)ev(land(i,30,B0,B1),'clink',.75);ev(B1+.05,'chime',.7);ev(Q3.that-.1,'marker',.7);ev(Q3.only,'marker',.7);
// ================= D  one payment, then a year =================
const Q4={keep:c4('keep'),year:c4('year'),tw:c4('twelve'),nine:c4('nine'),six:c4('six'),int:c4('interest'),heap:c4('heap'),three:c4('three'),sm:c4('smaller')};
const mD=t=>t<Q4.keep?P(t,Q3.two-.1,1.35):lin(t,[[Q4.keep+.15,1],[Q4.tw+.35,12]]);
function sD(t){base(790,[1340,460,430,SKY],t);const m=mD(t),run=t>Q4.keep;
 const bal=Math.round(lerpA(BAL,m)),pd=lerpA(CPAY,m);const it=Math.round(lerpA(CINT,m)),paid=it+3000-bal;
 cam(t,TD,W.s4[1]+.3,()=>{const hx=1330,hy=805;ghost(hx,hy,480,430);const c=heapC(hx,hy,bal,480,430,37);glints(t,hx,hy,bal,480,430);
 const c2_=it?heapC(420,hy,it,480,430,37):0;if(it)glints(t,420,hy,it,480,430,4);
 // coins on the move: from the heap side to the interest pile
 const mov=t>Q3.two-.1&&t<Q3.two+1.25||run&&t>Q4.keep+.15&&t<Q4.tw+.35;
 if(mov)for(let i=0;i<5;i++){const q=(t*1.7+i/5)%1,xx=mix(-60,400,q),yy=mix(420,hy-170,q)-170*Math.sin(q*Math.PI);coin(xx,yy,37,Math.floor(t*14+i)%8)}
 tag(hx,911,440,112,[[comma(bal)+' OWED',66]],{r:.012,s:5});
 if(m>0)ptag(t,Q3.two-.1,420,911,440,112,[['INTEREST '+comma(it),62,A,RED]],{r:-.012,s:12,p:Q4.int-.1});
 LOG={sc:'D',cal:Math.max(1,Math.ceil(m-1e-6)),m,heap:c,owed:bal,pile:c2_,intl:it,paid};
 if(t>Q4.six)arrow(800,312,520,560,P(t,Q4.six+.1,.6),RED,30);
 if(t>Q4.sm-1.9)pop(t,Q4.three-.1,k=>at(1660,415,()=>tag(0,0,400,112,[['£341 SMALLER',62,A,DGRN]],{r:.03,s:22}),0,k));
 if(t>Q4.three)arrow(1580,478,1440,560,P(t,Q4.three+.25,.4),INK,20)});
 // calendar and money paid in
 pop(t,TD+.35,k=>at(470,235,()=>dayCard(0,0,'PAYMENT',''+Math.max(1,Math.ceil(m-1e-6)),.92),0,k));
 if(m>0)ptag(t,Q3.two-.1,900,215,500,170,[['PAID IN',38,O,'#6b5636'],[comma(paid),100]],{r:.015,s:14,p:Q4.nine})}
ev(TD,'whoosh');ev(Q3.two-.1,'pop',.7);for(let t=Q3.two;t<Q3.two+1.2;t+=.12)ev(t,'clink',.5);for(let i=0;i<12;i++)ev(Q4.keep+.2+i*(Q4.tw+.1-Q4.keep)/11,'tick',.8);for(let t=Q4.keep+.2;t<Q4.tw+.33;t+=.1)ev(t,'clink',.4);ev(Q4.tw+.38,'pop',.7);ev(Q4.nine,'pop',.5);ev(Q4.int-.1,'thud',.6);ev(Q4.three-.1,'pop');ev(Q4.three+.25,'marker');
// ================= E  the shovel becomes a teaspoon =================
const Q5={watch:c5('watch'),min:c5('minimum'),wo:c5('worked'),left:c5('left'),as:c5('as'),shr:c5('shrinks'),shr2:c5('shrinks',2),five:c5('five'),f7:c5('forty-seven'),sc:c5('scoop'),sm:c5('smaller'),slow:c5('slower'),takes:c5('takes'),five2:c5('five',2),mo:c5('months'),half:c5('half'),ten:c5('ten'),t6:c5('twenty-six'),sp:c5('serving'),tf:c5('twenty-five'),five3:c5('five',3),tea:c5('teaspoon'),nob:c5('nobody'),miss:c5('missed'),card:c5('card',2),every:c5('every'),just:c5('just',2),less:c5('less')};
const TF=Q5.nob-.4;
const MK=[[Q5.as,12],[Q5.five+.35,60],[Q5.takes-.1,60],[Q5.mo+.1,69],[Q5.ten-1.4,69],[Q5.ten+.4,120],[Q5.tf-1.5,120],[Q5.five3-.25,300]];
const mE=t=>Math.floor(lin(t,MK)+1e-6);
const SW=[[0,'shovel',.84,1],[Q5.sc-.12,'scoop',.72,1],[Q5.sp-.05,'spoon',.74,1],[Q5.tea-.08,'tea',.56,1]];
function sE(t){base(790,[1370,460,430,SKY],t);const m=mE(t),bal=Math.round(BAL[m]),pay=PAY[m];
 cam(t,W.s5[0],TF+.6,()=>{const hx=1360,hy=800;ghost(hx,hy,470,425);const c=heapC(hx,hy,bal,470,425,37);glints(t,hx,hy,bal,470,425);
 let i=SW.length-1;while(t<SW[i][0])i--;const [a,k,s]=SW[i],nx=SW[i+1],go=nx?io(P(t,nx[0]-.22,.22)):0,inn=i?back(P(t,a,.4)):out(P(t,W.s5[0],.7));
 const dig=i==1?io(P(t,Q5.sm,.6))*(1-io(P(t,Q5.slow+.1,.7))):0;// the scoop reaches for the heap and comes back
 const X0={shovel:350,scoop:420,spoon:390,tea:430}[k];
 const n=toolS(k,X0+dig*190+(i?0:(1-inn)*-900),600+dig*30+5*Math.sin(t*1.7),s,Math.round(pay),37,{r:.02*Math.sin(t*1.2)+wob(t,Q5.watch,7,5)*.05,k:(i?Math.max(.01,inn):1)*(1-go*.98)});
 const after=span(m);tag(430,872,540,178,[['AFTER '+after,42,O,'#6b5636'],['PAYS £'+pay.toFixed(2),96]],{r:-.012,s:12});
 tag(hx,911,440,112,[[comma(bal)+' OWED',66]],{r:.012,s:5});
 if(t>Q5.wo-.1&&t<Q5.five+.3){arrow(1010,640,735,790,P(t,Q5.wo,.6),ORG,30)}
 const hk=t>Q5.half-.15&&t<Q5.ten-1.42;if(hk)pop(t,Q5.half-.15,k=>at(1690,440,()=>tag(0,0,360,112,[['HALF CLEARED',58,A,DGRN]],{r:.03,s:22}),0,k));
 LOG={sc:'E',m,heap:c,owed:bal,load:n,pay:pay.toFixed(2),tool:k,half:hk}});
 title(t,Q5.min,[['WORKED OUT FROM WHAT’S LEFT',HLO]],1060,140,88)}
ev(W.s5[0],'whoosh',.8);ev(Q5.watch,'clink',.8);ev(Q5.min,'pop',.6);ev(Q5.wo,'marker');
for(let j=0;j<MK.length;j+=2)for(let t=MK[j][0];t<MK[j+1][0]-.04;t+=.11)ev(t,'clink',.38);
for(const j of[1,2,3]){ev(SW[j][0]-.2,'whoosh',.45);ev(SW[j][0]+.08,'pop')}ev(Q5.sm+.5,'clink',.8);ev(Q5.sm+.6,'clink',.7);ev(Q5.half-.1,'chime',.6);ev(Q5.f7,'pop',.4);ev(Q5.t6,'pop',.4);ev(Q5.five3,'pop',.4);
// ================= F  all four side by side (key picture 3) =================
function sF(t){base(790,[980,540,450,WARM],t);let cs=[];const st=[['shovel',275,.68,1,'MONTH 1',86],['scoop',765,.56,60,'YEAR 5',48],['spoon',1215,.62,120,'YEAR 10',26],['tea',1640,.46,300,'YEAR 25',5]],ox={shovel:-85,scoop:-20,spoon:-75,tea:-55};
 cam(t,TF,W.s5[1],()=>{
 st.forEach(([k,x,s,m,l,n],i)=>{const a=TF+.3+i*.42,b=back(P(t,a,.4));if(b<=0)return;const z=pulse(t,Q5.just+.05+i*.24,.5);cs.push([toolS(k,x+ox[k],612+(1-b)*60,s,n,36,{k:b,R:122,H:142,r:.012*Math.sin(t*1.3+i)}),n]);
  at(x,852,()=>tag(0,0,330,196,[[l,40,O,'#6b5636'],['£'+PAY[m].toFixed(2),84],[comma(Math.round(BAL[m]))+' still owed',30,I,'#2c2e34']],{r:(m%7-2)*.006,s:m+3}),0,b*(1+.07*z))});
 [518,988,1426].forEach((x,i)=>arrow(x-26,850,x+30,850,P(t,TF+.85+i*.42,.25),ORG,0));
 pop(t,Q5.card,k=>at(1040,352,()=>hand('each one holds that month’s payment: 1 coin = £1',0,0,52,1,-.01),0,k))},.016);
 title(t,TF+.4,['AS THE DEBT SHRINKS,'],1040,118,102);title(t,TF+.9,[['SO DOES THE PAYMENT',HLO]],1040,236,102);LOG={sc:'F',cs}}
ev(TF,'whoosh');for(let i=0;i<4;i++){ev(TF+.35+i*.42,'pop',.8);ev(TF+.45+i*.42,'clink',.7)}ev(Q5.card,'marker',.8);for(let i=0;i<4;i++)ev(Q5.just+.1+i*.24,'pop',.5);ev(Q5.less+.1,'chime',.6);
// ================= running order =================
const DUR=W.s5[1];const RUN=[[0,sA],[W.sting[0],sting,0],[W.s2[0],sB1,0],[TB,sB2,1],[W.s3[0]-.15,sC,1],[TD,sD,1],[W.s5[0]-.15,sE,1],[TF,sF,1]];
function draw(t){let i=RUN.length-1;while(t<RUN[i][0])i--;const [a,f,sl]=RUN[i];const k=sl?io(P(t,a,.5)):1;
 if(k<1){RUN[i-1][1](t);const ol=LOG;X.save();X.translate(1920*(1-k),0);X.save();X.shadowColor='#0007';X.shadowBlur=40;X.fillStyle='#000';X.fillRect(0,0,1920,1080);X.restore();X.beginPath();X.rect(0,0,1920,1080);X.clip();f(t);X.restore();LOG.prev=ol}else f(t);
 if(f!==sting){brand();note()}}
function frame(t,q=.93){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;draw(t);
 if(t>DUR-.5){X.fillStyle=`rgba(15,18,24,${P(t,DUR-.5,.5)*.0})`;X.fillRect(0,0,1920,1080)}return cv.toDataURL('image/jpeg',q).split(',')[1]}
async function boot2(){await boot();return {DUR,EV,t:{Q1,Q2,Q3,Q4,Q5,TB,TD,TF,PAY1,A1,B1}}}
function check(t){X.setTransform(1,0,0,1,0,0);draw(t);return {t,...LOG}}
