// Episode 16, the whole video. frame(t) draws any moment.
const FIG={g:[17,15,13],s:[14108,11903,9854]};
// ================= A  hook: same £6,000, three arrival times =================
const q1=Q(1,{people:'people',same:'same',six:'six',p1:'pounds',one:'one',once:'once',first:'first',one2:['one',2],hun:'hundred',five:'five',yrs:'years',waits:'waits',then:'then',lot:'lot',these:'these',last:'last',pay:'payments',watch:'watch',dis:'disappears',sev:'seventeen',gone:'gone',fif:'fifteen',thi:'thirteen',f2:['first',2],four:'fourteen',int:'interest',sec:'second',el:'eleven',third:'third',nine:['nine',2],its:"it's",so:'so',why:'why',mat:'matter',arr:'arrives'});
const RY=[306,552,798],RX=300,RU=64,SX=694,SW=34,LIFT=[[q1.sev-1.15,q1.gone+.1],[q1.fif-.85,q1.fif+.45],[q1.thi-.85,q1.thi+.45]],SAVE=[[q1.f2+.3,q1.int],[q1.el-.3,q1.el+1.3],[q1.nine-.3,q1.nine+1.5]];
function strip(t,r,y,c){const n=FIG.g[r],[a,b]=LIFT[r],h=112,dt=(b-a-.45)/n;X.save();sh(16,9);X.fillStyle='#5d4630';X.fillRect(SX-7,y-h/2-7,24*SW+14,h+14);X.restore();X.beginPath();X.rect(SX-7,y-h/2-7,24*SW+14,h+14);tex();box('stones',SX-7,y-h/2-7,SX+24*SW+7,y+h/2+7);
 const gl=((NOW%3.6)/3.6)*32-4,fly=[];let gone=0;
 for(let i=0;i<24;i++){const k=23-i,x=SX+(i+.5)*SW,u=k<n?P(t,a+k*dt,.45):0;if(u>0){X.save();X.setLineDash([8,6]);X.lineWidth=2.5;X.strokeStyle='#8fe0b6';X.fillStyle='#3a2a1c';X.beginPath();X.rect(x-SW/2+3,y-h/2+2,SW-6,h-4);X.fill();X.stroke();X.restore();if(u>.6)txt(''+(k+1),x,y+2,22,O,'#c9f5dc','center',600);gone++;if(u<1)fly.push([x,u,i])}else{rslab(x,y,SW-4,h,i+r*31,k<n&&t>a-.7&&t<a+k*dt?'gr':'st');const g=1-Math.abs(i-gl)/1.6;if(g>0){X.save();X.globalCompositeOperation='screen';X.fillStyle=`rgba(255,236,190,${.38*g})`;X.fillRect(x-SW/2+2,y-h/2,SW-4,h);X.restore()}}}
 for(const [x,u,i] of fly)alpha(1-P(u,.55,.45),()=>at(x+u*26,y-u*(150-u*30),()=>rslab(0,0,SW-4,h,i+r*31,'gr'),u*.5));c.gone[r]=gone;
 pop(t,b-.15,k=>at(SX+(24-n/2)*SW,y+h/2+35,()=>sticker(n+' MONTHS EARLIER',0,0,31,1,0,GRN),0,k))}
function sA(t){bg(t,[470,560,420,ORS],[1560,560,430,PALE]);const c={gone:[0,0,0],coin:[0,0,0],sv:[0,0,0]};cam(t,0,W.s1[1],()=>{
 const fc=[t>q1.int-.4?'ac':'aw',t>q1.sec+.3?'bt':'bc',t>q1.nine?'cs':'cw'],arr=[q1.once-.2,q1.hun-.2,q1.lot-.45];
 txt('FIRST 5 YEARS',RX+160,184,31,O,FOOT,'center',600);
 txt('LAST 2 YEARS: 24 MONTHLY PAYMENTS',SX+12*SW,184,31,O,FOOT,'center',600);txt('INTEREST SAVED',1706,184,31,O,DGRN,'center',600);
 RY.forEach((y,r)=>{const hot=[t>q1.one&&t<q1.one2,t>q1.one2&&t<q1.waits-.3,t>q1.waits-.3&&t<q1.these][r]?1:0,pk=1;
  if(pk>0)at(0,0,()=>face2(t,fc[r],158,y,{s:r+4,b:pulse(t,.3+r*.22,.4)*1.4+pulse(t,[q1.one,q1.one2,q1.waits][r],.6)*1.2+pulse(t,[q1.int-.4,q1.sec+.3,q1.nine][r],.6),c:hot?HLO:SAND}));
  ruler(RX,y+52,RU,5,{e:1,h:48,l:0});
  const LB=[['ALL AT ONCE, MONTH 1',q1.once-.2],['£100 EACH MONTH',q1.hun-.2],['ALL AT ONCE, YEAR 5',q1.then-.1]][r];
  if(t<LB[1])stkS('£6,000',RX+160,y-74,44,{c:ORG,r:.012*Math.sin(t*2.6+r)});else pop(t,LB[1],k=>at(RX+160,y-74,()=>sticker(LB[0],0,0,33,1,0,hot?HLO:CARD),0,k));
  if(r==1){const u=(t-arr[1])/(q1.yrs-arr[1])*12,k=clamp(Math.floor(u),0,12);for(let i=0;i<Math.min(12,Math.ceil(u));i++){const f=clamp(u-i);coins(RX+13+i*(5*RU-26)/11,y+54-(1-f*f)*120,1,'or_50_9',1,{d:50,s:9,ns:1})}c.coin[1]=k}
  else c.coin[r]=land(t,arr[r],.55,r?RX+5*RU-36:RX+36,y+56,12,'or',66,6.6);
  strip(t,r,y-4,c);
  const [s0,s1]=SAVE[r];if(t>s0){const v=Math.round(FIG.s[r]*out(P(t,s0,s1-s0)));c.sv[r]=v;pop(t,s0,k=>at(1706,y,()=>tag(0,0,336,124,[[comma(v),84,A,DGRN]],{s:r+3}),0,k*(1+.05*pulse(t,s1,.6)+(t>q1.its?.03*Math.sin((t-q1.its)*3+r*2):0))))}
  else alpha(.9,()=>at(1706,y,()=>{X.save();X.setLineDash([12,9]);X.lineWidth=4;X.strokeStyle='#8a775c';X.strokeRect(-160,-56,320,112);X.restore();txt('?',0,4,76,A,'#8a775c')},.02*Math.sin(t*3+r)))})});
 LOG={sc:'A',c};
 if(t<q1.these-.1)TC(t,-1,[['£6,000 EXTRA ON A MORTGAGE, 3 WAYS',HLO]],82,92);else if(t<q1.f2-.1)TC(t,q1.these-.1,[['WATCH THE LAST 2 YEARS OF PAYMENTS',HLO]],82,92);else if(t<q1.its-.1)TC(t,q1.f2-.1,[['INTEREST SAVED ON THE MORTGAGE',HLG]],82,92);else TC(t,q1.its-.1,[['SAME £6,000. WHY DOES TIMING MATTER?',HLO]],82,92)}
ev(.05,'thud',.5);ev(.2,'pop',.5);ev(.45,'pop',.5);ev(q1.six,'marker',.7);clinks(q1.once-.2,.55,12);ev(q1.once+.4,'thud',.5);clinks(q1.hun-.2,q1.yrs-q1.hun,12);ev(q1.waits,'tick',1);ev(q1.five,'tick',1);ev(q1.then-.1,'pop',.6);clinks(q1.lot-.45,.55,12);ev(q1.lot+.15,'thud',.5);ev(q1.these-.1,'whoosh',.4);ev(q1.watch,'marker',.6);
LIFT.forEach(([a,b],r)=>{const n=FIG.g[r];for(let k=0;k<n;k++)ev(a+k*(b-a-.45)/n,'tick',.9);ev(b-.1,'thud',.6)});SAVE.forEach(([a,b])=>{ev(a,'pop',.6);ev(b,'chime',.6)});ev(q1.its-.1,'marker',.8);
// ================= sting =================
function sting(t){const q=t-W.sting[0],e=k=>io(clamp(k));X.fillStyle=INK;X.fillRect(0,0,1920,1080);const s=1+.05*q/2.6;at(960,540,()=>{X.save();X.beginPath();X.rect(-160,-290,320*e(q/.6),330);X.clip();X.drawImage(mark,-151,-280,302,260);X.restore();const b=e((q-.5)/.6);alpha(b,()=>X.drawImage(logo,1340,0,2598,800,-292,58+30*(1-b)-34,584,180));alpha(e((q-1.1)/.6),()=>txt('Where your money is heading, drawn out.',0,262,40,I,'#B0B4BC','center',500))},0,s);LOG={sc:'sting'}}
ev(W.sting[0]+.05,'sting');
// ================= B  the whole mortgage as a garden path =================
const q2=Q(2,{lay:'lay',whole:'whole',garden:'garden',three:'three',stones:'stones',one:'one',pay:'payment',tf:'twenty-five',yrs:'years',today:'today',door:'door',mort:['mortgage',2],two:'two',ex:'example',five:'five',cent:'cent',now:'now',add:'add',six:'six',right:'right',start:'start',mo:['monthly',2],stays:'stays',same:'same',less:'less',off:'off',so:'so',come:'come',far:'far',end:'end',tw:'twelve',year:'year',f2:['five',2],make2:['make',2],sev:'seventeen',months:'months',path:['path',2],reach:'reaches',door2:['door',2],alm:'almost',early:'early'});
const G1=geo(80,1440,872,246),GYB=612,HX=1676,HYB=846,LAY=[W.s2[0]+.15,q2.stones+.2];
const flyA=k=>k<12?q2.tw-.1+k*.075:q2.f2-.05+(k-12)*.16; // k counts back from the last stone
function sB(t){bg(t,[520,460,400,ORS],[1560,430,360,SND]);ground(GYB-12,77);const c={};cam(t,W.s2[0],W.s2[1]+.4,()=>{
 // laying the stones, year by year
 const L=Math.round(300*P(t,LAY[0],LAY[1]-LAY[0]));let fl=[],lifted=0;
 for(let k=0;k<17;k++){const u=P(t,flyA(k),.55);if(u>0)lifted++;if(u>0&&u<1)fl.push([k,u])}
 const laid=Math.min(L,300-lifted);c.n=laid;path(G1,laid,t>q2.so);
 // the last 17 glow before they go
 if(t>q2.come&&lifted<17){const g=.5+.5*Math.sin((t-q2.come)*7);for(let n=283;n<300-lifted;n++){const p=quad(G1,n);slab(p,n,'gr',2);X.save();X.globalAlpha=.35*g;X.fillStyle='#fff';X.beginPath();p.forEach((q,j)=>j?X.lineTo(...q):X.moveTo(...q));X.fill();X.restore()}}
 const sl=io(P(t,q2.path-.1,1.2));c.slide=sl;pic('cot',HX-72*sl,HYB,388,{sw:.5});
 [[0,'TODAY'],[5,'YEAR 5'],[10,'YEAR 10'],[15,'YEAR 15'],[20,'YEAR 20'],[25,'YEAR 25']].forEach(([y,s],i)=>{const k=P(t,i?q2.yrs+(q2.door-q2.yrs)*i/5:LAY[0]+.2,.3);if(k<=0)return;const A=G1.pt(y,0);alpha(k,()=>{X.fillStyle=INK;X.fillRect(A[0]-2,A[1]+12,4,14);txt(s,A[0]+(i==5?-12:i?0:12),A[1]+44,30,O,INK,'center',600)})});
 // she walks the whole path while the years are named
 const wk=P(t,q2.tf+.2,q2.door+.25-q2.tf-.2),back1=io(P(t,q2.now-.5,.9)),wx=t<q2.now-.5?mix(150,1330,wk):mix(1330,560,back1),mv=(wk>0&&wk<1)||(back1>0&&back1<1)?1:0;
 who(t,t>q2.door2?'ac':'aw',wx,GYB+6,300,{walk:mv,flip:back1>0&&back1<1});
 // the £6,000 lands on the start
 c.coin=t>q2.six-.3?land(t,q2.six-.3,.8,300,GYB+18,12,'or',128,13):0;if(t>q2.start-.2)pop(t,q2.start-.2,k=>at(300,GYB-206,()=>sticker('£6,000',0,0,58,1,0,ORG),0,k));
 // the pile of lifted stones
 const on=[...Array(17).keys()].filter(k=>P(t,flyA(k),.55)>=1).length;c.pile=pile(1196,GYB+6,on,150,15);
 for(const [k,u] of fl){const n=299-k,p=mid(G1,n),x=mix(p[0],1196,io(u)),y=mix(p[1],GYB-k*15,io(u))-Math.sin(u*Math.PI)*150;at(x,y,()=>rslab(0,0,mix(50,150,u),mix(24,15,u),n,'gr'),Math.sin(u*Math.PI)*.5)}
 // labels
 if(t<q2.tf-.1){if(t>q2.three-.1)stk(t,q2.three-.1,'300 STONES',620,300,96,{c:ORG,p:q2.stones});if(t>q2.one-.1)stk(t,q2.one-.1,'1 STONE = 1 MONTHLY PAYMENT',620,420,50,{})}
 else if(t<q2.now-.2){if(t<q2.mort-.2)stk(t,q2.tf,'25 YEARS',620,250,96,{c:ORG,p:q2.door});else{stk(t,q2.mort-.1,'£200,000 MORTGAGE',640,250,84,{c:CARD,p:q2.two+.4});stk(t,q2.ex-.1,'5% INTEREST, AN EXAMPLE RATE',640,376,50,{c:HLO,p:q2.five})}}
 else if(t<q2.so-.2){if(t>q2.mo)stk(t,q2.mo,'SAME £1,169.18 A MONTH',1010,250,62,{c:CARD,p:q2.same});if(t>q2.less-.1)stk(t,q2.less-.1,'£6,000 LESS TO PAY OFF',1010,366,62,{c:GRN,p:q2.off})}
 else{if(t>q2.tw-.1&&t<q2.path-.1)stk(t,q2.tw-.1,t<q2.f2?'12 STONES = 1 YEAR':'12 + 5 = 17 MONTHS',1180,t<q2.f2?330:256,56,{c:GRN,p:t<q2.f2?q2.year:q2.sev});
  if(t>q2.path-.1){stk(t,q2.path-.1,'17 MONTHS',1196,300,50,{c:GRN,p:q2.alm});stk(t,q2.path+.4,'£14,108 LESS INTEREST',690,236,60,{c:CARD,fg:DGRN,p:q2.early})}}
 });LOG={sc:'B',c};
 if(t<q2.tf-.1)TC(t,W.s2[0]+.2,[['THE WHOLE MORTGAGE, AS A PATH',HLO]],86,92);else if(t<q2.now-.2)TC(t,q2.tf-.1,['FROM TODAY TO THE FRONT DOOR'],86,92);else if(t<q2.so-.1)TC(t,q2.now-.2,[['ADD £6,000 AT THE VERY START',HLO]],86,92);else if(t<q2.path-.1)TC(t,q2.so-.1,[['STONES LIFT OFF THE FAR END',HLG]],86,92);else TC(t,q2.path-.1,[['THE PATH ENDS 17 MONTHS EARLIER',HLG]],86,92)}
