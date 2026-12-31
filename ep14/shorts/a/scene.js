// Episode 14 Short A. Two lorries carry the same £30,000 through one year. 1 coin = £1,000, drawn to scale. Gates: what it costs to get in to, and out of, a home.
// Everything is a function of time: frame(t) draws any moment.
const TRK=[im('s_lorry.png'),im('s_lorry_b.png')],HOUSE=im('s_house.png'),BOOTH=im('s_booth.png');
if(F.start!==30000||F.start-F.cin+F.bg-F.out!==F.b||F.start+F.rg!==F.n||F.n-F.b!==F.lead||F.cin+F.out!==F.tot)throw 'figures';
const gbp=n=>'£'+Math.round(n).toString().replace(/\B(?=(\d{3})+$)/g,',');
const RD=[846,1206],TX=118,TS=.4,CW2=54,CH=14,COL=['#B4520A','#0F62B8'],PC=[ORG,'#178AFD'],NM=['BUYER','RENTER'],SX=624,BX=797;
const C={same:cue('same'),one:cue('one'),ahead:cue('ahead'),why:cue('why'),watch:cue('watch'),gates:cue('gates'),in:cue('in'),pays:cue('pays'),in5:cue('five'),surv:cue('survey'),ren:cue('renter',2),drives:cue('drives'),now:cue('now'),year:cue('year',2),home:cue('home'),gains:cue('gains'),nine:cue('nine'),saves:cue('gains',2),five6:cue('five',2),they:cue('they'),leave:cue('leave'),out:cue('out'),out5:cue('five',3),sell:cue('sell'),thats:cue("that's"),ten:cue('ten'),so:cue('so'),time:cue('time'),full:cue('full')-.12};
// ---- coins on the move: [lane, first coin leaves, gap, sizes in £1,000, pay or gain]
const split=n=>{const k=n/1000,a=Array(Math.floor(k+1e-9)).fill(1),r=Math.round((k-a.length)*10)/10;return r>0?[...a,r]:a};
const FL=.5,MOVE=[[0,C.in5-.05,.17,split(F.cin),'pay'],[0,C.nine-.35,.13,split(F.bg),'gain'],[1,C.five6-.35,.17,split(F.rg),'gain'],[0,C.out5-.05,.2,split(F.out),'pay']];
const RW=[C.why-.1,C.why+.85],ENDV=[F.b/1000,F.n/1000],r1=x=>Math.round(x*10)/10;
// what is on lorry j, and what lane j has paid at the gates, in £1,000
// the hook runs the whole year in a few seconds: the same amounts, driven by the lorry's place on the road
const HK=[2.0,4.55],hp=t=>pos(0,t),HV=t=>{const p=hp(t),g=(a,d)=>io(P(p,a,d));return[Math.round(5*g(10,240)),Math.round(9*g(HX-120,300)),r1(F.out/1000*g(G2+10,240)),r1(F.rg/1000*g(HX-120,300))]};
function load(j,t){if(t<RW[0]){const h=HV(t);return r1(j?30+h[3]:30-h[0]+h[1]-h[2])}if(t<RW[1])return mix(ENDV[j],30,io(P(t,RW[0],RW[1]-RW[0])));let n=30;for(const[l,s,g,z,k]of MOVE)if(l===j)z.forEach((q,i)=>{if(k=='pay'){if(t>=s+i*g)n-=q}else if(t>=s+i*g+FL)n+=q});return r1(n)}
function paid(j,t){if(t<RW[0]){const h=HV(t);return j?0:r1(h[0]+h[2])}if(t<RW[1])return j?0:F.tot/1000*(1-io(P(t,RW[0],RW[1]-RW[0])));let n=0;for(const[l,s,g,z,k]of MOVE)if(l===j&&k=='pay')z.forEach((q,i)=>{if(t>=s+i*g+FL)n+=q});return r1(n)}
// ---- the road: gate one at 0, the home at 640, gate two at 1280, then open road. Each lane has its own position.
const HX=760,G2=1520,END=2280,DR=[[[C.surv+.55,1.75,0,HX],[C.they+.1,1.7,HX,G2],[C.sell+.75,1.6,G2,END]],[[C.drives-.15,1.6,0,HX],[C.they,1.7,HX,G2],[C.sell+.55,1.6,G2,END]]];
function pos(j,t){if(t<RW[0])return t<HK[0]?-230*Math.pow(1-P(t,0,1.5),2):mix(0,END,io(P(t,HK[0],HK[1]-HK[0])));if(t<RW[1])return mix(END,0,io(P(t,RW[0],RW[1]-RW[0])));let s=0;for(const[a,d,p,q]of DR[j])if(t>=a)s=mix(p,q,io(P(t,a,d)));return s}
const moving=(j,t)=>Math.min(1,Math.abs(pos(j,t+.02)-pos(j,t-.02))/.04/260);
let BG,COIN;function off(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const Q=X,g=GP;X=c.getContext('2d');GP=null;f();X=Q;GP=g;return c}
function bake(){COIN=off(CW2*4,CH*4+4,()=>{X.scale(4,4);const g=lg(0,0,CW2,0,['#8A5A12','#E8B445','#FFE39A','#E2A93A','#7E500E']);X.beginPath();X.roundRect(.7,.7,CW2-1.4,CH-1.4,4);X.fillStyle=g;X.fill();X.strokeStyle='#6E4710';X.lineWidth=1.3;X.stroke();X.globalAlpha=.4;X.lineWidth=1;for(let x=6;x<CW2-3;x+=4){X.beginPath();X.moveTo(x,3.4);X.lineTo(x,CH-3.4);X.stroke()}X.globalAlpha=.75;X.fillStyle='#FFF1C4';X.fillRect(5,1.9,CW2-10,1.5)});
 BG=off(1080,1920,()=>{X.drawImage(paper,0,0);[['rgba(255,188,104,.42)',RD[0]],['rgba(150,202,255,.42)',RD[1]]].forEach(([c,y],q)=>{X.beginPath();for(let i=0;i<=60;i++){const g=i/60*6.2832,r=1+.02*Math.sin(g*5+q)+.014*Math.sin(g*11);X.lineTo(480+Math.cos(g)*r*440,y-150+Math.sin(g)*r*162)}X.fillStyle=c;X.fill()});
 X.fillStyle='#CDB086';X.save();sh(18,-3);X.fillRect(-30,RD[1]+30,1140,900);X.restore();X.beginPath();X.rect(-30,RD[1]+30,1140,900);tex();
 for(const y of RD)pc(540,y+12,1180,42,'#3B3D46',y,6,3)})}
