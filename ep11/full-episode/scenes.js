// Episode 11, whole film. frame(t) draws any moment. Uses lib.js, kit7.js, keys.js. Main picture: a plank bridge; 1 plank = 1 month of essential bills.
let LOG={};const EV=[];const ev=(t,k,g=1)=>EV.push([+t.toFixed(3),k,g]);
const comma=n=>'£'+Math.round(n).toLocaleString('en-GB'),ORT='#B4520A';
const pop=(t,a,f,d=.38)=>{const k=back(P(t,a,d));if(k>0)f(k)};
const ptag=(t,a,x,y,w,h,l,o={})=>pop(t,a,k=>at(x,y,()=>tag(0,0,w,h,l,o),0,k*(o.p?1+.07*pulse(t,o.p,.6):1)));
const stk=(t,a,s,x,y,z,o={})=>pop(t,a,k=>at(x,y,()=>sticker(s,0,0,z,1,o.r||0,o.c||CARD,o.fg||INK,o.f||A,o.w||400),0,k*(o.p?1+.07*pulse(t,o.p,.6):1)));
const hnd=(t,a,s,x,y,z,r=-.01,c=INK)=>hand(s,x,y+(1-out(P(t,a,.3)))*14,z,P(t,a,.3),r,c);
function cam(t,a,b,f,z=.024){const s=1+z*P(t,a,b-a);X.save();X.translate(960,560);X.scale(s,s);X.translate(-960,-560);f();X.restore()}
const fade=(t,a,b,f)=>{const k=P(t,a,.22)*(1-P(t,b-.22,.22));if(k>0)alpha(k,f)};
// ---- cached layers
const LC=new Map();function layer(key,W0,H0,f){let c=LC.get(key);if(!c){if(LC.size>90)LC.delete(LC.keys().next().value);c=document.createElement('canvas');c.width=W0;c.height=H0;const o=X;X=c.getContext('2d');X.imageSmoothingQuality='high';f();X=o;LC.set(key,c)}return c}
const bankL=(a,y,d)=>X.drawImage(layer(['L',a,y,d].join(),2100,1240,()=>{X.translate(80,60);bank(-90,a,y,d,1)}),-80,-60);
const bankR=(b,y,d)=>X.drawImage(layer(['R',y,d].join(),2200,1240,()=>{X.translate(-100,60);bank(300,2300,y,d,-1)}),b-300+100,-60);
const rav=y=>X.drawImage(layer('V'+y,2100,1240,()=>{X.translate(80,60);ravine(-20,1940,y+40)}),-80,-60);
function plankC(i,x,y,w,d,o={}){const c=layer(['P',i%6,Math.round(w),d].join(),Math.round(w)+80,Math.round(d*.6)+90,()=>plankN(i,40,40-d*.18,w,d));const [dy,a,r]=o.f||[0,1,0];X.save();X.globalAlpha*=a;X.translate(x+w/2,y+d*.48+dy);X.rotate(r);X.drawImage(c,-w/2-40,-d*.3-40);X.restore()}
// fall: 0 = high above, 1 = landed (with a small settle)
const fallK=(t,a,d=.42)=>{if(t<a)return null;const k=P(t,a,d);return k<1?[-(1-k*k)*230,Math.min(1,k*3),(1-k)*.14]:[-9*Math.abs(Math.sin((t-a-d)*13))*Math.exp(-(t-a-d)*8),1,0]};
// the bridge. gap in planks, land[i] = when plank i starts to fall (null = never); a plank past the gap lies on the far bank
function bridge(t,o){const {a,w,y,d,gap}=o,b=a+gap*w;rav(y);bankL(a,y,d);if(b<1990)bankR(b,y,d);let n=0;const L=o.land||[];
 for(let i=0;i<L.length;i++)if(L[i]!=null&&t>=L[i]+.38&&(i+1)<gap-.08&&!o.nopost){const k=P(t,L[i]+.38,.2);alpha(k,()=>trestle(a+(i+1)*w,y,d))}
 const G=o.ghosts??Math.ceil(gap-.02);for(let i=0;i<G;i++)if(!(L[i]!=null&&t>=L[i]+.42)||(o.gone&&o.gone[i]!=null&&t>o.gone[i]+.15)){const e=Math.min(1,gap-i);if(e>.12)alpha(o.ga??1,()=>ghostP(a+i*w,y,w*e,d))}
 for(let i=0;i<L.length;i++){if(L[i]==null)continue;let f=fallK(t,L[i]);if(!f)continue;if(o.gone&&o.gone[i]!=null&&t>o.gone[i]){const q=t-o.gone[i];if(q>1)continue;f=[1500*q*q,1-q,q*.5]}n++;
  const on=clamp((i+.5-gap)*4+.5);plankC(i,a+i*w-(i?0:14),y-5*on,w+(i?0:14),d,{f})}
 return n}
// ---- people. Small ones are scaled once
const SMALL=(k,h)=>layer(['h',k,h].join(),Math.ceil(SD[k][0]*h/SD[k][1])+2,h,()=>X.drawImage(S[k],0,0,SD[k][0]*h/SD[k][1],h));
function walker(k,x,y,h,o={}){const H=Math.round(h),c=SMALL(k,H),u=o.walk||0,ph=(o.t||0)*11+(o.s||0),dy=-Math.abs(Math.sin(ph))*h*.045*u,r=Math.sin(ph)*.05*u+(o.r||0)+(o.t?.016*Math.sin(o.t*1.6+(o.s||0)*2)*(1-u):0);
 X.save();X.globalAlpha*=.33;X.fillStyle='#1a120c';X.beginPath();X.ellipse(x+h*.05,y-h*.012,h*.17,h*.035,0,0,7);X.fill();X.restore();X.save();X.translate(x,y+dy);X.rotate(r);if(o.flip)X.scale(-1,1);X.drawImage(c,-c.width/2,-H);if(o.k2&&o.m>0){X.globalAlpha*=o.m;const q=SMALL(o.k2,H);X.drawImage(q,-q.width/2,-H)}X.restore()}
function spots(n,rows,x0,x1,yb,dy,h,sd){const r=rnd(sd);r();const base=Math.floor(n/rows),ex=n%rows,L=[];for(let j=0;j<rows;j++){const m=base+(j<ex?1:0),sp=(x1-x0)/m,off=(j%2?.25:-.25)*Math.min(sp,40);for(let i=0;i<m;i++)L.push({k:r()>.5?'pA':'pB',x:x0+sp*(i+.5)+off+(r()-.5)*sp*.18,y:yb-(rows-1-j)*dy+(r()-.5)*5,h:Math.round(h*(.95+r()*.1)/2)*2,f:r()>.5,s:r()*6})}return L}
const HC=new Map();function heapC(x,yb,n,R,H,d){if(n<=0)return 0;const key=[n,R,H,d].join();let c=HC.get(key);if(!c){if(HC.size>6)HC.delete(HC.keys().next().value);c=document.createElement('canvas');c.width=2*R+160;c.height=H+R*.2+190;const o=X;X=c.getContext('2d');X.imageSmoothingQuality='high';heap(R+80,H+100,n,R,H,d,'tmp');X=o;HC.set(key,c);c.n=COUNT.tmp}X.drawImage(c,x-R-80,yb-H-100);return c.n}
function glints(t,x,yb,n,R,H,seed=1){if(n<20)return;const f=Math.cbrt(n/3000);for(let i=0;i<3;i++){const u=(t+i*.5)/1.5,k=Math.floor(u),q=u-k,r=rnd(seed*31+k*7+i*131+5);r();const h=r()*.8,s=(r()-.5)*1.5*(1-h),a=Math.sin(q*Math.PI);at(x+s*R*f,yb-h*H*f*.92-8,()=>{X.globalAlpha=a*.95;X.fillStyle='#fffbe6';X.beginPath();for(let j=0;j<8;j++){const g=j/8*6.2832,L=j%2?4:22*a;X.lineTo(Math.cos(g)*L,Math.sin(g)*L)}X.fill()},q*.6)}}
function note2(L){const w=Math.max(...L.map(s=>meas(s,26,I,600)))+50,h=16+34*L.length;pc(48+w/2,1066-h/2,w,h,CARD,9,5,3);L.forEach((s,i)=>txt(s,72,1066-h+26+i*34-(L.length>1?2:0),26,I,'#22252b','left',600))}
const Q=(s,o)=>{const r={};for(const k in o){const v=o[k];r[k]=Array.isArray(v)?cue(s,v[0],v[1]):cue(s,v)}return r};
const bg=(t,...b)=>{X.drawImage(paper,0,0);b.forEach(q=>blob(...q,t,q[2]%7))};
const thudAt=(a,g=.7)=>{ev(a+.4,'thud',g);ev(a,'whoosh',.25)};

