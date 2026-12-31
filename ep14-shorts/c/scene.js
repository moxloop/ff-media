// Episode 14 Short C. The same house on two kitchen scales: rent on the left, the mortgage on the right. The dial reads pounds a month.
// A boiler, roof slates and a leaking pipe stop at the landlord's card on the rented side, then land on the owner's scale and the needle climbs.
// Every needle angle is worked out from the amount. frame(t) draws any moment.
const D='#B3261E',K=.518,FEET=1236,LX=296,RX=674,MAX=2000,SWP=300,ang=v=>(-150+v/MAX*SWP)*Math.PI/180;
if(F.mort+F.up!==F.own||F.mort-F.rent!==F.gap0||F.own-F.rent!==F.gap1)throw 'figures';
const S={};for(const n of['pan','body','house','boiler','slates','tap'])S[n]=im('s_'+n+'.png');
const C={rent:cue('thirteen'),mort:cue('mortgage'),m2:cue('fourteen'),so:cue('so'),own:cue('owning'),g0:cue('a',2),not:cue('not'),boil:cue('boiler'),roof:cue('roof'),pipe:cue('leaking'),renter:cue('renter'),land:cue('landlord'),pays:cue('pays'),owner:cue('owner'),lands:cue('lands'),up:cue('upkeep'),two:cue('two'),so2:cue('so',2),cost:cue('cost'),six:cue('sixteen'),real:cue('real'),isnt:cue("isn't"),three:cue('three'),so3:cue('so',3),cr:cue('rent',2),cm:cue('mortgage',2),cp:cue('plus'),full:cue('full',2)-.12};
const wy=iy=>FEET+(iy-1037)*K,PANY=wy(180),DY=wy(715),DR=wy(715+233)-DY,DOX=(433-432)*K;
let BG;
function off(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const Q=X,g=GP;X=c.getContext('2d');GP=null;X.imageSmoothingQuality='high';f();X=Q;GP=g;return c}
function bake(){BG=off(1080,1920,()=>{X.drawImage(paper,0,0);X.beginPath();for(let i=0;i<=60;i++){const g=i/60*6.2832,r=1+.017*Math.sin(g*5)+.012*Math.sin(g*11);X.lineTo(520+Math.cos(g)*r*430,830+Math.sin(g)*r*330)}X.fillStyle='rgba(168,205,232,.55)';X.fill();
 const G=FEET-22,q=js(4),edge=o=>{X.beginPath();X.moveTo(-10,G);for(let x=-10;x<=1120;x+=42)X.lineTo(x,G+q()*7+o);X.lineTo(1120,1930);X.lineTo(-10,1930);X.closePath()};
 X.save();sh(16,6);edge(-7);X.fillStyle=CARD;X.fill();X.restore();edge(4);X.fillStyle='#C9AC7C';X.fill();tex()})}
