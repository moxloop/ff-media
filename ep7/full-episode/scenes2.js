// Episode 7 from 2:39 to the end. Uses lib.js, keys.js, scenes.js. draw2(t) covers the whole film; the opening's own code is unchanged.
const c6=(w,n)=>cue(6,w,n),c7=(w,n)=>cue(7,w,n),c8=(w,n)=>cue(8,w,n),c9=(w,n)=>cue(9,w,n);
const TOT=W.end[1],cum=(a,j)=>{let q=0;return [0,...a.map(r=>q+=r[j])]};
const HBAL=[3000,...HELD.map(r=>r[3])],HINT=cum(HELD,1),R0=x=>Math.round(x+1e-7);
const NB=Math.round(CINT[341]),NHI=Math.round(HINT[57]),N25=Math.round(cum(P25,1).at(-1));
// a bigger heap: same coins, same spacing, up to 5,433 of them
const HX=[];{const r=rnd(311);r();for(let i=0;i<NB;i++){const f=Math.cbrt((i+.5)/3000),h=1-Math.sqrt(r()),a=r()*6.2832,q=1-h,hh=h*(1-.12*h);HX.push({i,x:q*Math.cos(a)*f,z:q*Math.sin(a)*f,y:hh*f,v:Math.floor(r()*8),j:r()})}HX.sort((a,b)=>a.z+a.y*.35-(b.z+b.y*.35))}
function ghostOn(x,yb,R,H){const a=yb-H*.95,p=()=>{X.beginPath();X.moveTo(x-R*1.05,yb+2);X.lineTo(x-R*.12,a+22);X.quadraticCurveTo(x,a-14,x+R*.12,a+22);X.lineTo(x+R*1.05,yb+2);X.stroke()};X.save();X.lineCap='round';X.lineJoin='round';X.setLineDash([16,13]);X.lineWidth=11;X.strokeStyle='#fffbe6';p();X.lineWidth=5.5;X.strokeStyle=INK;p();X.restore()}
const HC2=new Map();
function heapX(x,yb,n,R,H,d){const key=[n,R,H,d].join();let c=HC2.get(key);if(!c){if(HC2.size>6)HC2.delete(HC2.keys().next().value);const g=Math.cbrt(NB/3000);c=document.createElement('canvas');c.width=2*R*g+160;c.height=H*g+R*.25+200;const o=X;X=c.getContext('2d');X.imageSmoothingQuality='high';const cx=R*g+80,cy=H*g+100,D=R*.2,f=Math.cbrt(n/3000);let k=0;if(n>0){X.save();X.globalAlpha=.34;X.filter='blur(14px)';X.fillStyle='#2a1f14';X.beginPath();X.ellipse(cx+14,cy+8,R*f*1.06,D*f*1.25+8,0,0,7);X.fill();X.restore()}
 for(const q of HX){if(q.i>=n)continue;const s=q.x*.9-q.z*.1-q.y*.5+(q.j-.5)*.5;cset(s>.33?VAR.dk2:s>.05?VAR.dk1:CN,cx+q.x*R,cy+q.z*D-q.y*H,d,q.v);k++}X=o;c.n=k;c.cx=cx;c.cy=cy;HC2.set(key,c)}X.drawImage(c,x-c.cx,yb-c.cy);return c.n}
const LN={a:['Example: £3,000 at 25.09% a year, no new spending.','Minimum = interest + 1% of what’s left, at least £5.']};
function note2(L){X.font=`600 26px ${I}`;const w=Math.max(...L.map(s=>meas(s,26,I,600)))+50,h=16+34*L.length;pc(48+w/2,1066-h/2,w,h,CARD,9,5,3);L.forEach((s,i)=>txt(s,72,1066-h+26+i*34-(L.length>1?2:0),26,I,'#22252b','left',600))}
// ---- a row of payment slips, one per month. n = how many have landed (fractional while they drop)
function slips(A,x0,yb,w,sc,n,t){const N=Math.min(A.length,Math.floor(n));if(n<=0)return 0;const m=Math.min(A.length,Math.ceil(n+22));
 if(N>0){X.save();sh(16,9);X.fillStyle=CARD;X.beginPath();X.moveTo(x0-10,yb+6);for(let i=0;i<N;i++)X.lineTo(x0+i*w-(i?0:10),yb-A[i][0]*sc-9);X.lineTo(x0+N*w+(N==A.length?10:2),yb-A[N-1][0]*sc-9);X.lineTo(x0+N*w+(N==A.length?10:2),yb+6);X.fill();X.restore()}
 for(let i=0;i<N;i++){const [p,int,of]=A[i],x=x0+i*w,g=i%2;X.fillStyle=g?'#C63A2B':'#a92d20';X.fillRect(x,yb-int*sc,w-.9,int*sc);X.fillStyle=g?'#2a9a66':'#1F7A4F';X.fillRect(x,yb-p*sc,w-.9,p*sc-int*sc)}
 if(N>0){X.save();X.beginPath();X.moveTo(x0,yb);for(let i=0;i<N;i++)X.lineTo(x0+i*w,yb-A[i][0]*sc);X.lineTo(x0+N*w,yb);X.closePath();tex();X.restore()}
 return N}