// ================= A  a hundred people and a three-month gap (key picture 1) =================
const q1=Q(1,{gap:'gap',three:'three',long:'long',sav:'savings',ft:'forty-two',stop:'stop',short:'short',uk:'uk',could:"couldn't",three2:['three',2],if:'if',so:'so',how:['how',2],be:'be',too:'too',price:'price',too2:['too',2],long2:['long',3]});
const TA2=q1.so-.45,A_={a:670,w:193,y:590,d:215},LA=[q1.gap+1.6,q1.gap+2.1,q1.gap+2.6];
const X0=q1.long-.1,X1=q1.ft-.15;
const PL=spots(42,6,20,650,A_.y+A_.d-14,34,128,5),PR=spots(58,6,1273,1905,A_.y+A_.d-14,34,128,8),PS=spots(58,6,34,640,A_.y+A_.d-22,34,128,12);
// nearest to the bridge leave first
const ordr=PS.map((p,i)=>i).sort((i,j)=>PS[j].x-PS[i].x);const RK=[];ordr.forEach((p,i)=>RK[p]=i);const farO=PR.map((p,i)=>i).sort((i,j)=>PR[j].x-PR[i].x);
function sA(t){bg(t,[960,330,430,SKY]);let l=0,r=0,tr=0;const brk=q1.stop-.05;
 cam(t,0,TA2+.5,()=>{const n=bridge(t,{...A_,gap:3,land:LA,gone:[null,null,brk]});
 for(let i=0;i<3;i++)stk(t,LA[i]+.35,'MONTH '+(i+1),A_.a+(i+.5)*A_.w,A_.y+A_.d*.78+58,30,{r:[.02,-.02,.015][i],f:O,w:600});
 // the crowd walks up to the edge, then stops
 const w0=1-io(P(t,-.5,3.6)),wx=x=>x*(1-.2*w0),wu=Math.min(1,w0*8);const D=[];PL.forEach(p=>{l++;D.push([p.y,()=>walker(p.k,wx(p.x),p.y,p.h,{t,s:p.s,walk:wu,flip:p.f,k2:p.k+'o',m:P(t,brk+.05+p.x/1600,.35),r:.03*wob(t,brk+.1,6,4)})])});
 PS.forEach((p,i)=>{const e=PR[farO[RK[i]]],s=X0+(X1-1.75-X0)*RK[i]/57,k=P(t,s,1.75),ly=A_.y+A_.d*(.42+.22*((i*7%10)/10));let x,y;if(k<=0){x=wx(p.x);y=p.y}else{x=mix(p.x,e.x,k);const u=(x-600)/(1300-600);y=x<600?mix(p.y,ly,clamp((x-p.x)/Math.max(40,600-p.x))):x>1300?mix(ly,e.y,clamp((x-1300)/Math.max(40,e.x-1300))):ly;}
  if(k>=1)r++;else if(k<=0)l++;else tr++;D.push([y,()=>walker(p.k,x,y,p.h,{flip:k>=1?e.f:p.f,walk:k>0&&k<1?1:k<=0?wu:0,t,s:p.s})])});
 D.sort((a,b)=>a[0]-b[0]).forEach(q=>q[1]());
 ptag(t,q1.short-.1,330,900,470,104,[['42 STOP SHORT',64,A,ORT]],{r:-.02});ptag(t,q1.uk,1590,900,540,118,[['THE OTHER 58',58],['49 could, 8 didn’t know (rounded)',27,I,FOOT]],{r:.018,s:8});LOG={sc:'A',l,r,tr,n}});
 title(9,0,[['42 IN 100',HLO]],1000,140,170);
 if(t<q1.uk-.1)alpha(1-P(t,q1.uk-.3,.2),()=>title(9,0,['CAN’T GET ACROSS'],1000,300,80));else{title(t,q1.uk-.05,['UK ADULTS COULDN’T COVER 3 MONTHS'],1000,300,80);hnd(t,q1.if-.1,'if the household’s main income stopped',1000,386,54)}}
LA.forEach(a=>thudAt(a,.6));for(let i=0;i<22;i++)ev(X0+.3+i*(X1-X0-.5)/21,'tick',.35);ev(q1.stop,'whoosh',.8);ev(q1.stop+.55,'thud',.6);ev(q1.short-.05,'pop');ev(q1.uk,'pop',.7);ev(q1.if,'marker',.7);
// ---- how long should it be
const B2={y:640,d:200,a:330,w:210};
function sA2(t){bg(t,[960,360,420,WARM]);cam(t,TA2,W.s1[1]+.4,()=>{const g=3+.9*Math.sin((t-TA2-.4)*1.5)*(1-P(t,q1.too-.5,.4)),s=q1.too2-.35,L=[TA2-1,t>s-.1?s:null,t>s?s+.12:null,t>s?s+.24:null,t>s?s+.36:null,t>s?s+.48:null];
 bridge(t,{...B2,gap:g,land:L});walker('pB',mix(200,B2.a+B2.w*.5,io(P(t,q1.how,1.1))),B2.y+B2.d*.55,330,{walk:P(t,q1.how,.1)*(1-P(t,q1.how+1.1,.1)),t,r:.03*wob(t,q1.too,6,4)});
 if(t<s)alpha(P(t,q1.too-.1,.25),()=>stk(t,q1.too-.1,'TOO SHORT: £?',B2.a+2*B2.w,B2.y+B2.d*.78+92,72,{r:-.02,fg:RED}));
 stk(t,q1.too2+.15,'TOO LONG: £?',B2.a+4.6*B2.w,B2.y+B2.d*.78+92,72,{r:.015,fg:ORT})});
 title(t,q1.so-.2,['HOW LONG SHOULD',['THE BRIDGE BE?',HLO]],1000,170,140);LOG={sc:'A2'}}
ev(TA2,'whoosh');ev(q1.too,'pop',.7);ev(q1.price,'marker',.5);for(let i=0;i<5;i++)ev(q1.too2+.05+i*.12,'thud',.45);ev(q1.too2+.2,'pop',.7);
// ================= sting =================
function sting(t){const q=t-W.sting[0],e=k=>io(clamp(k));X.fillStyle=INK;X.fillRect(0,0,1920,1080);const s=1+.05*q/2.6;at(960,540,()=>{X.save();X.beginPath();X.rect(-160,-290,320*e(q/.6),330);X.clip();X.drawImage(mark,-151,-280,302,260);X.restore();const b=e((q-.5)/.6);alpha(b,()=>X.drawImage(logo,1340,0,2598,800,-292,58+30*(1-b)-34,584,180));alpha(e((q-1.1)/.6),()=>txt('Where your money is heading, drawn out.',0,262,40,I,'#B0B4BC','center',500))},0,s);LOG={sc:'sting'}}
ev(W.sting[0]+.05,'sting');
// ================= B  what one plank is made of =================
const q2=Q(2,{start:'start',one:['one',2],month:'month',ess:'essential',rent:'rent',food:'food',en:'energy',tr:'travel',least:'least',debts:'debts',ex:'example',et:'eighteen',three:'three',five:'five',six:'six',ten:'ten',sav:'saving',first:'first',nine:'nine',three2:['three',2],two:['two',2],six2:['six',2],four2:['four',2],years2:['years',2],three4:['three',4],guide:'guide',but:'but',rule:'rule',nob:'nobody',wide:'wide'});
const TB2=q2.three-.45;
function sB1(t){bg(t,[960,520,430,SKY]);let c=0;cam(t,W.s2[0],TB2+.5,()=>{const y=770,k=fallK(t,W.s2[0]+.35,.5),sink=5*Math.sin(t*1.5);
 rav(700);bankL(150,700,220);bankR(1770,700,220);trestle(560,700,220);trestle(1360,700,220);
 if(k)at(960,y+k[0],()=>{alpha(k[1],()=>board(T.big,-820,-66,1640,132,34))},k[2]*.4);
 [['house',330,q2.rent,265,'RENT OR MORTGAGE'],['bag',655,q2.food,235,'FOOD'],['bulb',955,q2.en,225,'ENERGY AND WATER'],['bus',1265,q2.tr,190,'TRAVEL'],['letter',1590,q2.least,215,'LEAST OWED ON DEBTS']].forEach(([s,x,a,h,l],i)=>{const f=fallK(t,a-.45,.42);if(!f)return;c++;at(x,762+f[0],()=>alpha(f[1],()=>sprite(s,0,0,h,{r:f[2]+.008*Math.sin(t*1.8+i)})));stk(t,a,l,x,900,i==4||i==0||i==2?31:36,{r:[.01,-.015,.01,-.01,.012][i],f:O,w:600})});});
 if(t<q2.one-.25)title(t,W.s2[0]+.25,['START WITH ONE PLANK'],1010,130,116);else title(t,q2.one-.25,['1 PLANK = 1 MONTH'],1010,130,116);if(t<q2.et-.2)alpha(1-P(t,q2.et-.4,.2),()=>hnd(t,q2.ess-.1,'of essential bills',1010,240,66));else title(t,q2.et-.1,[['£1,800 OF ESSENTIAL BILLS',HLO]],1010,262,104);LOG={sc:'B1',c}}
