// Episode 9 Short C. Forty coin stacks on a table: each is what one year adds to the pot, drawn to scale (one coin = £200).
// Starting a year later moves every stack along by one place. The table ends at 65, so the last and biggest stack falls off.
// Everything is a function of time: frame(t) draws any moment.
const D='#B3261E',N=40,TX=130,SW=18,TY=1060,EDGE=TX+N*SW,FY=1224,PX=440/F.add[N-1],CO=200*PX,H=F.add.map(a=>a*PX);
if(F.early-F.late!==F.less||Math.round(F.add[N-1])!==F.less||Math.round(F.add.slice(0,N-1).reduce((a,b)=>a+b))!==F.late||Math.round(F.add[0])!==F.first)throw 'figures';
const S={edge:im('s_edge.png'),coin:im('s_coin.png'),hand:im('s_hand.png'),table:im('s_table.png')};
const C={start:cue('start'),less:cue('less'),here:cue("here's"),two:cue('two'),goes:cue('goes'),each:cue('each'),adds:cue('adds'),big:cue('bigger'),earns:cue('earns'),now:cue('now'),s26:cue('twenty-six'),every:cue('every'),but:cue('but'),s65:cue('sixty-five',2),stk:cue('stack',3),falls:cue('falls'),isnt:cue("isn't"),small:cue('small'),its:cue("it's"),biggest:cue('biggest'),so:cue('so'),first:cue('first'),loses:cue('loses'),last:cue('last'),full:cue('full')-.12};
function off(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const Q=X,g=GP;X=c.getContext('2d');GP=null;X.imageSmoothingQuality='high';f();X=Q;GP=g;return c}
const Z=4,TW=[],rn=(()=>{let a=91;return()=>{a=(a*16807)%2147483647;return a/2147483647}})();rn();rn();
let BG,E1,E2,F1;
const tint=()=>{X.globalCompositeOperation='source-atop';X.fillStyle='rgba(205,50,20,.42)';X.fillRect(0,0,X.canvas.width,X.canvas.height);X.globalCompositeOperation='source-over'};
function bake(){
 BG=off(1080,1920,()=>{X.drawImage(paper,0,0);X.beginPath();for(let i=0;i<=60;i++){const g=i/60*6.2832,r=1+.017*Math.sin(g*5)+.012*Math.sin(g*11);X.lineTo(560+Math.cos(g)*r*430,800+Math.sin(g)*r*300)}X.fillStyle='rgba(168,205,232,.55)';X.fill()});
 E1=off(SW*Z,Math.ceil(CO*Z),()=>X.drawImage(S.edge,0,0,X.canvas.width,X.canvas.height));E2=off(SW*Z,Math.ceil(CO*Z),()=>{X.drawImage(E1,0,0);tint()});
 F1=off(88,94,()=>{X.drawImage(S.coin,0,0,88,94);tint()});
 H.forEach((h,i)=>TW.push(off((SW+2)*Z,Math.ceil(h*Z),()=>{const n=h/CO;for(let k=0;k<n;k++)X.drawImage(E1,(1+(k?(rn()-.5)*.9:0))*Z,(h-(k+1)*CO)*Z,(SW-.6)*Z,CO*Z);if(i===N-1)tint()})))}
// ---- the falling stack: it tips over the edge, breaks up and lands in a heap (86 coins)
const NC=Math.round(H[N-1]/CO),TIP=.5,ANG=.3,G=2700,CN=[];
{const cols=10,hgt=Array(cols).fill(0);for(let i=0;i<NC;i++){let c=0,b=1e9;for(let k=0;k<cols;k++){const v=hgt[k]+Math.abs(k-4.5)*1.25+rn()*1.6;if(v<b){b=v;c=k}}const y=FY-hgt[c]*CO*1.02;hgt[c]++;CN.push({tx:884+c*18.4+(rn()-.5)*7,ty:y,r:(rn()-.5)*.2,sp:8+rn()*9,d:rn()*.12,ph:rn()*6})}}
function heap(tau){const k=clamp(tau/TIP),th=ANG*k*k;if(tau<=0)return false;
 if(tau<TIP){at(EDGE+3,TY,()=>X.drawImage(TW[N-1],-2,-H[N-1],SW+2,H[N-1]),th);return true}
 CN.forEach((c,i)=>{const h=(i+.5)*CO,x0=EDGE+3+Math.sin(ANG)*h+9,y0=TY-Math.cos(ANG)*h+3,s=tau-TIP-c.d*(1-i/NC),T=Math.sqrt(2*(c.ty-y0)/G);
  if(s<=0){at(x0,y0,()=>X.drawImage(E2,-9,-CO/2,18,CO),ANG);return}
  if(s<T){const u=s/T,x=x0+(c.tx-x0)*u,y=y0+.5*G*s*s;at(x,y,()=>{X.scale(1,.25+.75*Math.abs(Math.sin(c.ph+s*c.sp)));X.drawImage(F1,-10,-10.5,20,21)},s*c.sp*.5);return}
  const b=(s-T)<.22?14*Math.sin((s-T)/.22*Math.PI):0;at(c.tx,c.ty-CO/2-b,()=>X.drawImage(E2,-9,-CO/2,18,CO),c.r)});return true}