function coins(x,y,n){const k=Math.floor(n+1e-6),r=n-k;let c=0;for(let i=0;i<k;i++){const q=Math.floor(i/10);X.drawImage(COIN,x+q*58-CW2/2,y-(i%10+1)*CH,CW2,CH+1)}if(r>.02){const q=Math.floor(k/10);X.drawImage(COIN,x+q*58-CW2/2,y-(k%10)*CH-CH*r,CW2,CH*r)}}
const slot=(n)=>{const i=Math.max(0,Math.ceil(n-1e-6)-1);return[Math.floor(i/10),n-Math.floor(i/10)*10]};   // column and height of the top of a pile
const bed=j=>RD[j]-76,CX0=TX+40;
function spr(i,x,y,w){const h=w*i.height/i.width;X.save();sh(11,6);X.drawImage(i,x-w/2,y-h,w,h);X.restore();return h}
function lorry(j,t,o){const y=RD[j]+6,i=TRK[j],m=o?0:moving(j,t),b=o?0:m*Math.sin(t*31+j)*1.7+(1-m)*Math.sin(t*44+j*2)*.55,a=(o?0:pos(j,t))/25;at(TX,y+b,()=>{const w=i.width*TS,h=i.height*TS;X.save();sh(12,6);X.drawImage(i,0,-h,w,h);X.restore();
  for(const[wx,wy]of[[280,265],[872,262]]){X.save();X.translate(wx*TS,-h+wy*TS);X.beginPath();X.arc(0,0,57*TS,0,7);X.clip();X.rotate(a);X.drawImage(i,-wx*TS,-wy*TS,w,h);X.restore()}});return b}
