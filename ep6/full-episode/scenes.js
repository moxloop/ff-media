const EV=[];const ev=(t,k,g=1)=>EV.push([+t.toFixed(3),k,g]);
const c1=(w,n)=>cue(1,w,n),c2=(w,n)=>cue(2,w,n),c3=(w,n)=>cue(3,w,n),c4=(w,n)=>cue(4,w,n),c5=(w,n)=>cue(5,w,n);
const gbp=n=>'£'+Math.round(n).toLocaleString('en-GB');
// ================= 1 HOOK: the bucket and what is underneath =================
const H={two:c1('two'),after:c1('after'),thirty:c1('thirty'),look:c1('look'),same:c1('same'),three:c1('three'),credit:c1('credit'),over:c1('over'),six:c1('six'),sev:c1('seventy-eight'),in2:c1('thirty',2),out2:c1('six',2),nob:c1('nobody'),right:c1('right'),wrong:c1('wrong')};
const jCard=t=>lin(t,[[H.look+.5,0],[H.over,60],[H.six-.2,250],[H.sev+.55,678]]);
function hookWorld(t,wide){
 blob(700,430,430,SKY,t);blob(960,1560,560,WARM,t,3);
 ground(1835);plank(884,46);
 // hole in the plank
 at(700,886,()=>{X.beginPath();X.ellipse(0,4,46,10,0,0,7);X.fillStyle='#24170a';X.fill()});
 if(t<H.nob+.2)stream(t,-3,H.nob,700,250,455,17,46,1);
 tap(700,262,390);
 const f=lin(t,[[0,.3],[H.after+.3,.96]]);bucket(700,884,494,f,{r:wob(t,H.look,8,6)*.012});
 jar(700,1830,1,jCard(t));stream(t,H.look-.9,H.sev+.45,700,934,1826+jy(jCard(t)),30,40,2,0,22);
jar(1230,1830,1,t<H.look+.4?0:30);
 }
function hook(t){X.drawImage(paper,0,0);
 const k=io(P(t,H.look+.05,1.15)),z=io(P(t,H.nob-.1,1.2));
 const cy=mix(0,935,k),s=mix(1,.47,z),push=1+.03*P(t,0,H.look)*(1-k);
 X.save();X.translate(mix(0,110,z),mix(0,95,z));X.scale(s*push,s*push);X.translate(0,-cy*(1-z));hookWorld(t);
 // labels that live in the world, upper half
 if(k<1){
  if(t<H.after-.15)title(t,-.4,['SAVING',['£200 A MONTH',HLG]],1400,330,142);
  const m=clamp(Math.floor(lin(t,[[H.two,1],[H.after+.25,12.99]])),1,12);
  if(t<H.after+.3)dayCard(1400,735,'MONTH',''+m,1.05);
  if(t>=H.after-.15){title(t,H.after-.1,['AFTER ONE YEAR'],1400,250,96);
   const b=back(P(t,H.thirty-.12,.35));if(b>0){hl(1400,470,430,190,out(P(t,H.thirty+.1,.35)),HLG);at(1400,478,()=>txt('+£30',0,0,230,A),0,b)}
   hand('interest earned on the savings',1400,650,60,P(t,H.thirty+.6,.3));
   if(t>H.after+.3)alpha(P(t,H.after+.3,.25),()=>txt('£200 a month at the average easy-access rate, 2.68%',1400,735,27,I,'#4a4c52','center',600))}}
 // lower half
 const a=k*(1-0);if(k>.2){alpha(a,()=>{
  const y0=935;
  at(258,y0+365,()=>{card(0,0,360,-.05)},0,back(P(t,H.same,.4)));
  sticker('£3,000 OWED',258,y0+528,58,back(P(t,H.three-.05,.3)),-.02,INK,'#fff');
  if(t>H.over-.1){const n=jCard(t),u=pulse(t,H.out2,.9);at(258,y0+690,()=>txt(gbp(n),0,0,176+18*u,A,RED));hand('card interest, one year',250,y0+806,46,P(t,H.over,.3))}
  const g=pulse(t,H.in2,.9);at(1690,y0+690,()=>txt('£30',0,0,176+22*g,A,DGRN));hand('savings interest, one year',1690,y0+806,46,1);
  hand('1 coin = £1',1230,y0+470,64,P(t,H.look+1.1,.4)*(1-z),-.04,'#2f4a55')})}
 X.restore();
 if(z>0)alpha(z,()=>{title(t,H.right-.35,['RIGHT PLACES.'],1420,400,118);title(t,H.wrong-.2,[['WRONG ORDER.',HLO]],1420,560,150);hand('Same money. Same year.',1420,710,64,P(t,H.wrong+.5,.3))});
 example('Example: £3,000 at 25.09%, the average quoted card rate')}
