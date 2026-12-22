// Episode 6, everything after the approved opening. Loaded after scenes.js; adds its scenes to RUN.
const c6=(w,n)=>cue(6,w,n),c7=(w,n)=>cue(7,w,n),c8=(w,n)=>cue(8,w,n),c9=(w,n)=>cue(9,w,n),c10=(w,n)=>cue(10,w,n);
const HLB='#96CAFF',SHOW=[-9,-9,-9,-9,-9];
// a wide jar of any height, same coins and glass as jar()
function jarN(x,yb,s,n,h,o={}){at(x,yb,()=>{const w=JW,rr=(p,q)=>{X.beginPath();X.roundRect(-w/2-p,-h-p*.3,w+2*p,h+1.3*p,[6,6,46,46])};X.save();sh(20,10);rr(9);X.fillStyle=CARD;X.fill();X.restore();rr(0);X.fillStyle='#cfe0e4';X.fill();tex();X.save();rr(0);X.clip();const N=Math.min(Math.floor(n),JP.length);for(let i=0;i<N;i++)coin(JP[i][0],JP[i][1],50,JP[i][2]);X.fillStyle='#ffffff40';X.fillRect(-w/2+20,-h,26,h);X.fillRect(-w/2+56,-h,9,h);X.fillStyle='#17324022';X.fillRect(w/2-34,-h,34,h);X.restore();rr(0);X.lineWidth=4;X.strokeStyle='#5f7f8a';X.stroke();for(const d of[-1,1]){X.beginPath();X.roundRect(d*(w/2+2)-15,-h-14,30,22,7);X.fillStyle='#9fb9c1';X.fill();X.lineWidth=3;X.stroke()}},0,s)}
const tapR=(x,y,h,o={})=>at(x,y,()=>{X.scale(-1,1);tap(0,0,h,{x0:o.x0??-1500})});
const dash=(x0,y0,x1,y1,k,c,w=7)=>{if(k<=0)return;X.save();X.setLineDash([20,13]);X.lineWidth=w;X.strokeStyle=c;X.beginPath();X.moveTo(x0,y0);X.lineTo(mix(x0,x1,k),mix(y0,y1,k));X.stroke();X.restore()};
const big=(s,x,y,z,t,a,c=INK,hc)=>{const k=back(P(t,a,.35));if(k<=0)return;at(x,y,()=>{if(hc)hl(0,-z*.02,meas(s,z)+z*.34,z*1.04,out(P(t,a+.15,.35)),hc);txt(s,0,0,z,A,c)},0,k)};
const INTANK=(k=1)=>sticker('NOW IN THE TANK',250,775,30,k,-.02,CARD);
// caption redrawn at rest after a zoom, so nothing slides under the fixed labels or out of frame
const zcap=(i,x,k)=>alpha(k,()=>{sticker(ITEMS[i][0],x,889,64,1,-.015,CARD);hand(ITEMS[i][1],x,975,58,1,0)});
const wipe=(t,a,f)=>alpha(1-P(t,a,.25),f);
function bill2(x,yb,w,h,head,sum,s=1,r=0){at(x,yb,()=>{pc(0,-h/2,w,h,CARD,51,10,3);poly(0,-h+40,w,80,8,2);X.fillStyle=INK;X.fill();txt(head,0,-h+42,44,O,'#fff','center',600);['RENT','FOOD','POWER','BUS FARE'].forEach((q,i)=>{txt(q,-w/2+32,-h+122+i*46,28,O,'#5a4a3a','left',600);X.fillStyle='#0F121822';X.fillRect(20,-h+118+i*46,w/2-52,8)});X.fillStyle='#0F121866';X.fillRect(-w/2+30,-146,w-60,4);txt(sum,0,-74,96,A)},r,s)}
// ================= 6 FREE MONEY =================
const F={next:c6('next'),wait:c6("doesn't"),turn:c6('turn'),many:c6('in'),when:c6('when'),pen:c6('pension'),emp:c6('employer'),too:c6('too'),pfp:c6('sometimes'),pf2:c6('pound'),up:c6('up'),one:c6('one'),h1:c6('hundred'),jar:c6('jar'),same:c6('same'),sec:c6('second'),open:c6('opens'),emph:c6("employer's"),on:c6('goes'),top:c6('top'),now:c6('now'),an:c6('another'),avg:c6('average'),y1:c6('one',2),y2:c6('two'),y5:c6('five'),y10:c6('ten'),it:c6('takes'),y26:c6('twenty-six'),mat:c6('match'),by:c6('by'),keep:c6('keep'),tw:c6('twelve'),bec:c6('becomes'),tf:c6('twenty-four'),bef:c6('before'),catch_:c6("there's"),lock:c6('locked'),small:c6('small'),and5:c6('and',5),not:c6('not'),good:c6('good')};
const T6a=180.9,T6b=F.many-.2,T6c=F.keep-.2,T6d=F.catch_-.2,T6e=F.and5-.15;
function freeMaster(t){const k=io(P(t,F.wait-.1,.9)),after=t>F.wait+.1,z=0;
 const tx=kf(t,[[F.wait-.1,985],[F.wait+1,250]]);
 X.save();X.translate(960,540);X.scale(1+z,1+z);X.translate(-mix(960,985,z),-mix(540,690,z));
 master(t,{tx,show:SHOW,f:[mix(1,lin(t,[[F.wait+1,.06],[F.many,.133]]),k),mix(.75,.4,k)],hole:62*k,pour:t<F.wait+.95?[L.whole+.2,F.wait-.5]:[F.wait+.95,1e9],py:t<F.wait+.95?680:590,focus:after?null:2,done:after?[]:[0,1],doneAt:{0:-9,1:T5c+.5}});X.restore();
 if(z<.3)alpha(1-z*3,()=>{if(t<F.next-.05){title(t,L.here-.1,['£200 A MONTH, FREE AGAIN'],1130,78,72);sticker('NEXT JOB',1190,440,60,1,-.03,ORG)}
  else if(!after){title(t,F.next-.05,[['FREE MONEY',HLG]],1130,82,88);sticker('NEXT JOB',1190,440,60,1,-.03,ORG)}
  else{title(t,F.wait+.1,["IT DOESN'T HAVE TO WAIT"],1130,78,72);dayCard(640,430,'MONTH','1',.8*back(P(t,F.wait+.5,.35)),-.03);sticker('CAN RUN FROM THE START',1010,475,44,back(P(t,F.turn-.4,.35)),-.02,GRN,INK)}});
 example(after?'Example: £200 a month to spare':'Example figures, 23 months in')}