ev(W.s2[0],'whoosh',.6);ev(W.s2[0]+.8,'thud',.9);for(const a of[q2.rent,q2.food,q2.en,q2.tr,q2.least]){ev(a-.05,'thud',.55);ev(a+.05,'pop',.45)}ev(q2.et-.05,'chime',.7);
// ---- 1, 3 and 6 planks, and the months it takes to save each one (9 squares a plank)
const RW=[[1,250,q2.three-.2,q2.nine-1.2,q2.nine+.6],[3,470,q2.three+.1,q2.three2-.05,q2.three2+2.1],[6,690,q2.six-.1,q2.six2-.05,q2.years2+.35]],PW=212;
function sB2(t){bg(t,[1450,420,380,WARM]);const lg=[];cam(t,TB2,W.s2[1]+.4,()=>{
 RW.forEach(([n,y,a,s0,s1],r)=>{let c=0,m=0;for(let i=0;i<n;i++){const f=fallK(t,a+i*.1,.34);if(!f)continue;c++;plankC(i,130+i*PW,y,PW,130,{f:[f[0]*.5,f[1],f[2]]})}
  const N=Math.floor(lin(t,[[s0,0],[s1,n*9+.01]]));for(let i=0;i<n*9;i++){const x=130+i*PW/9+3,yy=y+124;if(i<N){X.fillStyle='#1F7A4F';X.fillRect(x,yy,PW/9-6,26);X.fillStyle='#fff';m++;X.fillRect(x+3,yy+5,PW/9-12,3)}else if(t>q2.sav-.2){X.strokeStyle='#8a775c';X.lineWidth=2;X.strokeRect(x+1,yy+1,PW/9-8,24)}}
  const x=130+n*PW+215;ptag(t,a+n*.1+.25,x,y+44,340,92,[[comma(n*1800),70]],{r:.01*(r%2?-1:1),s:r*4+2,p:s0});
  stk(t,s0,['9 MONTHS TO SAVE','2 YEARS 3 MONTHS','4½ YEARS'][r],x,y+130,40,{fg:DGRN,p:s1});lg.push([n,c,m])});
 const g=P(t,q2.three4-.1,.5);if(g>0){X.save();X.strokeStyle=ORG;X.lineWidth=9;X.lineJoin='round';X.beginPath();const xa=130+2*PW,xb=xa+(4*PW)*g;X.moveTo(xa,854);X.lineTo(xa,872);X.lineTo(xb,872);if(g==1)X.lineTo(xb,854);X.stroke();X.restore();stk(t,q2.guide-.2,'3 TO 6 MONTHS: A COMMON GUIDE',130+4*PW,918,46,{c:ORG,p:q2.rule})}
 stk(t,q2.wide-.2,'BUT HOW WIDE IS THE GAP?',1540,330,54,{c:INK,fg:'#fff',r:-.015});});
 title(t,TB2+.3,['WHAT EACH BRIDGE COSTS'],1040,120,96);if(t>q2.sav-.2&&t<q2.three4)fade(t,q2.sav-.1,q2.three4-.1,()=>hand('1 green square = 1 month of saving £200',1540,240,46,1,-.01));LOG={sc:'B2',lg}}
ev(TB2,'whoosh');RW.forEach(([n,y,a,s0,s1])=>{for(let i=0;i<n;i++)ev(a+i*.1+.32,'thud',.4);const m=Math.min(18,n*9);for(let i=0;i<m;i++)ev(mix(s0,s1,i/m),'tick',.5);ev(s0,'pop',.5)});ev(q2.three4,'marker',.9);ev(q2.guide-.15,'pop',.7);ev(q2.wide-.15,'pop',.8);
// ================= C  the bridge that is too short (key picture 2) =================
const q3=Q(3,{pay:'pay',three:'three',one:'one',plank:'plank',cov:'covers',month:'month',noth:'nothing',under:'underfoot',tt:['three',2],miss:'missing',card:'card',avg:'average',back:'back',year:'year',three3:['three',3],te:'thirty-eight',month2:['month',2],by:'by',four:'four',fs:'fifty-six',int:'interest',price:'price',and:['and',4],arr:'arrives',bill:'bill',pay2:['pay',2]});
const C_={a:300,w:255,y:640,d:200},CB=C_.a+3*C_.w;
function sC(t){bg(t,[1520,480,380,'rgba(198,58,43,.18)']);let h=0,m=0;cam(t,W.s3[0],W.s3[1]+.4,()=>{
 bridge(t,{...C_,gap:3,land:[q3.one-.35]});if(t<q3.tt-.25)for(let i=t<q3.month-.2?0:1;i<3;i++)stk(t,q3.three-.1+i*.2,'MONTH '+(i+1),C_.a+(i+.5)*C_.w,C_.y+C_.d*.78+58,34,{r:[.02,-.02,.015][i],f:O,w:600});
 // the card
 const ck=out(P(t,q3.card-.35,.7));if(ck>0)at((1-ck)*1500,0,()=>flatCard(C_.a+C_.w-20,C_.y+C_.d*.17,2*C_.w+50,C_.d*.62));
 // the walk: on to plank one, stop, then over the card once it is borrowed
 const x=kf(t,[[q3.plank,180],[q3.month+.1,C_.a+C_.w*.55],[q3.avg,C_.a+C_.w*.55],[q3.three3-.1,C_.a+C_.w*1.95],[q3.four+.2,C_.a+C_.w*1.95]]);
 const mv=(t>q3.plank&&t<q3.month+.1)||(t>q3.avg&&t<q3.three3-.1);
 walker('pB',x,C_.y+C_.d*.52,330,{walk:mv?1:0,t,r:.07*wob(t,q3.noth,5,2.4)+.006*Math.sin(t*2)});
 ptag(t,q3.month-.2,C_.a+C_.w*.44,C_.y+C_.d*.78+86,226,78,[['£1,800',52]],{r:-.03,s:3});
 if(t<q3.card+.1)ptag(t,q3.tt-.1,C_.a+2*C_.w,C_.y+C_.d*.78+90,410,100,[['£3,600 MISSING',58,A,RED]],{r:.012,s:14,p:q3.miss});else tag(C_.a+2*C_.w,C_.y+C_.d*.78+90,410,122,[['£3,600 BORROWED',52,A,RED],['two planks that aren’t there',27,I,FOOT]],{r:.012,s:14});
 // twelve payments, then the interest heap, one coin a pound
 m=Math.min(12,Math.floor(lin(t,[[q3.three3-.1,1],[q3.by+.3,12.01]])));pop(t,q3.back-.1,k=>at(1350,480,()=>dayCard(0,0,'PAYMENT',''+Math.max(1,m),.88),0,k*(1-P(t,q3.four-.1,.25))||.001));
 ptag(t,q3.three3-.1,1665,462,400,124,[['£338 A MONTH',62,A,RED],['for 12 months',27,I,FOOT]],{r:.015,s:7,p:q3.arr});
 const n=Math.floor(lin(t,[[q3.four-.1,0],[q3.int+.5,F.interest+.01]]));if(n>0){h=heapC(1560,790,n,520,470,38);glints(t,1560,790,n,520,470);if(n<F.interest)for(let j=0;j<7;j++){const q=(t*1.9+j/7)%1;coin(1560+(rnd(j+Math.floor(t*1.9+j/7)*13)()-.5)*130,mix(590,740,q*q),40,Math.floor(t*15+j)%8)}
  tag(1560,900,540,118,[[comma(n)+' INTEREST',62,A,RED],['1 coin = £1',27,I,FOOT]],{r:-.015,s:5})}
 LOG={sc:'C',h,n,m}});
 title(t,W.s3[0]+.25,['A 3-MONTH GAP. ONE PLANK.'],1060,112,96);
 if(t>q3.miss-.3&&t<q3.price)fade(t,q3.miss-.2,q3.int-.3,()=>title(9,0,[['2 PLANKS SHORT',HLO]],1060,240,104));if(t>q3.int-.25){title(t,q3.int-.2,[['£456 EXTRA TO CROSS',HLO]],1060,240,104);hnd(t,q3.pay2-1.2,'a new bill, just as the pay comes back',1060,346,54)}}