for(let t=.1;t<H.look;t+=.34)ev(t,'clink',.35);ev(H.after-.1,'pop');ev(H.thirty,'chime',.8);ev(H.look+.05,'whoosh');ev(H.same,'pop');ev(H.three,'pop');for(let t=H.look+.9;t<H.sev+.6;t+=.13)ev(t,'clink',.4);ev(H.sev+.5,'thud',.8);ev(H.in2,'pop');ev(H.out2,'thud',.6);ev(H.nob-.1,'whoosh');ev(H.right-.3,'pop',.7);ev(H.wrong-.2,'thud',.9);
// ================= STING =================
function sting(t){const q=t-W.sting[0],e=k=>io(clamp(k));X.fillStyle=INK;X.fillRect(0,0,1920,1080);X.save();X.beginPath();X.rect(0,0,1920,1080);X.globalAlpha=.5;X.restore();const s=1+.05*q/2.6;at(960,540,()=>{X.save();X.beginPath();X.rect(-160,-290,320*e(q/.6),330);X.clip();X.drawImage(mark,-151,-280,302,260);X.restore();const b=e((q-.5)/.6);alpha(b,()=>X.drawImage(logo,1340,0,2598,800,-292,58+30*(1-b)-34,584,180));alpha(e((q-1.1)/.6),()=>txt('Where your money is heading, drawn out.',0,262,40,I,'#B0B4BC','center',500))},0,s)}
ev(W.sting[0]+.05,'sting');
// ================= MASTER PICTURE: one tap, five jobs =================
const MX=[250,620,985,1335,1690],GY=880;
const ITEMS=[['BUFFER','one month of essentials'],['CARD DEBT','a leak to fix'],['FREE MONEY','an employer match'],['FULL FUND','three to six months'],['GROWTH','for the long term']];
function holeOn(r,yy=-150,x=40){return()=>{if(r<=1)return;X.save();X.translate(x,yy);const q=js(12);X.beginPath();for(let i=0;i<=18;i++){const g=i/18*6.283,R=r*(1+q()*.22);X.lineTo(Math.cos(g)*R,Math.sin(g)*R*.92)}X.closePath();X.fillStyle=CARD;X.fill();X.beginPath();const u=js(13);for(let i=0;i<=18;i++){const g=i/18*6.283,R=(r-9)*(1+u()*.2);X.lineTo(Math.cos(g)*R,Math.sin(g)*R*.92)}X.closePath();X.fillStyle='#0b0f14';X.fill();X.restore()}}
function master(t,o){ // o: tx tap x, pour, show[i] time each item lands, f fill, label
 if(!o.nobg)X.drawImage(paper,0,0);blob(960,560,440,SKY,t);ground(GY);
 const {tx,show,f}=o;
 if(o.pour)stream(t,o.pour[0],o.pour[1],tx,372,o.py||575,16,30,5,0,8);
 const it=i=>back(P(t,show[i]-.12,.4));
 const drop=(i,fn)=>{const k=P(t,show[i]-.28,.3);if(k<=0)return;const e=k*k;X.save();X.translate(0,-(1-e)*520);if(k>=1){const w=wob(t,show[i]+.02,12,9)*.05;X.translate(MX[i],GY);X.scale(1+w,1-w);X.translate(-MX[i],-GY)}fn();X.restore()};
 drop(0,()=>bucket(MX[0],GY,300,f[0],{k:'bucketg'}));
 drop(1,()=>{bucket(MX[1],GY,300,f[1],{front:holeOn(o.hole??62)});if((o.hole??62)>2&&t>show[1]+.3)stream(t,show[1]+.3,1e9,MX[1]+22,GY-72,GY-4,5,20,8,60,6)});
 drop(2,()=>{pc(MX[2]-112,GY-150,30,300,'#8a6338',5,6,3);tap(MX[2]+42,GY-150,190,{x0:MX[2]-46});if(o.match!==0)stream(t,show[2]+.3,1e9,MX[2]+42,GY-146,GY-22,9,24,11,0,5);at(MX[2]+42,GY,()=>{for(let i=0;i<26;i++){const q=rnd(i*13+4);q();coin((q()-.5)*170*(1-i/34),-6-i*1.7,26,Math.floor(q()*4))}})});
 drop(3,()=>sprite('tank',MX[3],GY,330));drop(4,()=>sprite('tree',MX[4],GY,390,{r:Math.sin(t*1.3)*.006}));
 for(let i=0;i<5;i++){const k=it(i);if(k>0){const on=o.focus==null||o.focus==i||(o.done||[]).includes(i);alpha((on?1:.45)*(o.cap??1),()=>{sticker(ITEMS[i][0],MX[i],GY+50,40,k,(i%2?.012:-.015),i==1?INK:CARD,i==1?'#fff':INK);hand(ITEMS[i][1],MX[i],GY+102,37,P(t,show[i]+.15,.3),0)})}}
 if(o.nums){const nk=j=>back(P(t,o.nums+j*.27,.35));[[MX[0],'1',.0],[(MX[1]+MX[2])/2,'2',1],[MX[3],'3',2],[MX[4],'4',3]].forEach(([x,n],j)=>{const k=nk(j);if(k<=0)return;const y=j==1?505:j==3?450:j==0?520:500;at(x,y,()=>{X.save();sh(12,7);X.beginPath();X.arc(0,0,40,0,7);X.fillStyle=ORG;X.fill();X.restore();txt(n,0,3,50,A)},0,k);if(j==1){alpha(clamp(k),()=>{X.lineWidth=6;X.strokeStyle=ORG;X.lineCap='round';X.beginPath();X.moveTo(MX[1]-60,540);X.lineTo(MX[1]-60,y);X.lineTo(x-56,y);X.moveTo(x+56,y);X.lineTo(MX[2]+70,y);X.lineTo(MX[2]+70,540);X.stroke()})}})}
 const tin=o.tin==null?1:out(P(t,o.tin,.7));X.save();X.translate(-(1-tin)*900,0);tap(tx,382,255,{x0:-1500});X.restore();
 (o.done||[]).forEach(i=>tick(MX[i]+(i?95:92),GY-300,1,P(t,(o.doneAt||{})[i]||-9,.35)));
 if(o.label)title(t,o.labelAt||-9,[o.label],1130,78,72);
}
// ================= 2 SETUP =================
const Q={day:c2('day'),people:c2('people'),promise:c2('promise'),sort:c2('sort'),out:c2('out'),hard:c2('hard'),where:c2('where'),start:c2('start'),so:c2('so'),tap:c2('tap'),run:c2('running'),every:c2('everything'),small:c2('small'),leak:c2('leak'),free:c2('free'),big:c2('big'),grows:c2('something'),take:c2('take'),order:c2('order'),isnt:c2("isn't"),some:c2('some')};
const NOTES=[['save more',300,330,-.09,HLG],['clear the card',1610,300,.07,'#FFD3A8'],['start a pension',290,770,.05,CARD],['build a safety net',1640,720,-.06,HLG],['overpay the mortgage?',1200,900,.04,'#FFD3A8'],['invest?',735,900,-.05,CARD],['sort it ALL out',960,250,.03,HLO]];
function setup(t){
 if(t<Q.so+.1){X.drawImage(paper,0,0);blob(960,560,470,WARM,t);
  const tr=P(t,Q.out-.1,.75),e=io(tr);dayCard(960,590,'JAN','1',1.75,-.015,GRN,170);
  if(tr<1)at(960+e*300,590+e*e*900,()=>dayCard(0,0,'DEC','31',1.75,-.015,ORG,150),e*.9);
  NOTES.forEach((n,i)=>{const a=mix(Q.people,Q.sort+.5,i/6),k=P(t,a,.32);if(k<=0)return;const jig=t>Q.hard?Math.sin(t*5+i*2)*.035*P(t,Q.hard,.4):0,ex=io(P(t,Q.so-.35+i*.02,.4));at(mix(n[1]+(n[1]<960?-500:500),n[1],back(k))+ex*(n[1]<960?-900:900),n[2]+(t>Q.hard?Math.sin(t*3+i)*7:0),()=>{const w=meas(n[0],66,V,700)+80;pc(0,0,w,130,n[4],i+20,10,5);txt(n[0],0,4,66,V,INK,'center',700)},n[3]+jig)});
  if(t>Q.where-.1)sticker('WHERE TO START?',960,600,120,back(P(t,Q.where-.1,.35)),-.03,INK,'#fff');
 }else{
  const sh0=[Q.small+.05,Q.leak+.05,Q.free+.05,Q.big+.05,Q.grows+.35];
  const tx=kf(t,[[Q.small-.6,250],[Q.small+.7,250],[Q.leak+.1,620],[Q.free-.5,620],[Q.free+.2,985],[Q.big-.5,985],[Q.big+.2,1335],[Q.grows-.3,1335],[Q.grows+.5,1690],[Q.take-.6,1690],[Q.order,250]]);
  const mv=t>Q.small+1&&t<Q.order+.1;
  // before the jobs arrive the tap sits centre and fills the frame
  const z=1-io(P(t,Q.every-.1,.9));X.drawImage(paper,0,0);
  X.save();X.translate(960,382);X.scale(1+.75*z,1+.75*z);X.translate(-mix(960,300,z),-mix(382,300,z));
  master(t,{nobg:1,tx,show:sh0,f:[t>Q.small?.35:0,.4],tin:Q.so-.1,pour:t<Q.small-.1?[Q.tap+.1,Q.small+3]:mv?null:[Q.small,1e9],py:t<Q.small?880:t<Q.small+.3?870:590,nums:Q.order-.9});X.restore();
  if(t<Q.every+.3)alpha(1-P(t,Q.every-.1,.3),()=>{title(t,Q.so+.3,['ONE TAP.'],1410,360,150);title(t,Q.run-.1,[['£200 A MONTH',HLO]],1410,545,150)});
  else title(t,Q.every,['WHAT £200 A MONTH COULD DO'],1130,78,72);
  if(t>Q.order-.1)sticker('A widely used order. Not personal advice.',960,190,38,back(P(t,Q.isnt-.2,.35)),-.008,CARD,INK,O,600,.7)}
 example('Example: £200 a month to spare')}