const JS=1.7,JHN=300,lvl=n=>905+JS*jy(n);
const yrs=t=>lin(t,[[F.an,0],[F.y1-.45,0],[F.y1,1],[F.y2-.3,1],[F.y2,2],[F.y5-.35,2],[F.y5,5],[F.y10-.4,5],[F.y10,10],[F.it-.1,10],[F.y26+.45,26]]);
function match(t){X.drawImage(paper,0,0);const mv=io(P(t,F.now-.25,.9)),x=mix(960,480,mv);blob(x,560,440,'rgba(160,228,190,.5)',t);if(mv>0)alpha(mv,()=>blob(1440,560,400,SKY,t,3));ground(905);
 const tin=out(P(t,F.when-.2,.6)),ein=out(P(t,F.emp-.1,.6)),aw=mv*1500;
 const n=lin(t,[[F.h1-.1,0],[F.jar+.1,100],[F.emph+.1,100],[F.top+.2,200]]);
 const L0=x-120,R0=x+120,ym=372;
 stream(t,F.one+.1,F.jar-.1,L0,ym,lvl(Math.max(12,n)),34,66,61,0,14);stream(t,F.emph-.05,F.top+.05,R0,ym,lvl(Math.max(100,n)),34,66,62,0,14);
 X.save();if(tin>0){X.save();X.translate(-(1-tin)*1100-aw,0);tap(L0,ym,235,{x0:-1500});X.restore()}if(ein>0){X.save();X.translate((1-ein)*1100+aw,0);tapR(R0,ym,235);X.restore()}X.restore();
 const jk=back(P(t,T6b+.35,.45));if(jk>0)jarN(x,905,JS*jk,n,JHN);
 if(mv<.5)alpha(1-mv*2,()=>{
  sticker('FROM PAY',300,392,52,back(P(t,F.when+.2,.35)),-.02,CARD);sticker('FROM THE EMPLOYER',1610,392,52,back(P(t,F.emp+.3,.35)),.02,GRN,INK);
  if(t<F.pfp-.1)title(t,F.when,['A PENSION AT WORK'],960,82,80);else title(t,F.pf2-.1,[['POUND FOR POUND',HLG]],960,82,88);
  hand('up to a limit',960,176,56,P(t,F.up,.3));
  big('£100',300,610,170,t,F.h1-.05,INK);hand('goes in',300,730,58,P(t,F.h1+.4,.3));
  big('+£100',1620,610,170,t,F.emph-.05,DGRN,HLG);hand('goes in on top, the same day',1610,730,50,P(t,F.on,.3))});
 if(n>=1){const u=pulse(t,F.top+.1,.5);sticker(gbp(n),x,972,72+10*u,1,-.012,n>100?GRN:CARD,INK)}
 if(mv>0){const y=yrs(t),nb=100*Math.pow(1.0268,Math.floor(y+.001)),bx=mix(2500,1440,mv);
  jarN(bx,905,JS,nb,JHN);sticker(gbp(nb),bx,972,72,1,.012,CARD);
  title(t,F.an-.1,['HOW LONG TO DOUBLE £100?'],1110,82,80);
  sticker('EMPLOYER MATCH',480,322,46,back(P(t,F.an,.35)),-.012,GRN,INK);sticker('AVERAGE SAVINGS, 2.68% A YEAR',1440,322,46,back(P(t,F.avg-.1,.35)),.012,CARD);
    dash(150,lvl(200),1775,lvl(200),out(P(t,F.an+.6,.8)),DGRN,6);const dk=back(P(t,F.y1-.6,.35));if(dk>0)dayCard(960,600,'YEAR',y<1?'0':''+Math.floor(y+.001),1.02*dk,-.02,ORG);
  big('ABOUT 26 YEARS',1440,205,92,t,F.y26+.35,INK,HLO);big('BY PAYDAY',480,205,92,t,F.by-.05,INK,HLG)}
 example(t<F.now?'Example: an employer that matches pound for pound':'Example: a £100 match, against £100 left at 2.68% with the interest kept in')}
function year(t){X.drawImage(paper,0,0);blob(470,560,430,'rgba(160,228,190,.5)',t);ground(905);title(t,T6c+.2,['KEEP GOING FOR A YEAR'],1110,82,80);
 const h=27,x=520,g=905;let a=0,b=0;
 for(let i=0;i<24;i++){const e=i>11,q=e?mix(F.bec-.15,F.tf+.7,(i-12)/11):mix(T6c+.45,F.tw+.9,i/11),k=P(t,q-.22,.22);if(k<=0)continue;if(k>=1)e?b++:a++;const y=g-(i+.5)*h-(1-k*k)*80;at(x+(rnd(i+2)()-.5)*8,y,()=>{X.globalAlpha*=Math.min(1,k*2);pc(0,0,430,h-2,e?(i%2?'#8fdcb4':HLG):(i%2?'#EFE6D2':CARD),60+i,3,2);txt((e?'EMPLOYER, MONTH ':'PAID IN, MONTH ')+(i%12+1),-196,1,18,O,'#2b3a32','left',600);txt('£100',196,1,22,A,INK,'right')},(rnd(i+9)()-.5)*.01)}
 const br=(y0,y1,k,c)=>{if(k<=0)return;alpha(k,()=>{X.lineWidth=6;X.strokeStyle=c;X.lineCap='round';X.beginPath();X.moveTo(760,y0-4);X.lineTo(782,y0-4);X.lineTo(782,y1+6);X.lineTo(760,y1+6);X.stroke()})};
 br(g,g-12*h,P(t,F.tw+.3,.3),INK);br(g-12*h-6,g-24*h,P(t,F.tf-.1,.3),DGRN);
 if(a)txt(gbp(a*100),980,g-6*h-24,104,A);hand('paid in',980,g-6*h+56,54,P(t,T6c+.6,.3));
 if(b)txt(gbp(b*100),980,g-18*h-24,104,A,DGRN);hand('from the employer',980,g-18*h+56,54,P(t,F.bec,.3));
 big('£2,400',1550,520,215,t,F.tf+.72,INK,HLG);hand('in the pot, before any growth',1550,690,60,P(t,F.bef-.1,.3));
 example('Example: £100 a month, matched pound for pound. Tax relief left out.')}
function catch_(t){X.drawImage(paper,0,0);blob(560,540,450,WARM,t);ground(905);title(t,T6d+.15,[['THE CATCH',HLO]],1110,90,100);
 jar(560,905,1,JP.length*.72);const k=P(t,F.lock-.3,.3);if(k>0)sprite('lock',560,870-(1-k*k)*900+wob(t,F.lock,12,7)*10,400,{r:wob(t,F.lock,9,5)*.06});
 hand('usually locked away',1370,330,104,P(t,F.lock-.1,.3)*(1-P(t,F.small-.5,.2)));hand('until later life',1370,460,104,P(t,F.lock+.5,.3)*(1-P(t,F.small-.5,.2)));
 const b=io(P(t,F.small-.5,.6));if(b>0){bucket(mix(2300,1370,b),905,430,.95,{k:'bucketg',r:wob(t,F.small+.1,8,6)*.02});sticker('STILL WITHIN REACH',1370,330,60,back(P(t,F.small+.3,.35)),-.02,GRN,INK)}
 example('Pension rules differ between countries and schemes')}
function vary(t){X.drawImage(paper,0,0);blob(960,560,460,SKY,t);ground(905);title(t,T6e+.1,['NOT EVERY MATCH IS THE SAME'],1110,82,80);
 const V_=[[1540,'NO MATCH',0,0],[960,'A SMALLER MATCH',6,45],[400,'POUND FOR POUND',18,100]];
 V_.forEach(([x,l,r,m],i)=>{if(r)stream(t,T6e-1,1e9,x,430,560,r,48,70+i,0,9);tap(x,430,250,{x0:-1500})});
 V_.forEach(([x,l,r,m],i)=>{jarN(x,905,1.05,100+m*clamp((t-T6e)/2.4),290);sticker(l,x,968,44,back(P(t,F.not-.1+(2-i)*.28,.3)),0,i==2?GRN:CARD)});
 example('Every jar holds the same £100 a month paid in')}