ev(W.s2[0]-.05,'whoosh',.5);for(let i=0;i<22;i++)ev(mix(LAY[0],LAY[1],i/22),'tick',.9);ev(q2.stones,'thud',.7);ev(q2.one,'pop',.6);for(let i=0;i<7;i++)ev(mix(q2.tf+.2,q2.door+.2,i/7),'paper',.9);ev(q2.door+.3,'pop',.7);ev(q2.mort,'pop',.7);ev(q2.ex,'pop',.6);ev(q2.now-.4,'paper',.8);clinks(q2.six-.3,.8,12,1);ev(q2.start-.1,'thud',.8);ev(q2.mo,'pop',.5);ev(q2.less,'pop',.6);ev(q2.come,'marker',.8);for(let k=0;k<17;k++)ev(flyA(k)+.5,'tick',1.1);ev(q2.year,'pop',.6);ev(q2.sev+.2,'thud',.8);ev(q2.path,'whoosh',.5);ev(q2.door2,'chime',.9);
// ================= C1  one pound stops being charged =================
const q3=Q(3,{but:'but',why:'why',early:'early',lets:"let's",single:'single',pound:'pound',mort:'mortgage',chg:'charges',int:'interest',owed:'owed',pay:'pay',p2:['pound',2],that:'that',stops:'stops',chd:'charged',not:'not',once:'once',every:'every',mon:'month',right:'right',end:'end',so:['so',2],paid:'paid',first:'first',save:'save',two:'two',tfi:'thirty-five',here:'here',pen:'pennies',t2:['two',2],tf2:['thirty-five',2],now:'now',year:'year',five:'five',does:['does',2],same:['same',2],job:'job',missed:'missed',f2:['five',2],work:'work',saves:'saves',hun:['hundred',2],sf:'sixty-four',p3:['pennies',2],wait:'waiting',cost:'cost',seo:'seventy-one',pence:'pence'});
const TC2=q3.so-.35,CX=[620,850,1080,1310,1540],CY=690;
// each tick is one month; every £1 still owed sends up a red interest slip
const MT=[];{let a=q3.chg-.1;while(a<q3.pay-.3){MT.push(a);a+=.85}a=q3.stops-.1;while(a<q3.every-.2){MT.push(a);a+=.85}a=q3.every-.1;while(a<q3.end+.2){MT.push(a);a+=.3}}
function sC1(t){bg(t,[420,560,360,ORS],[1120,560,440,SND]);ground(870);const c={};cam(t,W.s3[0],TC2+.5,()=>{
 if(t<q3.lets+.5){const o=io(P(t,q3.lets-.15,.6));X.save();X.translate(-o*1000,0);who(t,'ac',300,890,500);coinsT(620,886,28,'gr',190,15);stkS('MONTH 1',620,386,56,{c:GRN});X.restore();X.save();X.translate(o*1000,0);who(t,'cs',1640,890,500);coinsT(1320,886,20,'gr',190,15);stkS('YEAR 5',1320,506,56,{c:SAND});X.restore();if(o<1)alpha(1-o,()=>at(970,600,()=>sticker('WHY?',0,0,120,1,-.03+.012*Math.sin(t*3),ORG),0,back(P(t,q3.why-.1,.4))*(1+.05*pulse(t,q3.early,.6))))}
 const pk=t>q3.pay-.1,up=io(P(t,q3.pay-.1,.9)),inn=i=>back(P(t,i==0?q3.lets+.15:q3.mort-.25+i*.12,.4));
 if(t>q3.mort-.2)alpha(P(t,q3.mort-.2,.3),()=>{pc(1080,812,1160,46,'#A98A5C',6,8,3);txt('STILL OWED ON THE MORTGAGE',1080,813,30,O,'#fff','center',600)});
 let m=0;for(const a of MT)if(t>=a)m++;c.m=m;
 const mm=t<q3.every-.1?m:Math.round(mix(m,300,io(P(t,q3.every-.1,q3.end-q3.every+.3)))),lm=MT.filter(a=>t>=a).pop()||0;c.mm=mm;
 MT.forEach((a,j)=>{const u=(t-a)/1.05;if(u<=0||u>=1)return;CX.forEach((x,i)=>{if(i==0&&a>q3.pay-.1)return;alpha(clamp(u*6)*(1-P(u,.7,.3)),()=>at(x,CY-118-u*128,()=>{pc(0,0,128,44,RED,i+j%3+2,5,2);txt('INTEREST',0,1,27,O,'#fff','center',600)},(i%2?.05:-.05)))})});
 for(let i=0;i<5;i++){const k=inn(i);if(k<=0)continue;const first=i==0,start=first&&t<q3.mort-.3?1:0,mv=first?io(P(t,q3.mort-.5,.7)):1,big=first?mix(1.75,1,mv):1;let x=first?mix(960,CX[0],mv):CX[i],y=first?mix(560,CY,mv):CY;if(first&&pk){x=mix(CX[0],255,up);y=mix(CY,600,up)-Math.sin(up*Math.PI)*120}
  at(x,y,()=>pound(0,0,170),first&&pk?up*6.283:.02*Math.sin(t*2+i),k*big*(1+.05*(first?0:pulse(t,lm,.3))));if(t>q3.mort)box('pound',x-85*big,y-85*big,x+85*big,y+85*big)}
 if(pk){alpha(up,()=>{X.save();X.setLineDash([13,10]);X.lineWidth=5;X.strokeStyle=DGRN;X.beginPath();X.arc(CX[0],CY,80,0,7);X.stroke();X.restore()});stk(t,q3.that,'PAID OFF',255,735,54,{c:GRN,p:q3.stops});if(t>q3.stops)stk(t,q3.stops,'NO MORE INTEREST',255,455,40,{c:CARD,fg:DGRN,p:q3.end})}
 if(m>0)at(1080,310,()=>dayCard(0,0,'MONTH',''+mm,.82,-.012,ORG,mm>99?112:150),0,1+.05*pulse(t,lm,.25));
 if(t>q3.owed-.3&&t<q3.pay-.1)hnd(t,q3.owed-.3,'every £1 still owed, every month',1510,300,46)
 ;if(t>q3.once&&t<TC2+.6)hnd(t,q3.once,'for as long as the mortgage runs',1520,300,46)
 });LOG={sc:'C1',c};if(t<q3.lets-.1)TC(t,W.s3[0]+.2,['WHY DOES EARLY MONEY SAVE MORE?'],86,92);else if(t<q3.mort-.2)TC(t,q3.lets-.1,[['FOLLOW A SINGLE £1',HLO]],92,92);else if(t<q3.pay-.1)TC(t,q3.mort-.2,['INTEREST IS CHARGED ON WHAT’S OWED'],82,92);else if(t<q3.every-.1)TC(t,q3.pay-.1,[['PAY £1 OFF, AND ITS INTEREST STOPS',HLG]],82,92);else TC(t,q3.every-.1,[['EVERY MONTH, RIGHT TO THE END',HLG]],86,92)}
ev(W.s3[0]-.1,'whoosh',.5);ev(q3.why,'pop',.7);ev(q3.lets,'whoosh',.4);ev(q3.lets+.3,'pop',.7);ev(q3.single,'marker',.6);for(let i=1;i<5;i++)ev(q3.mort-.1+i*.12,'clink',1);MT.forEach((a,i)=>ev(a,'tick',i>8?.9:1.2));ev(q3.pay,'whoosh',.5);ev(q3.that,'thud',.6);ev(q3.stops,'pop',.8);ev(q3.end+.1,'chime',.7);
// ================= C2  counted in pennies =================
const GA=[{x:600},{x:1380}],PD=27,PC=15,PYB=822;
const PN=[[q3.t2-.5,q3.tf2+.3,235],[q3.hun-.35,q3.p3,164]];
function pgrid(t,x0,a,b,n){const k=Math.round(n*P(t,a,b-a));for(let i=0;i<k;i++)penny(x0+(i%PC)*PD+PD/2,PYB-Math.floor(i/PC)*PD,PD-2);if(k)box('pennies',x0,PYB-Math.ceil(k/PC)*PD+PD/2,x0+PC*PD,PYB+PD/2);return k}
function sC2(t){bg(t,[520,560,420,PALE],[1420,560,420,SND]);ground(862);const c={};cam(t,TC2,W.s3[1]+.4,()=>{
 const side=(j,a,who1,lab,col,v,va)=>{if(t<a)return;const x=GA[j].x-PC*PD/2,k=back(P(t,a,.4)),px=x-180;at(px,352,()=>pound(0,0,146),0,k);box('pound',px-73,279,px+73,425);arrow(px+88,352,x-22,352+0,P(t,a+.35,.35),INK,0);pop(t,a+.1,q=>at(px+4,238,()=>sticker(lab,0,0,37,1,0,col),0,q));who(t,who1,px,PYB+52,400);
  pop(t,va,q=>at(GA[j].x+4,262,()=>sticker(v,0,0,72,1,0,CARD,j?INK:DGRN,A,400,.35),0,q*(1+.05*pulse(t,va+.5,.5))))};
 side(0,TC2+.1,t>q3.tf2+.2?'ac':'aw','PAID IN MONTH 1',GRN,'£2.35 SAVED',q3.two-.1);side(1,q3.now-.1,t>q3.missed-.2?'cs':'cw','PAID AT YEAR 5',SAND,'£1.64 SAVED',q3.p3-.1);
 c.a=pgrid(t,GA[0].x-PC*PD/2,...PN[0]);c.b=pgrid(t,GA[1].x-PC*PD/2,...PN[1]);
 if(c.a)stkS(c.a+(c.a==235?' PENNIES':''),GA[0].x,904,44,{c:GRN});if(c.b)stkS(c.b+(c.b==164?' PENNIES':''),GA[1].x,904,44,{c:SAND});
 // five missed years, then the 71 pennies that never came
 if(t>q3.missed-.2&&t<q3.saves-.1){for(let i=0;i<5;i++){const a=q3.missed-.1+i*.17;pop(t,a,k=>at(1255+i*64,560,()=>{pc(0,0,58,70,CARD,i+3,5,2);txt(''+(i+1),0,2,40,A,INK);if(t>a+.25){X.lineWidth=7;X.lineCap='round';X.strokeStyle=RED;X.beginPath();X.moveTo(-22,-26);X.lineTo(22,26);X.stroke()}},0,k))}hnd(t,q3.f2,'years of work missed',1383,650,48)}
 if(t>q3.wait-.1){const k=Math.round(71*P(t,q3.wait-.1,q3.seo-q3.wait+.3)),x0=GA[1].x-PC*PD/2;c.miss=k;X.save();X.lineWidth=2.5;X.setLineDash([5,4]);X.strokeStyle=RED;for(let i=164;i<164+k;i++){X.beginPath();X.arc(x0+(i%PC)*PD+PD/2,PYB-Math.floor(i/PC)*PD,PD/2-3,0,7);X.stroke()}X.restore();box('pennies',x0,PYB-15.7*PD,x0+PC*PD,PYB);
  if(t>q3.seo-.1)stk(t,q3.seo-.1,'71p LOST',1712,470,56,{c:RED,fg:'#fff',p:q3.pence,r:-.03});if(t>q3.seo+.2)hnd(t,q3.seo+.2,'by waiting',1712,538,50)}
 });LOG={sc:'C2',c};if(t<q3.now-.1)TC(t,TC2+.15,[['WHAT £1 SAVES, PAID IN MONTH 1',HLG]],86,92);else if(t<q3.wait-.1)TC(t,q3.now-.1,['THE SAME £1, FIVE YEARS LATER'],86,92);else TC(t,q3.wait-.1,[['WAITING COST THAT £1 71p',HLO]],90,92)}