// ---- the three repairs: where they hover and where they land
const IT=[['boiler',152,-119,0,C.boil],['slates',86,0,0,C.roof],['tap',128,116,0,C.pipe]];
const asp=n=>S[n].naturalWidth/S[n].naturalHeight;
const HV=500,SL=C.renter-.05,SR=C.owner-.15,FL=C.lands-.02,FT=.3;   // hover height, slide left, slide right, fall
const HH=205,HB=PANY+7;                                              // house height and foot
const REST=[[-122,HB-2],[-34,HB-HH*.862],[124,HB-2]];                // foot of each item on the owner's scale
const HIT=FL+FT;
// needle: a damped swing to the new amount
const swing=(t,a,v0,v1)=>t<a?v0:v1-(v1-v0)*Math.exp(-(t-a)*3.4)*Math.cos((t-a)*9);
function amount(t,side){if(side<0)return t<0?F.rent:F.rent+26*wob(t,0,9,3);let v=swing(t,HIT,F.mort,F.own);if(t<1.2)v+=30*wob(t,.05,9,3);if(t>HIT+2.2)v=F.own;return v}
// the printed amount never wobbles with the needle: it holds, then counts up once when the repairs land
const shown=(t,side)=>side<0?F.rent:mix(F.mort,F.own,io(P(t,HIT,.45)));
const dip=v=>(v-F.rent)*.03;
function spr(n,x,foot,h,r=0,s=1){const w=h*asp(n);at(x,foot-h/2,()=>{X.save();sh(12,6);X.drawImage(S[n],-w/2,-h/2,w,h);X.restore()},r,s)}
const wedge=(v0,v1,c,r0,r1)=>{X.beginPath();X.arc(0,0,r1,ang(v0)-Math.PI/2,ang(v1)-Math.PI/2);X.arc(0,0,r0,ang(v1)-Math.PI/2,ang(v0)-Math.PI/2,true);X.closePath();X.fillStyle=c;X.fill()};
const fm=n=>'£'+Math.round(n).toString().replace(/\B(?=(\d{3})+$)/g,',');
function dial(x,t,side){const v=amount(t,side),R=DR;at(x+DOX,DY,()=>{
 X.beginPath();X.arc(0,0,R+3,0,7);X.fillStyle='#FBF8F0';X.fill();
 if(side>0){const g=P(t,C.own,.5);if(g>0)wedge(F.rent,mix(F.rent,F.mort,g),'#FFD08F',R*.62,R*.985);if(t>HIT&&v>F.mort)wedge(F.mort,Math.min(v,F.own),ORG,R*.62,R*.985)}
 for(let a=0;a<=MAX;a+=100){const q=ang(a),b=a%500===0;X.save();X.rotate(q);X.fillStyle=INK;X.fillRect(-(b?1.8:.9),-R*.97,b?3.6:1.8,b?15:9);X.restore();
  if(a===500||a===1000)txt(fm(a),Math.sin(q)*R*(b&&a===500?.6:.7),-Math.cos(q)*R*.7,17.5,I,INK,'center',700)}
 if(side>0){const k=P(t,C.own-.1,.25);if(k>0)alpha(k,()=>{X.save();X.rotate(ang(F.rent));X.fillStyle=BLU;X.fillRect(-3,-R*.99,6,R*.45);X.restore()})}
 X.save();X.rotate(ang(v));X.shadowColor='#0005';X.shadowBlur=5;X.shadowOffsetY=3;X.beginPath();X.moveTo(-5,16);X.lineTo(-2,-R*.86);X.lineTo(2,-R*.86);X.lineTo(5,16);X.closePath();X.fillStyle=side<0?BLU:D;X.fill();X.restore();
 X.beginPath();X.arc(0,0,11,0,7);X.fillStyle=INK;X.fill();
 const pu=side<0?1+.14*pulse(t,C.rent,.7)+.1*pulse(t,C.cr,.6):1+.14*pulse(t,C.m2,.7)+.18*pulse(t,C.six,.8);
 at(0,R*.5,()=>{txt(fm(shown(t,side)),0,0,50,A,side<0?BLU:D);txt('a month',0,33,18,I,INK,'center',700)},0,pu)})}
function scale(x,t,side){const v=amount(t,side),d=dip(v),hd=t<.35?-34*(1-out(P(t,-.1,.3))):0,put=(n)=>{X.save();sh(14,7);X.drawImage(S[n],x+(-15-432)*K,wy(-15),S[n].naturalWidth*K,S[n].naturalHeight*K);X.restore()};
 X.fillStyle='#1a120c33';X.beginPath();X.ellipse(x,FEET+1,172,8,0,0,7);X.fill();put('body');dial(x,t,side);
 X.save();X.beginPath();X.rect(x-230,wy(100),460,wy(388)-wy(100));X.clip();X.translate(0,d);X.drawImage(S.pan,x+(-15-432)*K,wy(-15),S.pan.naturalWidth*K,S.pan.naturalHeight*K);X.restore();
 spr('house',x,HB+d+hd,HH+9);
 if(side>0)items(t,1,d);
 // the front lip of the pan goes over whatever stands in it
 X.save();X.translate(0,d);X.beginPath();X.moveTo(x-200,wy(172));X.lineTo(x-357*K,wy(173));X.quadraticCurveTo(x,wy(206),x+358*K,wy(173));X.lineTo(x+200,wy(172));X.lineTo(x+200,wy(296));X.lineTo(x-200,wy(296));X.closePath();X.clip();X.drawImage(S.pan,x+(-15-432)*K,wy(-15),S.pan.naturalWidth*K,S.pan.naturalHeight*K);X.restore();
 const both=side>0&&t>C.two-.05,k=both?back(P(t,C.two-.05,.3)):1,pu=side<0?.1*pulse(t,C.cr,.6):.1*pulse(t,C.mort,.7)+.1*pulse(t,C.cm,.6)+.1*pulse(t,C.cp,.7);
 at(x,wy(236)+d,()=>{const s=side<0?'RENT':both?'MORTGAGE + UPKEEP':'MORTGAGE',z=both?33:36;pc(0,0,meas(s,z)+34,48,CARD,side<0?4:6,5,3);txt(s,0,1,z,A,side<0?BLU:D)},side<0?-.015:.012,(both?.6+.4*k:1)+pu)}