ev(F.next,'pop',.6);ev(F.wait,'whoosh',.7);ev(F.turn-.4,'pop',.7);ev(T6b,'whoosh',.7);ev(F.when,'whoosh',.4);ev(F.emp,'whoosh',.4);ev(F.pf2,'pop',.8);for(let i=0;i<9;i++)ev(F.h1+i*.16,'clink',.5);for(let i=0;i<9;i++)ev(F.emph+.35+i*.13,'clink',.5);ev(F.top+.2,'chime',.7);ev(F.now-.2,'whoosh',.7);ev(F.an+.6,'marker',.6);for(const q of[F.y1,F.y2,F.y5,F.y10])ev(q,'paper',.9);for(let i=0;i<8;i++)ev(mix(F.it,F.y26+.4,i/8),'paper',.55);ev(F.y26+.4,'thud',.8);ev(F.by,'pop',1);ev(T6c,'whoosh',.7);for(let i=0;i<12;i++)ev(mix(T6c+.45,F.tw+.9,i/11),'paper',.6);for(let i=0;i<12;i++)ev(mix(F.bec-.15,F.tf+.7,i/11),'thud',.32);ev(F.tf+.9,'chime',.6);ev(T6d,'whoosh',.7);ev(F.lock,'thud',1);ev(F.small-.4,'whoosh',.5);ev(F.small+.3,'pop',.7);ev(T6e,'whoosh',.6);for(let i=0;i<3;i++)ev(F.not-.1+i*.28,'pop',.5);
// ================= 7 THE BIG TANK =================
const G={big:c7('big'),sb:c7('small'),day:c7('day'),this:c7('this'),few:c7('few'),say:c7('say'),job:c7('job'),goes:c7('goes'),pay:c7('pay'),stops:c7('stops'),rent:c7('rent'),food:c7('food'),power:c7('power'),bus:c7('bus'),ex:c7('our'),fift:c7('fifteen'),every:c7('every'),sb2:c7('small',2),cov:c7('covers'),empty:c7('empty'),com:c7('common'),three:c7('three'),six:c7('six'),open:c7('open'),cnt:c7('count'),nine:c7('nine'),half:c7('half'),without:c7('without'),penny:c7('penny'),slow:c7('slow'),holds:c7('holds'),two:c7('two',2),reach:c7('reaching'),t3:c7('three',3),f15:c7('fifteen',2),mo:c7('months',2),wont:c7("won't"),fine:c7('fine'),its:c7("it's",2),bm:c7('bad',3),turn:c7('turn'),by:c7('bad',4)};
const MC=[c7('one',3),c7('two'),c7('three',2),c7('four'),c7('five'),c7('six',2)];
const T7a=W.s7[0]+.05,T7b=G.say-.2,T7c=G.sb2-.25,T7d=G.com-.35,T7e=G.its-.2;
function tankMaster(t){const tx=kf(t,[[T7a+.3,985],[G.big+.3,1335],[G.this+.12,1335],[G.few-.3,-420]]),z=io(P(t,G.few-.25,1.0));X.save();X.translate(960,540);X.scale(1+.6*z,1+.6*z);X.translate(-mix(960,1320,z),-mix(540,712,z));
 const sm=t>G.sb-.2&&t<G.this-.1;master(t,{tx,show:SHOW,f:[1,.75],hole:0,pour:[G.big+.35,G.this-.2],py:560,cap:1-clamp(z*12),focus:sm?0:3,done:[0,1],doneAt:{0:-9,1:-9}});
 sticker('FOR ONE BAD DAY',400,505,50,back(P(t,G.sb+.3,.35))*(1-P(t,G.this-.2,.2)),-.03,CARD);
 sticker('FOR A BAD FEW MONTHS',1335,478,44,back(P(t,G.this+.35,.35)),-.02,ORG);X.restore();zcap(3,984,P(z,.88,.12));
 if(z<.3)alpha(1-z*3,()=>title(t,T7a+.3,['NEXT JOB: THE BIG TANK'],1130,78,72));example('Example: £200 a month to spare')}
function jobGoes(t){X.drawImage(paper,0,0);blob(400,560,410,WARM,t);ground(905);
 const k=P(t,G.job-.25,.3);if(k>0)sprite('box',330,908,430*back(k),{r:wob(t,G.job+.05,9,6)*.03});
 if(t<G.ex-.1){title(t,G.job-.1,['THE JOB GOES.'],1200,190,130);title(t,G.pay-.1,[['THE PAY STOPS.',HLO]],1200,350,130)}
 else{big('£1,500',1200,250,220,t,G.fift-.1,RED);hand('still due, every month',1200,420,70,P(t,G.every-.1,.3))}
 [['house',770,330,'RENT',G.rent],['bag',1080,330,'FOOD',G.food],['bulb',1340,330,'POWER',G.power],['bus',1650,235,'BUS FARE',G.bus]].forEach(([s,x,h,l,a],i)=>{const q=P(t,a-.28,.28);if(q<=0)return;const hop=t>G.fift?Math.abs(Math.sin((t-G.fift)*4-i*.7))*14*Math.exp(-(t-G.fift)*.4):0;sprite(s,x,908-hop,h*back(q),{r:wob(t,a,10,7)*.03});sticker(l,x,965,46,back(P(t,a,.3)),i%2?.012:-.012,CARD)});
 sticker('NO PAY',330,965,46,back(P(t,G.stops-.1,.3)),-.012,INK,'#fff');
 example('Example: essentials of £1,500 a month')}
function oneMonth(t){X.drawImage(paper,0,0);blob(900,520,440,'rgba(160,228,190,.5)',t);ground(905);
 title(t,T7c+.2,['THE SMALL BUCKET COVERS ONE'],1110,82,80);
 const a=G.cov+.05,tip=io(P(t,a-.45,.55)),f=1-P(t,a,1.0);
 bill2(1090,900,380,470,'MONTH 1','£1,500',1,-.012);const b2=out(P(t,G.empty-.75,.4));if(b2>0)bill2(mix(2300,1540,b2),900,380,470,'MONTH 2','£1,500',1,.015);
 stream(t,a-.1,a+.85,588,420,870,60,46,33,110,40);bucket(370,mix(560,570,tip),330,Math.max(0,f*.98),{k:'bucketg',r:1.0*tip*(1-io(P(t,G.empty-.5,.5)))});
 const c=P(t,a,1.0);if(c>0)for(let i=0;i<150*c;i++){const r=rnd(i*7+90);r();const u=r()-.5,v=r();coin(655+u*330*(1-v*.35),898-v*52*c*(1-Math.abs(u)*1.4),44,Math.floor(r()*5))}
 const pk=P(t,a+.95,.22);if(pk>0)at(1175,640,()=>{X.fillStyle=CARD+'f4';X.fillRect(-150,-62,300,124);X.lineWidth=10;X.strokeStyle=DGRN;X.strokeRect(-150,-62,300,124);txt('PAID',0,5,108,A,DGRN)},-.14,.8+1.2*(1-out(pk)));
 sticker('EMPTY',370,660,72,back(P(t,G.empty-.05,.3)),-.04,RED,'#fff');
 example('Example: essentials of £1,500 a month')}