function sign(x,y,a,b,k,big){if(k<=0)return;at(x,y,()=>{pc(0,0,164,92,CARD,a.length+3,6,4);txt(a,0,-23,29,A,INK);txt(b,0,17,46,A,big)},-.02,k)}
function gate(j,x,t,which){if(x<-160||x>1240)return;const y=RD[j];spr(BOOTH,x,y+2,124);
 const lift=j||(which&&t<RW[1])?1:which?io(P(t,C.sell+.5,.5)):t<RW[0]?1:io(P(t,C.surv+.3,.5)),kn=!j&&!which&&t>RW[1]-.2?wob(t,C.watch,22,3.2)*.09:!j&&which?wob(t,C.out,22,3.2)*.09:0;
 X.fillStyle='#4a4d58';pc(x+76,y-32,20,66,'#4a4d58',5,4,1);at(x+76,y-60,()=>{X.save();sh(7,4);X.fillStyle=CARD;X.fillRect(-158,-11,172,22);X.restore();for(let i=0;i<8;i++){X.fillStyle=i%2?'#fff':'#C63A2B';X.fillRect(-154+i*20,-8,20,16)}X.fillStyle='#22232A';X.beginPath();X.arc(0,0,11,0,7);X.fill()},lift*1.42+kn);
 const amt=j?'£0':gbp(which?F.out:F.cin),p=!j?1+.1*pulse(t,which?C.out5:C.in5,.6):1+.1*pulse(t,which?C.out5+.9:C.drives,.6);const near=x>SX?1-P(x-SX,4,20):1-P(SX-x,70,70);alpha(near,()=>sign(x-4,y-232,which?'TO GET OUT':'TO GET IN',amt,p,j?DGRN:RED))}
function home(j,x,t){if(x<-160||x>1240)return;const y=RD[j];spr(HOUSE,x,y+3,182);const near=1-P(Math.abs(x-SX),70,70);if(near<=0)return;X.save();X.globalAlpha*=near;const m=Math.min(12,1+Math.floor(P(t,C.year-.15,1.5)*12)),g=j?C.five6-.3:C.nine-.3,k=back(P(t,g,.32)),mk=back(P(t,C.year-.2,.25))*(1-P(t,g-.12,.12));
 if(mk>0)at(x,y-150,()=>{pc(0,0,136,96,CARD,6,7,3);pc(0,-32,136,34,ORG,8,0,2);txt('MONTH',0,-31,26,A);txt(String(m),0,18,50,A)},.03,mk);
 if(k>0)at(x,y-118,()=>{pc(0,0,178,70,'#A0E4BE',7,7,4);txt('+'+gbp(j?F.rg:F.bg),0,1,46,A)},-.02,k);X.restore()}
function tray(j,t,o){const y=RD[j],n=paid(j,t),p=!j&&!o?1+.12*pulse(t,C.ten-.05,.7):1;pc(BX,y-128,142,268,CARD,40+j,9,4);at(BX,y-228,()=>{txt('PAID AT',0,-17,25,O,INK,'center',600);txt('THE GATES',0,10,25,O,INK,'center',600)});at(BX,y-178,()=>{if(!j&&!o&&t>=C.ten-.1&&t<C.full+1)hl(0,0,134,48,'#FFBC68',out(P(t,C.ten-.1,.3)));txt(n>0?gbp(t>=RW[0]&&t<RW[1]?Math.round(n)*1000:n*1000):'£0',0,1,n>0?39:46,A,j?DGRN:n>0?RED:INK)},0,p);
 X.fillStyle='#8E6337';X.fillRect(BX-50,y-6,100,7);if(n>0)coins(BX,y-6,n)}
function fly(t){for(const[j,s,g,z,k]of MOVE){let n=k=='pay'?0:0;z.forEach((q,i)=>{const u=P(t,s+i*g,FL);if(u<=0||u>=1)return;const e=io(u)*.5+u*.5;let a,b;
   if(k=='pay'){const h=load(j,s+i*g+1e-4),[c,H]=slot(h+q);a=[CX0+c*58,bed(j)-H*CH];b=[BX,RD[j]-6-(paid(j,s+i*g+FL+1e-4))*CH]}
   else{const h=load(j,s+i*g+FL+1e-4),[c,H]=slot(h);a=[SX,RD[j]-262];b=[CX0+c*58,bed(j)-H*CH]}
   const x=mix(a[0],b[0],e),y=mix(a[1],b[1],e)-Math.sin(u*Math.PI)*(k=='pay'?70:60);X.save();sh(6,4);X.drawImage(COIN,x-CW2/2,y,CW2,CH*q+(q==1?1:0));X.restore()})}}