ev(TC2,'whoosh',.6);ev(TC2+.2,'pop',.6);ev(q3.two,'pop',.9);for(let i=0;i<16;i++)ev(mix(PN[0][0],PN[0][1],i/16),'clink',.8);ev(PN[0][1],'chime',.7);ev(q3.now,'pop',.7);for(let i=0;i<5;i++)ev(q3.missed+.15+i*.17,'marker',.6);for(let i=0;i<12;i++)ev(mix(PN[1][0],PN[1][1],i/12),'clink',.8);ev(q3.p3,'pop',.8);for(let i=0;i<8;i++)ev(q3.wait+i*.18,'paper',.7);ev(q3.seo,'thud',.9);
// ================= D1  is the money already there? =================
const q4=Q(4,{is:'is',all:'all',win:'winner',only:'only',if:'if',mon:'money',there:'there',often:'often',turns:'turns',bit:'bit',time:'time',say:'say',hun:'hundred',spare:'spare',payday:'payday',it2:['it',2],could:'could',mort:'mortgage',each:'each',month:'month',or:'or',wait:'wait',tin:'tin',go:['go',2],after:'after',yrs:'years',big:'big',pay:'payment',this:'this',mw:'monthly',wins:'wins',every:['every',2],work:'work',away:'away',tin2:['tin',2],sits:'sits',over:'over',saves:'saves',two:'two',th:'thousand',more:'more',so:['so',2],pat:'pattern',soon:'sooner',arr:'arrives',saves2:['saves',2],but:'but',hang:'hang',real:'real',sav:'savings',int:'interest',while2:['while',2],wait2:['wait',2],so3:['so',3],fair:'fair',race:'race'});
const DUR1=Math.ceil((W.s4[1]+.25)*30)/30,TD2=q4.it2-.45,TD3=q4.over-.4,TD4=q4.so-.4,TD5=q4.but-.45,PD_=[q4.turns,q4.bit,q4.time,q4.say-.1,q4.hun,q4.spare,q4.payday+.3];
function sD1(t){bg(t,[500,560,410,ORS],[1420,560,410,SND]);ground(846);const c={};cam(t,W.s4[0],TD2+.5,()=>{
 who(t,t<q4.win+.2||t>q4.there?'aw':'ac',290,868,520);c.a=coinsT(610,864,60,'or',190,7);if(t>W.s4[0]+.3)stk(t,W.s4[0]+.3,'£6,000',610,308,72,{c:ORG,p:q4.all});if(t<q4.only-.1)stk(t,q4.win-.2,'ALWAYS THE WINNER?',1120,470,76,{c:CARD,r:-.03,p:q4.win+.2});else stk(t,q4.there-.1,'ALREADY THERE',610,900,42,{c:GRN});
 if(t>q4.often-.35){const k=io(P(t,q4.often-.35,.6));who(t,'bc',mix(2150,1700,k),868,520,{walk:k<1?1:0,flip:0});let n=0;PD_.forEach((a,i)=>{const u=P(t,a,.45);if(u>=1)n++;else if(u>0)coins(1390,864-n*7-(1-u*u)*420,1,'or_190_7',1,{d:190,s:7,ns:1})});c.b=coinsT(1390,864,n,'or',190,7);
  const lp=PD_.filter(a=>t>=a).pop();if(lp)at(1170,420,()=>dayCard(0,0,'PAYDAY',''+Math.max(1,PD_.filter(a=>t>=a).length),.92,-.012,GRN),0,1+.06*pulse(t,lp,.35));if(t>q4.hun-.1)stk(t,q4.hun-.1,'£100 A MONTH',1390,900,42,{c:CARD,p:q4.payday})}
 });LOG={sc:'D1',c};if(t<q4.only-.1)TC(t,W.s4[0]+.15,['IS ALL AT ONCE ALWAYS BEST?'],90,92);else if(t<q4.often-.2)TC(t,q4.only-.1,[['ONLY IF THE MONEY IS THERE',HLO]],90,92);else TC(t,q4.often-.2,[['OFTEN, IT ARRIVES BIT BY BIT',HLO]],90,92)}
ev(W.s4[0]-.1,'whoosh',.5);ev(W.s4[0]+.4,'pop',.6);ev(q4.win,'pop',.7);ev(q4.only,'marker',.8);ev(q4.there,'thud',.6);ev(q4.often-.3,'whoosh',.3);PD_.forEach(a=>{ev(a+.43,'clink',1.3);ev(a,'paper',.6)});
// ================= D2  send it, or save it up =================
const GA2=geo(500,1480,478,196),GB2=geo(500,1480,872,196),TA=[q4.mort-.2,q4.month+.45],TB=[q4.wait-.1,q4.yrs-.1],LF=[[q4.mw-.1,15],[q4.mw+.25,13]];
function lane(t,G,N0,a,c,key){let g=0;const f=[];for(let k=0;k<N0;k++){const u=P(t,a+k*.07,.5);if(u>0)g++;if(u>0&&u<1)f.push([k,u])}c[key]=path(G,300-g,g>0);for(const [k,u] of f){const n=299-k,p=mid(G,n);alpha(1-P(u,.6,.4),()=>at(p[0]+u*40,p[1]-u*130,()=>rslab(0,0,38,17,n,'gr'),u*.7))}}
function dot(x,y,s=1){coins(x,y+7,1,'or_30_7',1,{d:30*s,s:7*s,ns:1})}
function sD2(t){bg(t,[420,330,300,ORS],[420,760,300,PLM],[1620,560,330,PALE]);const c={};cam(t,TD2,TD3+.5,()=>{
 TW.or_30_7||coinsT(-400,0,1,'or',30,7);
 lane(t,GA2,15,LF[0][0],c,'a');lane(t,GB2,13,LF[1][0],c,'b');
 // upper lane: one £100 coin on each of the first 60 stones
 const na=Math.floor(60*P(t,TA[0],TA[1]-TA[0]));c.na=na;const wk=t>q4.every?((t-q4.every)%1.5)/1.5*64:-9;
 for(let n=0;n<na;n++){const p=mid(GA2,n),j=Math.max(0,1-Math.abs(n-wk)/5);dot(p[0],p[1]-j*16,1+.25*j)}
 // lower lane: the tin fills, then pours at the end of year 5
 const nb=Math.floor(60*P(t,TB[0],TB[1]-TB[0])),pr=P(t,q4.big-.25,.75),y5=mid(GB2,54);c.nb=nb;const tx=350,ty=906;
 who(t,t>q4.wins?'cs':'cw',150,908,330);who(t,t>q4.wins?'bt':'bc',150,514,330);
 const jig=t>q4.tin2-.2?Math.sin(t*3)*.008:wob(t,q4.tin,9,4)*.02;X.save();X.translate(tx,ty);X.rotate(jig);X.translate(-tx,-ty);pic('box',tx,ty,222,{});
 const inT=Math.round(nb*(1-pr));for(let i=0;i<inT;i++){const r=rnd(i*13+5);r();coin(tx-64+r()*128,ty-66-Math.floor(i/10)*6-r()*4,30,i%3)}X.restore();
 if(pr>0){const landed=Math.round(60*pr);for(let i=0;i<60;i++){const u=clamp((pr*1.6-i/60*.6));if(u<=0||u>=1)continue;coin(mix(tx,y5[0],u),mix(ty-90,y5[1]-30,u)-Math.sin(u*Math.PI)*170,30,i%8)}c.pour=landed;coinsT(y5[0],y5[1]+26,Math.round(landed/5),'or',74,8.5)}
 // labels
 stk(t,TD2+.25,'£100 SENT EACH MONTH',740,226,42,{c:t>q4.wins-.1?GRN:CARD,p:q4.each});if(t>q4.or-.1)stk(t,q4.or-.1,'SAVED UP IN A TIN, THEN £6,000',1030,620,42,{c:CARD,p:q4.big});
 [[GA2,t>TA[0]],[GB2,t>TB[0]]].forEach(([G,on])=>{if(on){const A=G.pt(5,0);X.fillStyle=INK;X.fillRect(A[0]-2,A[1]+11,4,12);txt('YEAR 5',A[0],A[1]+38,27,O,INK,'center',600)}});
 [[q4.wins-.1,378,'15 MONTHS','EARLIER',GRN],[q4.wins+.5,772,'13 MONTHS','EARLIER',CARD]].forEach(([a,y,s,s2,col])=>{if(t>a)pop(t,a,k=>at(1690,y,()=>tag(0,0,320,146,[[s,62,A,DGRN],[s2,36,O,FOOT]],{c:col==GRN?'#DDF5E7':CARD,s:y%7+2}),0,k))});
 if(t>q4.work-.1&&t<TD3+.6)hnd(t,q4.work-.1,'every £100 is already saving interest',1130,538,46);if(t>q4.sits-.1)hnd(t,q4.sits-.1,'waiting…',430,646,50,-.04)
 });LOG={sc:'D2',c};if(t<q4.or-.15)TC(t,TD2+.15,['SEND EACH £100 STRAIGHT AWAY?'],86,92);else if(t<q4.this-.1)TC(t,q4.or-.15,['OR SAVE IT UP FOR FIVE YEARS?'],86,92);else TC(t,q4.this-.1,[['THIS TIME, MONTHLY WINS',HLG]],92,92)}
ev(TD2,'whoosh',.6);for(let i=0;i<14;i++)ev(mix(TA[0],TA[1],i/14),'clink',.8);ev(q4.or,'pop',.6);for(let i=0;i<14;i++)ev(mix(TB[0],TB[1],i/14),'clink',.9);ev(q4.big-.2,'whoosh',.5);for(let i=0;i<8;i++)ev(q4.big+.1+i*.07,'clink',1.1);for(let k=0;k<15;k++)ev(LF[0][0]+k*.07,'tick',1);ev(q4.wins,'chime',.9);ev(q4.wins+.5,'pop',.6);ev(q4.sits,'marker',.5);
// ================= D3  about £2,000 more =================
function sD3(t){bg(t,[640,560,420,PALE],[1300,560,400,SND]);ground(846);const c={};cam(t,TD3,TD4+.5,()=>{const D=230,S1=20,yb=872;
 who(t,'bt',300,870,500);who(t,'cs',1660,870,500);
 c.a=land(t,TD3+.25,1.15,690,yb,24,'gr',D,S1);c.b=land(t,TD3+.25,.95,1230,yb,20,'gr',D,S1);
 if(t>q4.saves-.1){const y1=tTop(yb,24,D,S1),y2=tTop(yb,20,D,S1);dash(820,y1,1344,y1,DGRN,6);pop(t,q4.saves-.1,k=>{X.fillStyle=DGRN;X.fillRect(1226,y1+3,7,(y2-y1-6)*clamp(k))});stk(t,q4.about||q4.two-.3,'ABOUT £2,000 MORE',1120,y1-72,70,{c:GRN,p:q4.more})}
 stk(t,TD3+.5,'SENT EACH MONTH',690,906,41,{c:CARD});stk(t,TD3+.6,'SAVED UP FIRST',1230,906,41,{c:CARD});
 });LOG={sc:'D3',c};TC(t,TD3+.15,['INTEREST SAVED, WHOLE MORTGAGE'],84,92)}
ev(TD3,'whoosh',.6);clinks(TD3+.25,1.15,24,1,18);ev(q4.saves,'marker',.8);ev(q4.two-.2,'chime',.8);
// ================= D4  the pattern, on the path =================
const PAT=[14108,9854,6429,3732,1612],G3=geo(110,1450,866,226);
function sD4(t){bg(t,[520,480,400,PALE],[1500,420,330,ORS]);ground(616,77);const c={p:[]};cam(t,TD4,TD5+.5,()=>{path(G3,300);pic('cot',1684,838,380,{sw:.5});
 PAT.forEach((v,i)=>{const a=i==0?q4.pat-.2:mix(q4.soon-.1,q4.arr+.2,(i-1)/3.01),x=G3.pt(i*5,3)[0]+56,n=Math.round(v/500);if(t<a)return;const yb=G3.pt(0,3.4)[1];c.p[i]=land(t,a,.5,x,yb,n,'gr',112,15);pop(t,a+.3,k=>at(x,tTop(yb,n,112,15)-52,()=>sticker(comma(v),0,0,40,1,0,CARD,DGRN),0,k*(1+.06*pulse(t,q4.saves2+i*.1,.5))));
  const A=G3.pt(i*5,0);alpha(P(t,a,.3),()=>{X.fillStyle=INK;X.fillRect(A[0]+54,A[1]+12,4,12);txt(i?'YEAR '+i*5:'MONTH 1',A[0]+56,A[1]+40,28,O,INK,'center',600)})});
 if(t>q4.soon)arrow(330+110,236,1180,470,P(t,q4.soon,1.6),INK,-30);if(t>q4.saves2-.1)hnd(t,q4.saves2-.1,'later money has less time to work',1210,300,52)
 });LOG={sc:'D4',c};if(t<q4.soon-.15)TC(t,TD4+.15,['SO HERE’S THE PATTERN'],92,92);else TC(t,q4.soon-.15,[['THE SOONER IT ARRIVES, THE MORE IT SAVES',HLG]],78,92)}
ev(TD4,'whoosh',.6);PAT.forEach((v,i)=>{const a=i==0?q4.pat-.2:mix(q4.soon-.1,q4.arr+.2,(i-1)/3.01);clinks(a,.5,Math.round(v/500),.9,7);ev(a+.45,'pop',.5)});ev(q4.saves2+.2,'chime',.6);
// ================= D5  but savings earn interest too =================
function sD5(t){bg(t,[960,560,440,SND],[1560,520,300,PALE]);ground(846);const c={};cam(t,TD5,DUR1,()=>{const tx=960,ty=870,h=440;
 who(t,t>q4.so3?'bc':'bt',330,870,520);who(t,t>q4.so3?'cs':'cw',1690,870,520);pic('box',tx,ty,h,{});const grow1=P(t,q4.sav,q4.wait2+.4-q4.sav),n=60+Math.round(4*6.9*grow1/1);
 for(let i=0;i<60;i++){const r=rnd(i*17+3);r();coin(tx-140+r()*280,ty-140-Math.floor(i/10)*13-r()*8,58,i%3)}
 const ex=Math.floor(14*grow1);c.ex=ex;for(let i=0;i<14;i++){const u=P(t,q4.sav+i*.135,.5);if(u<=0)continue;const r=rnd(i*29+7);r();const x=tx-130+r()*260,y=ty-212-Math.floor(i/7)*12;X.save();X.globalAlpha=clamp(u*3);coins(x,y-(1-u*u)*260,1,'gr_60_8',1,{d:60,s:8,ns:1});X.restore()}
 if(t>q4.int-.2)stk(t,q4.int-.2,'+ INTEREST',1350,520,60,{c:GRN,p:q4.wait2});stk(t,q4.sav-.1,'SAVINGS',tx,908,42,{c:CARD});
 if(t>q4.so3-.1)stk(t,q4.so3-.1,'IS IT A FAIR RACE?',960,282,104,{c:ORG,r:-.015+.006*Math.sin(t*3),p:q4.race})
 });LOG={sc:'D5',c};if(t<q4.real-.1)TC(t,TD5+.15,['BUT HANG ON…'],96,92);else TC(t,q4.real-.1,[['SAVINGS EARN INTEREST WHILE THEY WAIT',HLG]],80,92)}