ev(W.s3[0],'whoosh');for(let i=0;i<3;i++)ev(q3.three-.05+i*.2,'pop',.4);thudAt(q3.one-.35,.8);for(let i=0;i<5;i++)ev(q3.plank+.2+i*.36,'tick',.4);ev(q3.noth,'whoosh',.4);ev(q3.tt,'pop',.8);ev(q3.card-.3,'whoosh',.8);ev(q3.card+.3,'thud',.7);for(let i=0;i<12;i++)ev(mix(q3.three3,q3.by+.3,i/11),'tick',.8);for(let a=q3.four;a<q3.int+.5;a+=.08)ev(a,'clink',.5);ev(q3.int+.55,'thud',.6);ev(q3.pay2-1.1,'marker',.8);
// ================= D  how wide can the gap be (key picture 3) =================
const q4=Q(4,{how:'how',wide:'wide',get:'get',here:'here',hund:'hundred',un:'unemployed',lined:'lined',long:'long',aug:'august',ff:'fifty-five',six:'six',months:'months',sixp:['six',2],hold:'holding',sev:'seventeen',year:'year',te:'twenty-eight',more:'more',year2:['year',2],six4:['six',4],reach:'reach',thats:"that's",so:['so',2],fore:'forecast',cant:"can't",does:'does',six5:['six',5],magic:'magic'});
const D_={y:610,d:185,a:110,m:101},dx=i=>D_.a+i*D_.m,DF=D_.y+D_.d*.70;
const G3=[spots(55,4,dx(0)+4,dx(6)-14,DF,26,132,3),spots(17,4,dx(6)+40,dx(12)-40,DF,26,132,6),spots(28,4,dx(12)+30,1895,DF,26,132,9)];
const MIXD=spots(100,4,130,1880,DF,26,132,21),ordm=MIXD.map((p,i)=>i);{const r=rnd(77);r();for(let i=99;i>0;i--){const j=Math.floor(r()*(i+1));[ordm[i],ordm[j]]=[ordm[j],ordm[i]]}}
const SD_=q4.sixp-.3,DL=[0,1,2,3,4,5].map(i=>SD_+i*.13);
function sD(t){bg(t,[1500,400,360,SKY]);const c=[0,0,0];let n=0;cam(t,W.s4[0],W.s4[1]+.4,()=>{const g=kf(t,[[W.s4[0]+.3,3],[q4.get+.5,18.2]]);
 n=bridge(t,{a:D_.a,w:D_.m,y:D_.y,d:D_.d,gap:Math.max(3,g),land:DL});
 const D=[];let id=0;const w0=[q4.ff,q4.sev,q4.te],kc=[null,'o','r'];G3.forEach((G,j)=>G.forEach((p)=>{const s=MIXD[ordm[id]],ar=q4.here-.5+(s.x/1900)*1.1,k0=out(P(t,ar,.5)),k=io(P(t,q4.lined-.1+(id%9)*.07,1.9));id++;if(t<ar)return;c[j]++;const x=mix(s.x,p.x,k),y=mix(s.y,p.y,k);D.push([y,()=>alpha(k0,()=>walker(p.k,x,y-(1-k0)*70,p.h,{flip:p.f,walk:k>0&&k<1?1:0,t,s:p.s,k2:kc[j]?p.k+kc[j]:null,m:kc[j]?P(t,w0[j]-.1+(p.x%200)/400,.3):0}))])}));
 D.sort((a,b)=>a[0]-b[0]).forEach(q=>q[1]());
 const ln=P(t,q4.long,.6);if(ln>0)for(const i of[6,12]){X.fillStyle=ORG;X.fillRect(dx(i)-3,D_.y-128,6,(128+D_.d*.78+70)*ln)}
 [['55','up to 6 months',INK,(dx(0)+dx(6))/2,q4.ff],['17','6 to 12 months',ORT,(dx(6)+dx(12))/2,q4.sev],['28','over a year',RED,(dx(12)+1900)/2,q4.te]].forEach(([a,b,col,x,q],i)=>ptag(t,q-.1,x,888,440,134,[[a,74,A,col],[b,32,I,FOOT]],{r:[-.015,.012,-.01][i],s:21+i*4,p:i==2?q4.year2:0}));
 stk(t,q4.six4-.1,'6 PLANKS END HERE',dx(6)+232,470,42,{c:INK,fg:'#fff',p:q4.reach});if(t>q4.six4)arrow(dx(6)+60,506,dx(6)+6,600,P(t,q4.six4+.1,.35),INK,0);
 LOG={sc:'D',c,n}});
 if(t<q4.here-.1)title(t,W.s4[0]+.3,['HOW WIDE CAN',['THE GAP GET?',HLO]],1010,150,130);
 else{title(t,q4.here-.05,['100 UNEMPLOYED PEOPLE'],1010,112,100);if(t<q4.te-.15)hnd(t,q4.lined,'by how long they’d been out of work',1010,222,56);else title(t,q4.te-.1,[['28 PAST A YEAR',HLO]],1010,240,112);
  if(t>q4.thats-.1)stk(t,q4.thats,'TIME SO FAR, NOT A FORECAST',1010,364,56,{c:INK,fg:'#fff',r:-.008,p:q4.cant})}}