const TX=600,WB=866,BH=97,TW=330;
function gauge(x,yb,w,bh,l,bands=6){const s=w/JW,H=bh*bands;X.save();X.beginPath();X.roundRect(x-w/2,yb-H,w,H,12*Math.min(1,s*1.6));X.fillStyle='#22333d';X.fill();X.clip();const N=Math.floor(l/6*690),fy=H/(690/7.5);if(l>0){X.fillStyle='#a9670f';X.fillRect(x-w/2,yb-l*bh+9*s,w,l*bh)}X.save();X.translate(x,yb);X.scale(s,1);/* top edge of the coins = the level */for(let i=0;i<N;i++)X.drawImage(CN[JP[i][2]],JP[i][0]-30,-Math.floor(i/7.5+1)*fy+fy*.0-(30-10)*s,60,60*s);X.restore();X.fillStyle='#ffffff22';X.fillRect(x-w/2+w*.06,yb-H,w*.07,H);X.restore();X.save();X.lineWidth=Math.max(3,w*.018);X.strokeStyle=CARD;X.beginPath();X.roundRect(x-w/2,yb-H,w,H,12*Math.min(1,s*1.6));X.stroke();X.lineWidth=Math.max(2,w*.008);X.setLineDash([w*.05,w*.035]);X.strokeStyle='#ffffffcc';for(let i=1;i<bands;i++){X.beginPath();X.moveTo(x-w/2,yb-i*bh);X.lineTo(x+w/2,yb-i*bh);X.stroke()}X.restore()}
const T3=G.slow-.45;
const tlev=t=>{if(t<MC[0]-.1)return 6;if(t<T3){let l=6;for(let i=0;i<6;i++){const a=MC[i]-.05,b=i<5?MC[i+1]-.2:MC[5]+.75;l-=io(P(t,a,b-a))}return l}return t<G.two?lin(t,[[G.holds-.7,0],[G.holds+.4,1]]):1+2*tmo(t)/15};
const tmo=t=>lin(t,[[G.two,0],[G.mo+.1,15]]);
function tank(t){X.drawImage(paper,0,0);blob(TX,540,480,SKY,t);ground(905);const l=tlev(t),dr=t>MC[0]-.05&&t<MC[5]+.7,rf=t>=T3;
 // the outlet tap at the foot of the tank
 if(dr)stream(t,MC[0]-.05,MC[5]+.65,1075,800,902,30,34,41,0,8);
 tap(1075,800,215,{x0:960});if(t>MC[0])for(let i=0;i<Math.min(60,(6-(rf?0:l))*10)*(rf?1-P(t,T3,.4):1);i++){const q=rnd(i*13+4);q();coin(1075+(q()-.5)*230*(1-i/80),898-i*1.1,32,Math.floor(q()*4))}
 if(rf){stream(t,G.holds-1.0,G.holds+.3,TX,-60,190,46,40,43,0,90);stream(t,G.two-.2,G.mo,TX,-60,190,14,40,44,0,20)}
 sprite('tank',TX,908,778);gauge(TX,WB,TW,BH,l);
 for(let i=0;i<6;i++)sticker(''+(i+1),TX-TW/2-46,WB-BH*(i+.5),40,back(P(t,T7d+.35+i*.07,.3)),0,l>i+.02?GRN:CARD,INK);
 const lead=(m,s,a,z=60)=>{const k=out(P(t,a,.3));if(k<=0)return;const y=WB-BH*m;dash(TX+TW/2+8,y,1090,y,k,INK,6);sticker(s,1330,y,z,back(P(t,a+.1,.3)),-.01,CARD)};
 if(!rf){
  if(t<G.open-.15){title(t,G.com-.1,['A COMMON GUIDE'],1420,100,84);lead(3,'3 MONTHS: £4,500',G.three-.1);lead(6,'6 MONTHS: £9,000',G.six-.1)}
  else{if(t<G.half-.1)title(t,G.open-.1,['OPEN THE TANK. COUNT.'],1420,100,84);else title(t,G.half-.1,[['HALF A YEAR COVERED',HLG]],1420,100,84);
   let c=0;MC.forEach((a,i)=>{if(t>a-.05)c=i+1;const k=P(t,a+.05,.28);if(k>0){const y=225+i*82;at(1540-(1-out(k))*-700,y,()=>{pc(0,0,500,72,i%2?'#EFE6D2':CARD,90+i,5,3);txt('MONTH '+(i+1),-226,2,34,O,INK,'left',600);txt('£1,500',90,3,46,A);alpha(P(t,a+.35,.2),()=>tick(205,0,.62,P(t,a+.35,.25)))},(rnd(i+5)()-.5)*.016)}});
   if(c)dayCard(1120,430,'MONTH',''+c,.92,-.03);
   big('£9,000',1540,800,150,t,G.nine-.05,DGRN)}
 }else{
  title(t,T3+.1,[t<G.wont-.2?'SLOW TO FILL':'IT BARELY GROWS'],1420,100,84);
  if(t<G.two-.1){sticker('MONTH 1: THE SMALL BUCKET',1420,300,58,back(P(t,G.holds-.6,.35)),-.015,GRN,INK);hand('£1,500, already saved',1420,420,64,P(t,G.holds,.3))}
  else if(t<G.wont-.2){const m=Math.floor(tmo(t)+.001);big('£200 A MONTH',1420,250,110,t,G.two-.05,INK,HLO);dayCard(1420,520,'MONTHS','+'+m,1.05,-.02,ORG,140);lead(3,'3 MONTHS: £4,500',G.t3+2.9);}
  else{lead(3,'3 MONTHS: £4,500',-9);big("THAT'S FINE",1420,300,130,t,G.fine-.4,INK,HLG);tick(1420,690,1.6,P(t,G.fine-.1,.35))}}
 example(t<G.open?'Example: essentials of £1,500 a month':rf?'£3,000 more at £200 a month = 15 months. Interest left out.':'Drawn to scale: each band is £1,500, one month of essentials')}
function badYear(t){X.drawImage(paper,0,0);blob(960,600,470,'rgba(160,228,190,.5)',t);const N='JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split(' ');
 title(t,T7e+.2,t<G.turn-.1?['ONE BAD MONTH.']:[['NOT A BAD YEAR.',HLG]],1110,90,100);
 N.forEach((m,i)=>{const x=390+(i%4)*380,y=315+Math.floor(i/4)*255,k=back(P(t,T7e+.1+i*.035,.3)),bad=i==5;if(k<=0)return;const b=bad&&t>G.bm-.15;dayCard(x,y,m,'',.86*k,(rnd(i+3)()-.5)*.05+(b?wob(t,G.bm,14,4)*.08:0),b?RED:bad?ORG:'#96CAFF');if(b)at(x,y+26,()=>{X.lineWidth=20;X.lineCap='round';X.strokeStyle=RED;const q=out(P(t,G.bm-.1,.3));X.beginPath();X.moveTo(-48,-48);X.lineTo(-48+96*q,-48+96*q);X.moveTo(48,-48);X.lineTo(48-96*q,-48+96*q);X.stroke()});else if(!bad)tick(x,y+26,1.1,P(t,G.turn-.1+i*.06,.3))});
 example('Its job is safety, not growth')}