function items(t,landed){IT.forEach(([n,h,dx,,c],i)=>{const a=FL+i*.07,down=t>=a;if(down!==!!landed)return;const k=back(P(t,c-.12,.3));if(k<=0)return;
 const cx=mix(mix(490,LX,io(P(t,SL,.6))),RX,io(P(t,SR,.75))),bob=Math.sin(t*2.4+i*1.3)*3,ho=[cx+dx,HV+h*(n==='slates'?.62:.5)+bob];
 if(!down){spr(n,ho[0],ho[1],h*(n==='slates'?1.22:1),.02*Math.sin(t*2+i*2),k);return}
 const u=P(t,a,FT-.02),e=u*u,x=mix(ho[0],RX+REST[i][0],u),b=u>=1?9*Math.abs(Math.sin((t-a-FT)*13))*Math.exp(-(t-a-FT)*7):0;
 spr(n,x,mix(ho[1],REST[i][1]+dip(amount(t,1)),e)-b,h*mix(n==='slates'?1.22:1,1,u),(1-u)*.05)})}
const EX=['Example, year 1: £250,000 home, £25,000 deposit.','£225,000 mortgage over 25 years at 6%, rounded.','Upkeep: 1% of the home’s price a year.'];
function example(){pc(CX,1301,652,98,CARD,9,4,3);EX.forEach((s,i)=>txt(s,CX,1272+i*29.5,24.5,I,'#22242a','center',600))}
function gap(t){const k=back(P(t,C.g0-.05,.3));if(k<=0||t>=C.full+.4)return;const nw=t>=C.three-.05,k2=nw?back(P(t,C.three-.05,.32)):k,st=out(P(t,C.isnt+.1,.35));
 at(490,wy(393),()=>{pc(0,0,196,96,nw?ORG:CARD,8,7,4);txt(nw?'THE REAL GAP':t<C.not?'THE GAP?':'THE GAP?',0,-28,23,I,INK,'center',800);txt(fm(nw?F.gap1:F.gap0),0,15,54,A,INK);
  if(!nw&&st>0){X.strokeStyle=D;X.lineWidth=8;X.lineCap='round';X.beginPath();X.moveTo(-66,30);X.lineTo(mix(-66,66,st),mix(30,0,st));X.stroke()}},nw?-.03:.02,k2*(1+.08*wob(t,C.not,24,5)+(nw?.1*pulse(t,C.three+.5,.7):0)))}
function card(t){const k=back(P(t,C.land-.1,.3)),e=P(t,C.full-.2,.15);if(k<=0)return;at(LX,584,()=>{pc(0,0,344,60,BLU,12,7,4);txt('LANDLORD NORMALLY PAYS',0,1,33,A,'#fff')},-.012,k*(1+.06*pulse(t,C.pays,.6)))}
function plus(t){const k=back(P(t,C.two-.05,.3));if(k<=0)return;at(783,586,()=>{pc(0,0,154,92,ORG,7,7,4);txt('+£208',0,-13,50,A,INK);txt('a month',0,30,23,I,INK,'center',700)},.02,k*(1-P(t,C.full-.2,.1)))}
function mini(t){for(const[x,s]of[[LX,-1],[RX,1]])scale(x,t,s)}
function endCard(t){const e=t-C.full,u=out(P(e,0,.25));if(u<=0)return;X.save();X.globalAlpha=u;X.translate(CX,790);X.scale(.95+.05*u,.95+.05*u);X.translate(-CX,-790);
 pc(CX,790,660,1040,CARD,31,10);at(CX,272,()=>{X.fillStyle='#E9DFA8cc';X.fillRect(-80,-16,160,34)},-.04);
 at(CX,392,()=>{pc(0,0,540,134,INK,3);X.drawImage(logo,-230,-46.7,460,93.4)},-.014);
 txt('WHICH YEAR DOES',CX,540,78);hl(CX,634,meas('BUYING PULL AHEAD?',78)+22,84,'#FFBC68',out(P(e,.3,.35)));txt('BUYING PULL AHEAD?',CX,636,78);
 sticker('WATCH THE FULL EPISODE',CX,742,46,back(P(e,.6,.35)),-.015);
 const q=back(P(e,.2,.35));if(q>0)at(CX,1160,()=>{X.scale(.52,.52);X.translate(-490,-FEET);mini(t)},0,q);
 txt('The narration is an AI-generated voice.',CX,1214,25,I,INK,'center',600);txt('General information only, not financial advice.',CX,1254,25,I,INK,'center',600);X.restore()}