// ---- timing of the two pushes
const HK={a:cue('saving')-.45,c:cue('one')-.02,e:cue('one')+.73},M={a:C.now,c:C.s26+.5};   // hook push; main push
const REW=C.here-.05,CLR=REW+.75;
function state(t){ // push 0..1, tau since the last stack left, hand x offset
 if(t<REW)return{p:io(P(t,HK.c,HK.e-HK.c)),tau:t-HK.e,hand:t<HK.c?mix(-190,0,out(P(t,HK.a,HK.c-HK.a))):t<HK.e+.7?0:mix(0,-300,io(P(t,HK.e+.7,.7)))};
 if(t<C.now){const k=P(t,REW,.6);return{p:1-io(P(t,REW+.35,.3)),tau:mix(1.75,-.01,io(k)),hand:-400}}
 const go=C.falls-.1,p=.52*io(P(t,C.every,C.but-C.every))+.48*io(P(t,C.stk,go-C.stk));
 return{p,tau:t-go,hand:t<M.c?mix(-190,0,out(P(t,C.now+.1,.8))):t<C.isnt?0:mix(0,-300,io(P(t,C.isnt,.8)))}}
const FALL=C.falls-.1;
// how much of stack i is standing (build-up)
const T1=C.two+.15,TB=C.big-.25;
function grow(i,t){if(t<REW+.55)return 1;if(t<CLR+.35)return i===N-1&&t<REW+.62?1:1-io(P(t,REW+.6+i*.002,.3));if(i===0)return 1;return out(P(t,TB+i*.047,.3))}
const coinT=k=>T1+k*.17; // twelve payments, then a little growth
const cam=t=>{const k=io(P(t,REW+.5,.75))*(1-io(P(t,C.big-.35,1.3)));return{k,z:1+1.9*k,fx:TX+SW/2,fy:TY,sx:mix(TX+SW/2,330,k),sy:mix(TY,1085,k)}};
const jigg=(t,i)=>{let j=0;for(const[a,b]of[[HK.c,HK.e],[C.every,C.but],[C.stk,FALL]])if(t>a&&t<b)j+=Math.sin(t*34+i*1.7)*.5;return j};
function world(t,s,k0){
 X.save();sh(16,6);X.beginPath();X.moveTo(-400,FY+300);const q=js(4);for(let x=-400;x<=1500;x+=42)X.lineTo(x,FY-26+q()*7-7);X.lineTo(1500,FY+300);X.lineTo(1500,2200);X.lineTo(-400,2200);X.closePath();X.fillStyle=CARD;X.fill();X.restore();
 X.beginPath();X.moveTo(-400,2200);const q2=js(4);for(let x=-400;x<=1500;x+=42)X.lineTo(x,FY-26+q2()*7+3);X.lineTo(1500,2200);X.closePath();X.fillStyle='#C9AC7C';X.fill();tex();
 X.fillStyle='#1a120c33';X.beginPath();X.ellipse(450,FY+2,400,9,0,0,7);X.fill();
 X.save();sh(12,6);X.drawImage(S.table,0,0,1195,246,40,TY-4,EDGE-40,172);X.restore();
 const off=s.p*SW,tw=s.p>.3&&s.tau<0?.02*Math.sin(t*9)*s.p:0;
 for(let i=0;i<N;i++){if(i===N-1&&s.tau>0)continue;const h=H[i];let g=grow(i,t);if(g<=0)continue;let x=TX+i*SW+off+jigg(t,i);
  if(i===0&&t>=CLR+.3&&t<C.big&&k0){const n=h/CO;for(let c=0;c<n;c++){const a=c<12?coinT(c):C.adds-.1;if(t<a-.22)continue;const f=P(t,a-.22,.22),y=TY-(c+1)*CO-(1-f*f)*150,part=Math.min(1,n-c);alpha(P(t,a-.22,.08),()=>X.drawImage(E1,x,y+(1-part)*CO,SW-.6,CO*part))}continue}
  at(i===N-1?x+SW*.5:x,TY,()=>{const c=TW[i],hh=h*g;X.drawImage(c,0,c.height*(1-g),c.width,c.height*g,(i===N-1?-SW*.5:0)-1,-hh,SW+2,hh)},i===N-1?tw:0)}
 if(s.p>.02&&s.tau>0){X.save();X.strokeStyle=D;X.lineWidth=3;X.setLineDash([7,5]);X.strokeRect(TX+1.5,TY-H[0]-2,SW-3,H[0]);X.restore()}
 heap(s.tau);
 if(s.hand>-280)at(TX+off+s.hand,TY+4,()=>{X.save();sh(10,5);X.drawImage(S.hand,-262,-203,272,203);X.restore()})}
