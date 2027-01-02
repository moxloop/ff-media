// Episode 16, first 3 minutes. frame(t) draws any moment.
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
const TD2=q4.it2-.45,TD3=q4.over-.4,TD4=q4.so-.4,TD5=q4.but-.45,PD_=[q4.turns,q4.bit,q4.time,q4.say-.1,q4.hun,q4.spare,q4.payday+.3];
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
function sD5(t){bg(t,[960,560,440,SND],[1560,520,300,PALE]);ground(846);const c={};cam(t,TD5,DUR,()=>{const tx=960,ty=870,h=440;
 who(t,t>q4.so3?'bc':'bt',330,870,520);who(t,t>q4.so3?'cs':'cw',1690,870,520);pic('box',tx,ty,h,{});const grow1=P(t,q4.sav,q4.wait2+.4-q4.sav),n=60+Math.round(4*6.9*grow1/1);
 for(let i=0;i<60;i++){const r=rnd(i*17+3);r();coin(tx-140+r()*280,ty-140-Math.floor(i/10)*13-r()*8,58,i%3)}
 const ex=Math.floor(14*grow1);c.ex=ex;for(let i=0;i<14;i++){const u=P(t,q4.sav+i*.135,.5);if(u<=0)continue;const r=rnd(i*29+7);r();const x=tx-130+r()*260,y=ty-212-Math.floor(i/7)*12;X.save();X.globalAlpha=clamp(u*3);coins(x,y-(1-u*u)*260,1,'gr_60_8',1,{d:60,s:8,ns:1});X.restore()}
 if(t>q4.int-.2)stk(t,q4.int-.2,'+ INTEREST',1350,520,60,{c:GRN,p:q4.wait2});stk(t,q4.sav-.1,'SAVINGS',tx,908,42,{c:CARD});
 if(t>q4.so3-.1)stk(t,q4.so3-.1,'IS IT A FAIR RACE?',960,282,104,{c:ORG,r:-.015+.006*Math.sin(t*3),p:q4.race})
 });LOG={sc:'D5',c};if(t<q4.real-.1)TC(t,TD5+.15,['BUT HANG ON…'],96,92);else TC(t,q4.real-.1,[['SAVINGS EARN INTEREST WHILE THEY WAIT',HLG]],80,92)}
ev(TD5,'whoosh',.6);ev(q4.real,'marker',.6);for(let i=0;i<14;i++)ev(q4.sav+.4+i*.135,'clink',1);ev(q4.int,'pop',.7);ev(q4.so3,'thud',.9);ev(q4.race,'pop',.7);
// ================= running order: start, scene, small print =================
const RUN=[[0,sA,t=>N2(t<q1.these-.1?'Monthly payment unchanged. 1 coin = £500.':'1 stone = 1 monthly payment of £1,169.18, unchanged.')],[W.sting[0],sting,null,0],[W.s2[0],sB,N2('12 stones = 1 year. Monthly payment £1,169.18. 1 coin = £500.')],[W.s3[0]-.15,sC1,t=>N2(t<q3.lets+.2?'Interest saved by the same £6,000. 1 coin = £500, rounded.':'5% a year is about 0.42p a month on each £1 owed.')],[TC2,sC2,N2('1 coin = 1p. Average for each £1 of the £6,000.')],[W.s4[0]-.15,sD1,['1 coin = £100.',...BASE]],[TD2,sD2,N2('£100 a month for 5 years, or £6,000 after 5 years. Savings interest left out.')],[TD3,sD3,N2('1 coin = £500, rounded. £11,903 against £9,854. Savings interest left out.')],[TD4,sD4,N2('£6,000 paid at each point. 1 coin = £500, rounded.')],[TD5,sD5,['Illustration only.',...BASE]]];
const DUR=Math.ceil((W.s4[1]+.25)*30)/30,LB=(L,t)=>typeof L=='function'?L(t):L;
function draw(t){NOW=t;let i=RUN.length-1;while(t<RUN[i][0]-1e-6)i--;const [a,f,L,sl]=RUN[i],k=sl===0||i==0?1:io(P(t,a,.5));
 if(k<1){const p=RUN[i-1];p[1](t);if(p[2]){brand();note2(LB(p[2],t))}const ol=LOG;X.save();X.translate(1920*(1-k),0);X.save();X.shadowColor='#0007';X.shadowBlur=40;X.fillStyle='#000';X.fillRect(0,0,1920,1080);X.restore();X.beginPath();X.rect(0,0,1920,1080);X.clip();f(t);if(L)note2(LB(L,t));X.restore();LOG.prev=ol}else{f(t);if(L)note2(LB(L,t))}
 if(L)brand()}
function frame(t,q=.93){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;draw(t);return cv.toDataURL('image/jpeg',q).split(',')[1]}
async function boot2(){await boot();for(const [s,d,h] of[['or',50,9],['or',30,7],['or',190,7],['gr',60,8]])coinsT(-900,0,1,s,d,h);return {DUR,EV,RUN:RUN.map(r=>[r[0],r[1].name])}}
function check(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;PB=[];draw(t);return {t,...LOG,pb:PB}}