ev(W.s4[0],'whoosh');ev(W.s4[0]+.6,'whoosh',.6);for(let i=0;i<12;i++)ev(q4.here-.3+i*.1,'pop',.25);for(let i=0;i<14;i++)ev(q4.lined+i*.14,'tick',.4);for(const a of[q4.ff,q4.sev,q4.te])ev(a-.05,'pop',.8);DL.forEach(a=>ev(a+.4,'thud',.5));ev(q4.six4,'pop',.8);ev(q4.six4+.2,'marker',.7);ev(q4.thats+.05,'pop',.7);ev(q4.magic,'marker',.5);
// ================= E  what else holds it up (key picture 4) =================
const q5=Q(5,{sav:'savings',only:'only',hold:'holding',take:'take',new:'new',nf:'ninety-five',week:'week',four:'four',month:'month',laid:'laid',cov:'covers',bit:'bit',quar:'quarter',lasts:'lasts',six:'six',dep:'depends',nat:'national',many:'many',wont:"won't",for:['for',3],three:'three',str:'stretch',near:'nearly',four2:['four',2],months2:['months',2]});
const TE2=q5.for-.35,E_={y:640,d:190,a:170,W:1580},EJ=E_.W*F.jsaShare;
function sE(t){bg(t,[1330,520,330,'rgba(80,200,140,.34)']);const {y,d,a}=E_,b=a+E_.W,k=out(P(t,q5.laid-.1,.9));cam(t,W.s5[0],TE2+.5,()=>{rav(y);bankL(a,y,d);bankR(b,y,d);
 ghostP(a,y,E_.W,d);{const p=out(P(t,q5.hold-.5,.8));if(p>0)at(0,(1-p)*600,()=>trestle(a+EJ-24,y,d));if(t<q5.four-.1)stk(t,q5.hold+.3,'HELP FROM OUTSIDE',a+EJ-24,900,44,{c:GRN,r:-.015,p:q5.new})}
 if(k>0){X.save();X.beginPath();X.rect(0,0,a+EJ,1080);X.clip();at(-(1-k)*700,0,()=>{X.drawImage(layer('jsa',1720,230,()=>board(T.big,40,40,E_.W+40,d*.6,24)),a-60,y+d*.18-40)});X.restore();if(k>=1){X.fillStyle='#8a5a2a';X.fillRect(a+EJ-3,y+d*.18,5,d*.6+24)}}
 walker('pA',mix(100,a+EJ*.5,io(P(t,q5.cov,1.2))),y+d*.5,330,{walk:P(t,q5.cov,.1)*(1-P(t,q5.cov+1.2,.1)),t,r:.006*Math.sin(t*2)});
 stk(t,q5.only-.2,'ONE MONTH OF BILLS: £1,800',a+E_.W*.62,y+d*.48,56,{r:0,p:q5.laid});
 ptag(t,q5.nf-.1,1310,505,420,124,[['£95.55 A WEEK',60,A,DGRN],['aged 25 or over',27,I,FOOT]],{r:-.012,s:12});
 ptag(t,q5.four-.1,a+EJ/2+6,y+d*.78+92,390,128,[['£414 A MONTH',58,A,DGRN],['drawn to scale',27,I,FOOT]],{r:-.02,p:q5.month});
 ptag(t,q5.quar+.1,a+EJ+(E_.W-EJ)/2,y+d*.78+92,560,128,[['£1,386 STILL TO FIND',58,A,RED],['1 plank = £1,800 of bills',27,I,FOOT]],{r:.012,s:7});
 });LOG={sc:'E',j:EJ/E_.W};
 if(t<q5.take-.1)title(t,W.s5[0]+.3,['WHAT ELSE',['HOLDS IT UP?',HLG]],1010,140,130);else{title(t,q5.take,['NEW STYLE JOBSEEKER’S ALLOWANCE'],1090,112,84);
  if(t>q5.bit-.2)title(t,q5.bit-.1,[['A BIT UNDER A QUARTER',HLG]],1090,232,100);
  if(t>q5.lasts-.1&&t<q5.nat-.1)fade(t,q5.lasts,q5.nat-.1,()=>hand('for up to 6 months (182 days)',1090,346,56,1,-.01));if(t>q5.nat-.1&&t<q5.many)fade(t,q5.nat,q5.many-.02,()=>hand('needs National Insurance from recent years',1090,346,56,1,-.01));if(t>q5.many)hnd(t,q5.many,'many people won’t qualify',1090,346,62,-.01,RED)}}
ev(W.s5[0],'whoosh');ev(q5.hold,'thud',.7);ev(q5.only-.1,'pop',.5);ev(q5.take+.05,'pop',.5);ev(q5.nf,'pop',.7);ev(q5.four,'pop',.7);ev(q5.laid-.05,'whoosh',.8);ev(q5.laid+.75,'thud',.8);ev(q5.quar+.15,'pop',.8);ev(q5.lasts+.05,'marker',.6);ev(q5.nat,'marker',.6);ev(q5.many,'marker',.8);
// ---- three planks, stretched over 3.9 months
const S_={a:260,w:300,y:640,d:200};
function sE2(t){bg(t,[900,420,380,'rgba(80,200,140,.34)']);const m=mix(3,F2.stretch,io(P(t,q5.str-.25,1.5)));cam(t,TE2,W.s5[1]+.4,()=>{const {a,w,y,d}=S_;rav(y);bankL(a,y,d);bankR(a+4*w,y,d);for(let i=0;i<4;i++)ghostP(a+i*w,y,w,d);
 for(const f of[1/3,2/3])trestle(a+m*w*f,y,d);for(let i=0;i<3;i++){const z=w*m/3,c=layer(['P',i,w,d].join(),w+80,Math.round(d*.6)+90,()=>plankN(i,40,40-d*.18,w,d));X.drawImage(c,40,0,w,c.height,a+i*z,y+d*.48-d*.3-40,z,c.height)}
 for(let i=0;i<4;i++)stk(t,TE2+.35+i*.1,'MONTH '+(i+1),a+(i+.5)*w,y+d*.78+66,38,{r:[.015,-.015,.01,-.01][i],f:O,w:600});
 walker('pA',a+m*w-150,y+d*.5,330,{walk:P(t,q5.str-.25,.1)*(1-P(t,q5.str+1.25,.1)),t});
 for(const x of[a+m*w*.33,a+m*w*.62])alpha(P(t,q5.str,.4),()=>arrow(x-60,500,x+70,500,P(t,q5.str,.6),DGRN,0));
 LOG={sc:'E2',m}});title(t,TE2+.25,['3 PLANKS, WITH THIS HELP'],1040,130,100);if(t>q5.three-.2)title(t,q5.three-.1,[['LAST '+m.toFixed(1)+' MONTHS',HLG]],1040,266,124)}
ev(TE2,'whoosh');ev(q5.str-.2,'whoosh',.7);for(let i=0;i<9;i++)ev(q5.str-.2+i*.15,'tick',.5);ev(q5.str+1.3,'chime',.8);
// ================= F  the bridge that is too long (key picture 5) =================
const q6=Q(6,{now:'now',flip:'flip',make:'make',long:'long',gap:'gap',three:'three',six:'six',three2:['three',2],far:'far',un:'unused',five:'five',avg:'average',earns:'earns',ff:'forty-five',year:'year',but:'but',rose:'rose',pc:'point',nov:'november',keep:'keep',need:'need',nin:'ninety-four',so:'so',fifty:'fifty',buy:'buying',slips:'slips',if:'if',longer:'longer',used:'used',if2:['if',2],doesnt:"doesn't",ready:'ready',put:'put',side:'side',two2:['two',2],four:['four',2],fs:'fifty-six',once:'once',keeping:'keeping',spare:'spare',about3:['about',3],fifty2:['fifty',2],every:'every',year4:['year',4]});
const TF2=q6.put-.4,F_={y:690,d:180,a:150,w:205},FL=[q6.flip-.35,q6.flip-.1,q6.flip+.15,q6.six-.35,q6.six-.2,q6.six-.05];
function sF(t){bg(t);let on=0,off=0,n=0;cam(t,W.s6[0],TF2+.5,()=>{const g=kf(t,[[q6.if+.1,3],[q6.longer+.4,5.6],[q6.if2-.2,5.6],[q6.doesnt+.5,3]]);
 n=bridge(t,{...F_,gap:g,land:FL});const wk=P(t,q6.three+.3,q6.un-q6.three);const on1=io(P(t,q6.make,1.3));walker('pB',mix(mix(80,F_.a+F_.w*.5,on1),1842,wk),F_.y+F_.d*.5,300,{walk:(wk>0&&wk<1)||(on1>0&&on1<1)?1:0,t});
 ptag(t,q6.three-.1,F_.a+1.5*F_.w,F_.y+F_.d*.78+74,440,92,[['3 PLANKS CROSS IT',52]],{r:-.015});ptag(t,q6.three2-.1,F_.a+4.5*F_.w,F_.y+F_.d*.78+74,480,92,[[t>q6.five-.1?'3 SPARE: £5,400':'3 SPARE',52,A,ORT]],{r:.012,s:6,p:q6.five});
 // 194 places: what keeping up with prices needs; 145 are filled by interest
 const cols=28,g0=32,N=F.need,rows=7,cx=1290,cy=505,tk=out(P(t,q6.earns-.4,.5));if(tk>0)at(0,(1-tk)*-700,()=>{pc(cx,cy,cols*g0+44,rows*g0+36,'#17583a',5,11,4);const c=Math.floor(lin(t,[[q6.earns,0],[q6.year+.2,F.earn+.01]])),e=Math.floor(lin(t,[[q6.keep,F.earn],[q6.nin+.4,N+.01]]));
  for(let i=0;i<N;i++){const px=cx-(cols-1)*g0/2+(i%cols)*g0,py=cy-(rows-1)*g0/2+Math.floor(i/cols)*g0;if(i<c&&i<F.earn){X.drawImage(FACE.grn,px-17,py-17,34,34);on++}else if(i>=F.earn&&i<e){const z=1+.25*Math.max(0,Math.sin((t-q6.so)*5-i*.12))*P(t,q6.so,.2)*(1-P(t,q6.if-.2,.3));X.beginPath();X.arc(px,py,12*z,0,7);X.fillStyle='#0b3320';X.fill();X.lineWidth=2.5;X.setLineDash([5,4]);X.strokeStyle='#FFBC68';X.stroke();X.setLineDash([]);off++}}});
 ptag(t,q6.earns-.1,470,410,560,112,[['EARNS '+comma(on||0),60,A,DGRN],['a year, at 2.68%',27,I,FOOT]],{r:-.015,s:4});ptag(t,q6.need-.1,470,532,560,112,[['NEEDS £194',60],['to keep up with 3.6% price rises',27,I,FOOT]],{r:.012,s:10});
 if(t<q6.earns-.3){}LOG={sc:'F',on,off,n}});
 if(t<q6.fifty-.15)title(t,W.s6[0]+.25,['A BRIDGE THAT’S TOO LONG'],1040,130,100);else{title(9,0,['A BRIDGE THAT’S TOO LONG'],1040,112,90);if(t<q6.if-.1){title(t,q6.fifty-.1,[['ABOUT £50 OF BUYING POWER GONE',HLO]],1040,228,84);hnd(t,q6.slips-.1,'in one year: the empty places',1040,330,50)}
  else if(t<q6.if2-.1)title(t,q6.if,[['A LONGER GAP USES THE SPARES',HLG]],1040,228,84);else title(t,q6.if2,[['IF NOT: THE PRICE OF BEING READY',HLO]],1040,228,84)}}