function lab(x,y,w,h,r,k,L,seed=5,col=CARD){if(k<=0)return;at(x,y,()=>{pc(0,0,w,h,col,seed,7,4);for(const[s,yy,z,f,c,wt]of L)txt(s,0,yy,z,f,c,'center',wt||400)},r,k)}
const EX=['Example, not a forecast: £200 a month until 65.','5% a year after fees, added monthly.','1 coin = £200. Investments can fall.'];
function example(){pc(CX,1299,652,98,CARD,9,4,3);EX.forEach((s,i)=>txt(s,CX,1270+i*29.5,24.5,I,'#22242a','center',600))}
const fm=n=>'£'+Math.round(n).toString().replace(/\B(?=(\d{3})+$)/g,',');
function endCard(t){const e=t-C.full,u=out(P(e,0,.25));if(u<=0)return;X.save();X.globalAlpha=u;X.translate(CX,790);X.scale(.95+.05*u,.95+.05*u);X.translate(-CX,-790);
 pc(CX,790,660,1040,CARD,31,10);at(CX,272,()=>{X.fillStyle='#E9DFA8cc';X.fillRect(-80,-16,160,34)},-.04);
 at(CX,392,()=>{pc(0,0,540,134,INK,3);X.drawImage(logo,-230,-46.7,460,93.4)},-.014);
 txt('START AT 25',CX,548,84);hl(CX,646,meas('OR START AT 35?',84)+22,88,'#FFBC68',out(P(e,.3,.35)));txt('OR START AT 35?',CX,648,84);
 sticker('WATCH THE FULL EPISODE',CX,762,46,back(P(e,.6,.35)),-.015);
 const q=back(P(e,.2,.35));if(q>0)at(CX,1140,()=>{X.scale(.56,.56);X.translate(-548,-FY);X.fillStyle='#1a120c33';X.beginPath();X.ellipse(450,FY+2,400,9,0,0,7);X.fill();X.drawImage(S.table,0,0,1195,246,40,TY-4,EDGE-40,172);for(let i=0;i<N-1;i++)X.drawImage(TW[i],TX+(i+1)*SW-1,TY-H[i],SW+2,H[i]);heap(9)},0,q);
 txt('The narration is an AI-generated voice.',CX,1204,25,I,INK,'center',600);txt('General information only, not financial advice.',CX,1244,25,I,INK,'center',600);X.restore()}