ev(T7a,'whoosh',.7);ev(G.sb+.3,'pop',.6);ev(G.this+.35,'pop',.7);ev(T7b,'whoosh',.7);ev(G.job+.03,'thud',.9);ev(G.pay,'thud',.6);for(const q of[G.rent,G.food,G.power,G.bus])ev(q,'thud',.6);ev(G.fift,'pop',.9);ev(T7c,'whoosh',.7);for(let i=0;i<14;i++)ev(G.cov+i*.07,'clink',.5);ev(G.cov+1,'thud',.8);ev(G.empty,'pop',.8);ev(T7d,'whoosh',.7);ev(G.three,'marker',.6);ev(G.six,'marker',.6);MC.forEach((a,i)=>{ev(a+.3,'thud',.5);for(let q=0;q<4;q++)ev(a+q*.17,'clink',.45)});ev(G.nine,'chime',.8);ev(T3+.1,'whoosh',.5);for(let i=0;i<7;i++)ev(G.holds-.7+i*.15,'clink',.5);for(let i=0;i<15;i++)ev(mix(G.two+.1,G.mo,i/14),'clink',.35);ev(G.mo+.1,'pop',.8);ev(G.fine-.1,'marker',.7);ev(T7e,'whoosh',.6);ev(G.bm,'thud',.8);for(let i=0;i<11;i++)ev(G.turn-.1+i*.06,'pop',.22);
// ================= 8 GROWTH =================
const R={now:c8('now'),tap:c8('tap'),reach:c8('reach'),most:c8('most'),start:c8('start'),where:c8('where'),long:c8('long'),one:c8('one'),over:c8('overpay'),five:c8('five'),fifty:c8('fifty'),steady:c8('steady'),other:c8('other'),inv:c8('invest'),many:c8('many'),grow:c8('grow'),more:c8('more'),fall:c8('fall'),nob:c8('nobody'),which:c8('which'),st2:c8('steady',2),maybe:c8('maybe'),ear:c8('earlier'),pt:c8('point'),sit:c8('sit'),last:c8('last'),not:c8('not'),first:c8('first')};
const T8a=W.s8[0]+.05,T8b=R.one-.2,T8c=R.pt-.25;
function growMaster(t){const tx=kf(t,[[T8a+.35,1335],[R.reach+.3,1690],[R.where-.3,1690],[R.where+.35,-420]]),z=io(P(t,R.where+.35,1.0));X.save();X.translate(960,540);X.scale(1+.6*z,1+.6*z);X.translate(-mix(960,1320,z),-mix(540,712,z));
 master(t,{tx,show:SHOW,f:[0,.75],hole:0,pour:[R.reach+.35,R.where-.65],py:520,cap:1-clamp(z*12),focus:4,done:[0,1,3],doneAt:{0:-9,1:-9,3:T8a+.3}});gauge(MX[3],GY-34,104,38,3);if(z<.05)INTANK();X.restore();zcap(3,984,P(z,.88,.12));zcap(4,1552,P(z,.88,.12));
 if(z<.3)alpha(1-z*3,()=>{title(t,T8a+.3,['LAST JOB: GROWTH'],1130,78,72);sticker('WHERE MOST PEOPLE START',1190,450,48,back(P(t,R.most-.05,.35)),-.02,CARD)});
 if(t>R.where)sticker('WHERE FOR THE LONG TERM?',760,178,84,back(P(t,R.where+.95,.35)),-.015,INK,'#fff');
 example('Example figures')}
function fork(t){X.drawImage(paper,0,0);const r=io(P(t,R.other-.25,.7));ground(905);if(r>0)alpha(r,()=>{blob(1450,560,410,'rgba(150,202,255,.6)',t,3);ground(905);dash(960,60,960,890,1,'#0F121855',5)});
 X.save();X.translate(420*(1-r),0);blob(520,560,410,WARM,t);ground(905);
 title(t,R.over-.25,[['OVERPAY',HLO]],590,90,96);hand('£1,000 off a mortgage at 5%',590,190,56,P(t,R.five-.1,.3));
 const hk=back(P(t,T8b+.25,.45));if(hk>0)sprite('house',330,908,470*hk);
 for(let i=0;i<5;i++){const a=i==0?R.fifty:mix(R.fifty+.7,R.steady+.9,i/4),k=P(t,a-.25,.25);if(k<=0)continue;at(740,905-(i+.5)*78-(1-out(k))*90,()=>alpha(k,()=>{pc(0,0,330,74,i%2?'#BFD6C4':'#cfe2d2',30+i,5,3);txt('YEAR '+(i+1),-146,2,30,O,'#24483A','left',600);txt('£50',146,3,46,A,'#24483A','right')}),(rnd(i+4)()-.5)*.012)}
 sticker('STEADY',740,400,70,back(P(t,R.steady-.05,.35))*(1+.16*pulse(t,R.st2,.6)),-.03,GRN,INK);X.restore();
 if(r>0){title(t,R.inv-.25,[['INVEST',HLB]],1430,90,96);hand('over many years',1430,190,56,P(t,R.many-.1,.3));
  const h=lin(t,[[R.other,330],[R.many,350],[R.more+.1,610],[R.fall-.1,600],[R.fall+.6,300]])+(t>R.fall+.6?170*(.5-.5*Math.cos((t-R.fall-.6)*1.7))+45*Math.sin((t-R.fall-.6)*3.9):0);
  sprite('tree',1390,908,Math.max(230,h)*r,{r:Math.sin(t*1.5)*.012});
  const y0=905-350;dash(1110,y0,1690,y0,out(P(t,R.many,.5)),INK,5);
  const ar=(d,a,l,c)=>{const k=P(t,a,.35);if(k<=0)return;const y=y0-d*20,e=out(k)*150*d;X.save();X.strokeStyle=c;X.lineWidth=16;X.lineCap='round';X.lineJoin='round';X.beginPath();X.moveTo(1755,y);X.lineTo(1755,y-e);X.moveTo(1755-34,y-e+34*d);X.lineTo(1755,y-e);X.lineTo(1755+34,y-e+34*d);X.stroke();X.restore();sticker(l,1755,y-d*200,38,back(k),0,CARD)};
  ar(1,R.grow,'MORE','#178AFD');ar(-1,R.fall-.05,'LESS',RED);
  sticker('A MAYBE',1390,290,70,back(P(t,R.nob-.05,.35))*(1+.16*pulse(t,R.maybe,.6)),.03,HLB,INK)}
 sticker('Earlier episode: overpay the mortgage or invest?',960,970,38,back(P(t,R.ear-.1,.35)),0,CARD,INK,O,600,.7);
 example('Interest saved at 5%, about £50 a year. The tree is a picture, not a forecast.')}
function sits(t){master(t,{tx:1690,show:SHOW,f:[0,.75],hole:0,pour:[T8c-1,1e9],py:480,focus:t>R.last-.1?4:null,done:[0,1,3],doneAt:{}});gauge(MX[3],GY-34,104,38,3);INTANK();
 [[MX[0],'1'],[(MX[1]+MX[2])/2,'2'],[MX[3],'3'],[MX[4]-125,'4']].forEach(([x,n],j)=>{const k=back(P(t,R.pt+.1+j*.22,.35));if(k<=0)return;const u=j==3&&t>R.last-.1?1.45:1;at(x,j==1?505:j==3?600:495,()=>{X.save();sh(12,7);X.beginPath();X.arc(0,0,40,0,7);X.fillStyle=ORG;X.fill();X.restore();txt(n,0,3,50,A)},0,k*u)});
 title(t,t<R.last-.2?T8c+.2:R.last-.2,t<R.last-.2?['WHERE IT SITS']:[['THE LAST JOB, NOT THE FIRST',HLO]],1130,78,72);
 example('Example figures')}
