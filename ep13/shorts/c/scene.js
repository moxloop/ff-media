// Episode 13 Short C. One machine sells one identical box: a year of living. The coins stand in a glass tube, 1 coin = £1,000,
// and the dashed line on the tube is the price. Prices rise, the line climbs away from the 15 coins, and nearly seven more are needed.
// Everything is a function of time: frame(t) draws any moment.
const D='#B3261E',FY=1226,KM=1.2*480/1752,MX=120,MW=1276*KM,MH=2133*KM,MY=FY-MH;           // machine, on the ground
const px=(x,y)=>[MX+(x-238)*KM,MY+(y-119)*KM];                                                // a point of the source picture on screen
const [WX0,WY0]=px(384,550),[WX1,WY1]=px(1275,1560),[DX0,DY0]=px(385,228),[DX1,DY1]=px(1368,430),[HX,HY]=px(830,1838);
const TX=646,TW=132,BASE=FY-22,CO=29,yOf=p=>BASE-p/1000*CO,BW=236,BH=BW*867/932,BX=(WX0+WX1)/2-4,BY=WY1-3;
const I0=F.inc[0],I1=F.inc[15],r1=Math.round(I1);if(r1!==21724||r1-I0!==F.more||F.inc.length!==16)throw 'figures';
const S={edge:im('s_edge.png'),machine:im('s_machine.png'),box:im('s_box.png')};
const C={fif:cue('fifteen'),a65:cue('sixty-five'),bec:cue('become'),by80:cue('eighty'),just:cue('just'),same:cue('same'),things:cue('things'),here:cue("here's"),say:cue('say'),mach:cue('machine'),one:cue('one'),liv:cue('living'),at2:cue('sixty-five',2),fif2:cue('fifteen',2),each:cue('thousand',3),now:cue('now'),rise:cue('rise'),by:cue('by',2),two:cue('two'),eachr:cue('each',2),lands:cue('lands'),top:cue('top'),by3:cue('by',3),e2:cue('eighty',2),fif3:cue('fifteen',3),arent:cue("aren't"),en:cue('enough'),same2:cue('same',2),needs:cue('needs'),sev:cue('seven',2),so:cue('so'),inc:cue('income'),up:cue('up'),but:cue('but'),life:cue('life'),doesnt:cue("doesn't"),it:cue('it',3),grow:cue('grow'),just2:cue('just',2),still:cue('still'),full:cue('full')-.12};
const fm=n=>'£'+Math.round(n).toString().replace(/\B(?=(\d{3})+$)/g,',');
function off(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const Q=X,g=GP;X=c.getContext('2d');GP=null;X.imageSmoothingQuality='high';f();X=Q;GP=g;return c}
let BG,E1,E2;const Z=2;
function bake(){BG=off(1080,1920,()=>{X.drawImage(paper,0,0);X.beginPath();for(let i=0;i<=60;i++){const g=i/60*6.2832,r=1+.017*Math.sin(g*5)+.012*Math.sin(g*11);X.lineTo(545+Math.cos(g)*r*440,840+Math.sin(g)*r*345)}X.fillStyle='rgba(168,205,232,.55)';X.fill()});
 E1=off(112*Z,(CO+1)*Z,()=>{X.drawImage(S.edge,0,0,X.canvas.width,X.canvas.height);X.fillStyle='#00000030';X.fillRect(0,X.canvas.height-3,X.canvas.width,3)});
 E2=off(112*Z,(CO+1)*Z,()=>{X.drawImage(E1,0,0);X.globalCompositeOperation='source-atop';X.fillStyle='rgba(255,120,20,.34)';X.fillRect(0,0,X.canvas.width,X.canvas.height);X.globalCompositeOperation='source-over'})}