// slips still in the air above the row
function falling(A,x0,yb,w,sc,n,rate){if(n>=A.length||n<=0)return;const k=Math.max(3,Math.min(26,rate*.35));for(let j=0;j<k;j++){const i=Math.floor(n)+j;if(i>=A.length)break;const q=clamp((i-n+1)/k),[p,int]=A[i],x=x0+i*w,y=yb-out(q)*Math.min(225,p*sc*1.6+30)-8;if(q>=1)continue;X.save();X.globalAlpha*=1-q*q;X.translate(x+w/2,y);X.rotate((rnd(i+3)()-.5)*q*.6);X.fillStyle=CARD;X.fillRect(-w/2-2.5,-p*sc-3,w+5,p*sc+6);X.fillStyle='#C63A2B';X.fillRect(-w/2,-int*sc,w,int*sc);X.fillStyle='#2a9a66';X.fillRect(-w/2,-p*sc,w,(p-int)*sc);X.restore()}}
// ---- cake with n lit candles set out for N places
function cake(t,cx,cyb,s,N,n,o={}){pc(cx,cyb+14,470*s/.7,40,'#A98A5C',6,10,4);let c=0;at(cx,cyb,()=>{sprite('cake',0,0,556*s);const ey=-412*s,L=[];for(let i=0;i<N;i++){const a=(i+.5)/N*6.2832+Math.PI*.5;L.push([Math.cos(a)*205*s,Math.sin(a)*70*s,i])}L.sort((a,b)=>a[1]-b[1]);
 for(const [x,y,i] of L){if(i>=Math.floor(n))continue;c++;const nw=clamp((n-i-1)*(o.sp||3)),e=back(nw),z=s/.7,h=66*z*e,X0=x,Y0=ey+y;if(e<=0)continue;X.save();sh(4,3,'#2a1f1455');X.fillStyle=['#FF8A1F','#C63A2B','#1F7A4F'][i%3];X.fillRect(X0-4.5*z,Y0-h,9*z,h);X.restore();X.fillStyle='#ffffff99';X.fillRect(X0-3*z,Y0-h,2.5*z,h);
  const fl=1+.16*Math.sin(t*11+i*2.1)+.08*Math.sin(t*23+i),sw=3.2*z*Math.sin(t*6+i*1.7),g=X.createRadialGradient(X0,Y0-h-12*z,1,X0,Y0-h-12*z,14*z);g.addColorStop(0,'#fff7c9');g.addColorStop(.55,'#ffc23c');g.addColorStop(1,'#f0781a');X.fillStyle=g;X.beginPath();X.moveTo(X0+sw,Y0-h-27*z*fl);X.quadraticCurveTo(X0+10*z,Y0-h-9*z,X0,Y0-h-2*z);X.quadraticCurveTo(X0-10*z,Y0-h-9*z,X0+sw,Y0-h-27*z*fl);X.fill()}});return c}

// ================= G  341 payments, and a candle for every full year (key picture 4) =================
const Q6={so:c6('so'),line:c6('line'),every:c6('every'),scale:c6('scale'),red:c6('red'),int:c6('interest'),green:c6('green'),debt:c6('debt'),full:c6('full'),candle:c6('candle'),cake:c6('cake'),three:c6('three'),fo:c6('forty-one'),pay:c6('payments'),baby:c6('baby'),te:c6('twenty-eight'),last:c6('last'),here:c6("here's"),th:c6('thousand'),bor:c6('borrowed'),here2:c6("here's",2),int2:c6('interest',2),five:c6('five'),it:c6('it'),makes:c6('makes'),eight:c6('eight'),paid:c6('paid')};
const TG=W.s6[0],TH=Q6.here-.45;
const KG=[[TG+.45,0],[Q6.every-.2,14],[Q6.red-.1,112],[Q6.green-.05,146],[Q6.full-.1,180],[Q6.fo-.05,341.01]];
const mG=t=>clamp(lin(t,KG),0,341.01);
function sG(t){base(899,[1330,440,390,SKY],t);const n=mG(t),m=Math.min(341,Math.floor(n)),x0=112,W0=1700,yb=895,sc=6.6,w=W0/341;let cn=0,sl=0;
 cam(t,TG,TH+.6,()=>{sl=slips(MIN,x0,yb,w,sc,n,t);falling(MIN,x0,yb,w,sc,n,n<150?26:75);
 for(const [k,l] of [[1,'MONTH 1'],[60,'YEAR 5'],[120,'YEAR 10'],[180,'YEAR 15'],[240,'YEAR 20'],[300,'YEAR 25'],[341,'341st']]){let a=0;for(let i=1;i<KG.length;i++)if(k<=KG[i][1]){a=mix(KG[i-1][0],KG[i][0],(k-KG[i-1][1])/(KG[i][1]-KG[i-1][1]));break}const q=P(t,a,.3);if(q<=0)continue;const x=x0+(k-.5)*w;X.fillStyle=INK;X.fillRect(x-2,yb+2,4,18);sticker(l,clamp(x,112,1790),yb+46,27,back(q),0,CARD,INK,O,600,.45)}
 const ck=out(P(t,Q6.full-.35,.6));if(ck>0){at((1-ck)*700,0,()=>{cn=cake(t,1560,742,.70,28,Math.min(28.99,n/12),{sp:4})});pop(t,Q6.candle,k=>at(1180,640,()=>{hand('1 candle =',0,-26,48,1,-.02);hand('1 full year',0,26,48,1,-.02)},0,k))}
 pop(t,Q6.red-.05,k=>at(330,790,()=>sticker('INTEREST',0,0,42,1,-.02,CARD,RED),0,k*(1+.08*pulse(t,Q6.int,.5))));
 pop(t,Q6.green-.05,k=>at(668,590,()=>sticker('OFF THE DEBT',0,0,42,1,.02,CARD,DGRN),0,k));if(t>Q6.green)arrow(540,606,456,640,P(t,Q6.green+.2,.35),INK,-8);
 pop(t,Q6.baby-.1,k=>at(870,400,()=>hand('A baby born at the start turns 28 before it is paid off.',0,0,46,1,-.012),0,k));
 });
 if(m>0){alpha(P(t,KG[0][0],.3),()=>{txt(m+(m==1?' PAYMENT':' PAYMENTS'),800,150,116);const s=span(m),k=1;hl(800,285,meas(s,104)+36,106,k,HLO);txt(s,800,287,104)})}
 LOG={sc:'G',m,sl,cn,ck:ck_(t)}}