function draw(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(BG,0,0);
 const s=state(t),c=cam(t),sx=x=>c.sx+(x-c.fx)*c.z,sy=y=>c.sy+(y-c.fy)*c.z,gone=P(t,C.full-.16,.15),pu=(q,a=.07)=>1+a*pulse(t,q,.6);
 X.save();X.translate(c.sx,c.sy);X.scale(c.z,c.z);X.translate(-c.fx,-c.fy);world(t,s,c.k>0);X.restore();
 strip();if(gone<1)alpha(1-gone,()=>{
 const hook=t<REW+.2,fell=s.tau>.9,main=t>=C.now,late=s.p>.3;
 // age tags on the table edge
 lab(mix(192,sx(TX+SW/2),c.k),sy(TY+17),158,44,0,1*pu(C.s26,.12),[[late?'start at 26':'start at 25',1,27,I,late?D:INK,700]],6);
 // the pot
 let nn=N;if(!hook&&!main){nn=1;while(nn<N&&grow(nn,t)>.5)nn++}const v=fell?F.late:nn===N?F.early:F.add.slice(0,nn).reduce((a,q)=>a+q);
 const kk=hook?1-P(t,REW,.2):back(P(t,TB+.2,.3));
 const show=fell?back(P(s.tau,.9,.3)):1-P(s.p,.1,.16);   // the start-at-25 pot leaves before the tag says 26; the start-at-26 pot arrives when the stack has landed
 if(kk>0&&show>0)lab(296,670,330,196,-.015,kk*show,[['pot at '+(25+nn),-66,30,I,INK,600],[fm(v),4,82,A,fell?D:INK],[fell?'£2,400 less paid in':'£200 a month',70,27,I,INK,600]],8);
 // zoomed in on year 1
 const yk=back(P(t,C.each-.05,.3))*(1-P(t,C.big-.3,.2));if(yk>0)lab(630,930,450,190,.012,yk,[['YEAR 1 ADDS £2,456',-46,54,A,INK],['12 payments of £200',18,30,I,INK,600],['+ £56 of growth',60,30,I,DGRN,600]],5);
 // first and last stack
 const fx=TX+SW/2+s.p*SW+78,sm=t>=C.small-.1;
 const fk=main&&t<C.so+9?back(P(t,C.isnt+.15,.3)):0;
 lab(fx+20,924,222,sm?108:74,-.02,fk*pu(C.small),sm?[['first year £2,456',-23,24.5,I,INK,700],['STILL HERE',20,42,A,DGRN]]:[['first year £2,456',0,24.5,I,INK,700]],4);
 const lk=hook?1-P(t,REW,.2):back(P(t,TB+39*.047,.3)),up=1-P(s.tau,-.1,.2);
 if(up>0)alpha(up,()=>lab(712,560,262,94,.015,lk,[['the last year adds',-25,25,I,INK,600],['£17,191',17,48,A,D]],9));
 if(s.tau>.8)lab(722,1163,270,94,-.015,lk*back(P(s.tau,.8,.3))*pu(C.biggest,.1)*pu(C.last,.1),[['gone: the last year',-25,25,I,INK,600],['£17,191',17,48,A,D]],9);
 if(c.k<.35)alpha(1-c.k/.35,()=>lab(800,TY+17,116,44,0,1*pu(C.s65,.2)*pu(C.s65+.5,.14),[['age 65',1,27,I,INK,700]],7));
 example();tag();
 head(t,-1,C.here-.1,'START SAVING 1 YEAR LATER:','£17,191 LESS AT 65',{z:88,a1:-1,a2:-1,h2:HK.e+.5});
 head(t,C.here+.1,C.each-.1,'£200 A MONTH','GOES IN FROM 25',{z:88,a2:C.goes-.1,h2:C.goes+.4});
 head(t,C.each-.05,C.big-.2,'EACH STACK IS','WHAT 1 YEAR ADDS',{z:88,h2:C.adds-.5});
 head(t,C.big-.15,C.now-.1,'THE STACKS GET BIGGER','GROWTH EARNS GROWTH',{z:82,a2:C.earns-.6,h2:C.earns});
 head(t,C.now-.05,C.but-.1,'NOW START AT 26','ALL MOVE 1 YEAR ALONG',{z:84,a2:C.every,h2:C.every+.6});
 head(t,C.but-.05,C.isnt-.2,'BUT 65','STAYS PUT',{z:88,h2:C.s65+.8});
 head(t,C.isnt-.15,C.so-.1,'NOT THE SMALL ONE','THE BIGGEST ONE FALLS',{z:84,a2:C.its,h2:C.biggest});
 head(t,C.so-.05,C.full+.5,'A LATE START LOSES','THE LAST YEAR',{z:90,a2:C.loses,h2:C.last-.1})});
 if(t>=C.full)endCard(t);captions(t)}
const EV=[['whoosh',HK.a,.6],['thud',HK.c,.8],['whoosh',HK.e+.1,.8],['sting',C.less-1.3,.4],['whoosh',REW,.9],['pop',C.goes,.6],['pop',C.each,.6],['chime',C.earns+.3,.5],['whoosh',C.now+.1,.6],['pop',C.s26,.6],['pop',C.s65,.8],['whoosh',FALL+.1,.9],['pop',C.small,.7],['sting',C.biggest,.45],['chime',C.last,.5],['whoosh',C.full,.9],['pop',C.full+.6,.7],['chime',C.full+1.1,.5]];
for(let k=0;k<12;k++)EV.push(['tick',coinT(k),1]);for(let k=0;k<13;k++)EV.push(['tick',TB+.1+k*.14,.7]);
for(const f of[HK.e,FALL])for(let k=0;k<9;k++)EV.push([k%3?'tick':'thud',f+TIP+.3+k*.07,k%3?1.2:.9]);for(let k=0;k<5;k++)EV.push(['tick',C.every+.1+k*.25,.6]);
async function boot(){await Promise.all([paper,grain,logo,...Object.values(S)].map(i=>i.decode()).concat(['400 20px Anton','500 20px Oswald','600 20px Oswald','700 20px Caveat','600 20px Inter','700 20px Inter'].map(f=>document.fonts.load(f))));X.imageSmoothingQuality='high';bake();
 const box=CAPS.map(c=>c[2].reduce((a,q)=>a+meas(q[0],50,O,500)+13,-13)+38),lb=LAST.map(l=>meas(l[0],33,O,500)+38);
 return{DUR,C,EV:EV.sort((a,b)=>a[1]-b[1]),caps:CAPS.map(c=>[c[0],c[1],c[2].map(q=>q[0]).join(' ')]).concat(LAST.map(l=>[l[1],l[2],l[0]])),capX:[540-Math.max(...box,...lb)/2,540+Math.max(...box,...lb)/2]}}
function frame(t){draw(t);return cv.toDataURL('image/jpeg',.93).slice(23)}