ev(TD5,'whoosh',.6);ev(q4.real,'marker',.6);for(let i=0;i<14;i++)ev(q4.sav+.4+i*.135,'clink',1);ev(q4.int,'pop',.7);ev(q4.so3,'thud',.9);ev(q4.race,'pop',.7);
// ================= second half helpers =================
KB.big=im('k_big.png');
// the end-screen card keeps the crate's contents blue: blue means investing
const pennyAt=(x,y,d)=>X.drawImage(layer('pen'+d,d+8,d+8,()=>penny(d/2+2,d/2+2,d)),x-d/2-2,y-d/2-2);
const flat=(x,y,d)=>X.drawImage(FACE.grn,x-d/2,y-d/2,d,d);
const flyTo=(u,x0,y0,x1,y1,h=150)=>[mix(x0,x1,io(u)),mix(y0,y1,io(u))-Math.sin(u*Math.PI)*h];
const wash=(G,a,b,c)=>{if(b<=a)return;X.save();X.beginPath();X.moveTo(...G.pt(a,0));X.lineTo(...G.pt(b,0));X.lineTo(...G.pt(b,12));X.lineTo(...G.pt(a,12));X.closePath();X.globalCompositeOperation='multiply';X.fillStyle=c;X.fill();X.restore()};
const GOLD='#F2C46B';
// ================= E1  the tin becomes a savings account =================
const q5=Q(5,{fair:'fair',swap:'swap',sav:'savings',acc:'account',dec:'december',rate:'rate',two:'two',cent:'cent',so:'so',hun:'hundred',every:'every',month:'month',five:'five',yrs:'years',six:['six',2],th:'thirteen',now:'now',mort:'mortgage',look:'look',lead:'lead',t2:['two',2],count:'count',int:'interest',drops:'drops',nine:['nine',1],ninety:'ninety',still:'still',wins:'wins',half:'half',and:['and',7],there:'there',all:['all',2],once:'once',t3:['two',3],hun2:['hundred',4],shr:'shrinks',th2:['thousand',4],sev:'seventy',so2:['so',3],left:'left',diff:'difference',rates:'rates',on:'on',charges:'charges',fivep:['five',2],year:'year',pay:['pay',2],se:'sixty-eight',push:'push',four:['four',2],ninec:['nine',2],both:'both',fall:'fall',below:'below',p3:['pounds',5],rates2:['rates',2],match:'matched',hardly:'hardly',all2:['all',3]});
const TE2=q5.look-.6,TE3=q5.so2-.45,SFX=900,SFY=880,SFH=560;
const shelf=(i,n)=>{const r=Math.floor(i/20),c=Math.floor((i%20)/5),k=i%5;return [SFX-30+38+c*56,SFY-[85,229,367][r]-4-k*12]};
function sE1(t){bg(t,[900,560,440,SND],[1540,520,340,ORS]);ground(846);const c={};cam(t,W.s5[0],TE2+.5,()=>{
 const sw=io(P(t,q5.swap-.2,1)),mo=clamp(Math.floor(60*P(t,q5.hun-.1,q5.yrs+.3-q5.hun)),0,60),it=clamp(Math.floor(4.13*mo/60+1e-6),0,4),outp=P(t,q5.now+.3,1.9);c.m=mo;
 who(t,t>q5.six?'cs':'cw',300,870,500);
 if(sw<1){X.save();X.translate(-sw*200,0);alpha(1-sw,()=>{pic('box',SFX,870,420,{});for(let i=0;i<60;i++){const r=rnd(i*17+3);r();coin(SFX-135+r()*270,870-135-Math.floor(i/10)*13-r()*8,56,i%3)}});X.restore()}
 if(sw>0){X.save();X.translate((1-sw)*1100,0);pic('safe',SFX,SFY,SFH,{sw:.4});X.restore()}
 const gone=Math.round(64*clamp(outp*1.25));
 for(let i=0;i<mo;i++){if(i>=60-gone)continue;const [x,y]=shelf(i);coins(x,y,1,'or_54_12',1,{d:54,s:12,ns:1})}
 // the newest coin drops in through the door
 if(mo>0&&mo<60){const f=(60*P(t,q5.hun-.1,q5.yrs+.3-q5.hun))%1;const [x,y]=flyTo(f,SFX-330,SFY-470,SFX+60,SFY-300,60);coins(x,y,1,'or_54_12',1,{d:54,s:12,ns:1})}
 for(let i=0;i<it;i++){if(gone>60-i)continue;coins(SFX+30+i*56,SFY-367-4-62,1,'gr_54_12',1,{d:54,s:12,ns:1})}c.it=it;
 if(t<q5.hun-.25){if(t>q5.dec-.1)pop(t,q5.dec-.1,k=>at(1500,390,()=>dayCard(0,0,'DECEMBER','2026',.95,-.012,ORG,104),0,k));if(t>q5.two-.2)stk(t,q5.two-.2,'2.68% A YEAR',1500,640,84,{c:GRN,p:q5.cent});}
 else if(t<q5.now-.15){at(1470,390,()=>dayCard(0,0,'YEAR',''+Math.max(1,Math.ceil(mo/12)),.95,-.012,ORG),0,1+.05*pulse(t,q5.hun+Math.floor(mo/12)*.5,.3));
  const pot=mo>=60?6413:Math.round(100*(Math.pow(1+.0268/12,mo)-1)/(.0268/12));c.pot=pot;at(1470,650,()=>tag(0,0,420,170,[[comma(pot),104,A,mo>=60?DGRN:INK],['IN THE ACCOUNT',34,O,FOOT]],{s:6}),0,1+.05*pulse(t,q5.th,.6));if(t>q5.six-.1)stk(t,q5.six-.1,'£6,000 + £413 INTEREST',1470,806,46,{c:GRN})}
 else{const k=io(P(t,q5.now-.15,.7));X.save();X.translate((1-k)*700,0);pic('cot',1560,868,400,{sw:.5});X.restore();if(k>=1)stk(t,q5.now+.55,'£6,413 INTO THE MORTGAGE',1500,390,50,{c:ORG,p:q5.mort});
  for(let i=0;i<16;i++){const u=(t-q5.now-.35-i*.1)/.7;if(u<=0||u>=1)continue;const [x,y]=flyTo(u,SFX+100,SFY-280,1560,760,190);coins(x,y,1,(i%16>14?'gr':'or')+'_54_12',1,{d:54,s:12,ns:1})}}
 });LOG={sc:'E1',c};if(t<q5.dec-.1)TC(t,W.s5[0]+.15,[['SWAP THE TIN FOR SAVINGS',HLG]],90,92);else if(t<q5.hun-.25)TC(t,q5.dec-.1,['AVERAGE EASY-ACCESS RATE'],90,92);else if(t<q5.now-.15)TC(t,q5.hun-.25,['£100 A MONTH, FOR FIVE YEARS'],90,92);else TC(t,q5.now-.15,[['THEN ALL OF IT GOES IN',HLO]],92,92)}
ev(W.s5[0]-.1,'whoosh',.5);ev(q5.swap,'whoosh',.5);ev(q5.acc,'thud',.8);ev(q5.dec,'pop',.6);ev(q5.two,'pop',.7);for(let i=0;i<20;i++)ev(mix(q5.hun,q5.yrs+.3,i/20),'clink',.9);ev(q5.six,'pop',.6);ev(q5.th,'chime',.7);ev(q5.now-.1,'whoosh',.4);for(let i=0;i<14;i++)ev(q5.now+1+i*.1,'clink',1);
// ================= E2  both leads shrink by about half =================
const LX=[560,1400],LD=230,LS=20,LYB=868,DROP=[[q5.drops-.3,q5.ninety],[q5.shr-.2,q5.sev]];
function lead(t,j,n0,n1,a,c){const x=LX[j],[b,e]=DROP[j],u=(t-b)/(e-b)*(n0-n1),off=clamp(Math.floor(u),0,n0-n1),n=t<a+.9?land(t,a,.85,x,LYB,n0,'gr',LD,LS):n0-off;if(t>=a+.9)coinsT(x,LYB,n,'gr',LD,LS);c[j?'o':'m']=n;
 for(let k=0;k<n0-n1;k++){const v=(t-b-(k+.1)*(e-b)/(n0-n1))/.75;if(v<=0||v>=1)continue;const [x1,y1]=flyTo(v,x,LYB-(n0-k)*LS,975,700,80);alpha(1-P(v,.8,.2),()=>at(x1,y1,()=>coins(0,0,1,'gr_230_20',1,{d:LD,s:LS,ns:1}),0,1-.6*v))}
 const y0=tTop(LYB,n0,LD,LS),y1=tTop(LYB,n1,LD,LS);
 if(t>b){X.save();X.setLineDash([14,11]);X.lineWidth=5;X.strokeStyle=RED;X.lineDashOffset=-NOW*20;X.beginPath();X.ellipse(x,y0,LD/2,LD*.118,0,0,7);X.moveTo(x-LD/2,y0);X.lineTo(x-LD/2,tTop(LYB,n,LD,LS)-4);X.moveTo(x+LD/2,y0);X.lineTo(x+LD/2,tTop(LYB,n,LD,LS)-4);X.stroke();X.restore()}return [y0,y1]}
function sE2(t){bg(t,[520,560,410,PALE],[1400,560,410,PALE]);ground(846);const c={};cam(t,TE2,TE3+.5,()=>{const r=t>q5.and-.3;
 who(t,t>q5.wins?'bt':'bc',240,870,500);pic('safe',985,870,300,{sw:.4});who(t,r?'ac':'aw',1720,870,t>0?500:500);
 const [a0,a1]=lead(t,0,20,10,TE2+.3,c);const mid1=(a0+a1)/2;
 if(t<q5.drops-.2)stk(t,q5.t2-.3,'ABOUT £2,000',560,a0-78,64,{c:CARD,p:q5.count});else{stk(t,q5.ninety-.35,'ABOUT £990',560,mid1+14,64,{c:GRN,p:q5.wins})}
 stk(t,TE2+.35,'MONTHLY, AHEAD OF SAVING UP',560,908,38,{c:CARD});
 if(r){const [b0,b1]=lead(t,1,22,11,q5.all-.1,c);if(t<q5.shr-.1)stk(t,q5.t3-.3,'ABOUT £2,200',1400,b0-78,64,{c:CARD,p:q5.hun2});else stk(t,q5.sev-.15,'ABOUT £1,070',1400,(b0+b1)/2+14,64,{c:GRN,p:q5.sev});stk(t,q5.and-.1,'ALL AT ONCE, AHEAD OF MONTHLY',1400,908,38,{c:CARD})}
 if(t>q5.int-.1)stk(t,q5.int-.1,'SAVINGS INTEREST',985,500,40,{c:GRN,p:t>q5.and?q5.shr:q5.drops});
 if(t>q5.half-.3)hnd(t,q5.half-.3,'about half the lead goes',985,420,48)
 });LOG={sc:'E2',c};if(t<q5.count-.1)TC(t,TE2+.15,['HOW FAR AHEAD WAS MONTHLY?'],90,92);else if(t<q5.still-.1)TC(t,q5.count-.1,[['COUNT THE SAVINGS INTEREST',HLG]],90,92);else if(t<q5.and-.1)TC(t,q5.still-.1,[['MONTHLY STILL WINS, BY ABOUT HALF AS MUCH',HLO]],80,92);else if(t<q5.shr-.1)TC(t,q5.and-.1,['AND IF THE MONEY IS ALREADY THERE?'],88,92);else TC(t,q5.shr-.1,[['THAT LEAD SHRINKS BY ABOUT HALF, TOO',HLO]],86,92)}
ev(TE2,'whoosh',.6);clinks(TE2+.3,.85,20,1,12);ev(q5.t2,'pop',.6);DROP.forEach(([a,b],j)=>{const n=j?11:10;for(let k=0;k<n;k++)ev(a+(k+.1)*(b-a)/n+.6,'clink',1)});ev(q5.ninety+.1,'chime',.7);ev(q5.half,'marker',.7);ev(q5.and,'pop',.6);clinks(q5.all-.1,.85,22,1,12);ev(q5.t3,'pop',.6);ev(q5.sev+.1,'chime',.6);
// ================= E3  what is left: the gap between two rates, in pennies =================
const P3={d:21,c:25,yb:846,x:[250,1060]};
function pg3(x0,a,b,y=P3.yb){for(let i=a;i<b;i++)pennyAt(x0+(i%25)*21+10.5,y-Math.floor(i/25)*21-10.5,20);if(b>a)box('pennies',x0,y-Math.ceil(b/25)*21,x0+525,y-Math.floor(a/25)*21)}
function sE3(t){bg(t,[520,620,420,'rgba(235,160,140,.34)'],[1330,620,420,PALE]);ground(852);const c={};cam(t,TE3,W.s5[1]+.4,()=>{
 const a=Math.round(500*P(t,q5.fivep-.4,1.1)),g=t<q5.push?268*P(t,q5.pay-.2,1.3):t<q5.rates2?mix(268,459,P(t,q5.four-.2,q5.ninec-q5.four+.5)):mix(459,500,P(t,q5.rates2-.1,q5.match-q5.rates2+.3)),b=Math.round(g);c.a=a;c.b=b;
 pic('cot',312,372,190,{sw:.5});pic('safe',1100,372,190,{sw:.4});
 stk(t,q5.diff-.3,'MORTGAGE: 5%',655,t<q5.charges-.1?300:246,54,{c:CARD,p:q5.rates});stk(t,q5.diff+.2,t<q5.four-.22?'SAVINGS: 2.68%':t<q5.match-.1?'SAVINGS: 4.59%':'SAVINGS: 5%',1460,t<q5.charges-.1?300:246,54,{c:CARD,p:t<q5.push?q5.rates:t<q5.rates2?q5.ninec:q5.match});
 if(t>q5.charges-.1)stk(t,q5.charges-.1,'CHARGES £5.00',655,340,58,{c:RED,fg:'#fff',p:q5.fivep});if(t>q5.pay-.2)stk(t,q5.pay-.2,'PAYS £'+(b/100).toFixed(2),1460,340,58,{c:GRN,p:q5.se});
 pg3(P3.x[0],0,a);if(t>q5.pay-.2){X.save();X.lineWidth=2;X.setLineDash([4,4]);X.strokeStyle=RED;X.beginPath();for(let i=b;i<500;i++){const x=P3.x[1]+(i%25)*21+10.5,y=P3.yb-Math.floor(i/25)*21-10.5;X.moveTo(x+8,y);X.arc(x,y,8,0,7)}X.stroke();X.restore()}pg3(P3.x[1],0,b);
 if(t>q5.se+.3&&t<q5.push-.1)stk(t,q5.se+.3,'£2.32 GAP',1745,520,54,{c:RED,fg:'#fff',r:-.03});
 if(t>q5.both-.1){const z=t>q5.match+.3;[['MONTHLY’S LEAD',z?'NEARLY £0':'ABOUT £180',q5.both-.1],['ALL AT ONCE’S LEAD',z?'NEARLY £0':'ABOUT £130',q5.fall]].forEach(([h,v,a],i)=>pop(t,a,k=>at(1738,500+i*190,()=>tag(0,0,286,140,[[h,30,O,FOOT],[v,54,A,z?INK:DGRN]],{s:i+4}),0,k*(1+.05*pulse(t,z?q5.match+.3:q5.p3,.5)))))}
 });LOG={sc:'E3',c};if(t<q5.on-.1)TC(t,TE3+.15,['SO WHAT’S LEFT IS THE RATE GAP'],88,92);else if(t<q5.push-.1)TC(t,q5.on-.1,[['£100 FOR ONE YEAR, IN PENNIES',HLO]],90,92);else if(t<q5.rates2-.25)TC(t,q5.push-.1,['PAY SAVERS MORE, AND THE GAP CLOSES'],84,92);else TC(t,q5.rates2-.25,[['MATCH THE RATES: TIMING HARDLY MATTERS',HLG]],82,92)}