const ck_=t=>P(t,Q6.full-.35,.6)>=1;
ev(TG,'whoosh');for(let t=KG[0][0];t<KG.at(-1)[0];t+=t<Q6.full?.14:.09)ev(t,'paper',t<Q6.full?.9:.7);ev(Q6.red-.05,'pop',.7);ev(Q6.green-.05,'pop',.7);ev(Q6.full-.3,'whoosh',.7);
for(let y=16;y<=28;y++)ev(mix(KG[4][0],KG.at(-1)[0],(y*12-180)/161),'tick',.7);ev(Q6.fo,'chime',.8);ev(Q6.baby,'marker',.8);
// ================= H  borrowed against interest, coin for coin =================
const HR=330,HH=290,HD=26,HY=812;
function sH(t){base(790,[1300,470,460,'rgba(198,58,43,.17)'],t);let b=0,i=0;const n=Math.floor(lin(t,[[Q6.int2-.1,0],[Q6.it+.1,NB+.01]]));
 cam(t,TH,W.s6[1]+.5,()=>{const k=back(P(t,Q6.th-.55,.5));if(k>0)at(430,HY,()=>{b=heapC(0,0,3000,HR,HH,HD)},0,k);glints(t,430,HY,3000,HR,HH);
 {const gk=P(t,Q6.bor+.1,.5);alpha(gk,()=>{if(n<=2200)ghost(1300,HY,HR,HH);hand('dotted line:',1715,512,42,1);hand('£3,000, for size',1715,560,42,1)})}if(n>0){i=heapX(1300,HY,n,HR,HH,HD);glints(t,1300,HY,n,HR,HH,5);if(n>2200)ghostOn(1300,HY,HR,HH);if(n<NB)for(let j=0;j<9;j++){const q=(t*1.9+j/9)%1;coin(1300+(rnd(j+Math.floor(t*1.9+j/9)*13)()-.5)*180,mix(120,HY-HH*Math.cbrt(n/3000),q*q),HD*1.15,Math.floor(t*15+j)%8)}}
 ptag(t,Q6.th-.3,430,907,470,112,[['BORROWED £3,000',62]],{r:-.012,s:5});
 if(n>0)ptag(t,Q6.int2-.1,1300,907,520,112,[['INTEREST '+comma(n),66,A,RED]],{r:.012,s:12,p:Q6.it+.1});
 pop(t,Q6.bor-.1,k=>at(850,500,()=>{hand('1 coin = £1,',0,-28,46,1,-.02);hand('same scale',0,28,46,1,-.02)},0,k));
 });
 if(t>Q6.makes-.1){title(t,Q6.makes,['PAID IN ALL:'],590,176,112);title(t,Q6.eight-.1,[['£'+(3000+NB).toLocaleString('en-GB'),HLO]],1090,176,128)}
 LOG={sc:'H',b:P(t,Q6.th-.55,.5)>0?b:null,i,n}}
ev(TH,'whoosh');for(let j=0;j<8;j++)ev(Q6.th-.45+j*.06,'clink',.6);ev(Q6.th-.25,'thud',.5);for(let t=Q6.int2;t<Q6.it+.1;t+=.075)ev(t,'clink',.5);ev(Q6.it+.15,'thud',.7);ev(Q6.makes,'pop',.6);ev(Q6.eight-.05,'chime',.7);
// ================= I  same first payment: left to shrink against held (key picture 5) =================
const Q7={now:c7('now'),one:c7('one'),card:c7('card'),same2:c7('same',2),six:c7('eighty-six'),left:c7('left'),shr:c7('shrinks'),right:c7('right'),stays:c7('stays'),started:c7('started'),one2:c7('one',2),year:c7('year'),much:c7('much'),three:c7('three'),gap:c7('gap'),see:c7('see'),month:c7('month'),fs:c7('fifty-seven'),clear:c7('clear'),left2:c7('left',2),owes:c7('owes'),tt:c7('twenty-three'),go:c7('go'),so:c7('so'),held:c7('held'),four:c7('four'),months:c7('months'),int:c7('interest'),nine:c7('nine',2),pounds:c7('pounds',3),less:c7('less'),thats:c7("that's"),same3:c7('same',3),same4:c7('same',4),pay2:c7('payment',2),only:c7('only'),diff:c7('difference'),never:c7('never'),shr2:c7('shrinks',2),this2:c7('this',2),comp:c7('comparison')};
const TI=W.s7[0],TJ=Q7.so-.4,TK=Q7.same3-.4;
const MI=[[Q7.started+.25,0],[Q7.year+.05,12],[Q7.three-.15,12],[Q7.gap+.1,36],[Q7.month-.55,36],[Q7.fs+.25,57]];
function sI(t){base(772,null,t);blob(480,560,380,'rgba(198,58,43,.17)',t);blob(1440,560,380,'rgba(80,200,140,.36)',t,3);ground(772);
 const m=Math.floor(lin(t,MI)+1e-6),a=Math.round(BAL[m]),h=Math.round(HBAL[m]),R=365,H=325,d=27,yb=808,run=t>MI[0][0];let cL=0,cR=0,tl=0,tr=0;const pL=PAY[Math.max(1,m)],pR=HELD[Math.max(1,m)-1][0];
 cam(t,TI,TJ+.6,()=>{const kL=out(P(t,TI+.15,.6));
 at(0,(1-kL)*500,()=>{ghost(470,yb,R,H);ghost(1450,yb,R,H);cL=heapC(470,yb,a,R,H,d);if(h>0)cR=heapC(1450,yb,h,R,H,d)});glints(t,470,yb,a,R,H,2);if(h>20)glints(t,1450,yb,h,R,H,3);
 const T0=pL>=60?'shovel':'scoop',k1=out(P(t,Q7.same2-.2,.6));
 if(k1>0){const jig=run&&t<MI[5][0]?Math.sin(t*9)*9:4*Math.sin(t*1.7);
  tl=toolS(T0,mix(-500,T0=='shovel'?165:175,k1),610+jig,T0=='shovel'?.40:.44,Math.round(pL),23,{R:70,H:82,r:.02*Math.sin(t*1.3)});
  tr=toolS('shovel',mix(-500,1168,k1),610+(m<57?jig:4*Math.sin(t*1.7)),.40,m<57?Math.round(pR):0,23,{R:70,H:82,r:-.02*Math.sin(t*1.3)})}
 ptag(t,Q7.left-.1,470,262,480,88,[['LEFT TO SHRINK',54]],{r:-.015,p:Q7.shr});ptag(t,Q7.right-.1,1450,262,480,88,[['HELD',54]],{r:.015,s:6,p:Q7.stays});
 const g1=P(t,Q7.six-.1,.3);if(g1>0){sticker('PAYS £'+pL.toFixed(2),470,372,54,back(g1),.01,CARD,RED);sticker((m==57?'LAST PAYMENT £':'PAYS £')+pR.toFixed(2),1450,372,54,back(g1),-.01,CARD,DGRN)}
 const cd=P(t,MI[0][0]-.25,.35);if(cd<1)at(960,410,()=>card(0,0,225,-.06+.02*Math.sin(t*1.5)),0,out(P(t,Q7.card-.15,.4))*(1-cd));
 pop(t,MI[0][0]-.05,k=>at(960,400,()=>dayCard(0,0,'MONTH',''+Math.max(1,m),1),0,k));
 pop(t,Q7.much-.4,k=>{[['dotted line:',612],['the £3,000',660],['at the start',708]].forEach(([s,y])=>hand(s,948,y,40,k))});
 ptag(t,TI+.5,470,898,560,122,[[comma(a)+' OWED',70,A,m==57?RED:INK]],{r:-.008,s:9,p:Q7.owes});
 if(m<57)ptag(t,TI+.5,1450,898,560,122,[[comma(h)+' OWED',70]],{r:.008,s:12});else ptag(t,Q7.fs+.25,1450,898,560,122,[['CLEARED',82,A,DGRN]],{r:.008,s:12,p:Q7.clear});
 if(m==57)tick(1690,560,1.35,P(t,Q7.clear-.1,.35));
 pop(t,Q7.tt-.2,k=>at(700,556,()=>{pc(0,0,250,132,INK,44,8,4);txt('MORE THAN 23',0,-28,40,A,'#fff');txt('YEARS TO GO',0,28,40,A,'#fff')},.03,k));
 });
 if(t<Q7.same2-.1)alpha(1-P(t,Q7.same2-.35,.2),()=>title(t,Q7.now,['NOW CHANGE ONE THING'],1040,112,88));title(t,Q7.same2-.1,['SAME FIRST PAYMENT: £86.49'],1040,112,88);
 LOG={sc:'I',m,a:cL,h:cR,la:a,lh:h,tl:k_(t)?tl:null,pL,pR}}