// ---- timing
const REW=C.here-.05,CLR=C.now-.05,NEW=C.now+.35;
const L1={a:C.bec-.05,d:(C.by80-C.bec-.1)/15},L2={a:C.by-.05,d:(C.e2-C.by-.15)/15};              // the 15 yearly rises, hook and main
// coins: [time each one lands, count], cleared at the end of each round
const R1={t0:.12,dt:.15,end:REW},R2={t0:C.fif2-.1,dt:(C.each-C.fif2)/15,end:CLR},R3={t0:C.fif3-.35,dt:.075,end:99},X0=C.needs+.05,XD=(C.sev+.35-X0)/6;
const land=(R,i)=>R===R3&&i>=15?X0+(i-15)*XD:R.t0+i*R.dt;
const PAID1=land(R2,14)+.25,FAIL=C.arent,PAID2=land(R3,21)+.2;
// price: years of rises so far (0..15)
function yrs(t){const run=(L,t)=>{const u=clamp((t-L.a)/L.d,0,15),n=Math.floor(u);return[n>=15?15:n+io(clamp((u-n)/.7)),n>=15?15:n+((u-n)>.35&&n<15?1:0)]};
 if(t<REW)return run(L1,t);if(t<C.now){const k=io(P(t,REW,.6));return[15*(1-k),Math.round(15*(1-k))]}return run(L2,t)}
const price=y=>{const n=Math.floor(y);return n>=15?I1:mix(F.inc[n],F.inc[n+1],y-n)};
const FALL=.22;
function coins(t){const R=t<REW+.5?R1:t<C.fif2-.4?(t<CLR?null:null):t<CLR+.5?R2:t>=C.fif3-.7?R3:null;if(!R)return;
 const N=R===R3?22:15,drain=P(t,R.end,.45);
 X.save();X.beginPath();X.rect(TX-TW/2,BASE-24*CO,TW,24*CO);X.clip();
 for(let i=0;i<N;i++){const a=land(R,i);if(t<a-FALL)continue;const f=P(t,a-FALL,FALL),part=i===21?I1/1000-21:1,h=CO*part,y=BASE-i*CO-h-(1-f*f)*(24-i)*CO+io(drain)*24*CO,j=((i*37)%7-3)*.8;
  alpha(P(t,a-FALL,.05),()=>X.drawImage(i>=15?E2:E1,0,0,112*Z,(CO+1)*Z*part,TX-56+j,y,112,h+.6))}
 X.restore()}
function count(t){for(const R of[R1,R2,R3]){if(t<R.t0-FALL||t>=R.end)continue;let n=0;while(n<(R===R3?22:15)&&t>=land(R,n))n++;return n}return 0}
function tube(t){const top=BASE-23.4*CO,g=lg(TX-TW/2,0,TX+TW/2,0,['#ffffffaa','#ffffff22','#ffffff10','#ffffff22','#ffffff88']);
 X.save();sh(14,7);X.beginPath();X.roundRect(TX-TW/2-14,BASE,TW+28,24,6);X.fillStyle='#2B3140';X.fill();X.restore();
 X.fillStyle='#e9f3f655';X.beginPath();X.roundRect(TX-TW/2,top,TW,BASE-top,[10,10,0,0]);X.fill();
 coins(t);X.fillStyle=g;X.beginPath();X.roundRect(TX-TW/2,top,TW,BASE-top,[10,10,0,0]);X.fill();
 X.strokeStyle='#5d7480';X.lineWidth=4;X.beginPath();X.moveTo(TX-TW/2,BASE);X.lineTo(TX-TW/2,top+4);X.moveTo(TX+TW/2,BASE);X.lineTo(TX+TW/2,top+4);X.stroke();X.beginPath();X.ellipse(TX,top+4,TW/2,8,0,0,7);X.stroke()}