ev(W.s6[0],'whoosh');for(let i=0;i<6;i++)ev(FL[i]+.4,'thud',.6);ev(q6.three,'pop',.5);ev(q6.three2,'pop',.7);ev(q6.five,'pop',.6);ev(q6.earns-.3,'paper',2);for(let a=q6.earns;a<q6.year+.2;a+=.07)ev(a,'clink',.5);for(let i=0;i<12;i++)ev(mix(q6.keep,q6.nin+.4,i/11),'tick',.5);ev(q6.need,'pop',.7);ev(q6.fifty,'thud',.6);ev(q6.slips,'marker',.7);ev(q6.if+.2,'whoosh',.8);ev(q6.longer+.4,'chime',.5);ev(q6.if2-.1,'whoosh',.7);
// ---- the two prices, coin for coin
function sF2(t){bg(t,[520,520,420,'rgba(198,58,43,.17)'],[1430,520,420,WARM]);ground(800);let a=0,b=0;cam(t,TF2,W.s6[1]+.4,()=>{const n=Math.floor(lin(t,[[q6.four-.1,0],[q6.once+.1,F.interest+.01]])),m=Math.floor(lin(t,[[q6.about3,0],[q6.fifty2+.5,F2.gap+.01]]));
 if(n){a=heapC(520,830,n,640,590,46);glints(t,520,830,n,640,590)}if(m){b=heapC(1430,830,m,640,590,46);glints(t,1430,830,m,640,590,4)}
 // the bridges they belong to
 pop(t,TF2+.75,k=>at(520,430,()=>{for(let i=0;i<3;i++)i<1?plankC(i,-210+i*140,-60,140,120):ghostP(-210+i*140,-60,140,120)},0,k));pop(t,TF2+1.3,k=>at(1430,430,()=>{for(let i=0;i<6;i++)alpha(i<3?.45:1,()=>plankC(i,-405+i*135,-60,135,120))},0,k));
 ptag(t,TF2+.55,520,300,520,92,[['2 PLANKS SHORT',56,A,RED]],{r:-.012});ptag(t,TF2+1.1,1430,300,520,92,[['3 PLANKS SPARE',56,A,ORT]],{r:.012,s:5});
 if(n)ptag(t,q6.four-.1,520,912,520,112,[[comma(n)+(t>q6.once-.1?', ONCE':''),76,A,RED]],{r:-.01,s:7,p:q6.once});if(m)ptag(t,q6.about3,1430,912,620,112,[[t>q6.every-.1?'ABOUT £50, EVERY YEAR':'ABOUT '+comma(m),t>q6.every-.1?66:76,A,ORT]],{r:.01,s:11,p:q6.every});
 pop(t,q6.once,k=>at(975,640,()=>{hand('1 coin = £1',0,0,50,1,-.02)},0,k));LOG={sc:'F2',a,b,n,m}});title(t,TF2+.25,['TWO PRICES, SIDE BY SIDE'],1040,130,104)}
ev(TF2,'whoosh');ev(TF2+.6,'pop',.6);for(let a=q6.four;a<q6.once+.1;a+=.08)ev(a,'clink',.5);ev(q6.once+.1,'thud',.7);ev(TF2+1.15,'pop',.6);for(let i=0;i<9;i++)ev(q6.about3+i*.1,'clink',.6);ev(q6.every,'chime',.6);
// ================= G  same bills, different bridge =================
const q7=Q(7,{so:'so',diff:'different',steady:'steady',sick:'sick',short:'shorter',free:'freelance',longer:'longer',two:'two',wage:'wage',com:'coming',child:'children',any:'anyone',more:'more',carry:'carry',cover:'cover',ins:'insurance',red:'redundancy',hold:'hold',span:'span'});
const G_={a:420,w:200,y:640,d:190};
function sG(t){bg(t,[960,420,420,SKY]);const L=[];let g=kf(t,[[q7.short-.3,4],[q7.short+.5,2.6],[q7.free-.1,2.6],[q7.longer-.3,2.6],[q7.longer+.6,5.6],[q7.two-.3,5.6],[q7.two+.6,4]]);if(t<q7.steady-.4)g=4+.7*Math.sin((t-W.s7[0]-.3)*1.7)*clamp((t-W.s7[0]-.3)*3)*(1-P(t,q7.steady-1,.6));
 cam(t,W.s7[0],W.s7[1]+.4,()=>{const {a,w,y,d}=G_,b=a+g*w,sag=6*P(t,q7.child,.6)*(1+.3*Math.sin(t*5)*Math.exp(-(t-q7.child)*.6)),N=Math.max(1,Math.round(g));rav(y);bankL(a,y,d);bankR(b,y,d);
 // plank count follows the gap; widths flex a little so the bridge always just reaches
 const z=b-a,pw=z/N;for(let i=1;i<N;i++)trestle(a+i*pw,y+sag*Math.sin(i/N*3.14),d);
 for(const [q,f,s] of [[q7.ins,.32,'INSURANCE'],[q7.red,.7,'REDUNDANCY PAY']]){const k=out(P(t,q-.3,.6));if(k>0)at(a+z*f,y+d*.8+(1-k)*400,()=>{X.fillStyle='#1F7A4F';X.save();sh(12,6);X.fillRect(-24,0,48,400);X.restore();X.fillStyle='#fff3';X.fillRect(-18,0,8,400);sticker(s,0,72,40,1,0,GRN,INK,O,600)})}
 for(let i=0;i<N;i++){const c=layer(['P',i%6,w,d].join(),w+80,Math.round(d*.6)+90,()=>plankN(i%6,40,40-d*.18,w,d));X.drawImage(c,40,0,w,c.height,a+i*pw,y+d*.48-d*.3-40+sag*Math.sin((i+.5)/N*3.14),pw,c.height)}
 L.push(N);const fx=a+z*.5,fy=y+d*.5+sag;
 const c2=back(P(t,q7.two-.2,.4)),cc=t>q7.child-.3;const pers=(k,x,h,q,f)=>{const s=back(P(t,q,.4));if(s>0)at(x,fy,()=>walker(k,0,0,h,{flip:f,r:.006*Math.sin(t*2+x)}),0,s)};
 pers('pA',fx-(c2>0?95:0)-(cc?150*P(t,q7.child-.3,.4):0),300,-1);pers('pB',fx+95-(cc?150*P(t,q7.child-.3,.4):0),300,q7.two-.2,1);
 pop(t,q7.child-.2,k=>at(fx+130,fy+6,()=>sprite('house',0,0,250*k,{r:.01*Math.sin(t*1.6)})));pop(t,q7.any-.1,k=>at(fx+310,fy+10,()=>sprite('bag',0,0,165*k)));
 const ar=(q,dir,s,col,e)=>{const k=P(t,q,.3)*(1-P(t,Math.min(q+2.2,e),.25));if(k>0)alpha(k,()=>{const x=Math.min(b,1560);arrow(x+(dir>0?20:210),500,x+(dir>0?210:20),500,P(t,q,.4),col,0);sticker(s,x+110,436,54,1,0,col,dir>0?'#fff':INK)})};ar(q7.short-.2,-1,'SHORTER',GRN,q7.free-.35);ar(q7.longer-.2,1,'LONGER',ORT,q7.two-.35);LOG={sc:'G',g,N}});
 const T_=[[W.s7[0]+.3,q7.steady-.1,'SAME BILLS,','A DIFFERENT BRIDGE',HLO],[q7.steady-.1,q7.free-.1,'STEADY PAY,','GOOD SICK PAY',HLG],[q7.free-.1,q7.two-.1,'FREELANCE OR','IRREGULAR PAY',HLO],[q7.two-.1,q7.child-.55,'TWO PEOPLE EARNING:','ONE WAGE MAY CARRY ON',HLG],[q7.child-.55,q7.cover-.35,'OTHERS RELY ON THE PAY:','MORE TO CARRY',HLO],[q7.cover-.35,1e9,'COVER ALREADY IN PLACE','CAN HOLD PART OF IT UP',HLG]];
 for(const [a,b,l,m,c] of T_)if(t>=a&&t<b)title(t,a+.02,[l,[m,c]],1010,130,108)}