const k_=t=>P(t,Q7.same2-.2,.6)>0;
ev(TI,'whoosh');for(let i=0;i<8;i++)ev(TI+.25+i*.05,'clink',.5);ev(Q7.card-.1,'pop',.6);ev(Q7.same2-.15,'whoosh',.7);ev(Q7.six-.05,'pop',.7);ev(Q7.left-.05,'pop',.5);ev(Q7.right-.05,'pop',.5);ev(MI[0][0],'pop',.6);
for(let j=0;j<6;j+=2)for(let t=MI[j][0];t<MI[j+1][0]-.04;t+=.11)ev(t,'clink',.4);for(let j=1;j<6;j+=2)ev(MI[j][0],'tick',.8);ev(Q7.clear-.05,'chime',.9);ev(Q7.owes,'thud',.6);ev(Q7.tt-.15,'pop',.7);
// ================= J  the two interest bills, coin for coin =================
function sJ(t){base(790,[1420,500,440,'rgba(80,200,140,.36)'],t);blob(500,480,430,'rgba(198,58,43,.17)',t,2);ground(790);const g=Math.cbrt(NB/3000),n=Math.floor(lin(t,[[Q7.int-.1,0],[Q7.pounds+.1,NHI+.01]]));let a=0,b=0;
 cam(t,TJ,TK+.6,()=>{const lk=out(P(t,TJ+.1,.6));at(0,(1-lk)*600,()=>{a=heapX(520,HY,NB,HR,HH,HD)});glints(t,520,HY,NB,HR,HH,5);
 if(n>0){b=heapX(1420,HY,n,HR,HH,HD);glints(t,1420,HY,n,HR,HH,6);if(n<NHI)for(let j=0;j<7;j++){const q=(t*1.9+j/7)%1;coin(1420+(rnd(j+Math.floor(t*1.9+j/7)*13)()-.5)*120,mix(405,HY-HH*Math.cbrt(n/3000),q*q),HD*1.15,Math.floor(t*15+j)%8)}}
 const gk=P(t,Q7.four-.1,.5);if(gk>0)alpha(gk,()=>{ghost(1420,HY,HR*g,HH*g);hand('dotted line:',975,506,42,1);hand('£5,433, for size',975,554,42,1)});
 ptag(t,TJ+.4,520,258,560,96,[['28 YEARS 5 MONTHS',58]],{r:-.012,s:6});ptag(t,Q7.four-.1,1420,258,560,96,[['4 YEARS 9 MONTHS',58]],{r:.012,s:8,p:Q7.months});
 ptag(t,TJ+.5,520,908,600,108,[['INTEREST '+comma(NB),66,A,RED]],{r:-.01,s:12});if(n>0)ptag(t,Q7.int-.1,1420,908,600,108,[['INTEREST '+comma(n),66,A,RED]],{r:.01,s:15,p:Q7.pounds+.1});
 hand('left to shrink',520,342,48,P(t,TJ+.6,.3));hand('held at £86.49',1420,342,48,P(t,Q7.held-.05,.3));
 pop(t,Q7.thats,k=>at(1420,512,()=>{pc(0,0,430,150,'#1F7A4F',31,9,5);txt('£'+(NB-NHI).toLocaleString('en-GB')+' LESS',0,4,84,A,'#fff')},-.02,k*(1+.05*pulse(t,Q7.less,.6))));
 });
 title(t,TJ+.3,['THE INTEREST BILL'],1000,120,96);LOG={sc:'J',a,b,n}}
ev(TJ,'whoosh');ev(TJ+.4,'thud',.5);ev(Q7.four-.05,'pop',.7);for(let t=Q7.int;t<Q7.pounds+.1;t+=.09)ev(t,'clink',.5);ev(Q7.pounds+.15,'thud',.5);ev(Q7.thats,'pop',.8);ev(Q7.less,'chime',.7);
// ================= K  the two rows of payments, same scale =================
function sK(t){base(884,null,t);blob(330,330,300,'rgba(80,200,140,.36)',t);blob(420,760,330,'rgba(198,58,43,.17)',t,2);ground(884);const x0=112,w=5,sc=3.7;let a=0,b=0;const nT=lin(t,[[TK+.35,0],[Q7.same4+.2,57.01]]),nB=lin(t,[[TK+.7,0],[Q7.only+.5,341.01]]);
 cam(t,TK,W.s7[1]+.5,()=>{X.fillStyle='#8d6f45';X.fillRect(x0-16,506,1740,5);
 a=slips(HELD,x0,502,w,sc,nT);falling(HELD,x0,502,w,sc,nT,20);b=slips(MIN,x0,880,w,sc,nB);falling(MIN,x0,880,w,sc,nB,60);
 pop(t,Q7.pay2-.1,k=>at(625,452,()=>tag(0,0,350,76,[['HELD: 57 PAYMENTS',42,A,DGRN]],{r:-.01}),0,k));
 pop(t,Q7.only+.1,k=>at(1000,680,()=>tag(0,0,520,76,[['LEFT TO SHRINK: 341 PAYMENTS',42,A,RED]],{r:.01,s:8}),0,k));
 // the level the payment started at
 const l=P(t,Q7.diff,.8);if(l>0)for(const [y,e] of [[502,57],[880,341]]){X.save();X.setLineDash([14,11]);X.lineWidth=5;X.strokeStyle=INK;X.beginPath();X.moveTo(x0-6,y-86.49*sc-14);X.lineTo(x0-6+(e*w+30)*l,y-86.49*sc-14);X.stroke();X.restore()}
 if(t>Q7.diff+.4)pop(t,Q7.diff+.5,k=>at(1400,592,()=>hand('dashed line: the first payment, £86.49',0,0,44,k,0)));
 if(t>Q7.never)arrow(860,330,430,330,P(t,Q7.never,.4),ORG,14);
 pop(t,Q7.this2-.1,k=>at(1380,768,()=>{pc(0,0,790,78,INK,52,7,4);txt('A COMPARISON, NOT A SUGGESTION',0,3,54,A,'#fff')},-.008,k));
 });
 title(t,TK+.25,['SAME CARD.','SAME FIRST PAYMENT.'],1290,108,82);title(t,Q7.never-.25,[['THIS ONE NEVER SHRINKS',HLG]],1290,332,96);LOG={sc:'K',a,b,nT:Math.min(57,Math.floor(nT)),nB:Math.min(341,Math.floor(nB))}}