ev(TE3,'whoosh',.6);ev(q5.diff-.2,'pop',.6);ev(q5.diff+.3,'pop',.6);for(let i=0;i<12;i++)ev(q5.fivep-.3+i*.09,'clink',.8);for(let i=0;i<12;i++)ev(q5.pay-.1+i*.1,'clink',.8);ev(q5.se+.35,'thud',.7);for(let i=0;i<14;i++)ev(mix(q5.four-.1,q5.ninec+.4,i/14),'clink',.8);ev(q5.both,'pop',.7);ev(q5.fall+.1,'pop',.7);for(let i=0;i<5;i++)ev(q5.rates2+i*.15,'clink',.9);ev(q5.match+.35,'chime',.6);
// ================= F1  10% of what is owed: one tower in ten =================
const q6=Q(6,{now:'now',two:'two',cat:'catches',lim:'limit',dur:'during',many:'many',allow:'allow',ten:'ten',year:'year',on:'on',tw:'twenty',pds:'pounds',so:'so',six:'six',fits:'fits',room:'room',but:'but',pays:'pays',tf:'twenty-five',once:'once',five:'five',over:'over',line:'line',part:'part',chg:'charged',at:['at',2],three:'three',every:'every',th:['thousand',5],costs:'costs',thirty:'thirty',so2:['so',2],hun:'hundred',fifty:'fifty',mon:'monthly',count:'count',same:'same',too:'too',and:['and',3],ch:'charge',cancel:'cancel',sav:'saving',needs:'needs',cing:'counting'});
const TF2=q6.so-.45,TF3=q6.at-.45,TF4=q6.mon-.45;
function sF1(t){bg(t,[560,560,420,SND],[1420,560,400,ORS]);ground(846);const c={};cam(t,W.s6[0],TF2+.5,()=>{const k1=t>q6.cat+.7;
 if(t<q6.dur-.3){const o=io(P(t,q6.dur-.9,.6));X.save();X.translate(-o*1400,0);who(t,'clerk',960,870,540);pic('gate',400,868,360,{sw:.6});pic('gate',1520,868,360,{sw:.6});[[400,'1','A LIMIT',q6.cat-.3,q6.lim],[1520,'2','THE PATH',q6.cat,99]].forEach(([x,n,s,a,p],i)=>{pop(t,a,k=>at(x,390,()=>tag(0,0,230,190,[['CATCH',44,O,FOOT],[n,112,A,INK]],{s:i+3}),.012*Math.sin(t*2.4+i*2),k*(1+.07*pulse(t,p,.6))))});X.restore()}
 if(t>q6.dur-.55){const u=(t-q6.dur+.45)/1.5*10;c.tw=0;for(let i=0;i<10;i++){const f=clamp(u-i);if(f<=0)continue;const x=300+i*125,lit=i==9&&t>q6.ten-.1;const up=lit?18*pulse(t,q6.ten,.5):0;alpha(f*(t>q6.ten-.1&&!lit?.62:1),()=>coinsT(x,868-up-(1-f)*(1-f)*160,20,lit?'or':'gy',110,14));c.tw++}
  who(t,'clerk',1740,870,500);
  if(t>q6.many-.2&&t<q6.allow)stk(t,q6.many-.2,'£200,000 OWED',860,410,66,{c:CARD});if(t>=q6.allow)stkS('£200,000 OWED',800,410,66,{c:CARD});
  if(t>q6.ten-.1)stk(t,q6.ten-.1,'10%',1425,490,62,{c:ORG,p:q6.year});if(t>q6.tw-.2)stk(t,q6.tw-.2,'£20,000 A YEAR',1390,370,62,{c:ORG,p:q6.pds,r:-.015});if(t>q6.tw+.4)hnd(t,q6.tw+.4,'one tower in ten',1180,490,48)}
 });LOG={sc:'F1',c};if(t<q6.dur-.55)TC(t,W.s6[0]+.15,[['NOW, TWO CATCHES',HLO]],100,98);else if(t<q6.ten-.1)TC(t,q6.dur-.5,['MANY FIXED DEALS HAVE A YEARLY LIMIT'],84,92);else TC(t,q6.ten-.1,[['OFTEN, 10% OF WHAT’S OWED',HLO]],90,92)}
ev(W.s6[0]-.1,'whoosh',.5);ev(q6.cat-.2,'thud',.7);ev(q6.cat+.1,'thud',.7);ev(q6.lim,'pop',.6);ev(q6.dur-.7,'whoosh',.4);for(let i=0;i<10;i++)ev(q6.dur-.3+i*.15,'clink',1.1);ev(q6.ten,'pop',.8);ev(q6.tw-.1,'thud',.7);
// ================= F2  £25,000 against the line =================
const FX=640,FD=300,FS=23,FY=868,OVER=q6.five-.15;
function sF2(t){bg(t,[640,540,430,ORS],[1440,560,390,t>OVER?'rgba(235,160,140,.4)':SND]);ground(846);const c={};cam(t,TF2,TF3+.5,()=>{const big=t>q6.but-.3,L=tTop(FY,20,FD,FS);
 const n0=big?0:land(t,q6.six-.3,.8,FX,FY,6,'or',FD,FS);if(!big)c.six=n0;
 if(big){const o=io(P(t,q6.but-.3,.5));if(o<1)alpha(1-o,()=>coinsT(FX-o*300,FY,6,'or',FD,FS));
  const inx=io(P(t,q6.but-.2,1.45)),bx=mix(2250,1290,inx),a=q6.tf-.05,d=q6.once+.45-a,u=(t-a)/d*25,k=clamp(Math.floor(u),0,25);c.n=k;
  // 25 coins ride in the barrow, then hop across one by one
  const wb=inx<1?Math.sin(t*22)*3:0;X.save();X.translate(0,wb);pic('barrow',bx,868,330,{sw:.5});X.restore();for(let i=0;i<25-Math.min(25,Math.ceil(u>0?u:0));i++)coins(bx-205+(i%5)*72,868-292-Math.floor(i/5)*17+wb+(i%5)*3,1,'or_90_17',1,{d:90,s:17,ns:1});
  coinsT(FX,FY,k,'or',FD,FS,{k:i=>(t>OVER&&i>=20?'rd':'or')+'_300_23'});if(u>0&&k<25){const f=u-k,[x,y]=flyTo(f,bx-60,540,FX,FY-k*FS,90);coins(x,y,1,'or_300_23',1,{d:FD,s:FS,ns:1})}
  if(t>OVER){const p=pulse(t,q6.over,.5);stk(t,OVER,'£5,000 OVER',1060,L-92,72,{c:RED,fg:'#fff',p:q6.over});if(t>q6.chg-.5)stk(t,q6.chg-.5,'THIS PART CAN BE CHARGED',1545,L-92,44,{c:CARD,fg:RED})}}
 X.save();X.setLineDash([18,12]);X.lineWidth=9;X.lineCap='round';X.strokeStyle=INK;X.lineDashOffset=-t*16;X.beginPath();X.moveTo(300,L);X.lineTo(FX-FD/2-12,L);X.moveTo(FX+FD/2+12,L);X.lineTo(850,L);X.stroke();X.beginPath();X.ellipse(FX,L,FD/2,FD*.118,0,0,Math.PI);X.stroke();if(!(c.n>19)){X.beginPath();X.ellipse(FX,L,FD/2,FD*.118,0,Math.PI,7);X.stroke()}X.restore();
 stkS('LIMIT: ABOUT £20,000',1090,L+6,56,{c:CARD});
 if(!big){stk(t,q6.six-.1,'£6,000 FITS',FX+380,770,64,{c:GRN,p:q6.fits});if(t>q6.room-.6)hnd(t,q6.room-.6,'plenty of room',FX,560,54);who(t,t>q6.fits?'ac':'aw',1560,870,500)}
 else if(t>q6.tf-.1)stk(t,q6.tf-.1,'£25,000 AT ONCE',FX,908,50,{c:ORG,p:q6.once});
 });LOG={sc:'F2',c};if(t<q6.but-.3)TC(t,TF2+.15,['£6,000 AGAINST THE LIMIT'],92,92);else if(t<OVER)TC(t,q6.but-.3,['WHAT ABOUT £25,000, ALL AT ONCE?'],90,92);else TC(t,OVER,[['£5,000 GOES OVER THE LINE',HLO]],92,92)}
ev(TF2,'whoosh',.6);clinks(q6.six-.3,.8,6,1.2);ev(q6.fits,'pop',.7);ev(q6.room-.5,'marker',.6);ev(q6.but-.2,'whoosh',.4);ev(q6.pays-.3,'paper',1.5);ev(q6.pays+.1,'paper',1.5);ev(q6.pays+.45,'thud',.5);for(let i=0;i<25;i+=1)if(i%2==0)ev(q6.tf-.05+(q6.once+.5-q6.tf)*(i+1)/25,'clink',1.1);ev(OVER+.05,'thud',1);ev(q6.chg-.4,'pop',.7);
// ================= F3  3% of £5,000, coin by coin =================
const GX=[370,665,960,1255,1550],GC=26,GY3=842,PK=[[0,9],[1,9],[2,9]];
function sF3(t){bg(t,[960,600,520,'rgba(235,160,140,.36)']);ground(862);const c={up:0};cam(t,TF3,TF4+.5,()=>{
 GX.forEach((x,g)=>{const a=TF3+.2+g*.12,n=Math.round(100*P(t,a,.7)),x0=x-130;const la=q6.th-.3+g*(q6.thirty+.1-q6.th)/5,sel=t>q6.three-.1;
  for(let i=0;i<n;i++){const cx=i%10,r=Math.floor(i/10),pk=r==9&&cx<3;const y=GY3-r*GC-13,X0=x0+cx*GC+13;if(pk&&sel){const j=g*3+cx,u=P(t,la+cx*.09,.7);if(u>=1)c.up++;const tx=960+(j-7)*78,ty=430,z=mix(GC,76,io(u));if(u<=0){flat(X0,y,24);X.lineWidth=3.5;X.strokeStyle=RED;X.beginPath();X.arc(X0,y,13,0,7);X.stroke()}else{X.save();X.lineWidth=2;X.setLineDash([4,3]);X.strokeStyle=RED;X.beginPath();X.arc(X0,y,10,0,7);X.stroke();X.restore();flat(mix(X0,tx,io(u)),mix(y,ty,io(u)),z-2);if(u>=1){X.lineWidth=5;X.strokeStyle=RED;X.beginPath();X.arc(tx,ty,36,0,7);X.stroke()}}}else flat(X0,y,24)}
  if(n)box('grid',x0,GY3-Math.ceil(n/10)*GC,x0+260,GY3);stk(t,a+.2,'£1,000',x,902,44,{c:RED,fg:'#fff'});if(t>la)stk(t,la,'£30',x,528,46,{c:CARD,fg:RED})});
 if(t>q6.three-.1&&t<q6.hun-.2)stk(t,q6.three-.1,'3 IN EVERY 100',960,310,70,{c:CARD,fg:RED,p:q6.every});if(t>q6.hun-.2)stk(t,q6.hun-.2,'5 × £30 = £150 CHARGE',960,300,92,{c:RED,fg:'#fff',p:q6.fifty});
 if(c.up<15&&t<q6.th-.3)hnd(t,TF3+.5,'the £5,000 over the line',960,430,52)
 });LOG={sc:'F3',c};TC(t,TF3+.15,[['AN EXAMPLE CHARGE: 3% OF THE EXTRA',HLO]],86,92)}