ev(T8a+.3,'whoosh',.6);ev(R.most,'pop',.6);ev(R.where+.35,'thud',.6);ev(T8b,'whoosh',.7);ev(R.over-.2,'pop',.6);for(let i=0;i<5;i++)ev(i==0?R.fifty:mix(R.fifty+.7,R.steady+.9,i/4),'thud',.5);ev(R.steady,'pop',.7);ev(R.other-.1,'whoosh',.5);ev(R.grow,'marker',.7);ev(R.fall,'marker',.8);ev(R.nob,'pop',.7);ev(R.ear,'paper',1);ev(T8c,'whoosh',.7);for(let j=0;j<4;j++)ev(R.pt+.15+j*.22,'pop',.5);ev(R.last-.1,'thud',.6);
// ================= 9 THE WHOLE ORDER, THEN THE LIMITS =================
const Y={turn:c9('turn'),start:c9('start'),run:c9('run'),mo:c9('months'),one:c9('one'),eight:c9('eight'),buf:c9('buffer'),nine:c9('nine'),t23:c9('twenty-three'),leak:c9('leak'),by:c9('by'),t38:c9('thirty-eight'),three:c9('three'),tank:c9('tank'),from:c9('from'),six:c9('six'),grow:c9('grow'),st2:c9('start',2),if1:c9('if'),match:c9('match'),along:c9('alongside'),now:c9('now'),hon:c9('honest'),this:c9('this'),debt:c9('debt'),exp:c9('expensive'),at:c9('at'),t25:c9('twenty-five'),hole:c9('hole'),sav:c9('savings'),keep1:c9('keep'),keep:c9('keep',2),cheap:c9('cheap'),drips:c9('drips'),ord:c9('order',2),it2:c9('it',2),tap2:c9('tap',3),every:c9('every'),inc:c9('income'),goes:c9('goes'),bigger:c9('bigger',2),make:c9('make'),if2:c9('if',2),hard:c9('hard'),free:c9('free'),ind:c9('independent'),adv:c9('advice'),video:c9('video')};
const T9a=W.s9[0]+.05,T9b=Y.now-.25,T9c=Y.it2-.25,T9d=Y.if2-.4;
const RE=Y.three+.75,TR=Y.by-.3; // three months saved is complete at RE; the buffer moves into the tank at TR
const rm=t=>lin(t,[[Y.one-.2,0],[Y.eight+.35,8],[Y.nine-.1,8],[Y.leak+.3,23],[TR+.65,23],[RE,38],[Y.keep1-.1,38],[Y.six+.3,44]]);
function replay(t){const m=rm(t),go=t>Y.run-.3,tx=kf(t,[[Y.turn-.1,1690],[Y.start+.15,250],[Y.nine-.5,250],[Y.nine+.2,620],[Y.leak+.45,620],[Y.by+.25,1335],[Y.st2-.2,1335],[Y.grow+.1,1690]]);
 // the buffer's £1,500 is month one of the tank, so it leaves the bucket as it enters the tank
 const bk=io(P(t,Y.turn+.1,1.1)),bal=clamp(1-(m-8)/15),mv=io(P(t,TR,.6)),f0=clamp(m/7.5)*(1-mv),hole=62*bk*Math.sqrt(bal);
 const lv=mix(3,0,bk)+mv*1+(m>23?2*(m-23)/15:0);
 const p=t<Y.one-.3?null:t<Y.nine-.5?[Y.one-.3,Y.eight+.2]:t<Y.leak+.4?[Y.nine+.2,Y.leak]:t<Y.st2-.2?[Y.by+.25,Y.st2-.55]:[Y.grow+.1,1e9];
 const done=[];if(m>=7.9)done.push(0);if(m>=22.9)done.push(1);if(m>=37.9)done.push(3);
 master(t,{tx,show:SHOW,f:[f0,mix(.4,.75,1-bal)],hole,pour:p,py:t<Y.leak+.4?590:t<Y.st2-.2?560:480,done,doneAt:{0:Y.eight+.35,1:Y.leak+.3,3:RE},match:t>Y.match-.2?1:0});
 gauge(MX[3],GY-34,104,38,Math.min(6,lv));
 if(t<Y.turn)INTANK();else if(mv>0)INTANK(back(P(t,TR+.45,.3)));
 if(t>TR-.05&&t<TR+.75)for(let i=0;i<26;i++){const u=(t-TR-i*.012)/.42;if(u>0&&u<1)coin(mix(250,1335,u),mix(585,565,u)-4*u*(1-u)*150+(rnd(i+3)()-.5)*44,32,Math.floor(rnd(i+8)()*8+u*12)%8)}
 if(go)dayCard(960,428,'MONTH',''+Math.max(1,Math.floor(m+.02)),.72*back(P(t,Y.run-.2,.35)),-.02,ORG,m>=9.98?130:150);
 const S=[[T9a+.3,'BACK TO THE START'],[Y.mo-.1,'MONTHS 1 TO 8: THE BUFFER'],[Y.nine-.1,'MONTHS 9 TO 23: THE LEAK'],[TR-.05,'MONTHS 24 TO 38: THE TANK'],[RE,'MONTH 38: THREE MONTHS SAVED'],[Y.from-.05,'THEN TOWARDS SIX, OR GROWTH'],[Y.if1-.1,'A MATCH CAN RUN ALONGSIDE']];
 let q=S[0];for(const v of S)if(t>=v[0])q=v;title(t,q[0],[q[1]],1130,78,72);
 if(t>Y.match-.2){const u=back(P(t,Y.match-.1,.35));at(MX[2]+42,718,()=>{X.lineWidth=9;X.strokeStyle=DGRN;X.beginPath();X.ellipse(-30,0,172*u,182*u,0,0,6.283*out(P(t,Y.match-.1,.6)));X.stroke()})}
 example('Example: £200 a month, one job at a time. A match is not counted in the months.')}