ev(TK,'whoosh');for(let t=TK+.35;t<Q7.only+.5;t+=.1)ev(t,'paper',.7);ev(Q7.pay2-.05,'pop',.6);ev(Q7.only+.15,'pop',.6);ev(Q7.diff,'marker',.8);ev(Q7.never-.2,'thud',.6);ev(Q7.this2-.05,'pop',.7);
// ================= L  the slow end: two cakes =================
const Q8={now:c8('now'),hon:c8('honest'),lim:c8('limits'),te:c8('twenty-eight'),slow:c8('slow'),nothing:c8('nothing'),time:c8('time'),many:c8('many'),more:c8('more'),at:c8('at'),plus:c8('plus'),two:c8('two'),half:c8('half'),thirteen:c8('thirteen'),months:c8('months'),two2:c8('two',2),ten:c8('ten'),int2:c8('interest',2),and:c8('and',4),uk:c8('uk'),step:c8('step'),test:c8('test'),et:c8('eighteen'),did:c8('did'),more2:c8('more',2),off:c8('off'),min:c8('minimum'),yes:c8('yes'),nine:c8('nine'),five:c8('thirty-five'),four:c8('four',2),ns:c8('ninety-six'),held:c8('held'),yes2:c8('yes',2),nine2:c8('nine',2),to:c8('twenty-one'),six:c8('six'),ts:c8('thirty-six'),so:c8('on',3),writes:c8('writes'),writes2:c8('writes',2),again:c8('again'),after:c8('after'),three:c8('three'),offer:c8('offer'),clear:c8('clear'),sooner:c8('sooner'),other:c8('other'),if:c8('if'),hard:c8('hard'),free:c8('free'),adv:c8('advice'),avail:c8('available'),mh:c8('moneyhelper')};
const TL_=W.s8[0],TM=c8('in',2)-.6,TN=Q8.so-.45,TO=Q8.if-.5;
function sL(t){base(850,[480,560,400,WARM],t);blob(1440,560,400,'rgba(80,200,140,.36)',t,3);ground(850);let a=0,b=0;const nA=lin(t,[[Q8.te-.2,0],[Q8.slow+.3,28.99]]),nB=lin(t,[[Q8.two2-2.9,0],[Q8.months+.1,13.99]]);
 cam(t,TL_,TM+.6,()=>{const k=out(P(t,TL_+.3,.6));at(-(1-k)*900,0,()=>{a=cake(t,480,812,.68,28,nA,{sp:3})});
 ptag(t,Q8.te-.05,480,898,600,118,[['28 YEARS 5 MONTHS',72]],{r:-.01,s:6});
 ptag(t,Q8.slow-.1,480,262,480,88,[['THE SLOW END',54]],{r:-.015,s:9});pop(t,Q8.nothing-.1,k=>at(480,346,()=>hand('and nothing changes in all that time',0,0,44,1,-.01),0,k));
 const k2=out(P(t,Q8.many-.15,.6));if(k2>0)at((1-k2)*900,0,()=>{b=cake(t,1440,812,.68,28,nB,{sp:3})});
 ptag(t,Q8.more-.3,1440,262,560,88,[['MANY CARDS ASK FOR MORE',50]],{r:.015,s:12});pop(t,Q8.at-.05,k=>at(1440,346,()=>hand('interest + 2.5%: first payment £'+P25[0][0].toFixed(2),0,0,44,1,.008),0,k));
 ptag(t,Q8.thirteen-.1,1440,898,600,118,[['13 YEARS 4 MONTHS',72]],{r:.01,s:8});
 pop(t,Q8.slow+.5,k=>at(960,560,()=>{hand('1 candle =',0,-26,46,1,-.02);hand('1 full year',0,26,46,1,-.02)},0,k));
 pop(t,Q8.two2-.1,k=>at(960,712,()=>{tag(0,0,300,156,[['£'+N25.toLocaleString('en-GB'),70,A,RED],['interest, not £'+NB.toLocaleString('en-GB'),27,I,'#2c2e34']],{r:-.02,s:14})},0,k));
 });
 title(t,Q8.hon-.15,['THE HONEST LIMITS'],1040,118,104);LOG={sc:'L',a,b,nA:Math.floor(nA),nB:Math.floor(nB)}}