ev(W.s7[0],'whoosh');for(const a of[q7.steady,q7.free,q7.two,q7.child,q7.cover])ev(a-.05,'pop',.6);ev(q7.short-.2,'whoosh',.7);ev(q7.longer-.2,'whoosh',.8);ev(q7.child+.1,'thud',.7);ev(q7.any+.1,'thud',.5);ev(q7.ins,'thud',.7);ev(q7.red,'thud',.7);
// ================= H  the honest limits =================
const q8=Q(8,{hon:'honest',et:'eighteen',rates:'rates',uni:'universal',above:'above',six:'six',red:'reduce',pay:'pay',ill:'illness',sick:'sick',any:'anyone',rent:'rent',those:'those',first:'first'});
function sH(t){bg(t,[960,560,440,WARM]);cam(t,W.s8[0],W.s8[1]+.4,()=>{
 [[500,410,q8.et,'plank','£1,800 IS AN EXAMPLE','rates and bills change',.008,q8.rates],[1420,410,q8.uni,'letter','UNIVERSAL CREDIT','not counted. Savings over £6,000 can reduce it',-.008,q8.above],[500,760,q8.pay,'person','PAY CAN STOP IF ILL','sick pay varies a lot',-.008,q8.sick],[1420,760,q8.any,'house','ALREADY BEHIND?','rent, energy or council tax usually comes first',.008,q8.those]].forEach(([x,y,a,s,h,b,r,p],i)=>pop(t,a-.15,k=>at(x,y+4*Math.sin(t*1.5+i*1.4),()=>{pc(0,0,860,300,CARD,31+i*3,11,6);
  if(s=='plank')at(-300,10,()=>plankC(2,-95,-70,190,180),-.06+.02*Math.sin(t*1.7));else if(s=='person')at(-300,128,()=>walker('pB',0,0,256,{t}));else at(-300,112,()=>sprite(s,0,0,205,{r:.02*Math.sin(t*1.9+i)}));
  txt(h,112,-48,h.length>18?62:66,A,INK);const W_=b.split(' ');let l=['',''];for(const q of W_){const j=meas(l[0]+' '+q,34,I,600)<560&&!l[1]?0:1;l[j]=(l[j]+' '+q).trim()}txt(l[0],112,l[1]?28:40,34,I,'#2c2e34','center',600);if(l[1])txt(l[1],112,74,34,I,'#2c2e34','center',600)},r,k*(1+.035*pulse(t,p,.6)))));
 });title(t,q8.hon-.2,['THE HONEST LIMITS'],1040,130,108);LOG={sc:'H'}}
ev(W.s8[0],'whoosh');ev(q8.hon-.1,'pop',.6);for(const a of[q8.et,q8.uni,q8.pay,q8.any]){ev(a-.1,'paper',2);ev(a+.1,'thud',.5)}
// ================= I  the comment question =================
const q9=Q(9,{com:'comments',two:'two',same:'same',bills:'bills',sal:'salaried',free:'freelance',how:'how',many:'many',each:'each',why:'why',so:'so',one:['one',4],plank:'plank',bills2:['bills',2],too:'too',short2:['short',2],gap:'gap',fill:'filled',bor:'borrowing',too2:['too',2],long:'long',ris:'rising',wear:'wear',three:'three',six:'six',guide:'guide',how2:['how',2],gap2:['gap',2],what:'what',up:'up',move:'move',next:'next',tf:'twenty-five',tt:'thirty-five',sub:'subscribe',ten:'ten-year',thanks:'thanks'});
const TJ=q9.so-.45,TK=q9.next-.45,TZ=W.end[0];
function sI(t){bg(t,[500,560,330,SKY],[1420,560,330,WARM]);ground(840);cam(t,W.s9[0],TJ+.5,()=>{[['pA',500,q9.sal,'SALARIED',0],['pB',1420,q9.free,'FREELANCE',2]].forEach(([k,x,a,l,j])=>{pop(t,W.s9[0]+.45+j*.17,s=>at(x-190,900,()=>walker(k,0,0,480,{flip:j>0,r:.008*Math.sin(t*1.8+j)}),0,s));
  ptag(t,a-.1,x-190,945,340,84,[[l,56]],{r:j?.012:-.012,s:4+j});ptag(t,q9.same-.1,x+150,800,340,110,[['£1,800',60],['same essential bills',27,I,FOOT]],{r:.01,s:9+j,p:q9.bills});
  // planks held up as a question: the pile grows and shrinks, it never settles on a number
  if(t>q9.how-.2){const n=1+Math.floor(3+2.99*Math.sin((t-q9.how)*1.7+j));for(let i=0;i<6;i++)alpha(i<n?1:.0,()=>plankC(i,x+30,690-i*47-120,240,60));pop(t,q9.many,s=>at(x+350,540,()=>txt('?',0,0,190,A,j?ORT:DGRN),.05*Math.sin(t*3),s))}})});
 title(t,q9.com-.6,['HOW MANY PLANKS',['FOR EACH, AND WHY?',HLO]],1010,130,104);LOG={sc:'I'}}