// ---- the box: waits behind the glass, drops when the price is met, lands in front of the machine
function boxAt(x,y,s,r=0,l=1){at(x,y,()=>{X.save();if(l)sh(12,6);X.drawImage(S.box,-BW/2,-BH,BW,BH);X.restore();pc(0,-58,182,64,CARD,5,3,3);txt('ONE YEAR',0,-73,23,A,INK);txt('OF LIVING',0,-45,23,A,INK)},r,s)}
function glassBox(t,y,sc,r){X.save();X.beginPath();X.rect(WX0,WY0,WX1-WX0,WY1-WY0);X.clip();boxAt(BX,y,sc,r);X.restore()}
function box(t,front){const dl=(q)=>P(t,q,.3),pul=1+.09*(pulse(t,C.same,.7)+pulse(t,C.one,.7)+pulse(t,C.same2,.7)),sha=wob(t,FAIL,44,5)*7;
 const g1=t<PAID1,g3=t>=NEW&&t<PAID2;
 if(!front){if(g1)glassBox(t,BY,pul);else if(t<PAID1+.3)glassBox(t,BY+dl(PAID1)**2*330,1);if(g3)glassBox(t,BY+(1-out(P(t,NEW,.5)))*-420,pul,sha*.004);else if(t>=PAID2&&t<PAID2+.3)glassBox(t,BY+dl(PAID2)**2*330,1);return}
 for(const[q,e]of[[PAID1,NEW-.45],[PAID2,99]]){const k=P(t,q+.28,.34);if(k<=0||t>e+.45)continue;const gone=io(P(t,e,.45)),kk=out(k),y=mix(HY+40,FY+26,kk)-Math.sin(k*Math.PI)*46,p=1+.08*(q===PAID2?pulse(t,C.life,.8)+pulse(t,C.still-.3,.8):0);alpha(1-gone,()=>boxAt(BX,y,mix(.55,1.12,kk)*p*(1-.25*gone)))}}
function lamp(t){const ok=(t>=PAID1&&t<CLR)||t>=PAID2,bad=t>=FAIL&&t<PAID2,c=ok?'#35C46F':bad?(Math.sin((t-FAIL)*14)>-.2?'#FF4A35':'#7a1c12'):'#3a4654';return[c,ok,bad]}
function machine(t){const w=wob(t,C.mach,30,6)*.006+wob(t,FAIL,46,5)*.008+wob(t,PAID1+.25,40,8)*.006+wob(t,PAID2+.25,40,8)*.006;
 at(MX+MW/2,FY,()=>{X.translate(-MX-MW/2,-FY);X.save();sh(20,10);X.drawImage(S.machine,MX,MY,MW,MH);X.restore();
  const[,yi]=yrs(t),[c,ok,bad]=lamp(t),cy=(DY0+DY1)/2+1;
  X.fillStyle='#0b1119';X.beginPath();X.roundRect(DX0+4,DY0+4,DX1-DX0-8,DY1-DY0-8,5);X.fill();
  txt(fm(F.inc[yi]),DX0+20,cy+2,54,A,bad?'#FF6A50':ok?'#6BE39A':'#FFB45E','left');txt('a year',DX0+190,cy+8,27,I,'#cfd6e2','left',600);
  X.save();X.shadowColor=c;X.shadowBlur=ok||bad?22:0;X.fillStyle=c;X.beginPath();X.arc(DX1-30,cy,13,0,7);X.fill();X.restore();
  box(t,false);
  X.save();X.beginPath();X.rect(WX0,WY0,WX1-WX0,WY1-WY0);X.clip();X.globalAlpha=.1;X.fillStyle='#fff';X.beginPath();X.moveTo(WX0+30,WY1);X.lineTo(WX0+190,WY0);X.lineTo(WX0+250,WY0);X.lineTo(WX0+90,WY1);X.fill();X.restore();
  at((WX0+WX1)/2,WY0+50,()=>{pc(0,0,196,72,CARD,8,5,3);txt('AGE '+(65+yi),0,3,50,A,yi===15?D:INK)},-.02,1+.13*(pulse(t,C.a65)+pulse(t,C.by80)+pulse(t,C.at2)+pulse(t,C.e2)))},w)}