ev(TF3,'whoosh',.6);for(let i=0;i<10;i++)ev(TF3+.3+i*.1,'clink',.9);ev(q6.three,'pop',.7);for(let g=0;g<5;g++)for(let i=0;i<3;i++)ev(q6.th+.2+g*(q6.thirty+.1-q6.th)/5+i*.09,'clink',1);ev(q6.hun,'thud',1);
// ================= F4  monthly counts too; the charge next to the saving =================
function sF4(t){bg(t,[420,560,370,ORS],[1300,540,440,PALE]);ground(846);const c={};cam(t,TF4,W.s6[1]+.4,()=>{const x=430,D=230,s=8.4,L=tTop(868,50,D,s);c.n=land(t,q6.count-.2,.9,x,868,3,'or',D,s);
 X.save();X.setLineDash([14,11]);X.lineWidth=6;X.strokeStyle=INK;X.lineDashOffset=-t*18;X.beginPath();X.ellipse(x,L,D/2,D*.118,0,0,7);X.moveTo(x-D/2,L);X.lineTo(x-D/2,836);X.moveTo(x+D/2,L);X.lineTo(x+D/2,836);X.stroke();X.restore();
 stkS('LIMIT: £20,000 A YEAR',x,L-66,44,{c:CARD});stk(t,q6.count,'12 × £100 = £1,200',x,908,44,{c:ORG,p:q6.same});if(t<q6.and-.2)who(t,'bc',t<0?0:780,870,480);
 if(t<q6.and-.2)for(let i=0;i<12;i++){const u=P(t,TF4+.5+i*.13,.6);if(u>0&&u<1){const [X1,Y1]=flyTo(u,800,560,x,820,170);coins(X1,Y1,1,'or_60_8',1,{d:60,s:8,ns:1})}}
 if(t>q6.and-.3){const g=io(P(t,q6.ch-.3,1.4)),x0=800,w=1014*g;pop(t,q6.and-.3,k=>alpha(k,()=>{pc(1310,560,1120,500,CARD,8,10,4);box('sheet',750,310,1870,810)}));
  if(g>0){X.save();X.beginPath();X.rect(x0,400,w,120);X.fillStyle=GRN;X.fill();tex();X.fillStyle='#14633f44';for(let i=0;i<w;i+=40.56)X.fillRect(x0+i,400,2,120);X.restore();const gl=((t%3)/3)*1300-120;X.save();X.beginPath();X.rect(x0,400,w,120);X.clip();X.fillStyle='#ffffff55';X.fillRect(x0+gl,400,70,120);X.restore()}
  c.bar=Math.round(1014*g);if(g>=1)txt('£50,686 LESS INTEREST',x0,370,44,A,DGRN,'left');else txt('THE SAVING',x0,370,44,A,DGRN,'left');
  if(t>q6.ch-.2){X.fillStyle=RED;X.fillRect(x0,600,3,120);alpha(P(t,q6.ch-.1,.3),()=>{txt('£150 CHARGE',x0+110,660,64,A,RED,'left')});arrow(x0+98,660,x0+18,660,P(t,q6.ch,.4),RED,0)}
  if(t>q6.sav)txt('both drawn to the same scale',1310,772,40,V,INK,'center',700)}
 });LOG={sc:'F4',c};if(t<q6.and-.3)TC(t,TF4+.15,['MONTHLY PAYMENTS COUNT TOWARDS IT, TOO'],80,92);else TC(t,q6.and-.3,[['THE CHARGE, NEXT TO THE SAVING',HLG]],88,92)}
ev(TF4,'whoosh',.6);for(let i=0;i<12;i++)ev(TF4+1+i*.13,'clink',.9);ev(q6.count,'pop',.6);ev(q6.and-.2,'whoosh',.3);for(let i=0;i<8;i++)ev(q6.ch-.2+i*.16,'paper',1);ev(q6.ch+.1,'marker',.8);ev(q6.cing,'chime',.6);
// ================= G1  fewer stones, or cheaper stones =================
const q7=Q(7,{second:'second',hap:'happens',path:'path',far:'far',every:'every',stone:'stone',cost:'cost',same:'same',fewer:'fewer',them:'them',saved:'saved',four:'fourteen',hun:'hundred',but:'but',lend:'lender',way:'way',keep:'keep',three:'three',stones:'stones',make:'make',each:'each',cheap:'cheaper',here:"here's",one:['one',3],pay:'payment',over:'overpayment',sh:'shaves',off:'off',tf:'thirty-five',pds:['pounds',2],so:['so',2],month:'month',easier:'easier',but2:['but',2],path2:['path',2],long:'long',sav:'saving',f2:'four',half:'half',th:['thousand',2],same2:['same',2],six:'six',day:'day',less:'less',third:'third',many:'many',keep2:['keep',2],date:'date',unless:'unless',asked:'asked'});
const TG3=q7.here-.45,TG4=q7.but2-.45,G5=geo(80,1440,872,246),REF=q7.keep-.2;
function sG1(t){bg(t,[520,460,400,t>q7.but?SND:PALE],[1560,430,360,ORS]);ground(600,77);const c={};cam(t,W.s7[0],TG3+.5,()=>{const la=q7.fewer-.7;let g=0;const f=[];for(let k=0;k<17;k++){const u=P(t,la+k*.07,.55);if(u>0)g++;if(u>0&&u<1)f.push([k,u])}
 let back0=0;if(t>REF)for(let k=0;k<17;k++){const u=P(t,REF+(16-k)*.06,.45);if(u>=1)back0++;else if(u>0)f.push([k,1-u])}
 const N=300-g+back0;c.n=N;path(G5,N,N<300);for(const [k,u] of f){const n=299-k,p=mid(G5,n);alpha(t>REF?1:1-P(u,.7,.3),()=>at(p[0]+u*50,p[1]-u*210,()=>rslab(0,0,50,22,n,t>REF?'st':'gr'),u*.6))}
 const wk=P(t,q7.make-.1,q7.cheap+.3-q7.make);if(wk>0){wash(G5,0,25*wk,'#FFD98E');c.w=wk}
 const sl=t>la+1?io(P(t,la+1.2,.8))*(1-io(P(t,REF,.8))):0;pic('cot',1676-72*sl,846,388,{sw:.5});
 who(t,'clerk',300,612,330);
 [[0,'TODAY'],[5,'YEAR 5'],[10,'YEAR 10'],[15,'YEAR 15'],[20,'YEAR 20'],[25,'YEAR 25']].forEach(([y,s],i)=>{const A=G5.pt(y,0);X.fillStyle=INK;X.fillRect(A[0]-2,A[1]+12,4,14);txt(s,A[0]+(i==5?-12:i?0:12),A[1]+44,30,O,INK,'center',600)});
 if(t>q7.path-.3&&t<q7.every-.1)stk(t,q7.path-.3,'WHAT DOES THE LENDER CHANGE?',880,330,66,{c:CARD,r:.008*Math.sin(t*3)});
 else if(t<q7.but-.2){if(t>q7.every-.1)stk(t,q7.every-.1,'EVERY STONE: £1,169.18',790,t>q7.saved-.1?240:300,60,{c:CARD,p:q7.same});if(t>q7.fewer-.1)stk(t,q7.fewer-.1,'17 FEWER STONES',790,t>q7.saved-.1?350:410,60,{c:GRN,p:q7.them});if(t>q7.saved-.1)stk(t,q7.saved-.1,'£14,108 LESS INTEREST',790,466,64,{c:CARD,fg:DGRN,p:q7.hun})}
 else{if(t<q7.keep-.1)stk(t,q7.but-.1,'OR ANOTHER WAY…',790,360,84,{c:ORG,p:q7.way,r:.01*Math.sin(t*3)});else{stk(t,q7.keep-.1,'ALL 300 STONES STAY',790,300,66,{c:CARD,p:q7.stones});if(t>q7.make-.1)stk(t,q7.make-.1,'EACH ONE CHEAPER',790,420,66,{c:GOLD,p:q7.cheap})}}
 });LOG={sc:'G1',c};if(t<q7.far-.3)TC(t,W.s7[0]+.15,[['CATCH 2: WHAT HAPPENS TO THE PATH',HLO]],84,92);else if(t<q7.but-.1)TC(t,q7.far-.3,['SO FAR: A SHORTER PATH'],92,92);else TC(t,q7.but-.1,[['THE OTHER WAY: CHEAPER STONES',HLO]],90,92)}
ev(W.s7[0]-.1,'whoosh',.5);ev(q7.path-.2,'pop',.6);ev(q7.every,'pop',.6);for(let k=0;k<17;k++)ev(q7.fewer-.5+k*.07,'tick',1);ev(q7.fewer,'pop',.6);ev(q7.saved,'pop',.6);ev(q7.hun,'chime',.6);ev(q7.but,'marker',.8);for(let k=0;k<17;k+=2)ev(REF+.35+k*.06,'tick',1);ev(q7.stones,'thud',.6);for(let i=0;i<6;i++)ev(q7.make+i*.17,'paper',1);ev(q7.cheap,'pop',.7);
// ================= G2  one stone, cut to scale (1 px = £1) =================
function sG2(t){bg(t,[900,560,470,SND],[1640,560,300,PALE]);ground(846);const c={};cam(t,TG3,TG4+.5,()=>{const x0=370,y0=470,w=1169,h=300,cut=q7.sh-.1,u=P(t,cut,.55),f=io(P(t,cut+.55,.8)),cx=x0+1134;c.cut=35;who(t,t>q7.so?'bt':'bc',190,870,480);
 const part=(a,b,dx,dy,r)=>{X.save();X.translate(x0+a+dx,y0+dy);X.rotate(r||0);X.save();sh(20,11);X.fillStyle='#7c7264';X.fillRect(0,0,b-a,h+16);X.restore();X.drawImage(KB.big,a,0,b-a,h,0,0,b-a,h);X.fillStyle='#5d5344';X.fillRect(0,h,b-a,16);X.strokeStyle='#ffffff99';X.lineWidth=3;X.strokeRect(1.5,1.5,b-a-3,h-3);X.restore()};
 pop(t,TG3+.2,k=>at(960,620,()=>{X.translate(-960,-620);if(u<1)part(0,w,0,0);else{part(0,1134,0,0);part(1134,1169,f*130,f*70,f*.22)}},0,k));box('stone',x0,y0,x0+1134,y0+h+16);
 const gl=((t%3.4)/3.4)*1500-150;X.save();X.beginPath();X.rect(x0,y0,1134,h);X.clip();X.fillStyle='#fff6dd44';X.fillRect(x0+gl,y0,80,h);X.restore();
 if(u>0&&u<1){X.save();X.setLineDash([16,10]);X.lineWidth=7;X.strokeStyle=RED;X.beginPath();X.moveTo(cx,y0-22);X.lineTo(cx,y0-22+(h+60)*u);X.stroke();X.restore()}
 stk(t,q7.one,'ONE PAYMENT: £1,169.18',930,t>q7.so-.1?270:360,74,{c:CARD,p:q7.pay});if(t>q7.so-.1)stk(t,q7.so-.1,'NOW £1,134.10',930,390,84,{c:GOLD,p:q7.month});
 if(t>q7.tf-.3)stk(t,q7.tf-.3,'£35.08 OFF',1690,400,62,{c:GRN,p:q7.pds});if(t>q7.easier-.5)hnd(t,q7.easier-.5,'every month, a little easier',960,864,54)
 });LOG={sc:'G2',c};if(t<q7.so-.1)TC(t,TG3+.15,['ONE STONE, DRAWN TO SCALE'],92,92);else TC(t,q7.so-.1,[['A LITTLE LESS TO PAY, EVERY MONTH',HLG]],88,92)}
ev(TG3,'whoosh',.6);ev(TG3+.35,'thud',.8);ev(q7.one,'pop',.6);for(let i=0;i<4;i++)ev(q7.sh-.05+i*.13,'marker',1.2);ev(q7.off+.4,'thud',.5);ev(q7.tf-.2,'pop',.7);ev(q7.so,'pop',.7);ev(q7.easier-.4,'marker',.6);
// ================= G3  same £6,000, less than a third of the saving =================
const GA6=geo(60,1130,500,176),GB6=geo(60,1130,866,176),TGE=q7.many-.35;
function sG3(t){bg(t,[560,400,350,PALE],[560,780,350,SND],[1500,560,380,ORS]);const c={};cam(t,TG4,W.s7[1]+.4,()=>{path(GA6,283,1);path(GB6,300);wash(GB6,0,25,'#FFD98E');
 stkS('SHORTER PATH',226,276,46,{c:GRN});hnd(t,TG4+.2,'same £1,169.18, for 283 months',740,276,44);stk(t,TG4+.2,'CHEAPER STONES',246,640,46,{c:GOLD,p:q7.path2});hnd(t,q7.long-.3,'£1,134.10, for all 300 months',760,640,44);
 const a1=TG4+.35,a2=q7.sav-.1,D=150,s=9.5;c.a=land(t,a1,.8,1290,512,28,'gr',D,s);c.b=land(t,a2,.5,1290,878,9,'gd',D,s);
 pop(t,a1+.5,k=>at(1570,400,()=>tag(0,0,330,150,[['£14,108',88,A,DGRN],['INTEREST SAVED',32,O,FOOT]],{s:3}),0,k));pop(t,q7.f2-.2,k=>at(1570,745,()=>tag(0,0,330,150,[['£4,521',88,A,ORT],['INTEREST SAVED',32,O,FOOT]],{s:4}),0,k*(1+.05*pulse(t,q7.half,.5))));
 // three of the small towers still do not reach the big one
 if(t>q7.less-.3&&t<TGE)for(let j=0;j<3;j++)pop(t,q7.less-.3+j*.28,k=>{const y=512-j*9*s,yy=y-9*s;X.save();X.globalAlpha=clamp(k);X.setLineDash([10,7]);X.lineWidth=5;X.strokeStyle=ORT;X.strokeRect(1290-D/2-10,yy-18+3,D+20,9*s-6);X.restore();txt(''+(j+1),1290-D/2-34,yy+9*s/2-18,38,A,ORT)});
 if(t>TGE){const k=io(P(t,TGE,.7));who(t,'clerk',mix(2150,1822,k),880,400,{walk:k<1?1:0});if(t>q7.keep2-.1)stk(t,q7.keep2-.1,t>q7.asked-.1?'…UNLESS ASKED':'END DATE STAYS PUT',1530,905,44,{c:t>q7.asked-.1?ORG:CARD,p:t>q7.asked-.1?q7.asked:q7.date})}
 else who(t,'aw',1835,640,360)
 });LOG={sc:'G3',c};if(t<q7.same2-.1)TC(t,TG4+.15,['THE PATH IS JUST AS LONG'],90,92);else if(t<TGE)TC(t,q7.same2-.1,[['SAME £6,000, UNDER A THIRD OF THE SAVING',HLO]],78,92);else TC(t,TGE,['MANY LENDERS KEEP THE END DATE'],88,92)}