ev(TL_,'whoosh');ev(Q8.hon-.1,'pop',.7);for(let i=0;i<14;i++)ev(mix(Q8.te-.2,Q8.slow+.3,i/14),'tick',.6);ev(Q8.slow-.1,'pop',.5);ev(Q8.nothing-.05,'marker',.6);ev(Q8.many-.1,'whoosh',.7);ev(Q8.at,'marker',.6);for(let i=0;i<13;i++)ev(mix(Q8.two2-2.9,Q8.months+.1,(i+1)/13.99),'tick',.8);ev(Q8.months+.1,'chime',.6);ev(Q8.two2-.05,'pop',.7);
// ================= M  the 18-month test, every pound a coin =================
const T18={mi:Math.round(cum(MIN,1)[18]),mo:Math.round(cum(MIN,2)[18]),hi:Math.round(HINT[18]),ho:Math.round(cum(HELD,2)[18])};
function grid(x,y,N,n,rows,col,p=14.4){const cols=Math.ceil(N/rows),w=cols*p+22,h=rows*p+22;pc(x+w/2,y+h/2,w,h,col,N,9,3);let c=0;for(let i=0;i<Math.min(N,n);i++){X.drawImage(FACE.red,x+11+Math.floor(i/rows)*p,y+11+(i%rows)*p,p*.98,p*.98);c++}return [c,w]}
function sM(t){base(945,null,t);blob(700,590,430,'rgba(198,58,43,.15)',t);blob(1480,590,360,'rgba(80,200,140,.32)',t,2);ground(945);let r={};const md=Math.max(1,Math.floor(lin(t,[[Q8.test,1],[Q8.et+.3,18.01]])));
 cam(t,TM,TN+.6,()=>{const q=P(t,Q8.test-.1,.4),lk=out(P(t,TM+.35,.6)),lo=io(P(t,Q8.test-.35,.5));if(lk>0&&lo<1)at(960,870+(1-lk)*600+lo*900+4*Math.sin(t*1.7),()=>sprite('letter',0,0,600),-.02+.05*wob(t,Q8.step,7,5));
 // calendar runs through the 18 months, then steps back
 const mv=io(P(t,Q8.min-.75,.7));if(q>0)at(mix(960,1785,mv),mix(500,152,mv),()=>dayCard(0,0,'MONTH',''+md,1),0,back(q)*mix(1.5,.72,mv));
 const fd=1-P(t,Q8.min-.75,.3);pop(t,Q8.more2-.1,k=>alpha(fd,()=>at(960,786,()=>{pc(0,0,1360,120,CARD,61,8,4);txt('MORE ON INTEREST AND CHARGES THAN OFF THE DEBT?',0,4,62,A)},0,k)));
 const row=(y,lab,q0,NI,NO,s1,e1,s2,e2,ys,id)=>{const k=back(P(t,q0,.4));if(k<=0)return;at(170,y+92,()=>{pc(0,0,250,84,INK,id+40,7,4);txt(lab,0,3,lab.length>5?44:58,A,'#fff')},-.02,k);
  const kk=out(P(t,q0+.1,.5));at((1-kk)*1700,0,()=>{const nI=Math.floor(lin(t,[[s1,0],[e1,NI+.01]])),nO=Math.floor(lin(t,[[s2,0],[e2,NO+.01]]));const [ci,wi]=grid(310,y,NI,nI,16,'#7d2319'),x2=310+wi+34,[co,wo]=grid(x2,y,NO,nO,16,'#17583a');r[id]=[ci,nI,co,nO];
   pop(t,s1-.05,z=>at(310+wi/2,y-12,()=>tag(0,0,370,74,[['INTEREST '+comma(nI),50,A,RED]],{r:-.01,s:id}),0,z));pop(t,s2-.05,z=>at(x2+wo/2,y-12,()=>tag(0,0,400,74,[['OFF THE DEBT '+comma(nO),46,A,DGRN]],{r:.01,s:id+3}),0,z))});
  sticker('YES',170,y+192,72,back(P(t,ys,.35)),-.05,RED,'#fff')};
 row(318,'MINIMUM',Q8.min-.3,T18.mi,T18.mo,Q8.nine-.05,Q8.five+.3,Q8.four-.05,Q8.ns+.3,Q8.yes,11);
 row(650,'HELD',Q8.held-.1,T18.hi,T18.ho,Q8.nine2-.05,Q8.to+.3,Q8.six-.05,Q8.ts+.3,Q8.yes2,12);
 pop(t,Q8.step+.5,k=>alpha(1-P(t,Q8.min-.75,.3),()=>at(960,246,()=>hand('there’s a test, and it looks back over 18 months',0,0,54,1,-.01),0,k)));
 pop(t,Q8.min,k=>at(960,230,()=>hand('18 months: more on interest than off the debt? 1 coin = £1',0,0,46,1,0),0,k));
 });
 title(t,Q8.uk-.2,['UK RULE: THE LENDER HAS TO STEP IN'],1010,130,84);LOG={sc:'M',r,md}}
ev(TM,'whoosh');ev(Q8.uk-.15,'pop',.7);for(let i=0;i<18;i++)ev(mix(Q8.test,Q8.et+.3,i/17),'tick',.6);ev(Q8.more2-.05,'pop',.7);
for(const [a,b] of[[Q8.nine,Q8.five+.3],[Q8.four,Q8.ns+.3],[Q8.nine2,Q8.to+.3],[Q8.six,Q8.ts+.3]])for(let t=a;t<b;t+=.08)ev(t,'clink',.45);ev(Q8.min-.3,'whoosh',.5);ev(Q8.held-.1,'whoosh',.5);ev(Q8.yes,'thud',.8);ev(Q8.yes2,'thud',.8);
// ================= N  the letters =================
function sN(t){base(840,[960,500,450,WARM],t);cam(t,TN,TO+.6,()=>{
 [[380,'18','THE LENDER WRITES',Q8.so+.25,-.03],[960,'27','AND WRITES AGAIN',Q8.writes2-.25,.02],[1540,'36','HAS TO OFFER A WAY OUT',Q8.three-.35,-.015]].forEach(([x,m,l,a,r],i)=>{const k=out(P(t,a,.55));if(k<=0)return;const f=(1-k)*(i?2250-x:-x-330),bob=4*Math.sin(t*1.6+i*1.3);// in from the side, clear of the title
  at(x+f,832+bob,()=>sprite('letter',0,0,430),r+.05*wob(t,a+.5,6,5));
  pop(t,a+.4,z=>at(x-190,420,()=>dayCard(0,0,'MONTH',m,.72),0,z));
  ptag(t,a+.5,x,906,540,96,[[l,i==2?52:56]],{r:r*.4,s:20+i,p:i==2?Q8.offer:0});
  if(i<2)arrow(x+245,600,x+320,600,P(t,[Q8.writes2-.2,Q8.three-.3][i],.3),ORG,0)});
 pop(t,Q8.clear-.1,k=>at(1610,560,()=>{pc(0,0,330,96,'#1F7A4F',71,7,4);txt('CLEAR IT SOONER',0,3,46,A,'#fff')},-.03,k));pop(t,Q8.other-.1,k=>at(1610,668,()=>{pc(0,0,330,84,CARD,72,7,4);txt('OR OTHER HELP',0,3,44,A,DGRN)},.02,k));
 });
 title(t,Q8.so,['ON THE MINIMUM, IF NOTHING CHANGES'],1040,150,88);LOG={sc:'N'}}