ev(Q.day,'pop',.7);for(let i=0;i<7;i++)ev(mix(Q.people,Q.sort+.5,i/6),'paper',.6);ev(Q.out-.1,'whoosh');ev(Q.where-.1,'thud',.6);ev(Q.so-.3,'whoosh');for(let t=Q.tap+.3;t<Q.small;t+=.3)ev(t,'clink',.3);for(const k of[Q.small,Q.leak,Q.free,Q.big,Q.grows+.3])ev(k+.05,'thud',.7);for(let j=0;j<4;j++)ev(Q.order-.9+j*.27,'pop',.7);
// ================= 3 ONE THOUSAND POUNDS, COUNTED IN COINS =================
const K={why:c3('why'),order:c3('order'),all:c3('all'),one:c3('one'),count:c3('count'),pc:c3('coins'),avg:c3('average'),n27:c3('twenty-seven'),short:c3('shorter'),mug:c3('mug'),use:c3('use'),five:c3('five'),fifty:c3('fifty'),clear:c3('clear'),n251:c3('two'),near:c3('nearly'),table:c3('table'),and:c3('and',5),match:c3('matches'),k1:c3('one',2),that:c3('that'),taller:c3('taller'),door:c3('door'),same:c3('same'),four:c3('four'),first:c4('first'),not:c4('not')};
const CT=.28,G3=905;
function coinStack(x,y,n,s){const w=Math.max(2.343*s,15),h=n*CT*s;if(h<1)return;X.save();sh(10,6);const sw=w/2;X.fillStyle='#b97814';X.fillRect(x-sw,y-h,w,h);X.restore();
 if(CT*s>2.2){for(let i=0;i<Math.floor(n);i++){const yb=y-i*CT*s,ox=(rnd(i+3)()-.5)*Math.min(5,.06*s),g=X.createLinearGradient(x-sw,0,x+sw,0);g.addColorStop(0,'#a9670f');g.addColorStop(.25,'#ffd978');g.addColorStop(.6,'#eda92f');g.addColorStop(1,'#8f560b');X.fillStyle=g;X.fillRect(x-sw+ox,yb-CT*s,w,CT*s-Math.max(.8,CT*s*.13));if(CT*s>7){X.fillStyle='#7a480955';for(let q=0;q<26;q++)X.fillRect(x-sw+ox+w*q/26,yb-CT*s*.86,1.4,CT*s*.6)}}}
 else{const g=X.createLinearGradient(x-sw,0,x+sw,0);g.addColorStop(0,'#a9670f');g.addColorStop(.3,'#ffd978');g.addColorStop(1,'#8f560b');X.fillStyle=g;X.fillRect(x-sw,y-h,w,h);X.fillStyle='#7a480966';for(let q=0;q<h;q+=4)X.fillRect(x-sw,y-q,w,1)}
 const e=Math.min(w*.16,26);X.beginPath();X.ellipse(x,y-h,sw,e,0,0,7);X.fillStyle='#ffe08a';X.fill();X.lineWidth=2;X.strokeStyle='#a9690f';X.stroke()}