ev(TG4,'whoosh',.6);clinks(TG4+.35,.8,28,.9,14);ev(TG4+.9,'pop',.6);clinks(q7.sav-.1,.5,9,1.1,9);ev(q7.f2,'pop',.8);ev(q7.same2,'marker',.7);for(let j=0;j<3;j++)ev(q7.less-.2+j*.28,'pop',.7);ev(TGE+.1,'whoosh',.3);ev(q7.keep2,'pop',.6);ev(q7.asked,'chime',.6);
// ================= H  the honest limits =================
const q8=Q(8,{honest:'honest',lim:'limits',five:'five',cent:'cent',tf:'twenty-five',ex:'example',real:'real',short:'shorter',and:'and',dec:'december',six:'six',at:'at',six2:['six',2],all:'all',big:'bigger',same:'same',order:'order',weve:"we've",tax:'tax',int:'interest',lim2:['limits',2],chg:'charges',lend:'lender',lend2:['lender',2],and3:['and',3],paid:'paid',hard:'hard',back:'back',mh:'moneyhelper',keep:'keeping',three:['three',2],mon:'months',res:'reserve',first:'first'});
const TH2=q8.and-.45,TH3=q8.weve-.45,TH4=q8.and3-.45;
function sH1(t){bg(t,[520,460,400,SND],[1560,430,360,ORS]);ground(600,77);const c={};cam(t,W.s8[0],TH2+.5,()=>{path(G5,300);pic('cot',1676,846,388,{sw:.5});
 const a=q8.real-.1;if(t<a)wash(G5,0,25*P(t,q8.five-.1,q8.ex-q8.five),'#FFC27A');else{const k=P(t,a,.8);wash(G5,0,mix(25,5,io(k)),'#FFC27A');c.h=io(k)}
 [[0,'TODAY'],[5,'YEAR 5'],[10,'YEAR 10'],[15,'YEAR 15'],[20,'YEAR 20'],[25,'YEAR 25']].forEach(([y,s],i)=>{const A=G5.pt(y,0);X.fillStyle=INK;X.fillRect(A[0]-2,A[1]+12,4,14);txt(s,A[0]+(i==5?-12:i?0:12),A[1]+44,30,O,INK,'center',600)});
 who(t,t>a+.5?'cs':'cw',mix(150,1280,t<a?P(t,q8.five,q8.ex-q8.five):1-io(P(t,a,1))*.68),612,250,{walk:(t>q8.five&&t<q8.ex)||(t>a&&t<a+1)?1:0});
 if(t<a){if(t>q8.cent-.3)stk(t,q8.cent-.3,'5% FOR 25 YEARS: AN EXAMPLE',760,262,62,{c:CARD,p:q8.ex})}else{stk(t,a+.5,'A FIVE-YEAR FIX: 60 STONES OF 300',960,262,60,{c:ORG,p:q8.short})}
 });LOG={sc:'H1',c};if(t<q8.real-.1)TC(t,W.s8[0]+.15,[['THE HONEST LIMITS',HLO]],100,98);else TC(t,q8.real-.1,['REAL FIXED DEALS ARE MUCH SHORTER'],88,92)}
ev(W.s8[0]-.1,'whoosh',.5);ev(q8.cent-.2,'pop',.6);for(let i=0;i<8;i++)ev(mix(q8.five,q8.ex,i/8),'paper',.9);ev(q8.real,'whoosh',.3);ev(q8.real+.5,'pop',.7);
const H5=[14108,11903,9854],H6=[19429,16173,13181];
function sH2(t){bg(t,[500,560,400,PALE],[1400,560,420,ORS]);ground(846);const c={n:[]};cam(t,TH2,TH3+.5,()=>{H5.forEach((v,i)=>{const x=500+i*520,a=TH2+.25+i*.15,b=q8.six2-.1+i*.22,n5=Math.round(v/500),n6=Math.round(H6[i]/500),D=180,s=11.5;who(t,[t>q8.big?'ac':'aw',t>q8.big?'bt':'bc','cw'][i],x-190,870,400);let n=Math.round(n5*P(t,a,.6));const u=P(t,b,.9);n=t>b?n5+Math.round((n6-n5)*u):n;c.n[i]=n;coinsT(x,868,n,'gr',D,s,{k:q=>(q>=n5?'gd':'gr')+'_180_11.5'});const val=Math.round(mix(v,H6[i],out(u)));c['v'+i]=val;if(t>a+.4)pop(t,a+.4,k=>at(x,tTop(868,n,D,s)-64,()=>sticker(comma(val),0,0,60,1,0,CARD,DGRN),0,k*(1+.05*pulse(t,q8.big+i*.1,.5))));stkS(['ALL AT ONCE','EACH MONTH','AFTER 5 YEARS'][i],x,906,38,{c:CARD})});const s6=t>q8.six2-.1;stk(t,s6?q8.six2-.1:TH2+.4,s6?'AT 6%':'AT 5%',1340,262,70,{c:s6?ORG:CARD});
 });LOG={sc:'H2',c};if(t<q8.six2-.2)TC(t,TH2+.15,['IN DECEMBER, THE AVERAGE WAS NEARER 6%'],82,92);else TC(t,q8.six2-.2,[['AT 6%, ALL THREE SAVE MORE',HLG]],92,92)}
ev(TH2,'whoosh',.6);for(let i=0;i<14;i++)ev(TH2+.3+i*.07,'clink',.9);for(let i=0;i<14;i++)ev(q8.six2+i*.1,'clink',1);ev(q8.big+.1,'chime',.6);
function sH3(t){bg(t,[480,560,390,SND],[1380,560,430,'rgba(235,160,140,.34)']);ground(846);const c={};cam(t,TH3,TH4+.5,()=>{pic('safe',480,870,470,{sw:.4});for(let i=0;i<4;i++)coins(480-20+i*46,870-72-4-(Math.abs(Math.sin(t*3+i))*5),1,'gr_54_12',1,{d:54,s:12,ns:1});
 stk(t,q8.tax-.1,'TAX: LEFT OUT',480,330,68,{c:CARD,r:-.03,p:q8.int});who(t,'clerk',1000,870,500);
 const g=t>q8.lim2-.2;if(!g)hnd(t,TH3+.5,'these examples ignore it',1400,500,52);else [['1%',50],['3%',150],['5%',250]].forEach(([p,v],i)=>{const a=q8.lim2+i*.42,x=1250+i*220;pop(t,a,k=>at(x,440,()=>tag(0,0,190,150,[[p,76,A,RED],['CHARGE',30,O,FOOT]],{s:i+2}),.01*Math.sin(t*2.2+i),k));const n=Math.round(v/25*P(t,a+.3,.6));c['t'+i]=n;coinsT(x,868,n,'rd',130,15);if(t>a+.7)stk(t,a+.7,'£'+v,x,tTop(868,v/25,130,15)-56,46,{c:CARD,fg:RED,p:q8.lend2})});
 });LOG={sc:'H3',c};if(t<q8.lim2-.3)TC(t,TH3+.15,['TAX ON SAVINGS INTEREST IS LEFT OUT'],86,92);else TC(t,q8.lim2-.3,[['LIMITS AND CHARGES DIFFER',HLO]],92,92)}
ev(TH3,'whoosh',.6);ev(q8.tax,'thud',.6);for(let i=0;i<3;i++){ev(q8.lim2+i*.42,'pop',.6);clinks(q8.lim2+i*.42+.3,.6,[2,6,10][i],1)}
function sH4(t){bg(t,[500,560,410,ORS],[1380,560,420,PALE]);ground(846);const c={};cam(t,TH4,W.s8[1]+.4,()=>{pic('cot',480,868,440,{sw:.5});for(let i=0;i<14;i++){const u=(t-q8.paid-i*.12)/.8;if(u<=0||u>=1)continue;const [x,y]=flyTo(u,1050,700,480,770,210);coins(x,y,1,'or_90_17',1,{d:90,s:17,ns:1})}
 const gk=io(P(t,q8.hard-.35,.6));if(gk>0){X.save();X.translate(0,(1-gk)*-700);pic('gate',480,886,230,{sw:.6,r:wob(t,q8.hard+.25,8,4)*.02});X.restore()}if(t>q8.hard)stk(t,q8.hard,'HARD TO GET BACK',480,340,62,{c:RED,fg:'#fff',p:q8.back});
 if(t>q8.mh-.4)for(let i=0;i<3;i++){const a=q8.mh+.2+i*.3,x=1060+i*290;pop(t,a,k=>at(x,500,()=>dayCard(0,0,'MONTH',''+(i+1),.82,-.012,GRN),0,k*(1+.05*pulse(t,q8.three+i*.15,.4))));const n=Math.round(10*P(t,q8.keep+i*.35,.5));c['r'+i]=n;coinsT(x,868,n,'gr',170,17)}
 if(t>q8.three-.2)stk(t,q8.three-.2,'AT LEAST 3 MONTHS’ COSTS IN RESERVE',1350,312,50,{c:GRN,p:q8.res});if(t>q8.mh&&t<1e9)hnd(t,q8.mh,'money that stays within reach',1350,906,48)
 });LOG={sc:'H4',c};if(t<q8.mh-.4)TC(t,TH4+.15,['ONCE IT’S PAID IN…'],96,92);else TC(t,q8.mh-.4,[['MONEYHELPER SUGGESTS A RESERVE',HLG]],90,92)}
ev(TH4,'whoosh',.6);for(let i=0;i<10;i++)ev(q8.paid+.7+i*.12,'clink',1);ev(q8.hard+.2,'thud',1);for(let i=0;i<3;i++){ev(q8.mh+.25+i*.3,'pop',.6);clinks(q8.keep+i*.35,.5,5,1)}ev(q8.three,'pop',.6);ev(q8.first,'chime',.6);
// ================= J  the comment question =================
const q9=Q(9,{one:'one',com:'comments',should:'should',over:'overpayment',sh:'shorten',mort:'mortgage',unless:'unless',bor:'borrower',oth:'otherwise',so:'so',short:'short',soon:'sooner',arr:'arrives',more:'more',saves:'saves',mon:'money',there:'there',most:'most',once:'once',mon2:['money',2],turns:'turns',sent:'sent',mly2:['monthly',2],sav:'savings',closes:'closes',gap:'gap',and:'and',rules:'rules',chg:'change',res:'result',next:'next',ind:'index',funds:'funds',whats:"what's",inside:'inside',one2:['one',2],sub:'subscribe',open:'opened',thanks:'thanks'});
const TJ2=q9.so-.45,TJ3=q9.mon-.4,TJ4=q9.sav-.45,TK=q9.next-.45,TZ=W.end[0];
function sJ(t){bg(t,[960,560,440,SND],[1600,560,300,ORS]);ground(846);const c={};cam(t,W.s9[0],TJ2+.5,()=>{who(t,'clerk',330,870,520);who(t,t>q9.bor-.2?'cs':'aw',1590,870,520);
 pop(t,W.s9[0]+.3,k=>at(960,590,()=>{pc(0,0,700,440,CARD,7,12,4);X.fillStyle=ORG;X.fillRect(-350+14,-206,672,84);txt('EXTRA PAYMENT: £6,000',0,-162,52,A,INK);const sel=t<q9.sh-.1?-1:t<q9.unless-.1?0:Math.floor((t-q9.unless)/.85)%2?0:1;c.s=sel;[['SHORTEN THE MORTGAGE',-40],['LOWER THE PAYMENT',90]].forEach(([s,y],i)=>{X.lineWidth=7;X.strokeStyle=INK;X.strokeRect(-300,y-34,68,68);txt(s,-196,y+2,48,A,INK,'left');if(sel==i){X.lineWidth=14;X.lineCap='round';X.lineJoin='round';X.strokeStyle=DGRN;X.beginPath();X.moveTo(-290,y-4);X.lineTo(-268,y+22);X.lineTo(-222,y-42);X.stroke()}});txt('if the borrower says nothing…',0,172,44,V,INK,'center',700)},.006*Math.sin(t*1.6),k));
 if(t>q9.oth)stk(t,q9.oth,'WHICH SHOULD IT BE?',960,906,54,{c:ORG,p:q9.oth+.6})});
 LOG={sc:'J',c};if(t<q9.should-.1)TC(t,W.s9[0]+.15,[['ONE FOR THE COMMENTS',HLO]],96,96);else{TC(t,q9.should-.1,[['SHOULD IT SHORTEN THE MORTGAGE,',HLO]],76,92);TC(t,q9.unless-.2,['UNLESS THE BORROWER SAYS OTHERWISE?'],70,196)}}