function lab(x,y,w,h,r,k,L,seed=5,col=CARD){if(k<=0)return;at(x,y,()=>{pc(0,0,w,h,col,seed,6,4);for(const[s,yy,z,f,c,wt]of L)txt(s,0,yy,z,f,c,'center',wt||400)},r,k)}
const RX=794,RW=140;
function lines(t){const[y,yi]=yrs(t),p=price(y),Y=yOf(p),Y0=yOf(I0),met=(t>=PAID1-.2&&t<CLR)||t>=PAID2-.15,c=met?DGRN:D;
 const ln=(Y,c,a)=>alpha(a,()=>{X.save();X.strokeStyle=c;X.lineWidth=5;X.setLineDash([12,7]);X.beginPath();X.moveTo(TX-TW/2-16,Y);X.lineTo(RX-RW/2+4,Y);X.stroke();X.restore()});
 const far=clamp((Y0-Y-58)/20);
 ln(Y0,INK,far*.75);ln(Y,c,1);
 if(far>0)lab(RX,Y0+2,RW,64,.01,far,[[fm(I0),-10,32,A,INK],['at 65',18,20,I,INK,600]],12);
 lab(RX,Y,RW,68,-.012,1+.1*(pulse(t,C.by80)+pulse(t,C.e2)+pulse(t,C.fif2)),[[fm(F.inc[yi]),-10,36,A,c],['at '+(65+yi),20,20,I,INK,600]],11);
 // the gap
 const gk=t<REW?back(P(t,C.by80+.25,.3)):back(P(t,C.arent,.3)),mid=(Y+Y0)/2;if(gk>0&&y>14.9){const up=t>=C.inc;
  lab(RX,mid,RW,64,.012,gk*(1+.12*(pulse(t,C.en)+pulse(t,C.up))),[[fm(F.more),-11,34,A,'#fff'],[t<PAID2?'short':'more',18,21,I,'#fff',700]],13,t<PAID2?D:DGRN)}
 // count of coins, on the base
 const n=count(t);if(n>0)lab(TX,BASE+21,n>21?150:128,40,0,1,[[n>21?'21.7 coins':n+(n===1?' coin':' coins'),1,25,I,INK,700]],6)}
function ground(sh2=1){X.save();sh(16,6);X.beginPath();X.moveTo(-40,FY+300);const q=js(4);for(let x=-40;x<=1140;x+=42)X.lineTo(x,FY-20+q()*7-7);X.lineTo(1140,1980);X.lineTo(-40,1980);X.closePath();X.fillStyle=CARD;X.fill();X.restore();
 X.beginPath();X.moveTo(-40,1980);const q2=js(4);for(let x=-40;x<=1140;x+=42)X.lineTo(x,FY-20+q2()*7+3);X.lineTo(1140,1980);X.closePath();X.fillStyle='#C9AC7C';X.fill();tex();
 if(sh2){X.fillStyle='#1a120c40';X.beginPath();X.ellipse(MX+MW/2,FY+2,MW/2+14,10,0,0,7);X.fill();X.beginPath();X.ellipse(TX,FY+3,92,8,0,0,7);X.fill()}}
const EX=['Example, not a forecast: prices rise 2.5% a year.','£15,000 a year at 65, before tax. 1 coin = £1,000.'];
function example(){pc(CX,1312,652,72,CARD,9,4,3);EX.forEach((s,i)=>txt(s,CX,1297+i*30,24.5,I,'#22242a','center',600))}
function endCard(t){const e=t-C.full,u=out(P(e,0,.25));if(u<=0)return;X.save();X.globalAlpha=u;X.translate(CX,790);X.scale(.95+.05*u,.95+.05*u);X.translate(-CX,-790);
 pc(CX,790,660,1040,CARD,31,10);at(CX,272,()=>{X.fillStyle='#E9DFA8cc';X.fillRect(-80,-16,160,34)},-.04);
 at(CX,392,()=>{pc(0,0,540,134,INK,3);X.drawImage(logo,-230,-46.7,460,93.4)},-.014);
 txt('HOW LONG CAN A PENSION',CX,544,60);hl(CX,628,meas('POT KEEP THAT UP?',72)+22,78,'#FFBC68',out(P(e,.3,.35)));txt('POT KEEP THAT UP?',CX,630,72);
 sticker('WATCH THE FULL EPISODE',CX,738,46,back(P(e,.6,.35)),-.015);
 const q=back(P(e,.2,.35));if(q>0)at(CX,1166,()=>{X.scale(.5,.5);X.translate(-495,-FY);X.fillStyle='#1a120c33';X.beginPath();X.ellipse(MX+MW/2,FY+2,MW/2+14,10,0,0,7);X.fill();machine(C.full);tube(C.full);box(C.full,true)},0,q);
 txt('The narration is an AI-generated voice.',CX,1220,25,I,INK,'center',600);txt('General information only, not financial advice.',CX,1258,25,I,INK,'center',600);X.restore()}