function bundle(x,y,s,r){at(x,y,()=>{for(let i=5;i>=0;i--){pc(i*3,-i*7,520,240,i?'#a9c7b2':'#BFD6C4',30+i,i?3:8,3)}X.strokeStyle='#35604A';X.lineWidth=5;X.strokeRect(-236,-96,472,192);pc(0,0,96,250,CARD,3,4,3);txt('£1,000',0,4,40,A);txt('£1,000',-160,-52,34,A,'#24483A');txt('£1,000',160,60,34,A,'#24483A')},r,s)}
function thousand(t){X.drawImage(paper,0,0);
 const s=kf(t,[[K.use-.1,62],[K.use+1.3,39],[K.clear-.1,39],[K.clear+1.4,8.6],[K.and-.1,8.6],[K.k1-.25,2.55]]);
 const p2=io(P(t,K.use-.1,1.4)),p3=io(P(t,K.clear-.1,1.5)),p4=io(P(t,K.and-.1,3.3));
 blob(mix(960,1240,p4),620,430,SKY,t);ground(G3);
 const X1=mix(mix(mix(960,640,p2),260,p3),250,p4),X2=mix(mix(1300,500,p3),590,p4),X3=mix(770,930,p4),X4=1400;
 const n1=27*io(P(t,K.avg,1.4)),n2=50*io(P(t,K.five,1.7)),n3=251*io(P(t,K.n251-1.6,2.1)),n4=1000*io(P(t,K.k1-.35,2.0));
 if(t<K.avg-.2){ // opening question, then the bundle
  if(t<K.one-.15){alpha(1-P(t,K.one-.35,.2),()=>{title(t,K.why-.2,['WHY DOES','THE ORDER',['MATTER?',HLO]],960,330,165)})}
  else{const k=back(P(t,K.one-.15,.4)),ex=io(P(t,K.avg-.75,.5));alpha(1-ex,()=>bundle(960,560-ex*300,1.35*k*(1-ex*.6),-.03+wob(t,K.one+.2,9,6)*.03));
   if(t>K.count-.1){hand('What does it add in a year?',960,860-0,74,P(t,K.count-.1,.3)*(1-ex),-.01)}}
 }else{
  // table and door sit behind the stacks
  const mk=P(t,K.short-.2,.4);if(mk>0)alpha(1,()=>sprite('mug',X1-(1.2+7)*s,G3+4,9.5*s,{sx:back(mk),sy:back(mk)}));
  const tk=back(P(t,K.near-.25,.45));if(tk>0)sprite('table',mix(1370,1110,p4),G3+4,75*s*tk);
  const dk=back(P(t,K.that-.1,.45));if(dk>0)sprite('door',1590,G3+4,198*s*dk);
  coinStack(X1,G3,n1,s);if(t>K.five)coinStack(X2,G3,n2,s);if(t>K.n251-1.6)coinStack(X3,G3,n3,s);if(t>K.k1-.35)coinStack(X4,G3,n4,s);
  // captions ride above each stack
  const beat=i=>pulse(t,K.same+.1+i*.85,.7);const cap=(x,y,n,l,a,big,col,bi)=>{const k=P(t,a,.3);if(k<=0)return;const u=beat(bi);if(u>0){hl(x,y+big*.3,big*2.6,big*1.9,1,'rgba(255,188,104,'+u+')');y-=16*u;big*=1+.22*u}alpha(k,()=>{txt(n,x,y,big,A,col||INK);const z=Math.max(big*.36,30);txt(l,x,y+big*.60+z*.35,z,O,INK,'center',600)})};
  const top=(n)=>G3-n*CT*s;
  const b1=mix(mix(150,104,p2),mix(92,70,p4),p3),b2=mix(mix(150,100,p3),78,p4),b3=mix(150,86,p4);
  if(p3<.5&&p2<.05)at(1430,480,()=>{const k=back(P(t,K.n27-.1,.35));if(k>0)at(0,0,()=>{hl(0,0,330,190,1,HLG);txt('£27',0,6,230,A)},0,k);hand('average savings account, 2.68%',0,170,54,P(t,K.avg,.3))});
  else cap(X1,top(27)-b1*1.35-(1-p3)*0,'£27','savings',K.use-.1,b1,null,0);
  cap(mix(X2+360,X2,p3),mix(480,top(50)-b2*1.35,p3),'£50',p3>.5?'mortgage overpaid':'5% mortgage overpaid',K.fifty-.15,b2,null,1);
  cap(mix(545,X3,p4),mix(330,top(251)-b3*1.35,p4),'£251','card cleared',K.n251-.1,b3,RED,2);
  if(t>K.k1-.1){const k=back(P(t,K.k1-.1,.35));at(X4-205,400,()=>{hl(0,-10,330,130,out(P(t,K.k1+.2,.35)),HLG);txt('£1,000',0,-4,120,A);txt('employer match,',0,98,38,O,INK,'center',600);txt('pound for pound',0,144,38,O,INK,'center',600)},0,k*(1+.14*beat(3)))}
  if(t>K.short-.1&&p2<.4)hand('shorter than a mug',X1-7*s,top(27)-190,64,P(t,K.short,.3)*(1-p2*2.5));
  if(t>K.near&&p4<.35)hand('nearly table height',1370,170,68,P(t,K.near,.3)*(1-p4*3));
  if(t>K.taller&&t<K.first-.2)hand('taller than the door',1625,335,54,P(t,K.taller,.3),.03);
  const hd=t<K.same-.1?['WHAT £1,000 ADDS IN A YEAR']:null;if(hd)title(t,K.avg-.3,hd,mix(1130,1130,p4),78,68);
  if(t>=K.same-.1&&t<K.first-.3)title(t,K.same,[['SAME £1,000. FOUR JOBS.',HLO]],820,82,84);
  // is the tallest first? not quite
  if(t>=K.first-.3)title(t,K.first-.3,[ 'SO THE TALLEST GOES FIRST?'],850,82,84);
  const nk=P(t,K.not-.1,.35);if(nk>0){X.save();X.strokeStyle=RED;X.lineWidth=20;X.lineCap='round';const e=out(nk);X.beginPath();X.moveTo(1290,250);X.lineTo(1290+300*e,250+560*e);X.stroke();const e2=out(P(t,K.not+.15,.35));if(e2>0){X.beginPath();X.moveTo(1590,250);X.lineTo(1590-300*e2,250+560*e2);X.stroke()}X.restore();sticker('NOT QUITE',1575,590,110,back(P(t,K.not+.1,.35)),-.05,RED,'#fff')}
 }
 example(t<K.match-1.2?'£1 coin: 2.8 mm thick. Heights drawn to scale.':'To scale. Match: only where an employer offers it, up to a limit.')}