ev(W.s9[0]-.1,'whoosh',.5);ev(W.s9[0]+.4,'paper',2);ev(q9.sh,'marker',1);ev(q9.unless,'marker',.9);ev(q9.unless+.85,'marker',.7);ev(q9.unless+1.7,'marker',.7);ev(q9.oth,'chime',.7);
// ================= recap: the path once more =================
function sJ2(t){bg(t,[520,480,400,PALE],[1500,420,330,ORS]);ground(616,77);const c={p:[]};cam(t,TJ2,TJ3+.5,()=>{path(G3,300);pic('cot',1684,838,380,{sw:.5});PAT.forEach((v,i)=>{const a=q9.soon-.2+i*.5,x=G3.pt(i*5,3)[0]+56,yb=G3.pt(0,3.4)[1],n=Math.round(v/500);const A=G3.pt(i*5,0);X.fillStyle=INK;X.fillRect(A[0]+54,A[1]+12,4,12);txt(i?'YEAR '+i*5:'MONTH 1',A[0]+56,A[1]+40,28,O,INK,'center',600);if(t<a)return;c.p[i]=land(t,a,.4,x,yb,n,'gr',112,15);pop(t,a+.3,k=>at(x,tTop(yb,n,112,15)-52,()=>sticker(comma(v),0,0,40,1,0,CARD,DGRN),0,k))});
arrow(440,236,1180,470,P(t,q9.soon,2),INK,-30)});LOG={sc:'J2',c};TC(t,TJ2+.15,t<q9.soon-.1?[['IN SHORT',HLO]]:[['THE SOONER IT ARRIVES, THE MORE IT SAVES',HLG]],t<q9.soon-.1?104:78,92)}
ev(TJ2,'whoosh',.6);PAT.forEach((v,i)=>clinks(q9.soon-.2+i*.5,.4,Math.round(v/500),.9,6));ev(q9.saves,'chime',.6);
function sJ3(t){bg(t,[420,330,300,ORS],[1560,620,360,PALE]);const c={};cam(t,TJ3,TJ4+.5,()=>{const A2=GA2,B2=GB2;path(A2,283,1);const b=t>q9.mon2-.2;c.b=path(B2,t>q9.sent?285:300,t>q9.sent);
 who(t,t>q9.most?'ac':'aw',180,514,330);who(t,t>q9.sent?'bt':'bc',180,908,330);
 c.a=land(t,q9.mon-.1,.9,mid(A2,6)[0]+18,mid(A2,2)[1]+8,12,'or',92,10.5);
 const na=b?Math.floor(60*P(t,q9.turns-.2,q9.mly2-q9.turns)):0;c.n=na;const wk=(t%1.6)/1.6*64;for(let n=0;n<na;n++){const p=mid(B2,n),j=Math.max(0,1-Math.abs(n-wk)/5);dot(p[0],p[1]-j*16,1+.25*j)}
 stk(t,q9.there-.2,'ALREADY THERE: ALL AT ONCE',1010,226,50,{c:ORG,p:q9.once});if(b)stk(t,q9.mon2,'ARRIVES MONTHLY: SENT MONTHLY',1010,620,50,{c:ORG,p:q9.mly2});
 pop(t,q9.most,k=>at(1690,378,()=>tag(0,0,320,140,[['17 MONTHS',60,A,DGRN],['EARLIER',34,O,FOOT]],{s:3}),0,k));pop(t,q9.sent+.2,k=>at(1690,772,()=>tag(0,0,320,140,[['15 MONTHS',60,A,DGRN],['EARLIER',34,O,FOOT]],{s:4}),0,k))
 });LOG={sc:'J3',c};TC(t,TJ3+.1,t<q9.mon2-.2?['MONEY THAT’S ALREADY THERE']:['MONEY THAT TURNS UP MONTHLY'],90,92)}
ev(TJ3,'whoosh',.5);clinks(q9.mon-.1,.9,12,1);ev(q9.there,'pop',.6);ev(q9.most+.1,'pop',.6);ev(q9.mon2,'pop',.6);for(let i=0;i<14;i++)ev(mix(q9.turns-.1,q9.mly2,i/14),'clink',.8);ev(q9.sent+.3,'chime',.6);
function sJ4(t){bg(t,[500,560,410,PALE],[1420,560,420,ORS]);ground(846);const c={};cam(t,TJ4,TK+.5,()=>{pic('safe',720,870,300,{sw:.4});const u=clamp(Math.floor((t-q9.closes+.3)/1.1*10),0,10),n=20-u;c.n=n;coinsT(400,868,n,'gr',210,20);const y0=tTop(868,20,210,20);if(u>0){X.save();X.setLineDash([14,11]);X.lineWidth=5;X.strokeStyle=RED;X.lineDashOffset=-t*20;X.beginPath();X.ellipse(400,y0,105,24.8,0,0,7);const y=tTop(868,n,210,20)-4;X.moveTo(295,y0);X.lineTo(295,y);X.moveTo(505,y0);X.lineTo(505,y);X.stroke();X.restore()}
 for(let k=0;k<10;k++){const v=(t-q9.closes+.3-k*.11)/.7;if(v<=0||v>=1)continue;const [x,y]=flyTo(v,400,868-(20-k)*20,710,700,80);at(x,y,()=>coins(0,0,1,'gr_210_20',1,{d:210,s:20,ns:1}),0,1-.6*v)}
 stk(t,TJ4+.3,'SAVINGS INTEREST',740,500,42,{c:GRN,p:q9.closes});stkS('THE LEAD, ABOUT HALVED',480,908,42,{c:CARD});
 if(t>q9.and-.3){const X0=1180,D=190,s=15.5,L=tTop(868,20,D,s),n2=Math.round(25*P(t,q9.and-.2,.8));c.l=n2;coinsT(X0,868,n2,'or',D,s,{k:i=>(i>=20?'rd':'or')+'_190_15.5'});dash(1040,L,1076,L,INK,7);dash(1284,L,1330,L,INK,7);who(t,'clerk',1740,870,500);stk(t,q9.rules-.2,'LIMITS',1440,L,50,{c:CARD,p:q9.rules});
  pop(t,q9.chg-.1,k=>at(1468,690,()=>{for(let i=0;i<8;i++)rslab(-126+i*36,-40,32,54,i,i>5?'gr':'st');for(let i=0;i<8;i++){rslab(-126+i*36,52,32,54,i+20,'st');X.save();X.globalCompositeOperation='multiply';X.fillStyle='#FFD98E';X.fillRect(-142+i*36,25,32,54);X.restore()}},0,k));stk(t,q9.chg,'SHORTER OR CHEAPER',1468,800,37,{c:CARD,p:q9.res})}
 });LOG={sc:'J4',c};TC(t,TJ4+.1,t<q9.and-.3?[['SAVINGS INTEREST CLOSES PART OF THE GAP',HLG]]:[['THE LENDER’S RULES CAN CHANGE IT',HLO]],t<q9.and-.3?80:88,92)}
ev(TJ4,'whoosh',.6);for(let k=0;k<10;k++)ev(q9.closes+.3+k*.11,'clink',1);ev(q9.gap,'pop',.5);clinks(q9.and-.2,.8,25,1,12);ev(q9.rules,'thud',.6);ev(q9.chg,'pop',.7);ev(q9.res,'chime',.5);
// ================= K  next time: what is inside an index fund =================
function sK(t){bg(t,[960,560,470,'rgba(150,200,245,.6)']);ground(846);const c={};cam(t,TK,TZ+.4,()=>{const x=960,yb=872,h=430,rim=yb-.794*h;pic('crate',x,yb,h,{sw:.55});X.save();X.beginPath();X.rect(0,0,1920,rim+2);X.clip();[['shop',-148,215,q9.inside-.1],['fact',150,265,q9.inside+.25],['offc',0,330,q9.inside+.6]].sort((a,b)=>b[2]-a[2]).forEach(([k,dx,hh,a])=>{const u=back(P(t,a,.6));if(u>0)sprite(k,x+dx,rim+hh*.14+(1-u)*hh*1.1+Math.sin(t*2+dx)*4,hh,{r:.012*Math.sin(t*1.6+dx)})});X.restore();
 if(t<q9.inside-.1)at(x,300,()=>sticker('?',0,0,130,1,.05*Math.sin(t*3),'#96CAFF'),0,back(P(t,q9.whats-.2,.4)));who(t,t>q9.sub?'ac':'aw',330,870,520);who(t,t>q9.sub?'bt':'bc',1590,870,520);
 stk(t,q9.sub-.1,'SUBSCRIBE TO SEE IT OPENED UP',960,908,54,{c:INK,fg:'#fff',p:q9.thanks})});LOG={sc:'K',c};TC(t,TK+.2,t<q9.whats-.15?[['NEXT TIME: INDEX FUNDS','#96CAFF']]:[['WHAT’S ACTUALLY INSIDE AN INDEX FUND?','#96CAFF']],t<q9.whats-.15?98:84,92)}
ev(TK,'whoosh',.8);ev(q9.ind,'pop',.6);ev(q9.whats,'pop',.6);ev(q9.inside,'pop',.8);ev(q9.inside+.35,'pop',.8);ev(q9.inside+.7,'pop',.8);ev(q9.sub,'chime',.7);
// ================= end card, 12 s, left half kept empty =================
function sZ(t){X.drawImage(paper,0,0);at(1420,360,()=>{pc(0,0,620,190,INK,3,12);X.drawImage(logo,-265,-54,530,107.7)},-.026,1+.018*Math.sin((t-TZ)*2.1));at(1712,268,()=>{X.fillStyle='#E9DFA8bb';X.fillRect(-72,-20,144,40)},.35);
 arrow(1420,638+8*Math.sin(t*3),1420,492+8*Math.sin(t*3),out(P(t,TZ+.7,.5)),ORG,0);txt('Click the logo to subscribe',1420,700,62,O,INK,'center',600);
 txt('The narration is an AI-generated voice.',1420,806,32,I,'#3a3c42','center',600);txt('General information only, not financial advice.',1420,856,32,I,'#3a3c42','center',600);LOG={sc:'Z'}}
ev(TZ,'whoosh',.6);
const RUN2=[[W.s5[0]-.15,sE1,N2('2.68%: average easy access, December 2026, if it held. 1 coin = £100.')],[TE2,sE2,N2('Extra saved over the whole mortgage. 2.68% savings, tax left out. 1 coin = £100.')],[TE3,sE3,t=>N2(t<q5.push-.1?'1 coin = 1p. £100 for one year at each rate.':t<q5.rates2-.25?'1 coin = 1p. 4.59%: average one-year fix, December 2026, if it held.':'1 coin = 1p. If savings also paid 5%.')],[W.s6[0]-.15,sF1,N2('1 coin = £1,000. 10% a year is common on fixed deals; lenders differ.')],[TF2,sF2,N2('1 coin = £1,000. 10% a year is common on fixed deals; lenders differ.')],[TF3,sF3,['1 coin = £10. Example charge of 3%, only on the £5,000 over the limit.','Many lenders charge somewhere from 1% to 5%.']],[TF4,sF4,t=>N2(t<q6.and-.3?'1 coin = £400.':'£25,000 in month 1, monthly payment unchanged. Example 3% charge.')],[W.s7[0]-.15,sG1,N2('£6,000 in month 1. 1 stone = 1 monthly payment.')],[TG3,sG2,N2('£6,000 in month 1, payment worked out again over 25 years.')],[TG4,sG3,N2('£6,000 in month 1. 1 coin = £500, rounded.')],[W.s8[0]-.15,sH1,N2('1 stone = 1 monthly payment.')],[TH2,sH2,['The same £6,000 on £200,000 over 25 years. 1 coin = £500, rounded.','Example rates: 5%, then 6% (£1,288.60 a month).']],[TH3,sH3,t=>t<q8.lim2-.3?['Illustration only.']:['Examples: the charge on £5,000 over the limit. 1 coin = £25.']],[TH4,sH4,['Illustration only. Suggestion: MoneyHelper, checked 2 January 2027.']],[W.s9[0]-.15,sJ,['An imaginary form.']],[TJ2,sJ2,N2('£6,000 paid at each point. 1 coin = £500, rounded.')],[TJ3,sJ3,N2('Above: 1 coin = £500. Below: 1 coin = £100. Savings interest left out.')],[TJ4,sJ4,N2('Left: 1 coin = £100, savings at 2.68%. Right: 1 coin = £1,000.')],[TK,sK,['Illustration only.']],[TZ,sZ,null]];
// ================= running order: start, scene, small print =================
const RUN=[[0,sA,t=>N2(t<q1.these-.1?'Monthly payment unchanged. 1 coin = £500.':'1 stone = 1 monthly payment of £1,169.18, unchanged.')],[W.sting[0],sting,null,0],[W.s2[0],sB,N2('12 stones = 1 year. Monthly payment £1,169.18. 1 coin = £500.')],[W.s3[0]-.15,sC1,t=>N2(t<q3.lets+.2?'Interest saved by the same £6,000. 1 coin = £500, rounded.':'5% a year is about 0.42p a month on each £1 owed.')],[TC2,sC2,N2('1 coin = 1p. Average for each £1 of the £6,000.')],[W.s4[0]-.15,sD1,['1 coin = £100.',...BASE]],[TD2,sD2,N2('£100 a month for 5 years, or £6,000 after 5 years. Savings interest left out.')],[TD3,sD3,N2('1 coin = £500, rounded. £11,903 against £9,854. Savings interest left out.')],[TD4,sD4,N2('£6,000 paid at each point. 1 coin = £500, rounded.')],[TD5,sD5,['Illustration only.',...BASE]],...RUN2];
const DUR=W.end[1],LB=(L,t)=>typeof L=='function'?L(t):L;
function draw(t){NOW=t;let i=RUN.length-1;while(t<RUN[i][0]-1e-6)i--;const [a,f,L,sl]=RUN[i],k=sl===0||i==0?1:io(P(t,a,.5));
 if(k<1){const p=RUN[i-1];p[1](t);if(p[2]){brand();note2(LB(p[2],t))}const ol=LOG;X.save();X.translate(1920*(1-k),0);X.save();X.shadowColor='#0007';X.shadowBlur=40;X.fillStyle='#000';X.fillRect(0,0,1920,1080);X.restore();X.beginPath();X.rect(0,0,1920,1080);X.clip();f(t);if(L)note2(LB(L,t));X.restore();LOG.prev=ol}else{f(t);if(L)note2(LB(L,t))}
 if(L)brand()}
function frame(t,q=.93){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;draw(t);return cv.toDataURL('image/jpeg',q).split(',')[1]}
async function boot2(){await boot();for(const [s,d,h] of[['or',50,9],['or',30,7],['or',190,7],['gr',60,8],['or',54,12],['gr',54,12],['or',90,17],['or',60,8],['or',300,23],['rd',300,23],['gr',230,20],['gr',210,20],['gd',180,11.5],['gr',180,11.5],['or',190,15.5],['rd',190,15.5]])coinsT(-900,0,1,s,d,h);return {DUR,EV,RUN:RUN.map(r=>[r[0],r[1].name])}}
function check(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;PB=[];draw(t);return {t,...LOG,pb:PB}}