function draw(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(BG,0,0);ground(t<C.full);
 const gone=P(t,C.full-.16,.15);strip();
 if(gone<1)alpha(1-gone,()=>{machine(t);tube(t);lines(t);box(t,true);example();tag();
 head(t,-1,C.just-.05,'A £15,000 PENSION AT 65','MUST BE £21,724 BY 80',{z:84,a1:-1,a2:-1,h2:C.bec});
 head(t,C.just,C.here-.05,'JUST TO BUY','THE SAME THINGS',{z:88,h2:C.same});
 head(t,C.here,C.at2-.15,'THIS MACHINE SELLS','ONE YEAR OF LIVING',{z:86,a1:C.say,a2:C.one-.3,h2:C.one});
 head(t,C.at2-.1,C.now-.1,'AT 65 IT TAKES','15 COINS',{z:88,a2:C.fif2-.1,h2:C.fif2+.3});
 head(t,C.now-.05,C.eachr-.1,'NOW PRICES RISE','2.5% A YEAR',{z:88,a2:C.by,h2:C.two});
 head(t,C.eachr-.05,C.by3-.1,'EACH RISE LANDS','ON TOP OF THE LAST',{z:88,a2:C.lands,h2:C.top});
 head(t,C.by3-.05,C.same2-.2,'BY 80, 15 COINS',"AREN'T ENOUGH",{z:88,a2:C.arent-.05,h2:C.en-.1});
 head(t,C.same2-.15,C.so-.1,'THE SAME BOX','NEEDS NEARLY 7 MORE',{z:88,a2:C.needs,h2:C.sev-.2});
 head(t,C.so-.05,C.it-.12,'THE INCOME GOES UP',"THE LIFE DOESN'T",{z:88,a2:C.but,h2:C.doesnt-.1});
 head(t,C.it-.07,C.full+.5,'IT HAS TO GROW','JUST TO STAND STILL',{z:88,a2:C.just2-.05,h2:C.still-.3})});
 if(t>=C.full)endCard(t);captions(t)}
const EV=[['whoosh',C.bec-.1,.7],['pop',C.by80,.8],['pop',C.by80+.3,.7],['pop',C.same,.6],['whoosh',REW,.9],['thud',C.mach,.6],['pop',C.one,.6],['chime',PAID1-.05,.5],['thud',PAID1+.55,.9],['whoosh',CLR,.8],['pop',NEW+.4,.6],['thud',FAIL,1],['thud',FAIL+.16,.8],['pop',C.en,.7],['chime',PAID2-.05,.6],['thud',PAID2+.55,.9],['pop',C.up,.6],['pop',C.life,.6],['sting',C.still-.2,.35],['whoosh',C.full,.9],['pop',C.full+.6,.7],['chime',C.full+1.1,.5]];
for(const R of[R1,R2,R3])for(let i=0;i<(R===R3?22:15);i++)EV.push(['tick',land(R,i),i>=15?1.4:1]);for(const L of[L1,L2])for(let i=1;i<=15;i++)EV.push(['tick',L.a+i*L.d-.1,.55]);
async function boot(){await Promise.all([paper,grain,logo,...Object.values(S)].map(i=>i.decode()).concat(['400 20px Anton','500 20px Oswald','600 20px Oswald','700 20px Caveat','600 20px Inter','700 20px Inter'].map(f=>document.fonts.load(f))));X.imageSmoothingQuality='high';bake();
 const box=CAPS.map(c=>c[2].reduce((a,q)=>a+meas(q[0],50,O,500)+13,-13)+38),lb=LAST.map(l=>meas(l[0],33,O,500)+38);
 return{DUR,C,EV:EV.sort((a,b)=>a[1]-b[1]),caps:CAPS.map(c=>[c[0],c[1],c[2].map(q=>q[0]).join(' ')]).concat(LAST.map(l=>[l[1],l[2],l[0]])),capX:[540-Math.max(...box,...lb)/2,540+Math.max(...box,...lb)/2]}}
function frame(t){draw(t);return cv.toDataURL('image/jpeg',.93).slice(23)}