function limits(t){X.drawImage(paper,0,0);const s=io(P(t,Y.this-.35,.6));
 if(s<1)alpha(1-s,()=>{blob(960,540,470,WARM,t);big('THE HONEST LIMITS',960,540,190,t,T9b+.15,INK,HLO)});
 if(s<=0)return;alpha(s,()=>{blob(520,520,400,WARM,t);ground(905);const r=out(P(t,Y.cheap-.25,.6));
 // left: coins in and out in proportion, 2.68 in for every 25.09 out
 const q=1/1.25,f=lin(t,[[Y.this,.75],[Y.keep+.4,.12]]);const stand=x=>{pc(x,810,300,190,'#A98A5C',15,8,4);pc(x,712,390,32,'#8d6f45',16,5,3)};
 const one=(x,R0,rin,rout,ff,sd)=>{stand(x);stream(t,T9b,1e9,x,335,470,rin,40,sd,0,8);tap(x,335,190,{x0:-1500});stream(t,T9b,1e9,x+74,592,902,rout,34,sd+1,170,8,{v0:-120,g:700});bucket(x,700,340,ff,{front:holeOn(R0,-150,140)})};
 if(r>0){X.save();X.translate((1-r)*1100,0);one(1430,17,2.68*q,.7,.72,85);X.restore()}
 one(520,96,2.68*q,25.09*q,f,80);
 title(t,Y.this-.1,[t<Y.cheap-.2?'IT ASSUMES THE DEBT IS EXPENSIVE':'CHEAP DEBT CAN CHANGE THE ORDER'],1130,78,72);
 sticker('SAVINGS INTEREST: 2.68%',950,400,44,back(P(t,Y.sav-.4,.35)),-.02,GRN,INK);sticker('CARD INTEREST: 25.09%',1010,640,44,back(P(t,Y.t25-.1,.35)),.02,RED,'#fff');
 sticker('WITH AN EXPENSIVE CARD',520,966,46,back(P(t,Y.exp-.1,.3)),0,INK,'#fff');
 if(r>0){sticker('WITH A CHEAP, FIXED DEBT',1430,966,46,back(P(t,Y.cheap,.3)),0,CARD);sticker('BARELY DRIPS',1748,600,48,back(P(t,Y.drips-.3,.3)),-.03,CARD)}});
 if(s>0)example('Left: coins drawn in proportion, 2.68 of savings interest in for every 25.09 of card interest out')}
const SP=[[0,.55],[1.15,1.5],[2.5,3.1],[4.1,4.35],[5.2,6]];
function unsteady(t){X.drawImage(paper,0,0);blob(560,560,450,SKY,t);ground(905);const g=io(P(t,Y.bigger-.15,.7)),h=mix(300,520,g);
 SP.forEach(([a,b],i)=>stream(t,T9c+.2+a,T9c+.2+b,560,320,905-h*.8,22,44,90+i,0,14));tap(560,320,232,{x0:-1500});
 bucket(560,905,h,lin(t,[[T9c,.25],[Y.goes,.45],[Y.bigger,.4],[Y.if2,.62]]),{k:'bucketg',r:wob(t,Y.bigger+.4,8,6)*.02});
 title(t,T9c+.2,['IT ASSUMES THE TAP','RUNS EVERY MONTH'],1370,150,92);
 const M='JAN FEB MAR APR MAY'.split(' ');M.forEach((m,i)=>{const a=mix(Y.tap2-.1,Y.goes,i/4),k=back(P(t,a,.3)),ok=i%2==0;if(k<=0)return;const x=1010+i*182,y=480;dayCard(x,y,m,'',.62*k,(rnd(i+3)()-.5)*.06,ok?GRN:ORG);if(ok)tick(x,y+20,.8,P(t,a+.15,.3));else{X.save();X.strokeStyle='#8a8d92';X.lineWidth=12;X.lineCap='round';X.beginPath();X.moveTo(x-24,y+20);X.lineTo(x+24,y+20);X.stroke();X.restore()}});
 if(t>Y.bigger-.2)title(t,Y.bigger-.15,['A BIGGER BUCKET',['MAY COME FIRST',HLG]],1370,690,92);
 example('Green: pay came in. Orange: it did not.')}
function advice(t){X.drawImage(paper,0,0);blob(540,560,450,'rgba(160,228,190,.55)',t);ground(905);const k=P(t,T9d+.1,.35),rg=t>Y.free-.4?Math.sin(t*46)*.022*(Math.sin(t*3.1)>-.3?1:0):0;if(k>0)sprite('phone',540,908,520*back(k),{r:rg});
 if(rg)for(const d of[-1,1])for(let i=0;i<3;i++)alpha(.35+.4*Math.sin(t*9-i),()=>{X.lineWidth=11;X.lineCap='round';X.strokeStyle=DGRN;X.beginPath();const x=540+d*(330+i*38);X.arc(540,480,Math.abs(x-540),d>0?-.42:Math.PI-.42,d>0?.12:Math.PI+.12);X.stroke()});
 hand('repayments already hard to meet?',1400,270,64,0);hand('if repayments are already hard to meet',1400,280,60,P(t,T9d+.4,.3));
 title(t,Y.free-.15,['FREE, INDEPENDENT',['DEBT ADVICE',HLG]],1400,430,120);hand('helps more than any video',1400,730,66,P(t,Y.video-.7,.3));
 example('Free debt advice charities and services exist in many countries')}
ev(T9a+.3,'whoosh',.6);for(let i=0;i<8;i++)ev(mix(Y.one-.1,Y.eight+.3,i/8),'clink',.5);ev(Y.eight+.35,'chime',.5);for(let i=0;i<10;i++)ev(mix(Y.nine,Y.leak+.3,i/10),'paper',.55);ev(Y.leak+.45,'chime',.5);for(let i=0;i<10;i++)ev(mix(TR+.1,RE-.1,i/10),'clink',.45);ev(RE,'chime',.6);ev(Y.st2-.2,'whoosh',.5);ev(Y.match-.1,'marker',.7);ev(T9b,'whoosh',.7);ev(Y.hon-.1,'thud',.7);ev(Y.t25,'pop',.7);ev(Y.sav-.4,'pop',.6);ev(Y.cheap-.2,'whoosh',.5);ev(Y.drips-.3,'pop',.5);ev(T9c,'whoosh',.7);for(let i=0;i<5;i++)ev(mix(Y.tap2-.1,Y.goes,i/4),'pop',.4);ev(Y.bigger-.1,'whoosh',.5);ev(T9d,'whoosh',.7);ev(T9d+.45,'thud',.7);ev(Y.free-.1,'pop',.8);
// ================= 10 QUESTION, RECAP, NEXT, END =================
const Z={com:c10('comments'),which:c10('which'),most:c10('most'),skip:c10('skip'),why:c10('why'),so:c10('so'),first:c10('first'),second:c10('second'),any:c10('any'),third:c10('third'),then:c10('then'),gr:c10('growth'),and3:c10('and',3),jar:c10('jar'),floor:c10('floor'),with_:c10('with'),closed:c10('closed'),noth:c10('nothing'),into:c10('into'),same:c10('same'),s2:c10('same',2),better:c10('better'),next:c10('next'),min:c10('minimum'),same3:c10('same',3),card:c10('card'),paid:c10('paid'),min2:c10('minimum',2),can:c10('can'),dec:c10('decades'),sub:c10('subscribe'),that:c10('that',2),thanks:c10('thanks')};
const T10a=W.s10[0]+.05,T10b=Z.so-.25,T10c=Z.and3-.3,T10d=Z.next-.25,T10e=DUR-12;
function question(t){master(t,{tx:-900,show:SHOW,f:[.95,.5],hole:62,done:[],doneAt:{}});
 title(t,Z.com-.5,['FOR THE COMMENTS'],1130,78,72);title(t,Z.which-.05,[['WHICH JOB DO MOST PEOPLE SKIP?',HLO]],960,235,124);hand('and why?',960,365,84,P(t,Z.why-.1,.3));
 const u=(t-Z.which)*2.6,i=((Math.floor(u)%5)+5)%5,e=u-Math.floor(u);if(t>Z.which+.2)at(MX[i],482-Math.sin(Math.min(1,e*1.6)*Math.PI)*34,()=>{X.save();sh(12,7);X.beginPath();X.arc(0,0,48,0,7);X.fillStyle=ORG;X.fill();X.restore();txt('?',0,4,66,A)});
 example('A view on people in general, not about anyone’s own money')}