const what=(j,t)=>{if(j)return'cash in savings';const p=paid(0,t),n=load(0,t);return t>=RW[0]&&t<RW[1]||p<5?'before buying costs':p<10.05&&n<=25?'after buying costs':p<10.05?'in the home':'after selling costs'};
function tagOn(j,t,o,b=0){const n=load(j,t),k=o?1:t>=RW[0]&&t<RW[1]?0:t>=RW[1]?back(P(t,RW[1],.3)):1;if(k<=0)return;at(TX+128,RD[j]-271+b,()=>{pc(0,-8,218,108,CARD,11+j,7,4);pc(0,-46,218,32,PC[j],13+j,0,2);txt(NM[j]+' HAS',0,-45,25,A,j?'#fff':INK);txt(gbp(n*1000),0,-5,46,A,INK);if(!o)txt(what(j,t),0,31,20.5,I,INK,'center',600)},j?.012:-.012,k)}
// the coins the buyer is short of, against the renter
function ghost(t,k){if(k<=0)return;alpha(k,()=>{X.save();X.setLineDash([7,6]);X.lineWidth=3;X.strokeStyle=RED;const y=bed(0),n=F.n/1000,b=F.b/1000;X.fillStyle='#C63A2B22';for(const[c,lo,hi]of[[2,b-20,10],[3,0,n-30]]){const x=CX0+c*58-CW2/2;X.fillRect(x,y-hi*CH,CW2,(hi-lo)*CH);X.strokeRect(x+1,y-hi*CH,CW2-2,(hi-lo)*CH)}X.restore()})}
function lead(j,k,t){if(k<=0)return;at(SX,RD[j]-140,()=>{pc(0,0,176,128,j?'#A0E4BE':CARD,9,7,4);txt(gbp(F.lead),0,-23,54,A,j?INK:RED);txt(j?'AHEAD':'BEHIND',0,34,36,A,j?INK:RED)},j?-.03:.02,k)}
function scenery(t){for(const j of[0,1]){const s=pos(j,t)*.45;X.save();X.beginPath();X.rect(0,RD[j]-200,1080,196);X.clip();for(let i=-1;i<9;i++){const x=((i*170-s)%1530+1530)%1530-200,w=150+((i*37)%50),h=26+((i*53+90)%26);X.fillStyle=i%2?'#A9B08A':'#BBBE9A';X.beginPath();X.ellipse(x,RD[j]-4,w/2,h,0,Math.PI,0);X.fill()}
  X.restore();X.fillStyle='#E9DFC6';for(let i=0;i<9;i++){const x=((i*150-pos(j,t))%1350+1350)%1350-130;X.fillRect(x,RD[j]+16,70,5)}}}
function world(t,o={}){for(const j of[0,1]){if(!o.still){const s=pos(j,t);gate(j,SX-s,t,0);home(j,SX+HX-s,t);gate(j,SX+G2-s,t,1)}
  const hook=!o.still&&t<RW[0]?back(P(t,HK[1]-.15+(j?0:.2),.3)):0,fin=o.still?1:back(P(t,(j?C.so-.15:C.so+.1),.35));lead(j,hook||fin,t);if(!j)ghost(t,hook||(o.still?1:out(P(t,C.so,.35))));
  tray(j,t,o.still);const b=lorry(j,t,o.still);coins(CX0,bed(j)+b,load(j,t));if(o.still)tagOn(j,t,1)}if(!o.still){fly(t);for(const j of[0,1])tagOn(j,t,0)}}
const EX=['Example: first-time buyer, £250,000 home, 6% mortgage,','£1,300 rent, prices up 2%, savings 4%. We assume £5,000','to buy, 1% a year upkeep, 2% to sell. Not a forecast.'];
function example(){pc(490,1298,730,94,CARD,9,4,3);EX.forEach((s,i)=>txt(s,490,1270+i*29,24.5,I,'#22242a','center',600))}
function endCard(t){const e=t-C.full,u=out(P(e,0,.25));if(u<=0)return;X.save();X.globalAlpha=u;X.translate(CX,790);X.scale(.95+.05*u,.95+.05*u);X.translate(-CX,-790);
 pc(CX,790,660,1040,CARD,31,10);at(CX,272,()=>{X.fillStyle='#E9DFA8cc';X.fillRect(-80,-16,160,34)},-.04);
 at(CX,392,()=>{pc(0,0,540,134,INK,3);X.drawImage(logo,-230,-46.7,460,93.4)},-.014);
 txt('£10,100 TO GO IN AND OUT:',CX,540,58);hl(CX,632,meas('BUYING NEEDS TIME',80)+22,88,'#FFBC68',out(P(e,.3,.35)));txt('BUYING NEEDS TIME',CX,634,80);
 sticker('WATCH THE FULL EPISODE',CX,740,46,back(P(e,.6,.35)),-.015);
 const q=back(P(e,.2,.35));if(q>0)at(CX,990,()=>{X.scale(.53,.53);X.translate(-494,-890);X.fillStyle='#3B3D46';for(const y of RD)X.fillRect(100,y-2,775,26);world(C.full,{still:1})},0,q);
 txt('The narration is an AI-generated voice.',CX,1222,25,I,INK,'center',600);txt('General information only, not financial advice.',CX,1260,25,I,INK,'center',600);X.restore()}