ev(K.why,'pop',.6);ev(K.one-.1,'thud',.7);ev(K.avg-.6,'whoosh',.7);for(const[a,d,n]of[[K.avg,1.4,14],[K.five,1.7,16],[K.n251-1.6,2.1,26],[K.k1-.35,2,34]])for(let i=0;i<n;i++)ev(a+d*(.12+.76*i/n),'clink',.45);ev(K.n27,'pop');ev(K.short-.1,'pop',.6);ev(K.use-.1,'whoosh',.6);ev(K.fifty,'pop');ev(K.clear-.1,'whoosh',.8);ev(K.n251,'pop');ev(K.near-.2,'thud',.6);ev(K.and,'whoosh');ev(K.k1+1.5,'thud',1);ev(K.that,'pop',.6);for(let i=0;i<4;i++)ev(K.same+.3+i*.85,'pop',.5);ev(K.not-.1,'marker',.8);ev(K.not+.15,'thud',.8);
// ================= 4 THE BUFFER AND THE BOILER =================
const B={the:c4('the',3),buf:c4('buffer'),about:c4('about'),ess:c4('essentials'),cash:c4('cash'),reach:c4('reach'),ex:c4('example'),fift:c4('fifteen'),pounds:c4('pounds'),earns:c4('earns'),fine:c4('fine'),this:c4('this'),cold:c4('cold'),tue:c4('tuesday'),boiler:c4('boiler'),breaks:c4('breaks'),rep:c4('repair'),r15:c4('fifteen',2),withb:c4('with'),empt:c4('empties'),bill:c4('bill'),paid:c4('paid'),heat:c4('heating'),wo:c4('without'),bill2:c4('bill',2),card:c4('card'),twelve:c4('twelve'),forty:c4('forty'),stack:c4('stack',2),same:c4('same'),six:c4('sixteen'),nine:c4('ninety'),hund:c4('hundred',5),extra:c4('extra'),not:c4('not',2)};
const T4a=101.62,T4b=B.cold-.35,T4c=B.wo-.3;
function buffer(t){X.drawImage(paper,0,0);blob(620,560,470,'rgba(160,228,190,.5)',t);ground(905);
 const f=lin(t,[[T4a+.6,0],[B.fift+.7,1]]);
 stream(t,T4a+.5,B.fift+.7,620,262,470,19,50,21);tap(620,272,360);bucket(620,905,470,f,{k:'bucketg',r:wob(t,B.fine,8,6)*.012});
 title(t,B.the,['THE SMALLEST BUCKET'],1370,190,92);
 title(t,B.buf-.1,[['THE BUFFER',HLG]],1370,330,150);
 if(t<B.fift-.2){const e=1-P(t,B.fift-.4,.2);alpha(e,()=>{hand('about one month of essentials:',1370,480,62,P(t,B.about,.3));[['rent',1130],['food',1290],['bills',1455],['travel',1640]].forEach((q,i)=>sticker(q[0].toUpperCase(),q[1],590+(i%2)*14,50,back(P(t,B.ess-.1+i*.13,.3)),(i%2?.03:-.03),i%2?'#FFD3A8':CARD));hand('in cash, easy to reach',1370,735,68,P(t,B.cash-.1,.3))})}
 else{const k=back(P(t,B.fift-.15,.35));at(1370,545,()=>txt('£1,500',0,0,230,A,DGRN),0,k);hand('one month of essentials in our example',1370,700,52,P(t,B.fift+.3,.3));hand('earns almost nothing',1310,815,66,P(t,B.earns,.3),-.02,'#5a5c62');tick(1640,812,.95,P(t,B.fine-.1,.35))}
 example('Example: essentials of £1,500 a month')}