ev(TN,'whoosh');for(const q of[Q8.so+.25,Q8.writes2-.25,Q8.three-.35]){ev(q,'whoosh',.6);ev(q+.45,'thud',.6);ev(q+.5,'paper',1.5)}ev(Q8.clear-.05,'pop',.7);ev(Q8.other-.05,'pop',.6);
// ================= O  the help line =================
function sO(t){base(905,[540,560,450,'rgba(160,228,190,.55)'],t);const k=P(t,TO+.1,.35),rg=Math.sin(t*46)*.022*(Math.sin(t*3.1)>-.3?1:0);cam(t,TO,W.s8[1]+.5,()=>{if(k>0)sprite('phone',540,908,520*back(k),{r:rg});
 hand('if repayments are hard to meet',1400,270,64,P(t,Q8.hard-.5,.3));hand('for example through MoneyHelper',1400,700,64,P(t,Q8.avail+.6,.3))});title(t,Q8.free-.15,['FREE DEBT',['ADVICE',HLG]],1400,420,150);LOG={sc:'O'}}
ev(TO,'whoosh',.7);ev(TO+.3,'thud',.6);ev(Q8.free-.1,'pop',.8);ev(Q8.avail+.6,'marker',.7);
// ================= P  the comment question =================
const Q9={com:c9('comments'),sh:c9('should'),st:c9('statement'),show:c9('show'),long:c9('long'),min:c9('minimum'),alone:c9('alone'),take:c9('take'),so:c9('so'),short:c9('short'),pay:c9('payment'),shovel:c9('shovel'),shr:c9('shrinks'),scoop:c9('scoop'),spoon:c9('spoon'),tea:c9('teaspoon'),and:c9('and'),three:c9('three'),te:c9('twenty-eight'),years:c9('years'),next:c9('next'),big:c9('big'),em:c9('emergency'),be:c9('be'),sub:c9('subscribe'),that:c9('that'),out:c9('out'),thanks:c9('thanks')};
const TP=W.s9[0],TQ=Q9.so-.4,TR=Q9.next-.4,TE=W.end[0];
function sP(t){base(905,[560,560,450,SKY],t);cam(t,TP,TQ+.6,()=>{const k=out(P(t,TP+.15,.6)),r=-.025+.006*Math.sin(t*1.4);at(590,545+(1-k)*1000,()=>{pc(0,0,680,790,CARD,81,13,6);X.fillStyle='#B5402F';X.fillRect(-300,-360,600,14);txt('CARD STATEMENT',-300,-304,52,O,INK,'left',600);
  [['Balance','£3,000.00',-216],['Minimum payment','£'+MIN[0][0].toFixed(2),-140]].forEach(([a,b,y])=>{txt(a,-300,y,38,I,'#2c2e34','left',600);txt(b,300,y,38,I,'#2c2e34','right',600);X.fillStyle='#d8cfbb';X.fillRect(-300,y+30,600,3)});
  // the line the question is about
  const z=back(P(t,Q9.show-.1,.4));if(z>0)at(0,70,()=>{X.save();X.setLineDash([15,12]);X.lineWidth=6;X.strokeStyle=ORG;X.strokeRect(-315,-125,630,250);X.restore();txt('Paying only the minimum',0,-70,40,I,'#2c2e34','center',600);hl(0,20,meas('28 YEARS 5 MONTHS',72)+28,82,out(P(t,Q9.long-.1,.6)),HLO);txt('28 YEARS 5 MONTHS',0,24,72,A)},0,z*(1+.05*pulse(t,Q9.take,.6)));
  X.fillStyle='#d8cfbb';for(let i=0;i<4;i++)X.fillRect(-300,240+i*36,[600,540,590,360][i],12)},r);
 const b=(x,y,s,c,a,fg,z=70)=>pop(t,a,k=>at(x,y+7*Math.sin(t*2.2+x),()=>{X.save();sh(14,8);X.fillStyle=c;X.beginPath();X.roundRect(-115,-70,230,140,38);X.fill();X.shadowColor='transparent';X.beginPath();X.moveTo(-50,60);X.lineTo(-70,112);X.lineTo(14,60);X.fill();X.restore();txt(s,0,4,z,A,fg)},.02*Math.sin(t*1.7+x),k));
 b(1140,770,'YES?',GRN,Q9.take+.15,INK);b(1420,740,'NO?',RED,Q9.take+.5,'#fff');b(1700,770,'WHY?',ORG,Q9.take+.85,INK)});
 title(t,Q9.com-.6,['FOR THE COMMENTS'],1420,200,84);title(t,Q9.sh,['SHOULD EVERY',['STATEMENT',HLO],'SHOW THIS?'],1420,345,118);LOG={sc:'P'}}
ev(TP,'whoosh',.8);ev(Q9.sh,'pop',.7);ev(Q9.show-.05,'pop',.8);ev(Q9.long,'marker',.8);for(let i=0;i<3;i++)ev(Q9.take+.2+i*.35,'pop',.6);
// ================= Q  the recap: the whole 28 years in one go =================
const MQ=[[Q9.shovel-.2,1],[Q9.shovel+.5,1],[Q9.scoop-.1,60],[Q9.spoon-.15,120],[Q9.tea-.2,285],[Q9.tea+.5,300],[Q9.and,300],[Q9.years+.1,341.01]];
const mQ=t=>Math.floor(lin(t,MQ)+1e-6);const SQ=[[0,'shovel',.84],[Q9.scoop-.12,'scoop',.76],[Q9.spoon-.12,'spoon',.80],[Q9.tea-.12,'tea',.70]];
function sQ(t){base(812,[1370,480,450,SKY],t);const m=mQ(t),n=Math.round(BAL[m]);let c=0,ld=0;
 cam(t,TQ,TR+.6,()=>{const hx=1370,hy=850;ghost(hx,hy,490,440);c=n?heapC(hx,hy,n,490,440,38):0;glints(t,hx,hy,n,490,440);
 let i=SQ.length-1;while(t<SQ[i][0])i--;const [a,k,s]=SQ[i],nx=SQ[i+1],go=nx?io(P(t,nx[0]-.22,.22)):0,inn=i?back(P(t,a,.4)):out(P(t,TQ+.2,.7)),dig=m<341&&m>1?Math.sin(t*7):0;
 const X0={shovel:360,scoop:430,spoon:400,tea:400}[k];ld=toolS(k,X0+dig*26+(i?0:(1-inn)*-1000),610+dig*12+5*Math.sin(t*1.7),s,Math.round(PAY[m]),38,{r:.02*Math.sin(t*1.2)+dig*.02,k:(i?Math.max(.01,inn):1)*(1-go*.98)});
 ptag(t,Q9.shovel-.1,420,890,520,124,[m==341?['LAST PAYMENT £'+PAY[m].toFixed(2),62]:['PAYS £'+PAY[m].toFixed(2),80]],{r:-.012,s:12});
 if(m<341)tag(hx,928,440,104,[[comma(n)+' OWED',64]],{r:.012,s:5});else ptag(t,Q9.years+.1,hx,740,620,170,[['CLEARED',120,A,DGRN]],{r:-.02,s:22});
 });
 title(t,Q9.short-.3,['IN SHORT'],560,168,84);if(t>Q9.shovel-.2){const s=span(m);hl(560,298,meas(s,112)+38,114,1,HLO);txt(s,560,300,112)}
 LOG={sc:'Q',m,c,n,ld,pay:PAY[m]}}