function draw(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(BG,0,0);const gone=P(t,C.full-.16,.15);
 strip();if(gone<1){const sk=t>HIT?5*wob(t,HIT,48,8):0;X.save();X.translate(0,sk);mini(t);items(t,0);card(t);plus(t);gap(t);X.restore();example();tag();
 alpha(1-gone,()=>{
 head(t,-1,C.not-.1,'SAME HOME: IS OWNING','£150 A MONTH MORE?',{z:88,a1:-1,a2:-1,h2:C.own});
 head(t,C.not-.05,C.renter-.15,'BUT WHO PAYS FOR REPAIRS?',null,{z:72});
 head(t,C.renter-.1,C.owner-.2,'RENTER: THE LANDLORD',null,{z:72,h1:C.land});
 head(t,C.owner-.15,C.up-.15,'OWNER: IT ALL LANDS ON TOP',null,{z:72,h1:C.lands});
 head(t,C.up-.1,C.so2-.1,'UPKEEP: £208 A MONTH',null,{z:72,h1:C.two});
 head(t,C.so2-.05,C.real-.2,'FULL COST OF OWNING:','£1,658 A MONTH',{z:80,a2:C.six,h2:C.six+.4});
 head(t,C.real-.15,C.so3-.1,'THE REAL GAP:','£358 A MONTH',{z:88,a2:C.three,h2:C.three+.4});
 head(t,C.so3-.05,C.full+.5,'COMPARE RENT WITH','MORTGAGE + UPKEEP',{z:88,a2:C.cm,h2:C.cp})})}
 if(t>=C.full)endCard(t);captions(t)}
const EV=[['thud',.05,.7],['pop',C.rent,.5],['pop',C.m2,.5],['pop',C.g0,.8],['sting',C.not,.45],['pop',C.boil-.1,.7],['pop',C.roof-.1,.7],['pop',C.pipe-.1,.7],['whoosh',SL,.6],['pop',C.land-.1,.8],['whoosh',SR,.7],['whoosh',FL-.1,.7],['thud',HIT,1.2],['thud',HIT+.07,1],['thud',HIT+.14,1.2],['pop',C.two,.8],['chime',C.six,.5],['whoosh',C.isnt+.1,.5],['sting',C.three,.45],['pop',C.cm,.6],['chime',C.cp+.3,.5],['whoosh',C.full,.9],['pop',C.full+.6,.7],['chime',C.full+1.1,.5]];
for(let k=0;k<7;k++)EV.push(['tick',HIT+.1+k*.09,1]);
async function boot(){await Promise.all([paper,grain,logo,...Object.values(S)].map(i=>i.decode()).concat(['400 20px Anton','500 20px Oswald','600 20px Inter','700 20px Inter','800 20px Inter'].map(f=>document.fonts.load(f))));X.imageSmoothingQuality='high';bake();
 const box=CAPS.map(c=>c[2].reduce((a,q)=>a+meas(q[0],50,O,500)+13,-13)+38),lb=LAST.map(l=>meas(l[0],33,O,500)+38);
 return{DUR,C,EV:EV.sort((a,b)=>a[1]-b[1]),caps:CAPS.map(c=>[c[0],c[1],c[2].map(q=>q[0]).join(' ')]).concat(LAST.map(l=>[l[1],l[2],l[0]])),capX:[540-Math.max(...box,...lb)/2,540+Math.max(...box,...lb)/2]}}
function frame(t){draw(t);return cv.toDataURL('image/jpeg',.93).slice(23)}