function recap(t){X.drawImage(paper,0,0);blob(960,580,470,SKY,t);ground(905);title(t,T10b+.2,['IN SHORT: THE ORDER'],1110,90,92);
 const K=[[300,'SMALL BUCKET',Z.first],[740,'LEAK + FREE MONEY',Z.second],[1180,'BIG TANK',Z.third],[1620,'GROWTH',Z.then]];
 K.forEach(([x,l,a],i)=>{const c=P(t,T10b-.3+i*.1,.45),k=back(P(t,a-.15,.35));at(x,545+(1-out(c))*700+Math.sin(t*1.7+i)*4,()=>{pc(0,0,400,640,CARD,120+i,11,5);if(k>0)at(0,0,()=>{
  if(i==0)bucket(0,170,310,.95,{k:'bucketg'});
  if(i==1){bucket(-82,175,215,.5,{front:holeOn(62,-150,60)});stream(t,a,1e9,-64,128,172,6,20,95,20,4);const q=back(P(t,Z.any-.1,.35));if(q>0)at(135,-60,()=>tap(0,0,150,{x0:-46}),0,q);if(q>=1)stream(t,Z.any+.2,1e9,135,-56,165,9,24,96,0,4)}
  if(i==2){stream(t,a,1e9,0,-255,-120,9,26,97,0,16);sprite('tank',0,175,330)}
  if(i==3)sprite('tree',0,178,lin(t,[[a,250],[a+1.6,400]]),{r:Math.sin(t*1.5)*.012});
  txt(l,0,248,i==1?44:50,O,INK,'center',600)},0,k);X.save();sh(10,6);X.beginPath();X.arc(-140,-250,46,0,7);X.fillStyle=ORG;X.fill();X.restore();txt(''+(i+1),-140,-247,58,A)},(rnd(i+7)()-.5)*.03)});
 example('A widely used order. Not personal advice.')}
function floor(t){X.drawImage(paper,0,0);const k=io(P(t,Z.jar-.35,1.15)),z=io(P(t,Z.same-.35,1.1)),y0=935,s=mix(1,.47,z);
 X.save();X.translate(mix(0,110,z),mix(0,95,z));X.scale(s,s);X.translate(0,-mix(0,935,k)*(1-z));
 blob(700,430,430,SKY,t);blob(960,1560,560,'rgba(160,228,190,.5)',t,3);ground(1835);plank(884,46);
 at(700,907,()=>pc(0,0,150,52,'#BFD6C4',71,5,3),-.02);
 alpha(z>0?P(z,.93,.07):1-P(t,Z.jar-.6,.25),()=>{stream(t,-3,1e9,700,250,440,17,46,1);tap(700,262,390)});bucket(700,884,494,.96);jar(700,1830,1,0);
 if(k<1&&z<=0){title(t,T10c+.2,['REMEMBER'],1400,300,130);title(t,T10c+.4,[['THIS BUCKET?',HLG]],1400,460,130)}
 if(k>.2)alpha(k,()=>{card(258,y0+365,360,-.05);sticker('£0 OWED',258,y0+528,58,back(P(t,Z.closed-.3,.3)),-.02,GRN,INK);
  if(z<1)alpha(1-z,()=>{big('£0',1330,y0+400,330,t,Z.noth-.05,DGRN,HLG);hand('falling through the floor',1330,y0+630,76,P(t,Z.into-.3,.3))})});
 X.restore();
 if(z>0)alpha(z,()=>{title(t,Z.same-.1,['SAME £200.'],1420,270,118);title(t,Z.s2-.1,['SAME PLACES.'],1420,420,118);title(t,Z.better-.15,[['BETTER ORDER.',HLG]],1420,650,150)});
 example('Example: the £3,000 card cleared, £200 a month carrying on')}
function nextUp(t){X.drawImage(paper,0,0);blob(520,540,450,WARM,t);ground(905);const sb=t>Z.sub-.15;
 card(520,400,480*back(P(t,T10d+.3,.4)),-.04+Math.sin(t*1.2)*.008);sticker('£3,000 OWED',520,630,64,back(P(t,Z.card-.3,.3)),-.02,INK,'#fff');
 const y=lin(t,[[Z.paid,1],[Z.dec+.2,20]]);if(t>Z.paid-.2)dayCard(520,800,'YEAR',y>=20?'20+':''+Math.floor(y),.78*back(P(t,Z.paid-.2,.35)),-.02,ORG,y>=20?118:150);
 hand('next time',1360,200,84,P(t,T10d+.3,.3));title(t,Z.min-.15,['THE MINIMUM',['PAYMENT',HLO]],1360,340,160);
 hand('how a small payment can take decades',1360,680,58,P(t,Z.can-.3,.3));
 sticker('SUBSCRIBE TO SEE IT DRAWN OUT',1360,810,62,back(P(t,Z.sub-.1,.35)),-.015,ORG);
 example('Example: £3,000 at 25.09%. Minimum payment: interest plus 1% of the balance, at least £5 (about 28 years).')}
function endCard(t){X.drawImage(paper,0,0);at(1420,360,()=>{pc(0,0,620,190,INK,3,12);X.drawImage(logo,-265,-54,530,107.7)},-.026);at(1712,268,()=>{X.fillStyle='#E9DFA8bb';X.fillRect(-72,-20,144,40)},.35);
 arrow(1150,650,1225,480,out(P(t,T10e+.7,.5)),ORG,-20);txt('Click the logo to subscribe',1420,690,62,O,INK,'center',600);
 txt('The narration is an AI-generated voice.',1420,800,30,I,'#4a4c52','center',600);txt('General information only, not financial advice.',1420,848,30,I,'#4a4c52','center',600)}
ev(T10a,'whoosh',.6);ev(Z.which,'pop',.8);for(let i=0;i<9;i++)ev(Z.which+.4+i*.385,'pop',.25);ev(T10b,'whoosh',.6);for(const q of[Z.first,Z.second,Z.third,Z.then])ev(q-.1,'thud',.6);ev(Z.any,'pop',.5);ev(T10c,'whoosh',.6);ev(Z.jar-.3,'whoosh',.8);ev(Z.noth,'chime',.7);ev(Z.same-.3,'whoosh',.6);ev(Z.same,'pop',.6);ev(Z.s2,'pop',.6);ev(Z.better,'thud',1);ev(T10d,'whoosh',.7);ev(Z.min,'pop',.8);for(let i=0;i<9;i++)ev(mix(Z.paid,Z.dec,i/9),'paper',.6);ev(Z.sub,'chime',.6);ev(T10e,'whoosh',.6);
RUN.push([T6a,freeMaster,0],[T6b,match,.55],[T6c,year,.5],[T6d,catch_,.5],[T6e,vary,.5],[T7a,tankMaster,.55],[T7b,jobGoes,.55],[T7c,oneMonth,.5],[T7d,tank,.55],[T7e,badYear,.5],[T8a,growMaster,.55],[T8b,fork,.55],[T8c,sits,.55],[T9a,replay,.55],[T9b,limits,.5],[T9c,unsteady,.5],[T9d,advice,.5],[T10a,question,.55],[T10b,recap,.5],[T10c,floor,.55],[T10d,nextUp,.55],[T10e,endCard,.5]);