ev(TQ,'whoosh');ev(Q9.short-.2,'pop',.6);for(let i=0;i<5;i++)ev(TQ+.6+i*.08,'clink',.6);for(let t=Q9.shovel+.5;t<Q9.tea+.4;t+=.1)ev(t,'clink',.4);for(const j of[1,2,3]){ev(SQ[j][0]-.2,'whoosh',.45);ev(SQ[j][0]+.08,'pop')}for(let t=Q9.and;t<Q9.years;t+=.13)ev(t,'tick',.6);ev(Q9.years+.1,'chime',.9);
// ================= R  next time =================
function sR(t){base(905,[520,540,450,WARM],t);cam(t,TR,TE+.5,()=>{const k=back(P(t,TR+.2,.45)),n=kf(t,[[TR+.6,30],[Q9.big+.2,230],[Q9.em+.3,440],[Q9.be+.2,640],[Q9.sub+.3,330],[Q9.that+.4,560],[TE,420]]);
 at(500,905,()=>jar(0,0,.98,n),0,Math.max(.01,k));stream(t,TR+.7,1e9,500,150,Math.max(320,905+.98*jy(n)-10),12,46,7,0,30);
 [[230,Q9.big],[440,Q9.em],[640,Q9.be]].forEach(([q,a],i)=>{const y=905+.98*jy(q);pop(t,a-.1,z=>{X.save();X.lineWidth=5;X.setLineDash([13,10]);X.strokeStyle=INK;X.beginPath();X.moveTo(706,y);X.lineTo(752,y);X.stroke();X.restore();sticker('THIS MUCH?',850,y,40,z*(1+.12*pulse(t,Q9.sub+i*.5,.5)),0,CARD,INK)})});});
 hand('next time',1400,180,84,P(t,TR+.3,.3));title(t,Q9.big-.2,['HOW BIG SHOULD','AN EMERGENCY',['FUND BE?',HLO]],1400,310,124);sticker('SUBSCRIBE TO SEE IT DRAWN OUT',1400,790,60,back(P(t,Q9.sub-.1,.35)),-.015,ORG);LOG={sc:'R'}}
ev(TR,'whoosh',.8);ev(TR+.4,'thud',.5);for(let t=TR+.9;t<TE-.3;t+=.17)ev(t,'clink',.35);ev(Q9.big-.1,'pop',.7);ev(Q9.em,'pop',.5);ev(Q9.be,'pop',.5);ev(Q9.sub,'chime',.7);
// ================= end card, 12 s, left half kept empty =================
function sEnd(t){X.drawImage(paper,0,0);const u=(t-TE)%3;at(1420,360,()=>{pc(0,0,620,190,INK,3,12);X.drawImage(logo,-265,-54,530,107.7)},-.026,1+.018*Math.sin((t-TE)*2.1));at(1712,268,()=>{X.fillStyle='#E9DFA8bb';X.fillRect(-72,-20,144,40)},.35);
 arrow(1420,638+8*Math.sin(t*3),1420,492+8*Math.sin(t*3),out(P(t,TE+.7,.5)),ORG,0);txt('Click the logo to subscribe',1420,700,62,O,INK,'center',600);
 txt('The narration is an AI-generated voice.',1420,806,32,I,'#3a3c42','center',600);txt('General information only, not financial advice.',1420,856,32,I,'#3a3c42','center',600);LOG={sc:'END'}}
ev(TE,'whoosh',.6);
// ================= running order for the rest =================
const N25L=['Example: £3,000 at 25.09% a year, no new spending, at least £5.','Minimum = interest + 1% of what’s left, or interest + 2.5%.'],CMP=['Example: £3,000 at 25.09% a year, no new spending.','Left to shrink = interest + 1% of what’s left, at least £5.'];
const RUN2=[[TG,sG,LN.a],[TH,sH,LN.a],[TI,sI,CMP],[TJ,sJ,CMP],[TK,sK,CMP],[TL_,sL,N25L],[TM,sM,['Example: £3,000 at 25.09% a year, no new spending.','Minimum = interest + 1% of what’s left, at least £5. Test: UK persistent debt rules.']],[TN,sN,['Example: the £3,000 card, paying only the minimum.','Source: FCA Handbook, CONC 6.7.']],[TO,sO,['General information for the UK.']],[TP,sP,LN.a],[TQ,sQ,LN.a],[TR,sR,['Illustration only. Not a suggested amount.']],[TE,sEnd,null]];
function draw2(t){if(t<TG-1e-6)return draw(t);let i=RUN2.length-1;while(t<RUN2[i][0]-1e-6)i--;const [a,f,L]=RUN2[i],k=io(P(t,a,.5)),prev=i?RUN2[i-1]:[0,sF,LN.a];
 if(k<1){prev[1](t);if(!L){brand();note2(prev[2]);disc()}const ol=LOG;X.save();X.translate(1920*(1-k),0);X.save();X.shadowColor='#0007';X.shadowBlur=40;X.fillStyle='#000';X.fillRect(0,0,1920,1080);X.restore();X.beginPath();X.rect(0,0,1920,1080);X.clip();f(t);X.restore();LOG.prev=ol}else f(t);
 if(L){brand();if(i==0)note();else note2(k<.5&&i?prev[2]:L)}}
function disc(){}
function frame2(t,q=.93){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;draw2(t);return cv.toDataURL('image/jpeg',q).split(',')[1]}
async function boot3(){await boot();return {DUR:TOT,EV,T:{TG,TH,TI,TJ,TK,TL_,TM,TN,TO,TP,TQ,TR,TE}}}
function check2(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;draw2(t);return {t,...LOG}}