const puff=(x,y,r,a)=>alpha(a,()=>{X.save();sh(10,5);X.beginPath();for(const[u,v,q]of[[-.7,.1,.62],[0,-.25,.85],[.7,.05,.6],[.1,.35,.6]]){X.moveTo(x+u*r+q*r,y+v*r);X.arc(x+u*r,y+v*r,q*r,0,7)}X.fillStyle='#dfe3e6';X.fill();X.restore()});
function billPaper(x,yb,w,h,s=1,r=0,big=100){at(x,yb,()=>{pc(0,-h/2,w,h,CARD,51,10,3);poly(0,-h+44,w,88,8,2);X.fillStyle=INK;X.fill();txt('BOILER REPAIR',0,-h+46,46,O,'#fff','center',600);for(let i=0;i<4;i++){X.fillStyle='#0F121822';X.fillRect(-w/2+34,-h+130+i*34,w-(i%2?150:68),9)}X.fillStyle='#0F121866';X.fillRect(-w/2+30,-208,w-60,4);txt('£1,500',0,-122,big,A)},r,s)}
function boilerScene(t){X.drawImage(paper,0,0);
 const warm=io(P(t,B.heat-.1,1));blob(560,430,430,`rgba(${Math.round(mix(150,255,warm))},${Math.round(mix(196,180,warm))},${Math.round(mix(230,96,warm))},.66)`,t);ground(905);
 const br=t>B.breaks&&t<B.heat,shk=br?Math.sin(t*70)*5*Math.exp(-(t-B.breaks)*1.1):0,k=back(P(t,T4b+.1,.5));
 sprite('boiler',560+shk,700,560*k,{r:br?.025*Math.min(1,(t-B.breaks)*6):.025*(1-warm)*(t>B.heat?1:0)});
 if(br)for(let i=0;i<7;i++){const q=((t-B.breaks)*.75+i/7)%1;if((t-B.breaks)*.75+i/7>=1||i<2)puff(560+Math.sin(i*3)*70+q*90*(i%2?1:-1),150-q*130+40,30+q*46,(1-q)*.95*(1-P(t,B.empt,.8)))}
 if(warm>0)for(let i=0;i<3;i++)alpha(warm*(.55+.45*Math.sin(t*5+i)),()=>{X.strokeStyle=ORG;X.lineWidth=13;X.lineCap='round';for(const d of[-1,1]){X.beginPath();for(let q=0;q<=20;q++){const y=230+q*18,x=560+d*(235+i*52)+Math.sin(q*.55+t*4)*11;q?X.lineTo(x,y):X.moveTo(x,y)}X.stroke()}});
 const dk=back(P(t,B.tue-.2,.35));if(dk>0&&t<B.empt)alpha(1-P(t,B.withb-.1,.3),()=>dayCard(200,470,'COLD','TUE',.95*dk,-.05,'#96CAFF',104));
 sticker('BROKEN',560,470,76,back(P(t,B.breaks,.3))*(t<B.heat?1:1-P(t,B.heat-.1,.2)),-.08,RED,'#fff');
 // the bill
 const bk=P(t,B.rep-.2,.4),by=mix(-60,890,io(bk));if(bk>0)billPaper(1330,by,430,560,1,.02+wob(t,B.rep+.2,8,5)*.03,118);
 if(t<B.withb-.2)title(t,B.boiler-.2,['THE BOILER BREAKS.'],1230,170,110);
 // the buffer bucket tips over the bill
 const inn=out(P(t,B.withb-.1,.7))*(1-io(P(t,B.bill-.05,.6))),tip=io(P(t,B.empt-.5,.7)),bx=mix(2200,1690,inn);
 if(t>B.withb-.1){const f=1-P(t,B.empt-.1,1.0);
  title(t,B.withb,[['WITH A BUFFER',HLG]],1330,170,110);
  if(t<B.paid+.2)stream(t,B.empt-.15,B.empt+.85,1500,470,640,60,46,31,-260,60);
  bucket(bx,mix(560,600,tip),300,Math.max(0,f*.98),{k:'bucketg',r:-1.05*tip});
  const c=P(t,B.empt,1.0);if(c>0){for(let i=0;i<150*c;i++){const r=rnd(i*7+90);r();const u=r()-.5,v=r();coin(1330+u*420*(1-v*.35),884-v*64*c*(1-Math.abs(u)*1.4),44,Math.floor(r()*5))}}
  const pk=P(t,B.paid-.08,.22);if(pk>0)at(1330,548,()=>{X.lineWidth=12;X.strokeStyle=DGRN;X.strokeRect(-190,-78,380,156);txt('PAID',0,6,140,A,DGRN)},-.14,1+1.2*(1-out(pk)))}
 example('Example: a £1,500 repair')}
const PX=540/1500,GB=900,SLIP=140.82;
function without(t){X.drawImage(paper,0,0);blob(1010,560,450,'rgba(255,188,104,.42)',t);ground(GB);
 title(t,T4c+.25,[['WITHOUT ONE',HLO]],1130,92,96);
 billPaper(700,GB,370,1500*PX,1,0,100);
 const ck=back(P(t,B.card-.25,.4)),up=io(P(t,B.twelve-.15,.5));if(ck>0)card(mix(1180,300,up),mix(560,420,up),mix(520,320,up)*ck,mix(-.05,-.07,up));
 if(t>B.twelve)hand('on a card at 25.09%,',300,590,48,P(t,B.twelve,.3));if(t>B.twelve)hand('paid back over a year',300,648,48,P(t,B.twelve+.2,.3));
 // the £1,500 line and what sits above it
 const lk=out(P(t,B.same-.1,.5)),yl=GB-1500*PX;if(lk>0){X.save();X.setLineDash([20,12]);X.lineWidth=6;X.strokeStyle=RED;X.beginPath();X.moveTo(500,yl);X.lineTo(500+870*lk,yl);X.stroke();X.restore()}
 const X0=1160,h=SLIP*PX;let n=0;for(let i=0;i<12;i++){const a=mix(B.twelve,B.stack+.75,i/11),k=P(t,a-.3,.3);if(k<=0)continue;if(k>=1)n++;const y=GB-(i+.5)*h-(1-k*k)*1100,hot=t>B.hund-.15&&i>10;at(X0+(rnd(i+2)()-.5)*9,y,()=>{pc(0,0,370,h-3,i%2?'#FFE2C2':CARD,60+i,4,2);txt('PAYMENT '+(i+1),-166,1,25,O,'#5a4a3a','left',600);txt('£140.82',166,2,34,A,INK,'right')},(rnd(i+9)()-.5)*.012)}
 const ek=out(P(t,B.hund-.1,.4)),xh=(1689.84-1500)*PX;if(ek>0){X.save();X.globalCompositeOperation='multiply';X.fillStyle='#ffb27a';X.fillRect(X0-190,yl-xh,380*ek,xh);X.restore()}
 const tot=n*SLIP;at(1640,480,()=>{txt(n<12?gbp(tot):'£1,690',0,0,168,A,n>10?RED:INK)});hand(n<12?'paid so far':'for the same £1,500 boiler',1640,600,50,P(t,B.twelve+.3,.3));
 if(ek>0)at(1640,262,()=>{sticker('£190 EXTRA',0,0,88,back(P(t,B.hund-.1,.35)),-.03,ORG)});
 const nk=back(P(t,B.not-.1,.4));if(nk>0){bucket(1640,GB,190*nk,0,{k:'bucketg'});hand('for not having this',1640,GB+52,50,P(t,B.not+.2,.3))}
 example('12 payments of £140.82. The £1,500 bill and the stack are drawn to scale.')}