function draw(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(BG,0,0);const gone=P(t,C.full-.16,.15);
 if(gone<1)alpha(1-gone,()=>{scenery(t);world(t);example()});
 strip();if(gone<1)alpha(1-gone,()=>{tag();const z={z:84};
 head(t,-1,RW[0]+.15,'SAME £30,000. 1 YEAR ON:','RENTER £6,700 AHEAD',{...z,a1:-1,a2:-1,h2:.4});
 head(t,C.why,C.in-.35,'WHY?','WATCH THE GATES',{...z,a2:C.watch-.05,h2:C.gates});
 head(t,C.in-.3,C.ren-.15,'TO GET IN,','THE BUYER PAYS £5,000',{...z,a2:C.pays-.2,h2:C.in5});
 head(t,C.ren-.1,C.now-.15,'THE RENTER','DRIVES STRAIGHT THROUGH',{...z,a2:C.drives,h2:C.drives+.3});
 head(t,C.now-.1,C.gains-.45,'ONE YEAR','IN THE SAME HOME',{...z,a2:C.year+.2,h2:C.home});
 head(t,C.gains-.4,C.saves-.55,'BUYER GAINS £9,000:',gbp(F.paid)+' OFF THE LOAN, '+gbp(F.rise)+' ON PRICE',{...z,a1:C.nine-.35,a2:C.nine+.1,z2:44});
 head(t,C.saves-.5,C.they-.3,'RENTER GAINS £5,600:',gbp(F.sv)+' SAVED, '+gbp(F.int)+' INTEREST',{...z,a1:C.five6-.35,a2:C.five6+.1,z2:44});
 head(t,C.they-.25,C.out-.45,'THEN','THEY BOTH LEAVE',{...z,a2:C.leave-.35,h2:C.leave});
 head(t,C.out-.4,C.thats-.15,'TO GET OUT,','£5,100 MORE',{...z,a2:C.out5-.15,h2:C.out5+.1});
 head(t,C.thats-.1,C.so-.15,'£10,100 GONE,','JUST TO GO IN AND OUT',{...z,a1:C.ten-.15,a2:C.ten+1.5,h2:C.ten+2});
 head(t,C.so-.1,C.full+.5,'BUYING NEEDS TIME','TO CATCH UP',{...z,a2:C.time+.2,h2:C.time+.6})});
 if(t>=C.full)endCard(t);captions(t)}
const EV=[['whoosh',HK[0]+.3,.8],['thud',2.75,.5],['pop',3.25,.5],['thud',3.95,.5],['pop',HK[1]-.1,.7],['pop',HK[1]+.1,.5],['whoosh',RW[0],1],['pop',C.watch,.5],['thud',C.watch+.05,.5],['whoosh',DR[1][0][0],.7],['whoosh',DR[0][0][0],.7],['tick',C.surv+.35,1],['pop',C.nine-.3,.6],['pop',C.five6-.3,.6],['whoosh',C.they,.8],['thud',C.out,.5],['tick',C.sell+.5,1],['whoosh',C.sell+.6,.8],['thud',C.ten,1],['pop',C.so-.1,.6],['pop',C.so+.1,.5],['sting',C.time+.6,.5],['whoosh',C.full,.9],['pop',C.full+.6,.7],['chime',C.full+1.1,.5]];
for(const[j,s,g,z,k]of MOVE)z.forEach((q,i)=>EV.push([k=='pay'?'thud':'tick',s+i*g+FL,k=='pay'?.6:1.3]));for(let m=0;m<12;m++)EV.push(['tick',C.year-.15+m*.125,.6]);
async function boot(){await Promise.all([paper,grain,logo,HOUSE,BOOTH,...TRK].map(i=>i.decode()).concat(['400 20px Anton','500 20px Oswald','600 20px Oswald','700 20px Caveat','600 20px Inter'].map(f=>document.fonts.load(f))));X.imageSmoothingQuality='high';bake();
 const box=CAPS.map(c=>c[2].reduce((a,q)=>a+meas(q[0],50,O,500)+13,-13)+38),lb=LAST.map(l=>meas(l[0],33,O,500)+38);
 return{DUR,C,EV:EV.sort((a,b)=>a[1]-b[1]),caps:CAPS.map(c=>[c[0],c[1],c[2].map(q=>q[0]).join(' ')]).concat(LAST.map(l=>[l[1],l[2],l[0]])),capX:[540-Math.max(...box,...lb)/2,540+Math.max(...box,...lb)/2]}}
function frame(t){draw(t);return cv.toDataURL('image/jpeg',.93).slice(23)}