ev(W.s9[0],'whoosh');ev(W.s9[0]+.5,'pop',.6);ev(W.s9[0]+.67,'pop',.6);ev(q9.sal,'pop',.6);ev(q9.free,'pop',.6);for(let i=0;i<9;i++)ev(q9.how+i*.37,'thud',.3);ev(q9.why,'chime',.6);
// ================= J  in short =================
const J_={a:230,w:205,y:650,d:195};
function sJ(t){bg(t,[1100,420,400,SKY]);const L=[q9.one-.3,null,null,null,null,null],s=q9.too2-.1;if(t>s-.05)for(let i=1;i<6;i++)L[i]=s+i*.1;let n=0;
 const g=kf(t,[[q9.how2,3],[q9.gap2+.5,5.4],[q9.what-.1,5.4],[q9.up,4.5]])+.12*Math.sin((t-q9.up)*2)*P(t,q9.up,.5);cam(t,TJ,TK+.5,()=>{n=bridge(t,{...J_,gap:g,land:L});
 const ck=out(P(t,q9.gap-.3,.6)),co=io(P(t,s-.2,.4));if(ck>0&&co<1)at((1-ck)*1700,co*900,()=>flatCard(J_.a+J_.w-20,J_.y+J_.d*.17,2*J_.w+50,J_.d*.62));
 const k=out(P(t,q9.what,.6));if(k>0)at(J_.a+J_.w*1.5,J_.y+J_.d*.8+(1-k)*400,()=>{X.fillStyle='#1F7A4F';X.fillRect(-24,0,48,400);sticker('OTHER HELP',0,76,42,1,0,GRN,INK,O,600)});
 walker('pB',kf(t,[[q9.one,130],[q9.bills2,J_.a+J_.w*.5],[q9.fill-.2,J_.a+J_.w*.5],[q9.bor+.5,J_.a+J_.w*1.9]]),J_.y+J_.d*.52,310,{walk:(t>q9.one&&t<q9.bills2)||(t>q9.fill-.2&&t<q9.bor+.5)?1:0,t,r:.006*Math.sin(t*2)});
 if(t<q9.what-.1){ptag(t,q9.plank,J_.a+J_.w*.5,J_.y+J_.d*.78+84,300,110,[['1 MONTH',54],['of essential bills',27,I,FOOT]],{r:-.015,s:6})}
 if(t<s)ptag(t,q9.bor-.2,J_.a+J_.w*2.2,J_.y+J_.d*.78+84,360,96,[['BORROWED',58,A,RED]],{r:.012,s:3});
 if(t>s&&t<q9.how2)ptag(t,q9.wear-.2,J_.a+J_.w*4.5,J_.y+J_.d*.78+84,480,96,[['WORN BY RISING PRICES',46,A,ORT]],{r:.012,s:3})});
 const T_=[[q9.so-.2,q9.too-.15,'IN SHORT','1 PLANK = 1 MONTH OF BILLS',HLO],[q9.too-.15,s,'TOO SHORT:','BORROWING FILLS THE GAP',HLO],[s,q9.three-.15,'TOO LONG:','PRICES WEAR AWAY THE SPARE',HLO],[q9.three-.15,q9.how2-.15,'3 TO 6 PLANKS:','A COMMON GUIDE, NOT A RULE',HLG],[q9.how2-.15,1e9,'WHAT MOVES IT: HOW LONG THE GAP,','AND WHAT ELSE HOLDS IT UP',HLG]];
 for(const [a,b,l,m,c] of T_)if(t>=a&&t<b)title(t,a,[l,[m,c]],1030,140,96);LOG={sc:'J',n}}
ev(TJ,'whoosh');thudAt(q9.one-.3,.8);ev(q9.gap-.2,'whoosh',.6);ev(q9.bor-.15,'pop',.6);for(let i=1;i<6;i++)ev(q9.too2-.1+i*.1+.4,'thud',.4);ev(q9.wear-.1,'pop',.5);ev(q9.three,'chime',.5);ev(q9.how2+.2,'whoosh',.6);ev(q9.what+.2,'thud',.6);
// ================= K  next time =================
function sK(t){bg(t,[560,560,340,'rgba(80,200,140,.36)'],[1380,560,340,WARM]);ground(840);cam(t,TK,TZ+.4,()=>{const g=1+.04*Math.sin(t*1.2);
 pop(t,TK+.7,k=>at(560,880,()=>sprite('tree',0,0,500*k*g,{r:.012*Math.sin(t*1.7)})));pop(t,TK+1,k=>at(1380,880,()=>sprite('seed',0,0,270*k*g,{r:.015*Math.sin(t*2)})));
 ptag(t,q9.tf-.1,560,930,420,96,[['START AT 25',62]],{r:-.012});ptag(t,q9.tt-.1,1380,930,420,96,[['START AT 35',62]],{r:.012,s:6});
 stk(t,q9.ten-.1,'10-YEAR HEAD START',1025,570,54,{c:ORG,r:-.02,p:q9.thanks})});title(t,TK+.25,['NEXT TIME'],1010,120,84);title(t,TK+.6,[['START INVESTING AT 25, OR 35?',HLO]],1010,240,108);stk(t,q9.sub-.1,'SUBSCRIBE TO SEE IT DRAWN OUT',1010,362,54,{c:INK,fg:'#fff'});LOG={sc:'K'}}
ev(TK,'whoosh',.8);ev(q9.tf,'pop',.7);ev(q9.tt,'pop',.7);ev(q9.sub,'chime',.7);ev(q9.ten,'pop',.5);
// ================= end card, 12 s, left half kept empty =================
function sZ(t){X.drawImage(paper,0,0);at(1420,360,()=>{pc(0,0,620,190,INK,3,12);X.drawImage(logo,-265,-54,530,107.7)},-.026,1+.018*Math.sin((t-TZ)*2.1));at(1712,268,()=>{X.fillStyle='#E9DFA8bb';X.fillRect(-72,-20,144,40)},.35);
 arrow(1420,638+8*Math.sin(t*3),1420,492+8*Math.sin(t*3),out(P(t,TZ+.7,.5)),ORG,0);txt('Click the logo to subscribe',1420,700,62,O,INK,'center',600);
 txt('The narration is an AI-generated voice.',1420,806,32,I,'#3a3c42','center',600);txt('General information only, not financial advice.',1420,856,32,I,'#3a3c42','center',600);LOG={sc:'Z'}}
ev(TZ,'whoosh',.6);
// ================= running order: start, scene, label (null = no furniture), slide =================
const NE='Example: essential bills of £1,800 a month.';
const RUN=[[0,sA,['Source: FCA Financial Lives survey, 2024.','100 figures = all UK adults.']],[TA2,sA2,['Illustration.']],[W.sting[0],sting,null,0],[W.s2[0],sB1,[NE],0],[TB2,sB2,[NE+' No interest counted.','The 3 to 6 month guide: MoneyHelper.']],[W.s3[0]-.15,sC,['Example: £3,600 on a card at 25.09% (Bank of England average,','30 Nov 2026), repaid in 12 equal payments.']],[W.s4[0]-.15,sD,['Source: ONS, Aug to Oct 2026. 1 plank = 1 month.','100 figures = all unemployed people in the UK.']],[W.s5[0]-.15,sE,['Example: aged 25 or over and qualifies. Bills £1,800 a month.','Rate: gov.uk, 2026/27.']],[TE2,sE2,['Example: £5,400 saved, bills £1,800, help £414 a month.','For someone aged 25 or over who qualifies.']],[W.s6[0]-.15,sF,['Example: £5,400 spare. 1 coin = £1. Savings rate: Moneyfacts','average, Dec 2026. Prices: ONS CPI, Nov 2026.']],[TF2,sF2,['Example: £3,600 on a card at 25.09% for a year, against','£5,400 at 2.68% with prices up 3.6%.']],[W.s7[0]-.15,sG,['Illustration only. Not a suggested number of planks.']],[W.s8[0]-.15,sH,['General information for the UK.','Sources: gov.uk and MoneyHelper.']],[W.s9[0]-.15,sI,['Two imaginary people. '+NE]],[TJ,sJ,[NE]],[TK,sK,['Illustration only.']],[TZ,sZ,null]];
const DUR=W.end[1];
function draw(t){let i=RUN.length-1;while(t<RUN[i][0]-1e-6)i--;const [a,f,L,sl]=RUN[i],k=sl===0||i==0?1:io(P(t,a,.5));
 if(k<1){const p=RUN[i-1];p[1](t);if(p[2]){brand();note2(p[2])}const ol=LOG;X.save();X.translate(1920*(1-k),0);X.save();X.shadowColor='#0007';X.shadowBlur=40;X.fillStyle='#000';X.fillRect(0,0,1920,1080);X.restore();X.beginPath();X.rect(0,0,1920,1080);X.clip();f(t);if(L)note2(L);X.restore();LOG.prev=ol}else{f(t);if(L)note2(L)}
 if(L)brand()}
function frame(t,q=.93){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;draw(t);return cv.toDataURL('image/jpeg',q).split(',')[1]}
async function boot2(){await boot();return {DUR,EV,RUN:RUN.map(r=>[r[0],r[1].name])}}
function check(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;draw(t);return {t,...LOG}}