ev(T4a+.05,'whoosh',.8);for(let t=T4a+.8;t<B.fift+.7;t+=.27)ev(t,'clink',.32);ev(B.buf,'pop');for(let i=0;i<4;i++)ev(B.ess-.1+i*.13,'pop',.5);ev(B.fift,'chime',.7);ev(B.fine-.1,'marker',.7);ev(T4b,'whoosh',.8);ev(B.breaks,'thud',1);ev(B.rep+.1,'paper',1);ev(B.withb,'whoosh',.8);for(let i=0;i<16;i++)ev(B.empt+i*.06,'clink',.5);ev(B.paid,'thud',1);ev(B.heat,'chime',.8);ev(T4c,'whoosh',.8);ev(B.card-.2,'pop');for(let i=0;i<12;i++)ev(mix(B.twelve,B.stack+.75,i/11),'thud',.45);ev(B.same,'marker',.6);ev(B.hund,'pop',1);ev(B.not,'pop',.6);
// ================= 5 CLOSING THE LEAK =================
const L={two:c5('two'),full:c5('full'),eight:c5('eight'),tap:c5('tap'),moves:c5('moves'),hole:c5('hole'),time:c5('time'),pour:c5('pour'),it:c5('it'),closes:c5('closes'),paid:c5('paid'),every:c5('every'),another:c5('another'),comes:c5('comes'),hole2:c5('hole',2),small:c5('smaller'),n56:c5('fifty-six'),first:c5('first'),by:c5('by'),twelve:c5('twelve'),n15:c5('fifteen'),in15:c5('in',3),m15:c5('fifteen',2),stops:c5('stops'),left:c5('left'),six:c5('six'),this:c5('this',2),n429:c5('four'),and:c5('and',5),here:c5('here'),whole:c5('whole'),free:c5('free'),next:c5('next')};
const T5b=L.hole+.45,T5c=L.and-.15;
const RT=Math.pow(1.2509,1/12)-1,INTR=[...Array(15)].map((_,i)=>(3000-200*i)*RT);const cum=m=>{let s=0;for(let i=0;i<15;i++)s+=INTR[i]*clamp(m-i);return s};
const month=t=>lin(t,[[L.n56-.1,0],[L.first+.35,1],[L.by-.1,1],[L.n15-.15,12],[L.in15+.1,12],[L.stops-.1,15]]);
function leakMaster(t){const m=clamp(Math.floor(lin(t,[[L.two,1],[L.eight+.2,8.99]])),1,8),f=lin(t,[[L.two,.15],[L.eight+.2,1]]);
 const tx=kf(t,[[L.tap,250],[L.hole-.35,620]]),z=io(P(t,L.hole+.05,.8));X.save();X.translate(960,540);X.scale(1+z*1.1,1+z*1.1);X.translate(-mix(960,700,z),-mix(540,700,z));
 master(t,{tx,show:[-9,-9,-9,-9,-9],f:[f,.4],pour:t<L.eight+.4?[L.two-1,L.eight+.3]:null,py:590,focus:t<L.tap?0:1,done:[0],doneAt:{0:L.eight+.25}});X.restore();
 if(z<.2){title(t,L.two-.2,[t<L.tap-.1?'FIRST JOB: THE BUFFER':'SECOND JOB: THE LEAK'],1130,78,72);if(t<L.tap)dayCard(640,415,'MONTH',''+m,.8,-.03)}
 example('Example: £200 a month to spare')}
function patch(x,y,r,k,sd){if(k<=0)return;at(x,y,()=>{pc(0,0,150,62,sd%2?'#BFD6C4':'#cfe2d2',sd+70,5,3);txt('£200',0,3,38,A,'#24483A')},r,1+.6*(1-out(k)))}
function leak(t){X.drawImage(paper,0,0);blob(560,430,420,SKY,t);ground(905);
 const m=month(t),mc=Math.min(15,Math.ceil(m-.02)),bal=3000-200*mc,stopped=t>L.stops-.05;
 pc(400,722,330,366,'#A98A5C',15,8,4);pc(400,560,420,34,'#8d6f45',16,5,3);
 const pr=P(t,L.closes-.1,.5),demo=t<L.n56-.1?1:0,R=stopped?0:92*Math.sqrt(clamp(bal/3000,0,1));
 // coins that get out
 const rate=t<L.n56?11:Math.max(1.5,14*bal/3000); const n=t<L.n56-.1?0:cum(m);
 jar(860,905,.62,n,{mid:()=>{const q=out(P(t,L.left+.1,.6));if(q>0){const y=jy(678);X.save();X.setLineDash([22,14]);X.lineWidth=9;X.strokeStyle=RED;X.beginPath();X.moveTo(-JW/2,y);X.lineTo(-JW/2+JW*q,y);X.stroke();X.restore()}const g=out(P(t,L.n429-.2,.5));if(g>0){const y=jy(429);X.save();X.lineWidth=10;X.strokeStyle=DGRN;X.beginPath();X.moveTo(-JW/2,y);X.lineTo(-JW/2+JW*g,y);X.stroke();X.restore()}}});
 if(!stopped)stream(t,T5b-1,L.stops-.25,478,434,905+.62*jy(Math.max(n,20)),rate,34,40,400,8,{v0:-150,g:700,xm:968});
 bucket(400,546,410,.5,{front:()=>{holeOn(R,-178,120)()}});
 // one £200 note a month, stuck round the hole
 const PA=[[-1,-.9,-.5],[1.05,.8,-.4],[-.95,.85,.45],[.95,-.85,.5],[0,-1.2,.04],[0,1.15,-.05],[-1.25,0,1.5],[1.25,0,1.55],[-.6,-.6,-.3],[.6,.6,-.35],[-.55,.6,.4],[.6,-.5,.35],[0,-.35,.02],[0,.3,-.04],[0,0,.03]];
 const sc=410/640,hx=400+120*sc,hy=546-178*sc;for(let i=0;i<15;i++){const a=i==0?L.closes+.1:null;const k=t<L.n56-.1?(i==0?P(t,L.closes,.35):0):(m>=i+.02||i==0?1:0);if(k>0){const Rr=Math.max(18,92*Math.sqrt((3000-200*i)/3000))*sc;if(i==0&&k<1){patch(mix(1100,hx+PA[0][0]*Rr,io(k)),mix(60,hy+PA[0][1]*Rr,io(k)),PA[0][2],1,0)}else patch(hx+PA[i][0]*Rr,hy+PA[i][1]*Rr*.95,PA[i][2],1,i)}}
 // words
 if(t<L.every-.1){title(t,L.time-.2,['KEEP FILLING IT?'],1500,240,112);title(t,L.closes-.1,[['CLOSE IT.',HLG]],1500,390,150);const k=P(t,L.paid-.9,.3);hand('The card’s interest is still paid each month.',1500,560,46,k)}
 else if(t<L.left-.15){
  title(t,L.every-.1,['£200 OFF THE DEBT','EVERY MONTH'],1540,160,84);
  if(t>L.n56-.3){dayCard(1390,480,'MONTH',''+Math.max(1,Math.min(15,Math.ceil(m-.02))),.92,-.03);const im_=INTR[Math.max(0,Math.min(14,Math.ceil(m-.02)-1))];at(1700,455,()=>txt(stopped?'£0':gbp(im_),0,0,150,A,stopped?DGRN:RED));hand(stopped?'left to leak':'leaks out this month',1700,560,46,1,0)}
  const bk=P(t,L.comes-.2,.3);alpha(bk,()=>{const w=560,b0=t<L.n56-.1?mix(3000,2800,io(P(t,L.comes,.7))):bal;txt('STILL OWED',1260,705,34,O,INK,'left',600);txt(gbp(b0),1820,705,52,A,INK,'right');pc(1540,770,w+16,56,CARD,9,5,3);if(b0>20){const ww=w*b0/3000;X.fillStyle=ORG;X.fillRect(1260,748,ww,44)}})
 }else{
  const a=(y,n,l,c,q,h)=>{const k=P(t,q,.3);if(k>0)alpha(k,()=>{if(h)hl(1540,y,400,170,out(P(t,q+.2,.4)),h);txt(n,1540,y+4,190,A,c);txt(l,1540,y+134,40,O,INK,'center',600)})};
  a(250,'£678','LEFT ALONE, FIRST YEAR',RED,L.six-.15);a(610,'£429','THIS WAY, FIRST YEAR',DGRN,L.n429-.15,HLG)}
 if(stopped){const k=P(t,L.stops-.05,.3);if(t<L.left-.1)sticker('IT STOPS.',800,330,96,back(k),-.05,GRN,INK)}
 example('£3,000 at 25.09%, interest paid monthly, no new spending')}
function nextJob(t){const tx=kf(t,[[T5c+.4,620],[L.whole+.3,985]]);
 master(t,{tx,show:[-9,-9,-9,-9,-9],f:[1,.75],hole:0,pour:t>L.whole+.2?[L.whole+.2,1e9]:null,py:680,focus:t>L.whole?2:1,done:[0,1],doneAt:{0:-9,1:T5c+.5}});
 title(t,L.here-.1,['£200 A MONTH, FREE AGAIN'],1130,78,72);const k=back(P(t,L.next-.3,.35));if(k>0)sticker('NEXT JOB',1190,440,60,k,-.03,ORG);
 example('Example figures, 23 months in')}
ev(L.two,'pop',.6);for(let i=0;i<8;i++)ev(mix(L.two,L.eight+.2,i/8),'clink',.5);ev(L.eight+.25,'chime',.7);ev(L.moves,'whoosh',.7);ev(L.hole+.1,'whoosh',.6);ev(L.closes+.3,'thud',.8);ev(L.every,'pop',.6);ev(L.comes,'marker',.5);ev(L.n56,'pop');for(let i=1;i<12;i++)ev(mix(L.by-.1,L.n15-.15,i/11),'paper',.55);ev(L.n15,'pop',.7);for(let i=0;i<3;i++)ev(mix(L.in15+.1,L.stops-.1,(i+1)/3),'paper',.6);ev(L.stops,'chime',1);ev(L.six,'thud',.6);ev(L.n429,'pop',1);ev(T5c,'whoosh',.8);ev(T5c+.6,'marker',.6);ev(L.whole+.2,'whoosh',.5);ev(L.next-.2,'pop',.8);
// ================= RUNNING ORDER =================
const DUR=413.2,RUN=[[0,hook,0],[W.sting[0],sting,.35],[W.sting[1],setup,.45],[W.s3[0]+.15,thousand,.55],[T4a,buffer,.55],[T4b,boilerScene,.55],[T4c,without,.55],[W.s5[0]+.1,leakMaster,.55],[T5b,leak,.35],[T5c,nextJob,.55]];
function draw(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.shadowColor='transparent';let i=RUN.length-1;while(i>0&&t<RUN[i][0])i--;const [a,fn,d]=RUN[i];
 const k=d?io(P(t,a,d)):1;if(k<1){X.save();X.translate(-k*300,0);RUN[i-1][1](t);X.restore();X.save();const x=(1-k)*1960;X.save();X.shadowColor='#0008';X.shadowBlur=50;X.fillStyle='#fff';X.fillRect(x,0,1960,1080);X.restore();X.translate(x,0);X.beginPath();X.rect(0,0,1920,1080);X.clip();fn(t);X.restore()}else{X.save();fn(t);X.restore()}
 if(!(t>=W.sting[0]+.2&&t<W.sting[1]+.2)&&t<DUR-11.6)brand();
 const fade=P(t,DUR-.5,.45);if(fade>0){X.fillStyle=`rgba(236,228,211,${fade})`;X.fillRect(0,0,1920,1080)}}
async function boot(){await Promise.all([paper,grain,logo,mark,...Object.values(S)].map(i=>i.decode()));await Promise.all(['400 20px Anton','600 20px Oswald','700 20px Caveat','600 20px Inter','500 20px Inter'].map(f=>document.fonts.load(f)));mkCoins();return{DUR,EV:EV.sort((a,b)=>a[0]-b[0]),INTR}}
function frame(t){draw(t);return cv.toDataURL('image/jpeg',.92).slice(23)}
