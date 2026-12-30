// Episode 9, whole film. frame(t) draws any moment. Main picture: two piles of £1,000 bundles, drawn to scale.
const E40=F.Y[40]/1000,L30=F.Y[30]/1000,GY=880,XL=640,XR=1270,W70=70;
const potAt=a=>{const y=clamp(a-25,0,40),i=Math.min(39,Math.floor(y));return (F.Y[i]+(F.Y[i+1]-F.Y[i])*(y-i))/1000}; // £000 after a-25 years
const late=a=>a<=35?0:potAt(a-10);
const T1=(t,a,l,z=92,x=1000,y=112)=>title(t,a,l,x,y,z);
function twoPiles(t,o){const a=wall(XL,GY,o.e,{k:o.ke,f:o.fe,fall:o.fall}),b=o.l>0?wall(XR,GY,o.l,{k:o.kl,fall:o.fall}):{};return [a,b]}
// ================= A  two piles (opens on the finished picture) =================
const q1=Q(1,{here:'here',piles:'piles',two:['two',2],both:'both',sf:'sixty-five',one:'one',three:'three',other:'other',ss:'sixty-six',only:'only',tf:'twenty-five',tt:'thirty-five',early:'early',fr:'twenty-four',more:'more',gap:'gap',near:'nearly',tn:'thirty-nine',so:'so',where:'where',rest:'rest'});
function sA(t){bg(t,[640,520,430,SKY],[1330,560,400,WARM]);ground(862);let c;const k=out(P(t,-.6,5.8)),z=W.s1[1]+.4;cam(t,0,z,()=>{
 c=twoPiles(t,{e:E40*mix(.84,1,k),l:L30*mix(.84,1,k),fall:k<.9995?10*(1-Math.pow(k,8))+.01:0});
 folk(t,'f65',235,GY+8,400);folk(t,'m65',1690,GY+8,400,{flip:true});
 ptag(t,q1.three-.1,XL,930,430,90,[[comma(F.Y[40]),70,A,BLT]],{r:-.012,p:q1.three+1});ptag(t,q1.ss-.6,XR,930,430,90,[[comma(F.Y[30]),70,A,BLT]],{r:.012,s:5,p:q1.ss+.5});
 stk(t,q1.tf-.1,'STARTED AT 25',235,440,38,{c:GRN,r:-.03});stk(t,q1.tt-.1,'STARTED AT 35',1690,440,38,{c:ORG,r:.03});
 // the extra £24,000 fills only a sliver of the missing shape
 const g=P(t,q1.gap-1.9,.5),n=24;if(t>q1.fr-.2){const o=wall(XR,GY,Math.round(L30)+n,{from:Math.round(L30),k:()=>'bo',f:i=>{const d=drop(t,q1.fr-.1+(i-Math.round(L30))*.035);return d?[0,d[0]*.3,0,d[1]]:[0,0,0,0]}});c[2]=o.bo||0}
 if(t>q1.gap-.3)alpha(P(t,q1.gap-.3,.3),()=>gapBox(XR,GY,Math.round(L30),Math.round(E40),{t}));
 ptag(t,q1.fr+.6,XR,620,470,72,[['£24,000 MORE PAID IN',44,A,ORT]],{r:-.01,s:8});
 ptag(t,q1.near,XR,372,520,116,[[comma(F.gap)+' GAP',72,A,INK]],{r:.01,s:3,p:q1.rest});
 pop(t,q1.where,s=>{for(const [x,d] of[[1075,0],[1465,1]])at(x,462,()=>txt('?',0,0,78,A,ORT),.14*Math.sin(t*3+d*2),s)})});
 LOG={sc:'A',c};
 if(t<q1.only-.1){title(9,0,[['£200 A MONTH EACH',HLO]],1000,118,118);if(t<q1.one-.2||1)hnd(t,q1.both-.1,'both counted at 65',1000,222,62)}
 else if(t<q1.so-.1)T1(t,q1.only-.1,['THE ONLY DIFFERENCE:',['WHEN THEY STARTED',HLO]],88);else T1(t,q1.so-.1,['WHERE DID',['THE REST COME FROM?',HLO]],88)}
ev(.15,'whoosh',.6);for(let i=0;i<14;i++)ev(.2+i*.2+i*i*.008,'thud',.4-i*.018);ev(q1.both,'marker',.6);ev(q1.three-.05,'pop',.8);ev(q1.ss-.55,'pop',.8);ev(q1.tf,'pop',.6);ev(q1.tt,'pop',.6);for(let i=0;i<12;i++)ev(q1.fr+.2+i*.07,'thud',.22);ev(q1.gap-.2,'whoosh',.7);ev(q1.near+.05,'pop',.8);ev(q1.where,'marker',.7);
// ================= sting =================
function sting(t){const q=t-W.sting[0],e=k=>io(clamp(k));X.fillStyle=INK;X.fillRect(0,0,1920,1080);const s=1+.05*q/2.6;at(960,540,()=>{X.save();X.beginPath();X.rect(-160,-290,320*e(q/.6),330);X.clip();X.drawImage(mark,-151,-280,302,260);X.restore();const b=e((q-.5)/.6);alpha(b,()=>X.drawImage(logo,1340,0,2598,800,-292,58+30*(1-b)-34,584,180));alpha(e((q-1.1)/.6),()=>txt('Where your money is heading, drawn out.',0,262,40,I,'#B0B4BC','center',500))},0,s);LOG={sc:'sting'}}
ev(W.sting[0]+.05,'sting');
// ================= B1  five payments make one bundle =================
const q2=Q(2,{lets:"let's",ground:'ground',five:'five',pay:'payments',two:'two',make:'make',bun:'bundle',th:'thousand',two2:['two',2],sav:'savers',each:'each',inv:'invest',until:'until',sf:'sixty-five',ex:'example',five2:['five',2],fees:'fees',thats:"that's",ex2:['example',2],fore:'forecast',off:'off',go:'go',at:'at',tf:'twenty-five',only:'only',started:'started',by:['by',2],tt:'thirty-five',paid:'paid',fr:'twenty-four',to:'thirty-one',nice:'nice',now:'now',he:'he',joins:'joins',from:['from',2],both:'both',same:['same',1],so:['so',2],exp:'expect',gap:'gap',stay:'stay',but:['but',2],watch:'watch',ff:'forty-five',fo:'fifty-one',f5:'fifty-five',ef:'eighty-four',sf2:['sixty-five',2],near:'nearly',tn:'thirty-nine'});
const TB2=q2.two2-.45,TB3=q2.off-.55;
function sB1(t){bg(t,[960,560,430,SKY]);ground(840);let n=0;cam(t,W.s2[0],TB2+.5,()=>{const m=io(P(t,q2.make-.1,.6)),b=back(P(t,q2.bun-.15,.4));
 if(b<.95)for(let i=0;i<5;i++){const a=i==0?W.s2[0]+.35:q2.five-.2+i*.26,d=drop(t,a);if(!d)continue;n++;const x=mix(960+(i-2)*330,960,m),y=mix(610,700-i*6,m);alpha(d[1]*(1-P(t,q2.bun-.1,.15)),()=>slipN(x,y+d[0]+5*Math.sin(t*2+i),290,170,'£200','#DCEBFA',{r:[-.03,.02,-.015,.03,-.02][i]*(1-m)+.004*Math.sin(t*2+i),s:i+3,sub:'MONTH '+(i+1)}))}
 if(b>0)at(960,850,()=>{const w=760;sprx('bb',0,0,w*BR,{sw:.95,shadow:1});txt('£1,000',4,-w*BR*.285,50,A,BLT)},.006*Math.sin(t*2),b*(1+.03*pulse(t,q2.th,.6)))});
 LOG={sc:'B1',n};if(t<q2.make-.1)T1(t,W.s2[0]+.3,['FROM THE GROUND UP'],110,1000,140);else{T1(t,q2.make-.1,['5 PAYMENTS OF £200'],100,1000,130);T1(t,q2.bun-.1,[['= 1 BUNDLE: £1,000',HLO]],110,1000,262)}}
ev(W.s2[0],'whoosh',.5);for(let i=0;i<5;i++)ev((i==0?W.s2[0]+.35:q2.five-.2+i*.26)+.3,'paper',2);ev(q2.make,'whoosh',.6);ev(q2.bun,'thud',.9);ev(q2.th,'chime',.6);
// ---- B2  the two savers and the example rate
function sB2(t){bg(t,[560,560,380,'rgba(80,200,140,.34)'],[1360,560,380,WARM]);ground(840);cam(t,TB2,TB3+.5,()=>{
 for(const [x,k,a,l,c,f] of[[430,'f25',TB2+.35,'STARTS AT 25',GRN,0],[1490,'m35',TB2+.6,'STARTS AT 35',ORG,1]]){pop(t,a,s=>folk(t,k,x,880,500,{s,flip:f}));stk(t,a+.3,l,x,350,48,{c,r:f?.02:-.02});
  ptag(t,q2.inv+(f?.25:0),x,927,400,86,[['£200 A MONTH',58]],{r:f?.012:-.012,s:4+f});
  // the monthly payments keep coming
  if(t>q2.inv+.4)for(let j=0;j<2;j++){const u=((t-q2.inv-.4)*.5+j/2+f*.2)%1,X0=mix(x+(f?-170:170),f?1130:790,u);if(t-q2.inv-.4>j*.9)alpha(Math.sin(u*Math.PI),()=>slipN(X0,560-40*Math.sin(u*3.14)+230*u*u,120,66,'£200','#DCEBFA',{r:.12*Math.sin(u*6)}))}}
 const n=Math.floor(lin(t,[[q2.inv+.8,0],[q2.go,27.9]]));if(n>0){const a=wall(790,860,Math.ceil(n/2),{w:62,per:4}),b=wall(1130,860,Math.ceil(n/2),{w:62,per:4})}
 stk(t,q2.until-.1,'BOTH UNTIL 65',960,440,50,{c:INK,fg:'#fff'});});
 LOG={sc:'B2'};if(t<q2.ex-.1)T1(t,TB2+.25,['TWO IMAGINARY SAVERS'],110,1000,140);else{T1(t,q2.ex-.1,[['5% A YEAR, AFTER FEES',HLO]],110,1000,130);if(t>q2.thats)T1(t,q2.thats,['AN EXAMPLE, NOT A FORECAST'],80,1000,252)}}
ev(TB2,'whoosh');ev(TB2+.4,'pop',.6);ev(TB2+.65,'pop',.6);ev(q2.inv,'pop',.5);ev(q2.inv+.25,'pop',.5);ev(q2.until,'pop',.6);ev(q2.ex-.05,'chime',.5);ev(q2.thats,'marker',.8);
// ================= B3  the race: age 25 to 65 =================
const AG=t=>lin(t,[[q2.started+.3,25],[q2.to-.2,35],[q2.watch+.35,35],[q2.fo+.2,45],[q2.f5-.4,45],[q2.ef+.1,55],[q2.sf2-.5,55],[q2.near+.2,65]]);
const inQ=(t,s)=>s.some(([a,b])=>t>a&&t<b),MOV=[[q2.started+.3,q2.to-.2],[q2.watch+.35,q2.fo+.2],[q2.f5-.4,q2.ef+.1],[q2.sf2-.5,q2.near+.2]];
function sB3(t){bg(t,[640,520,430,SKY],[1330,560,400,WARM]);ground(862);const a=AG(t),mv=inQ(t,MOV);let e=potAt(a),l=late(a),c;if(t>MOV[3][1]){e=E40;l=L30}
 const joined=t>q2.joins-.9;cam(t,TB3,W.s2[1]+.4,()=>{
 if(joined){const ge=Math.round(e),gl=Math.round(l);alpha(P(t,q2.gap-.4,.4),()=>gapBox(XR,GY,gl,ge,{t}))}
 c=twoPiles(t,{e,l,fall:mv?9:0});folk(t,aged(AF,a),235,GY+8,400);
 const wk=out(P(t,q2.joins-.9,1.2));if(joined)folk(t,aged(AM,a),mix(2080,1690,wk),GY+8,400,{flip:true,walk:wk<1?1:0});
 // equal payments landing on both piles
 if(t>q2.from&&t<q2.but)for(const x of[XL,XR])for(let j=0;j<3;j++){const u=((t-q2.from)*.62+j/3)%1;if((t-q2.from)*.62<j/3-.01)continue;alpha(clamp(u*5)*clamp((1-u)*5),()=>slipN(x+(j-1)*130,mix(300,GY-70-(x==XL?WH(e):0),u*u),118,64,'£200','#DCEBFA',{r:.15*Math.sin(u*5+j)}))}
 ptag(t,q2.started,XL,930,430,90,[[a<25.2?'STARTED':comma(e*1000),70,A,BLT]],{r:-.012,p:q2.to});
 if(l>0||t>q2.joins)ptag(t,q2.joins,XR,930,430,90,[[l>0?comma(l*1000):'£0',70,A,BLT]],{r:.012,s:5});
 if(t<q2.joins)ptag(t,q2.fr-.1,XR,600,520,128,[['£24,000 PAID IN',60],['24 of the bundles are payments',27,I,FOOT]],{r:.012,s:9});
 if(t>q2.gap-.2){const gh=WH(e-l),top=GY-WH(e)-18,k=clamp((gh-150)/80);ptag(t,q2.gap-.1,XR,mix(top-66,top+gh/2-4,k),470,96,[['GAP '+comma((e-l)*1000),66,A,ORT]],{r:.008,s:3,p:q2.stay})}
 at(1690,300,()=>ageCard(0,0,Math.floor(a+1e-6),.78),0,1+.05*pulse(t,TB3+.5,.5));});
 LOG={sc:'B3',c,a,e,l};
 if(t<q2.now-.1){T1(t,TB3+.3,['ONLY ONE HAS STARTED'],92);if(t>q2.by-.1)T1(t,q2.by-.1,[['BY 35: ABOUT £31,000',HLO]],88,1000,216)}
 else if(t<q2.but-.1){T1(t,q2.now-.1,['NOW THEY BOTH PAY IN'],92);T1(t,q2.both-.1,[['EXACTLY THE SAME',HLO]],88,1000,216)}else{T1(t,q2.but-.1,[['WATCH THE GAP',HLO]],104,960,120)}}
ev(TB3,'whoosh');ev(q2.go,'pop',.6);for(const [a,b] of MOV)for(let x=a;x<b;x+=.13)ev(x,'thud',.17);ev(q2.fr,'pop',.7);ev(q2.to,'chime',.4);ev(q2.joins-.3,'whoosh',.6);for(let i=0;i<5;i++)ev(q2.from+.9+i*.55,'paper',1.4);ev(q2.gap,'pop',.6);ev(q2.fo+.3,'pop',.6);ev(q2.ef+.2,'pop',.6);ev(q2.near+.3,'chime',.8);
// ================= C  what is inside the gap =================
const q3=Q(3,{so:'so',in:'inside',gap:'gap',lets:"let's",turn:'turn',every:'every',her:'her',ten:'ten',or:'orange',lift:'lift',out:'out',left:'left',hun:'hundred',ss:'sixty-six',very:'very',same:'same',his:'his',so2:['so',2],whole:'whole',ten2:['ten',2],early:'early',ev:'everything',grew:'grew',fr:'twenty-four',went:'went',by:'by',tt:'thirty-five',to:'thirty-one',then:'then',noth:'nothing',fo:'fifty-one',ef:'eighty-four',and:['and',4],tn:'thirty-nine',thats:"that's",near:'nearly',six:'six',pound:'pound'});
const NB=Math.round(L30),NE=Math.round(E40),TC2=q3.fr-.5;
function sC(t){bg(t,[640,520,430,SKY],[1330,560,400,WARM]);ground(862);const c={};const mv=io(P(t,q3.lift,1.9)),dn=P(t,q3.whole-.15,.32),dx=(XR-XL)*mv,dy=-22*Math.sin(Math.min(1,mv)*Math.PI)-30*io(P(t,q3.lift,.5))*(1-dn*dn);
 cam(t,W.s3[0],TC2+.5,()=>{const w=P(t,q3.turn-.1,q3.or-q3.turn);
 alpha(1,()=>gapBox(XR,GY,NB,NE,{t}));const a=wall(XL,GY,NB),b=wall(XR,GY,NB);c.l=a.bb;c.r=b.bb;
 const o=wall(XL,GY,NE,{from:NB,k:i=>(i-NB)/(NE-NB)<w?'bo':'bb',f:i=>[dx,dy]});c.o=o.bo||0;
 folk(t,'f65',235,GY+8,400);folk(t,'m65',1690,GY+8,400,{flip:true});
 // the level line
 const lk=out(P(t,q3.left,.6))*(1-P(t,q3.whole-.2,.3)),ly=GY-WR(NB)*W70*ST-(W70*BR-W70*ST);if(lk>0){X.save();X.strokeStyle=INK;X.lineWidth=6;X.setLineDash([22,14]);X.beginPath();X.moveTo(330,ly-8);X.lineTo(330+1250*lk,ly-8);X.stroke();X.restore()}
 ptag(t,W.s3[0]+.5,XL,930,440,90,[[t>q3.left?'166 BUNDLES':comma(F.Y[40]),66,A,BLT]],{r:-.012,p:q3.ss});ptag(t,W.s3[0]+.6,XR,930,440,90,[[t>q3.left?'166 BUNDLES':comma(F.Y[30]),66,A,BLT]],{r:.012,s:5,p:q3.same});
 if(t<q3.lift+.2)alpha(1-P(t,q3.lift-.1,.3),()=>ptag(t,W.s3[0]+.7,XR,418,470,96,[['GAP '+comma(F.gap),66,A,ORT]],{r:.008,s:3,p:q3.gap}));
 ptag(t,q3.whole+.1,XR,418,500,132,[[comma(F.gap),76,A,ORT],['her first ten years, grown',28,I,FOOT]],{r:-.01,s:8,p:q3.grew});
 alpha(1-P(t,q3.whole-.4,.2),()=>stk(t,q3.very-.05,'THE SAME PILE',640,ly-60,48,{c:GRN}))});
 LOG={sc:'C',c,mv};
 if(t<q3.turn-.2)T1(t,W.s3[0]+.3,[['WHAT’S INSIDE THE GAP?',HLO]],104,1000,120);else if(t<q3.lift-.1){T1(t,q3.turn-.2,['ORANGE = MONEY FROM'],88);T1(t,q3.turn-.1,[['HER FIRST TEN YEARS',HLO]],92,1000,214)}
 else if(t<q3.left-.2)T1(t,q3.lift-.1,[['LIFT THEM OUT',HLO]],100,1000,92);else if(t<q3.whole-.2)T1(t,q3.left-.2,['TAKE THEM AWAY, AND',['BOTH PILES MATCH',HLG]],78,1000,92);else T1(t,q3.whole-.15,['THE WHOLE GAP IS',['TEN EARLY YEARS, GROWN',HLO]],90)}
ev(W.s3[0],'whoosh');for(let i=0;i<14;i++)ev(q3.turn+i*(q3.or-q3.turn)/14,'tick',.6);ev(q3.or,'chime',.5);ev(q3.lift,'whoosh',.9);ev(q3.left+.1,'marker',.9);ev(q3.very,'pop',.7);ev(q3.whole+.15,'thud',1);ev(q3.whole+.2,'pop',.5);
// ---- C2  the same 24 bundles, ten years at a time
const JX=[270,615,960,1305,1650],JA=[q3.fr-.2,q3.to-.7,q3.fo-.7,q3.ef-.6,q3.tn-1.1],JB=[q3.fr+.7,q3.to+.2,q3.fo+.4,q3.ef+.5,q3.tn+.5];
function sC2(t){bg(t,[1500,520,420,WARM]);ground(850);const c=[];cam(t,TC2,W.s3[1]+.4,()=>{F.alone.forEach((v,i)=>{const n=v/1000,k=P(t,JA[i],JB[i]-JA[i]);if(k<=0)return;const N=i==0?24*k:mix(F.alone[i-1]/1000,n,k)*1;const r=wall(JX[i],870,k>=1?n:N,{w:66,per:4,k:()=>'bo',fall:k<1?6:0});c[i]=r.bo;
  const top=870-WR(k>=1?n:N,4)*66*ST-24;tag(JX[i],top-52,i==4?330:290,76,[[comma(i==0?Math.round(24*k)*1000:(k>=1?v:N*1000)),i==4?60:52,A,i==4?ORT:INK]],{r:[-.012,.01,-.01,.012,-.01][i],s:i+2});
  stk(t,JA[i]+.1,['PAID IN','AT 35','AT 45','AT 55','AT 65'][i],JX[i],925,44,{f:O,w:600,p:i==4?q3.tn:0});
  if(i>0){const f=1+.12*Math.sin(t*3-i);at((JX[i]+JX[i-1])/2+(4),820,()=>arrow(-22,0,26,0,1,ORT,0),0,f)}});
 // £1 in, £5.78 back
 const y=430,x0=300,k=P(t,q3.near-.1,.2);if(k>0){pop(t,q3.near-.1,s=>at(x0,y,()=>X.drawImage(FACE.grn,-52,-52,104,104),0,s));if(t>q3.near+.2)arrow(x0+75,y,x0+145,y,P(t,q3.near+.2,.3),INK,0);for(let i=0;i<6;i++)pop(t,q3.six-.1+i*.13,s=>at(x0+220+i*98,y+4*Math.sin(t*3+i),()=>{if(i==5){alpha(.25,()=>X.drawImage(FACE.grn,-52,-52,104,104));X.beginPath();X.rect(-52,-60,104*(F.gap/24000-5),120);X.clip()}X.drawImage(FACE.grn,-52,-52,104,104)},0,s))}});
 LOG={sc:'C2',c};
 if(t<q3.then-.1){T1(t,TC2+.25,[['24 BUNDLES WENT IN',HLO]],108,1000,130);hnd(t,q3.fr+.3,'120 payments of £200, from 25 to 35',1000,250,60)}else if(t<q3.thats-.1){T1(t,q3.then-.1,['NOTHING ADDED AFTER 35'],100,960,120);T1(t,q3.fo-.1,[['LEFT TO GROW',HLO]],100,960,238)}else{T1(t,q3.thats-.1,['FOR EVERY £1 PAID IN'],96,960,120);T1(t,q3.near,[['NEARLY £6 BACK',HLO]],110,960,240)}}
ev(TC2,'whoosh');JA.forEach((a,i)=>{for(let x=a;x<JB[i];x+=.12)ev(x,'thud',.22);ev(JB[i],'pop',.6)});for(let i=0;i<6;i++)ev(q3.six-.1+i*.13,'clink',1);ev(q3.near,'pop',.5);
// ================= D  growth earns growth =================
const q4=Q(4,{how:'how',bec:'because',gr:'growth',earns:'earns',gr2:['growth',2],in:'in',first:'first',year:'year',adds:'adds',fs:'fifty-six',coup:'couple',coins:'coins',but:'but',stays:'stays',pot:'pot',next:'next',little:'little',and:'and',little2:['little',2],by:'by',fort:'fortieth',adds2:['adds',2],fourt:'fourteen',one:['one',1],its:"it's",same:'same',five:'five',just:['just',2],much:'much',big:'bigger',and2:['and',2],twist:'twist',start:'start',one2:['one',2],late:'later',ts:'twenty-six',isnt:"isn't",tiny:'tiny',drops:'drops',its3:["it's",3],giant:'giant',last:'last',sev:'seventeen',less:'less',sf:'sixty-five'});
const TD2=q4.stays-.5,TD3=q4.and2-.35;
function sD1(t){bg(t,[600,560,430,WARM]);ground(900);let n=0;cam(t,W.s4[0],TD2+.5,()=>{const lift=8*Math.sin(t*1.6);
 pop(t,W.s4[0]+.35,k=>at(600,905+lift,()=>sprite('hands',0,0,510,{}),.006*Math.sin(t*1.3),k));
 n=Math.floor(lin(t,[[q4.adds-.1,0],[q4.fs+.55,56.01]]));if(n>0){heapC(600,788+lift,n,740,460,53);glints(t,600,788+lift,Math.max(n,20),740,460);if(n<56)for(let j=0;j<6;j++){const u=(t*2+j/6)%1;coin(600+(rnd(j+Math.floor(t*2+j/6)*13)()-.5)*120,mix(390,700,u*u),44,Math.floor(t*15+j)%8)}}
 if(t<q4.in-.1){const s=['£','GROWS','£','GROWS'];for(let j=0;j<5;j++){const a=t*.9+j*1.2566;at(1390+330*Math.cos(a),610+185*Math.sin(a),()=>X.drawImage(FACE.grn,-48,-48,96,96),.2*Math.sin(a),out(P(t,q4.bec+j*.1,.3)))}stk(t,q4.gr2-.1,'AND AROUND AGAIN',1390,610,46,{c:GRN})}
 ptag(t,q4.first-.1,1390,480,620,110,[['£2,400 PAID IN',70]],{r:-.01});ptag(t,q4.fs-.2,1390,640,620,150,[['+ £'+n+' GROWTH',84,A,DGRN],['1 coin = £1',28,I,FOOT]],{r:.012,s:7,p:q4.coins})});
 LOG={sc:'D1',n};if(t<q4.in-.1){T1(t,W.s4[0]+.25,['HOW DOES MONEY DO THAT?'],100,1000,120);T1(t,q4.gr-.1,[['GROWTH EARNS GROWTH',HLG]],110,1000,244)}else T1(t,q4.in-.1,['YEAR 1:',['A COUPLE OF HANDFULS',HLG]],100,1000,130)}
ev(W.s4[0],'whoosh');ev(W.s4[0]+.4,'pop',.5);ev(q4.bec,'whoosh',.5);ev(q4.gr2,'pop',.6);ev(q4.first,'pop',.5);for(let a=q4.adds;a<q4.fs+.5;a+=.05)ev(a,'clink',.6);ev(q4.fs,'pop',.6);
// ---- D2  growth added each year, all forty, to scale
const CX=i=>150+i*39.5,CB=850,GH=470/F.g[39]; // px per £
const YA=i=>i==0?q4.stays-.1:i==1?q4.next-.1:i==2?q4.little2-.1:mix(q4.by-.35,q4.fourt-.15,Math.pow((i-3)/36,.8));
function strip(x,w,y,h,c1,c2){if(h<.5)return;X.fillStyle='#0f121833';X.fillRect(x+5,y+4,w,h-2);X.fillStyle=c1;X.fillRect(x,y,w,h);if(h>10){X.fillStyle='#ffffff30';X.fillRect(x+3,y+3,5,h-3);X.fillStyle=c2;X.fillRect(x+w-5,y,5,h)}}
function sD2(t){bg(t,[1450,520,420,'rgba(80,200,140,.34)']);ground(CB);let n=0;cam(t,TD2,TD3+.5,()=>{for(let i=0;i<40;i++){const k=back(P(t,YA(i),.25));if(k<=0)continue;n++;const h=F.g[i]*GH;strip(CX(i),33,CB-h*k,h*k,'#2f9d63','#1F7A4F');if(n>=40||t>q4.fourt){const g=1-Math.abs(i-(((t-q4.fourt)%2.2)/2.2*52-6))/4;if(g>0){X.fillStyle=`rgba(225,255,235,${.6*g})`;X.fillRect(CX(i),CB-h*k,33,h*k)}}if(h<10){X.fillStyle=DGRN;X.fillRect(CX(i),CB-Math.max(3,h),33,Math.max(3,h))}}
 const j=Math.max(0,n-1),v=F.g[j];
 if(n>0&&n<4){const x=CX(j)+16;for(let i=0;i<n;i++)ptag(t,YA(i),CX(i)+16+150+i*330,CB-190-i*0,300,84,[['YEAR '+(i+1)+': +£'+Math.round(F.g[i]),44,A,DGRN]],{r:i%2?.012:-.012,s:i+3});for(let i=0;i<n;i++)arrow(CX(i)+16+110+i*330,CB-142,CX(i)+18,CB-14,P(t,YA(i)+.15,.3),INK,0)}
 else{ptag(t,YA(0),320,CB-190,320,84,[['YEAR 1: +£56',46,A,DGRN]],{r:-.012,s:3});arrow(290,CB-142,CX(0)+18,CB-14,1,INK,0)}
 if(n>=4){const y=CB-v*GH,tx=Math.min(CX(j)-60,1430);tag(clamp(tx,480,1400),Math.max(332,y-20),430,84,[['YEAR '+n+': +'+comma(v),48,A,DGRN]],{r:.008,s:9})}
 stk(t,q4.one-.1,'ABOUT 265 TIMES YEAR 1',732,634,44,{c:GRN,p:q4.one+.9});stk(t,q4.its-.05,'THE SAME 5%',760,560,54,{c:INK,fg:'#fff',p:q4.five});
 if(t>q4.much-.2){ptag(t,q4.much-.2,440,475,400,84,[['5% OF A SMALL PILE',42]],{r:-.01,s:5});ptag(t,q4.big-.1,945,440,400,84,[['5% OF A BIG PILE',46,A,DGRN]],{r:.01,s:6});}
 for(const [i,s] of[[0,'YEAR 1'],[9,'YEAR 10'],[19,'YEAR 20'],[29,'YEAR 30'],[39,'YEAR 40']])if(t>YA(i))stk(t,YA(i)+.05,s,CX(i)+17,900,30,{f:O,w:600})});
 LOG={sc:'D2',n,v:F.g[Math.max(0,n-1)]};if(t<q4.by-.2){T1(t,TD2+.25,['GROWTH ADDED EACH YEAR'],96,1000,120);hnd(t,TD2+.8,'it stays in the pot, so there’s more to grow',1000,226,56)}else T1(t,q4.by-.15,['YEAR 40 ADDS',[comma(F.g[39])+' ON ITS OWN',HLG]],96,960,112)}
ev(TD2,'whoosh');for(let i=0;i<40;i++)ev(YA(i),i<3?'pop':'tick',i<3?.6:.55);ev(q4.fourt+.1,'thud',.8);ev(q4.one,'chime',.7);ev(q4.its,'pop',.6);ev(q4.much-.1,'pop',.5);ev(q4.big,'pop',.6);
// ---- D3  start a year later: the last year drops off
const SH=430/(F.Y[40]-F.Y[39]),CX3=i=>120+i*37.5,PX3=120+40*37.5+4;
function sD3(t){bg(t,[1500,520,420,'rgba(198,58,43,.16)']);ground(CB);const s=io(P(t,q4.one2-.1,q4.ts-q4.one2+.4)),f=P(t,q4.giant-.35,1.5);let fell=0;cam(t,TD3,W.s4[1]+.4,()=>{
 for(let i=0;i<40;i++){const g=F.g[i]*SH,p=2400*SH,x=CX3(i)+37.5*s,h=g+p,L=i==39;const hi=i==0?1+.0*0:1;const d=()=>{strip(0,31,-p,p,'#178AFD','#0F4E8C');strip(0,31,-h,g,L&&s>.6?'#C63A2B':'#2f9d63',L&&s>.6?'#7d1f15':'#1F7A4F')};if(!L||f<=0)at(x,CB,d);else if(f<1){fell=1;const u=f*f;at(x+31+80*u,CB+620*Math.pow(Math.max(0,f-.35),2)*2,()=>{X.translate(-31,0);d()},1.35*u)}}
 if(s>.02){X.save();X.globalAlpha=s;X.setLineDash([9,7]);X.lineWidth=4;X.strokeStyle=INK;X.strokeRect(CX3(0),CB-2400*SH-4,31,2400*SH);X.restore()}
 X.fillStyle=INK;X.save();sh(8,4);X.fillRect(PX3-1,330,9,CB-330+30);X.restore();stk(t,TD3+.5,'AGE 65',PX3+2,330,44,{c:INK,fg:'#fff'});stk(t,TD3+.45,s>.5?'START AT 26':'START AT 25',CX3(0)+95,905,40,{f:O,w:600,c:s>.5?ORG:CARD,p:q4.ts});
 if(t>q4.isnt&&t<q4.its3){ptag(t,q4.isnt,360,560,400,110,[['YEAR 1 IS STILL HERE',44],['just a year later',27,I,FOOT]],{r:-.012,p:q4.tiny});arrow(330,620,CX3(1)+16,CB-2400*SH-16,P(t,q4.tiny-.2,.35),INK,0)}
 ptag(t,q4.giant,1200,390,480,96,[['THE LAST YEAR IS GONE',50,A,RED]],{r:.01,s:6});
 ptag(t,q4.sev-.15,600,520,640,150,[['£17,191 LESS AT 65',80,A,RED],['£14,791 of growth + £2,400 of payments',28,I,FOOT]],{r:-.01,s:8,p:q4.less});
 for(const [c,l,x] of[['#178AFD','PAID IN THAT YEAR',640],['#2f9d63','GROWTH THAT YEAR',1010]])pop(t,TD3+.7,k=>at(x,905,()=>{X.fillStyle=c;X.fillRect(-150,-14,28,28);txt(l,-110,1,30,O,INK,'left',600)},0,k))});
 LOG={sc:'D3',s,f};if(t<q4.giant-.2){T1(t,TD3+.25,['START ONE YEAR LATER'],100,960,116);T1(t,q4.isnt,[['WHICH YEAR DROPS OFF?',HLO]],96,960,232)}else T1(t,q4.giant-.15,['IT’S THE LAST ONE,',['THE BIGGEST OF ALL',HLO]],100,960,116)}
ev(TD3,'whoosh');for(let i=0;i<6;i++)ev(q4.one2+i*.28,'tick',.7);ev(q4.tiny-.1,'marker',.6);ev(q4.giant-.2,'whoosh',.9);ev(q4.last+.5,'thud',.9);ev(q4.sev-.1,'pop',.9);
// ================= E  the one who stopped =================
const q5=Q(5,{now:'now',race:'race',say:'say',stops:'stops',tt:'thirty-five',ten:'ten',years:'years',noth:'nothing',ever:'ever',late:'late',pays:'pays',full:'full',thirty:'thirty',so:'so',fr:'twenty-four',st:'seventy-two',three:'three',much:'much',and:'and',sf:'sixty-five',tn:'thirty-nine',ss:'sixty-six',win:'win',but:'but',three2:['three',2],only:'only',fifth:'fifth',big:'bigger'});
function sE(t){bg(t,[640,520,430,WARM],[1330,560,400,SKY]);ground(862);const c={};const k=io(P(t,q5.sf-.2,q5.tn-q5.sf+.4)),e0=24*P(t,q5.race-.2,q5.years-q5.race),l0=72*P(t,q5.late-.1,q5.full-q5.late+1),g=k>0,e=g?mix(24,F.gap/1000,k):e0,l=g?mix(72,L30,k):l0,mv=(k>0&&k<1)||(e0<24&&e0>0)||(l0<72&&l0>0);cam(t,W.s5[0],W.s5[1]+.4,()=>{
 const fk=t>q5.fifth-.4;if(fk)alpha(P(t,q5.fifth-.4,.3),()=>gapBox(XL,GY,Math.round(F.gap/1000),NB,{t,c:BLT,fill:'rgba(23,138,253,.12)'}));
 const a=wall(XL,GY,e,{k:()=>'bo',fall:mv?8:0}),b=wall(XR,GY,l,{fall:mv?8:0});c.e=a.bo||0;c.l=b.bb||0;
 const age=k>0?65:35;folk(t,aged(AF,k>0?age:35),235,GY+8,400);folk(t,aged(AM,k>0?age:35),1690,GY+8,400,{flip:true});
 if(k>0){for(const [x,n,s] of[[XL,24,'PAID IN'],[XR,72,'PAID IN']]){const y=GY-WR(n)*W70*ST-10;X.save();X.strokeStyle=INK;X.lineWidth=6;X.setLineDash([18,12]);X.beginPath();X.moveTo(x-300,y);X.lineTo(x+300,y);X.stroke();X.restore();stk(t,q5.sf,'PAID IN: '+comma(n*1000),x,n==24?GY-22:y+34,31,{f:O,w:600})}}
 stk(t,q5.stops-.1,'STOPS AT 35',235,440,42,{c:ORG,r:-.03,p:q5.noth});stk(t,q5.pays-.1,'PAYS FOR 30 YEARS',1690,440,36,{c:'#96CAFF',r:.03});
 const f=(x,o,a0,v,i,col,s)=>ptag(t,a0,x,930,470,90,[[k>=1?comma(v):(k>0?'+ GROWTH':comma(Math.round(i)*1000)+' PAID IN'),k>0?70:58,A,col]],{r:o,s,p:s==3?q5.tn:q5.ss});f(XL,-.012,q5.race,F.gap,e,ORT,3);f(XR,.012,q5.late,F.Y[30],l,BLT,5);
 if(k>0)pop(t,q5.sf-.2,z=>at(955,430,()=>ageCard(0,0,65,.7),0,z));
 if(t>q5.noth&&k<=0)hnd(t,q5.noth,'then £0 a month',XL,700,64,-.02,ORT)});
 LOG={sc:'E',c,k,e0,l0};
 if(t<q5.so-.1){T1(t,W.s5[0]+.25,['A STRANGE RACE'],104,1000,116);if(t>q5.stops)T1(t,q5.stops,[['10 YEARS OF PAYMENTS, OR 30?',HLO]],78,1000,222)}else if(t<q5.sf-.3)T1(t,q5.so-.1,['24 BUNDLES IN, AGAINST 72',['3 TIMES AS MUCH',HLO]],92);else if(t<q5.but-.1){T1(t,q5.sf-.3,['BOTH AT 65'],96,1000,112);if(t>q5.win-1.6)T1(t,q5.win-1.6,[['30 YEARS STILL WINS',HLG]],92,1000,218)}else T1(t,q5.but-.1,['3 TIMES THE MONEY IN,',['ONLY A FIFTH MORE OUT',HLO]],92)}
ev(W.s5[0],'whoosh');ev(q5.stops,'pop',.7);for(let i=0;i<24;i++)ev(q5.race-.1+i*(q5.years-q5.race)/24,'thud',.25);ev(q5.noth,'marker',.7);for(let i=0;i<18;i++)ev(q5.late+i*.14,'thud',.25);ev(q5.pays,'pop',.6);ev(q5.three,'chime',.5);for(let i=0;i<14;i++)ev(q5.sf-.1+i*.16,'thud',.22);ev(q5.ss+.3,'pop',.7);ev(q5.win-1.5,'marker',.5);ev(q5.fifth-.3,'marker',.9);
// ================= F  catching up =================
const q6=Q(6,{so:'so',catch:'catch',reach:'reach',three:'three',five:'five',from:'from',tt:'thirty-five',two:'two',wont:"won't",takes:'takes',three2:['three',2],ss:'sixty-seven',thats:"that's",hun:['hundred',4],more:'more',every:'every',thirty:'thirty',total:'total',early:'early',ns:'ninety-six',catching:'catching',ttw:'thirty-two',money:'money',job:'job',time:'time'});
const TF2=q6.total-.6;
const sp=(p,j)=>{const c=j%5,r=Math.floor(j/5);return [p+(c-2)*148,470+r*92]};
function note(j,x,y,t,o){at(x,y,()=>{const v=j<18?20:j==18?5:2,c=o?'#FFC277':'#CBE3FB';if(v==2)X.drawImage(FACE.two,-42,-42,84,84);else slipN(0,0,v==5?116:134,v==5?68:76,'£'+v,c,{s:j%5+2,fg:o?'#6b2d00':BLT})},.02*((j*7)%5-2)/2+.01*Math.sin(t*2+j))}
function sF(t){if(!FACE.two)face('two','#fff','#c3cad0','#5b6268','£2');bg(t,[480,560,400,SKY],[1420,560,420,WARM]);let a=0,b=0;cam(t,W.s6[0],TF2+.5,()=>{
 for(const [x,s,c,q,p] of[[440,'FROM 25','£200 A MONTH',q6.reach-.2,0],[1480,'FROM 35',t>q6.ss-.3?'£367 A MONTH':'£200 A MONTH',q6.from-.1,1]]){pop(t,q-.2,k=>at(x,610,()=>{pc(0,0,770,430,p?'#4a2f16':'#16395c',p+5,12,5)},0,k));ptag(t,q,x,890,480,120,[[c,68,A,p?ORT:BLT],[s,28,I,FOOT]],{r:p?.01:-.01,s:3+p*3,p:p?q6.ss:0})}
 for(let j=0;j<10;j++){const d=drop(t,q6.reach+.1+j*.09,.3);if(d){a++;const [x,y]=sp(440,j);alpha(d[1],()=>note(j,x,y+d[0]*.3,t,0))}}
 for(let j=0;j<20;j++){const d=drop(t,j<10?q6.two-.1+j*.09:q6.takes+.1+(j-10)*.14,.3);if(d){b++;const [x,y]=sp(1480,j),pu=j>9?1+.09*Math.max(0,Math.sin((t-q6.thats)*4-j*.5))*P(t,q6.thats,.2)*(1-P(t,q6.thirty+.6,.3)):1;alpha(d[1],()=>at(x,y+d[0]*.3,()=>note(j,0,0,t,j>9),0,pu))}}
 if(t>q6.wont-.1&&t<q6.takes)stk(t,q6.wont-.1,'NOT ENOUGH',1480,700,70,{c:CARD,fg:RED,r:-.05});
 stk(t,q6.hun-.1,'+£167',960,610,64,{c:ORG,r:-.03,p:q6.more});stk(t,q6.every-.1,'EVERY MONTH',960,700,38,{c:INK,fg:'#fff'});stk(t,q6.thirty-.1,'FOR 30 YEARS',960,770,38,{c:INK,fg:'#fff'})});
 LOG={sc:'F',a,b};T1(t,W.s6[0]+.25,['CATCHING UP FROM 35'],100,1000,116);if(t>q6.three-.1)T1(t,q6.three-.1,[['TO REACH THE SAME £305,204',HLO]],84,1000,230)}
ev(W.s6[0],'whoosh');for(let j=0;j<10;j++){ev(q6.reach+.3+j*.09,'paper',1.2);ev(q6.two+.1+j*.09,'paper',1.2);ev(q6.takes+.35+j*.14,'paper',1.6)}ev(q6.wont,'thud',.7);ev(q6.ss,'pop',.7);ev(q6.hun,'chime',.6);ev(q6.every,'pop',.5);ev(q6.thirty,'pop',.5);
// ---- F2  totals paid in
function sF2(t){bg(t,[640,560,400,SKY],[1330,560,400,WARM]);ground(862);let a={},b={};cam(t,TF2,W.s6[1]+.4,()=>{
 const n=96*P(t,q6.early-.1,1.3),m=132*P(t,q6.catching-.1,1.5);a=wall(XL,GY,n,{fall:n<96?8:0});b=wall(XR,GY,m,{k:i=>i<96?'bb':'bo',fall:m<132?8:0});
 folk(t,'f65',235,GY+8,400);folk(t,'m65',1690,GY+8,400,{flip:true});ptag(t,q6.early,XL,930,480,90,[[comma(Math.round(n)*1000)+' PAID IN',58,A,BLT]],{r:-.012,p:q6.ns});ptag(t,q6.catching,XR,930,480,90,[[(m>=132?comma(F.catchTot):comma(Math.round(m)*1000))+' PAID IN',58,A,ORT]],{r:.012,s:5,p:q6.ttw});
 if(t>q6.ttw+.2)ptag(t,q6.ttw+.3,XR,520,400,84,[['£36,018 MORE',54,A,ORT]],{r:-.015,s:3});
 pop(t,q6.time-.9,k=>{at(XL,GY-WR(96)*W70*ST-14,()=>sprite('glass',0,0,300,{r:.02*Math.sin(t*2)}),0,k)});stk(t,q6.time-.1,'+ 10 YEARS',XL+215,520,46,{c:GRN,r:.03})});
 LOG={sc:'F2',a:a.bb||0,b:(b.bb||0)+(b.bo||0)};if(t<q6.money-.1)T1(t,TF2+.25,['TOTAL PAID IN, FOR THE',['SAME £305,204 AT 65',HLO]],92);else T1(t,q6.money-.1,['HIS EXTRA MONEY DOES',['THE JOB HER TIME DID',HLG]],92)}
ev(TF2,'whoosh');for(let i=0;i<9;i++)ev(q6.early+i*.14,'thud',.25);for(let i=0;i<11;i++)ev(q6.catching+i*.14,'thud',.25);ev(q6.ttw+.35,'pop',.7);ev(q6.time-.8,'thud',.6);ev(q6.time,'chime',.6);
// ================= G  any starting age =================
const q7=Q(7,{of:'of',plenty:'plenty',cant:"can't",tf:'twenty-five',rent:'rent',child:'children',debts:'debts',nob:"nobody's",fault:'fault',but:'but',slide:'slide',start:'start',start2:['start',2],along:['along',2],start3:['start',3],ff:'forty-five',fe:'forty-eight',paid:'paid',grows:'grows',et:'eighty-two',look:['look',2],or:'orange',even:'even',first:'first',more:'more',last:'last',ten2:['ten',2],so:'so',fair:'fair',some:"somebody",tf2:['twenty-five',2],now:'now',ag:'against',late:'later',any:'any',age:'age'});
const TG2=q7.but-.4;
function sG1(t){bg(t,[960,540,430,WARM]);ground(850);cam(t,W.s7[0],TG2+.5,()=>{folk(t,'f25',760,900,500);pop(t,W.s7[0]+.7,s=>folk(t,'m35',1010,900,500,{s,flip:true}));
 [['house',330,q7.rent,330,'RENT'],['basket',1370,q7.child,300,'CHILDREN TO FEED'],['letter',1690,q7.debts,270,'DEBTS']].forEach(([s,x,a,h,l],i)=>{const d=drop(t,a-.35);if(d)at(x,880+d[0],()=>alpha(d[1],()=>sprx(s,0,0,h,{r:.012*Math.sin(t*1.8+i),shadow:1})));stk(t,a,l,x,935,40,{r:[.012,-.012,.012][i]})})});
 LOG={sc:'G1'};T1(t,W.s7[0]+.25,['NOT EVERYONE CAN START AT 25'],96,1010,120);if(t>q7.nob-.1)T1(t,q7.nob-.1,[['THAT’S NOBODY’S FAULT',HLG]],100,1010,240)}
ev(W.s7[0],'whoosh');ev(W.s7[0]+.75,'pop',.5);for(const a of[q7.rent,q7.child,q7.debts]){ev(a-.02,'thud',.6);ev(a+.05,'pop',.4)}ev(q7.nob,'marker',.6);
const RX=a=>300+(a-25)*33,GX=1130,RB=830;
function ruler(t,y){pc((RX(25)+RX(65))/2,y,RX(65)-RX(25)+90,64,'#D9BE8E',12,8,3);for(let a=25;a<=65;a++){X.fillStyle=INK;const m=a%10==5;X.fillRect(RX(a)-(m?2.5:1.2),y-32,m?5:2.4,m?26:14)}for(const a of[25,35,45,55,65])txt(''+a,RX(a),y+12,34,O,INK,'center',600)}
const SA=t=>kf(t,[[q7.slide-.1,25],[q7.along+1.1,45],[q7.so,45],[q7.tf2-.2,45],[q7.now-.3,30],[q7.now+.4,30],[q7.late+.2,40],[q7.any,40],[q7.age+.9,33]]);
function sG2(t){bg(t,[1130,480,420,SKY]);ground(RB-6);const s0=SA(t),s=Math.round(s0),y=65-s,tot=F.Y[y],bl=F.Y[y-10],c={};cam(t,TG2,W.s7[1]+.4,()=>{ruler(t,905);
 const nb=Math.round(bl/1000),N=Math.round(tot/1000);const r=wall(GX,RB,N,{k:i=>i<nb?'bb':'bo'});c.b=r.bb||0;c.o=r.bo||0;
 const mx=RX(s0);X.save();X.fillStyle='#FF8A1F66';X.fillRect(mx,873,Math.min(330,RX(65)-mx),64);X.restore();X.fillStyle=RED;X.beginPath();X.moveTo(mx,878);X.lineTo(mx-22,842);X.lineTo(mx+22,842);X.fill();
 if(s>=41&&0){}
 ptag(t,TG2+.3,430,500,460,110,[['START AT '+s,78,A,ORT]],{r:-.012,p:q7.ff});ptag(t,q7.fe-1.1,430,620,460,84,[[comma(y*2400)+' PAID IN',50]],{r:.01,s:4,p:q7.fe});ptag(t,TG2+.6,430,730,460,100,[[comma(tot)+' AT 65',62,A,BLT]],{r:-.008,s:6,p:q7.et});
 const ty=RB-WH(N)-30;if(t>q7.or-.15){ptag(t,q7.or-.1,1640,t<q7.so?640:560,430,100,[[comma(tot-bl),56,A,ORT],['from the first ten years',26,I,FOOT]],{r:.01,s:8,p:q7.first});ptag(t,q7.last-.2,1640,t<q7.so?765:690,430,100,[[comma(bl),56,A,BLT],[y==20?'from the last ten years':'from the years after that',26,I,FOOT]],{r:-.01,s:9,p:q7.last})}});
 LOG={sc:'G2',c,s};if(t<q7.start3-.1)T1(t,TG2+.25,['SLIDE THE START ALONG'],92,1000,104);else if(t<q7.or-.2){T1(t,q7.start3-.1,['EVEN FROM 45'],100,1000,112);T1(t,q7.grows-.1,[['IT STILL GROWS',HLG]],100,1000,230)}else if(t<q7.so-.1){T1(t,q7.or-.2,['ORANGE: THE FIRST TEN YEARS'],88,1000,112);T1(t,q7.more-.1,[['STILL THE BIGGER PART',HLO]],100,1000,226)}
 else T1(t,q7.so-.05,[t<q7.now-.2?'THE FAIR COMPARISON':'STARTING NOW, OR LATER'],92,1000,104)}
ev(TG2,'whoosh');for(let i=0;i<20;i++)ev(q7.slide+i*(q7.along+1-q7.slide)/20,'tick',.7);ev(q7.fe-1,'pop',.5);ev(q7.et,'chime',.5);ev(q7.or-.05,'pop',.7);ev(q7.last-.15,'pop',.6);for(let i=0;i<14;i++)ev(q7.tf2+i*.12,'tick',.6);for(let i=0;i<8;i++)ev(q7.now+.5+i*.13,'tick',.6);ev(q7.age,'chime',.5);
// ================= H  the honest limits =================
const q8=Q(8,{now:'now',hon:'honest',lim:'limits',real:'real',grow:'grow',neat:'neat',line:'line',fall:'fall',some:'sometimes',years:'years',and:'and',five:'five',only:'only',ex:'example',three:'three',sn:'sixty-nine',seven:'seven',eo:'eighty-one',pat:'pattern',size:'size',these:'these',fut:'future',if:'if',rise:'rise',two:['two',2],three2:['three',2],forty:'forty',buys:'buys',what:'what',te:'thirty-eight',today:'today',and2:['and',5],cash:'cash',buf:'buffer',exp:'expensive',debts:'debts',usu:'usually',first:'first'});
const TH2=q8.and-.4,TH3=q8.these-.4,TH4=q8.and2-.4;
const WOB=(()=>{const r=rnd(17);r();let v=0;const L=[0];for(let i=1;i<=80;i++){let d=.021+(r()-.5)*.085;if(i>22&&i<30)d=-.05;if(i>52&&i<58)d=-.075;v=Math.max(0,v+d);L.push(v)}const m=L[80];return L.map(q=>q/m)})();
function sH1(t){bg(t,[960,560,440,SKY]);const x0=330,x1=1590,yb=850,H=520;cam(t,W.s8[0],TH2+.5,()=>{pc(960,585,1420,640,CARD,14,14,5);X.strokeStyle='#0f121822';X.lineWidth=2;for(let i=1;i<6;i++){X.beginPath();X.moveTo(x0-40,yb-i*90);X.lineTo(x1+40,yb-i*90);X.stroke()}
 X.strokeStyle=INK;X.lineWidth=6;X.beginPath();X.moveTo(x0-10,yb-H-20);X.lineTo(x0-10,yb);X.lineTo(x1+50,yb);X.stroke();
 const k1=P(t,W.s8[0]+.5,1.9),k2=P(t,q8.real-.1,q8.years-q8.real+.5);X.save();X.setLineDash([20,14]);X.lineWidth=7;X.strokeStyle='#8a775c';X.beginPath();for(let i=0;i<=80*k1;i++)X.lineTo(x0+(x1-x0)*i/80,yb-H*.86*Math.pow(i/80,1.5));X.stroke();X.restore();
 X.lineWidth=11;X.lineJoin='round';X.lineCap='round';let pv=null;for(let i=1;i<=80*k2;i++){const a=[x0+(x1-x0)*(i-1)/80,yb-H*.86*WOB[i-1]],b=[x0+(x1-x0)*i/80,yb-H*.86*WOB[i]];X.strokeStyle=WOB[i]<WOB[i-1]?RED:'#178AFD';X.beginPath();X.moveTo(...a);X.lineTo(...b);X.stroke();pv=b}if(pv)X.drawImage(FACE.grn,pv[0]-34,pv[1]-34+3*Math.sin(t*6),68,68);
 stk(t,q8.neat-.1,'THE NEAT EXAMPLE',1370,775,42,{r:-.012});arrow(1420,735,1440,520,P(t,q8.neat+.1,.35),'#8a775c',0);stk(t,q8.fall-.1,'REAL LIFE FALLS TOO',1010,330,46,{c:CARD,fg:RED,r:.012,p:q8.some});if(t>q8.some)hnd(t,q8.some,'sometimes for years',1010,404,48,-.01,RED)});
 LOG={sc:'H1'};T1(t,W.s8[0]+.25,['THE HONEST LIMITS'],110,1000,130)}
ev(W.s8[0],'whoosh');ev(q8.real,'marker',1);ev(q8.fall,'thud',.7);ev(q8.neat,'pop',.4);ev(q8.some,'marker',.5);
function sH2(t){bg(t,[960,560,440,WARM]);const c=[];const D=[[400,'3%',F.g3,q8.three-.1,q8.sn+.3],[960,'5%',F.gap,TH2+.2,q8.ex-.6],[1520,'7%',F.g7,q8.seven-.2,q8.eo+.5]];cam(t,TH2,TH3+.5,()=>{D.forEach(([x,l,v,a,b],i)=>{const k=P(t,a,b-a);if(k<=0)return;const r=wall(x,GY,v/1000*k,{w:54,k:()=>'bo',fall:k<1?8:0});c[i]=r.bo;const wv=t>q8.pat&&t<TH3?1+.03*Math.sin((t-q8.pat)*6-i):1;at(x,927,()=>tag(0,0,400,86,[[k>=1?comma(v):comma(v*k),64,A,ORT]],{r:[-.012,.01,-.01][i],s:i+3}),0,wv);stk(t,a,l+' A YEAR',x,GY-WH(v/1000*k,54)-62,46,{c:i==1?ORG:CARD})})});
 LOG={sc:'H2',c};if(t<q8.pat-.1){T1(t,TH2+.25,['THE GAP, IF GROWTH'],92,960,104);T1(t,TH2+.5,[['WERE DIFFERENT',HLO]],92,960,208)}else T1(t,q8.pat-.1,['THE PATTERN HOLDS,',['THE SIZE DOESN’T',HLO]],92,960,104)}
ev(TH2,'whoosh');for(const [a,b] of[[TH2+.2,q8.ex-.6],[q8.three-.1,q8.sn+.3],[q8.seven-.2,q8.eo+.5]]){for(let x=a;x<b;x+=.14)ev(x,'thud',.2);ev(b,'pop',.5)}ev(q8.pat,'chime',.5);ev(q8.size,'marker',.5);
function sH3(t){bg(t,[620,560,420,'rgba(205,176,134,.5)'],[1400,600,360,'rgba(80,200,140,.3)']);ground(850);const k=io(P(t,q8.rise-.1,q8.buys-q8.rise-.1)),real=mix(NE,Math.round(F.real/1000),k),N=Math.round(real);let r={};cam(t,TH3,TH4+.5,()=>{alpha(P(t,q8.if,.4),()=>gapBox(XL,GY,N,NE,{t,c:'#6b5535',fill:'rgba(107,85,53,.08)'}));r=wall(XL,GY,NE,{k:i=>i<N?'bk':(i<N+14&&k<1?'bk':null),f:i=>i>=N?[0,-60*(i-N)/14,0,.55*(1-(i-N)/14)]:null});
 ptag(t,TH3+.5,XL,930,500,90,[[t>q8.what-.2?'BUYS ABOUT £138,000':'£305,204 AT 65',t>q8.what-.2?54:62]],{r:-.012,p:q8.te});
 pop(t,TH3+.7,s=>at(1400,890,()=>sprx('basket',0,0,mix(430,430*Math.cbrt(F.real/F.Y[40]),k),{r:.012*Math.sin(t*2),shadow:1}),0,s));
 if(t>q8.if-.1)at(1045,520,()=>ageCard(0,0,Math.round(40*k),.8,'YEARS'));
 stk(t,q8.two-.2,'PRICES UP 2% A YEAR',1400,400,48,{c:INK,fg:'#fff',p:q8.forty});stk(t,q8.today-.4,'IN TODAY’S MONEY',1400,935,44,{c:GRN})});
 LOG={sc:'H3',n:r.bk||0,k};T1(t,TH3+.25,['THESE ARE FUTURE POUNDS'],96,1000,112);if(t>q8.rise-.1)T1(t,q8.rise-.1,[['THEY’LL BUY LESS',HLO]],96,1000,222)}
ev(TH3,'whoosh');ev(TH3+.75,'pop',.5);for(let i=0;i<16;i++)ev(mix(q8.rise,q8.buys,i/16),'tick',.6);ev(q8.what-.1,'pop',.7);ev(q8.today-.3,'pop',.5);
function sH4(t){bg(t,[560,560,360,'rgba(80,200,140,.34)'],[1360,560,360,'rgba(198,58,43,.17)']);ground(850);let n=0;cam(t,TH4,W.s8[1]+.4,()=>{n=Math.floor(lin(t,[[TH4+.4,40],[q8.debts,330]]));jar(560,890,.82,n);if(t<q8.debts)for(let j=0;j<5;j++){const u=(t*1.8+j/5)%1;coin(560+(j-2)*34,mix(300,640,u*u),46,Math.floor(t*14+j)%8)}pop(t,TH4+.75,k=>at(1360,650,()=>card(0,0,620,-.03+.01*Math.sin(t*2)),0,k));stk(t,q8.cash-.05,'A CASH BUFFER',560,940,54,{c:GRN});stk(t,q8.exp-.05,'EXPENSIVE DEBTS',1360,900,54,{c:CARD,fg:RED})});
 LOG={sc:'H4',n};T1(t,TH4+.25,[['USUALLY COME FIRST',HLO]],116,1000,150)}
ev(TH4,'whoosh');for(let i=0;i<20;i++)ev(TH4+.4+i*.14,'clink',.6);ev(TH4+.8,'whoosh',.5);ev(q8.exp+.05,'thud',.6);ev(q8.usu,'marker',.7);
// ================= I  the comment question: the one chart, on a blackboard =================
const q9=Q(9,{now:'now',com:'comments',should:'should',teach:'teach',one:['one',2],chart:'chart',eight:'eighteen',yes:'yes',no:'no',why:'why',so:'so',same:'same',two:'two',ten:'ten',apart:'apart',fr:'twenty-four',in:['in',2],near:'nearly',tn:'thirty-nine',out:'out',whole:'whole',first:'first',ten2:['ten',2],left:'left',grow:'grow',time:'time',nob:'nobody',buy:'buy',back:'back',next:'next',pen:'pension',pot:'pot',inc:'income',sub:'subscribe',drawn:'drawn',thanks:'thanks'});
const TI2=q9.so-.45,TI3=q9.time-.4,TK=q9.next-.45,TZ=W.end[0];
function sI(t){bg(t,[960,560,440,SKY]);ground(900);let n=0;cam(t,W.s9[0],TI2+.5,()=>{const h=790,s=h/767,L=x=>960+(x-456)*s,top=990-h;sprx('board',960,990,h,{sw:.55});
 const x0=692,pw=14.2,yb=632,H=345/F.Y[40];X.strokeStyle='#efe6d3';X.lineWidth=5;X.lineCap='round';X.beginPath();X.moveTo(x0-14,yb-362);X.lineTo(x0-14,yb+3);X.lineTo(x0+41*pw,yb+3);X.stroke();
 for(let i=1;i<=40;i++){const a=W.s9[0]+.5+i*.055;if(t<a)continue;n++;const b=(i>10?F.Y[i-10]:0)*H,o=(F.Y[i]*H-b),x=x0+(i-1)*pw,j=1+.02*Math.sin(t*3-i*.25);X.fillStyle='#7cc0ff';X.fillRect(x,yb-b*j,pw-3,b*j);X.fillStyle='#ffa94d';X.fillRect(x,yb-(b+o)*j,pw-3,o*j)}
 for(const a of[25,35,45,55,65])txt(''+a,x0+(a-25)*pw+(a==25?6:-2),yb+21,25,O,'#efe6d3','center',600);
 if(t>q9.one-.1){alpha(P(t,q9.one-.1,.3),()=>{txt('first ten years',850,330,46,V,'#ffb866','center',700);txt('everything since',850,380,46,V,'#9fd0ff','center',700)})}
 stk(t,q9.yes-.1,'YES',240,520,110,{c:GRN,r:-.06+.03*Math.sin(t*3)});stk(t,q9.no-.1,'NO',1690,520,110,{c:ORG,r:.06+.03*Math.sin(t*3+1)});stk(t,q9.why-.1,'AND WHY?',1690,690,56,{c:INK,fg:'#fff',r:-.02+.02*Math.sin(t*2.4)})});
 LOG={sc:'I',n};T1(t,W.s9[0]+.25,[['TEACH THIS CHART IN SCHOOL?',HLO]],88,1010,104)}
ev(W.s9[0],'whoosh');for(let i=0;i<20;i++)ev(W.s9[0]+.55+i*.11,'tick',.5);ev(q9.yes,'pop',.8);ev(q9.no,'pop',.8);ev(q9.why,'chime',.6);
// ---- in short: the two piles again, and the orange comes home
function sI2(t){bg(t,[640,520,430,SKY],[1330,560,400,WARM]);ground(862);const k=out(P(t,TI2+.3,1.6)),c={};const wv=P(t,q9.whole-.3,.9),mv=io(P(t,q9.first-.1,1.1)),dx=(XR-XL)*mv,dy=-20*Math.sin(mv*Math.PI);cam(t,TI2,TI3+.5,()=>{gapBox(XR,GY,Math.round(L30*k),Math.round(E40*k),{t});c.l=wall(XL,GY,NB*k,{fall:k<1?10:0}).bb;c.r=wall(XR,GY,NB*k,{fall:k<1?10:0}).bb;if(k>=.999||1){const o=wall(XL,GY,NB+(NE-NB)*P(t,TI2+.9,1.2),{from:NB,k:i=>(i-NB)/(NE-NB)<wv?'bo':'bb',f:()=>[dx,dy]});c.o=(o.bo||0)+(o.bb||0)}
 folk(t,'f65',235,GY+8,400);folk(t,'m65',1690,GY+8,400,{flip:true});stk(t,q9.ten-.2,'FROM 25',235,440,42,{c:GRN,r:-.03});stk(t,q9.ten,'FROM 35',1690,440,42,{c:ORG,r:.03});
 ptag(t,q9.fr-.1,XL,930,480,90,[['£24,000 MORE IN',60]],{r:-.012});ptag(t,q9.near+.2,XR,930,480,90,[['£138,752 MORE OUT',56,A,ORT]],{r:.012,s:5,p:q9.tn})});
 LOG={sc:'I2',c,k};if(t<q9.fr-.2)T1(t,TI2+.25,['IN SHORT: THE SAME £200,',['TEN YEARS APART',HLO]],88);else if(t<q9.whole-.2)T1(t,q9.fr-.2,['A LITTLE MORE WENT IN,',['A LOT MORE CAME OUT',HLO]],88);else T1(t,q9.whole-.2,['THE GAP = THE FIRST TEN YEARS,',['LEFT TO GROW',HLO]],78,1000,96)}
ev(TI2,'whoosh');for(let i=0;i<10;i++)ev(TI2+.5+i*.15,'thud',.25);ev(q9.fr,'pop',.6);ev(q9.near+.25,'pop',.7);for(let i=0;i<7;i++)ev(q9.whole-.2+i*.11,'tick',.6);ev(q9.first,'whoosh',.8);ev(q9.first+1,'thud',.9);
function sI3(t){bg(t,[960,600,420,'rgba(80,200,140,.34)']);ground(880);cam(t,TI3,TK+.5,()=>{pop(t,TI3+.2,k=>at(960,940,()=>{sprx('glass',0,0,600,{r:.006*Math.sin(t*2)});for(let i=0;i<26;i++){const u=(t*1.5+i/26)%1;X.fillStyle='#8a5a22';X.beginPath();X.arc(3*Math.sin(i*9+t*4)*u,-295+215*u*u,4.4,0,7);X.fill()}},0,k));for(let i=0;i<4;i++){const x=[330,600,1320,1590][i];pop(t,TI3+.4+i*.15,k=>at(x,560+14*Math.sin(t*1.8+i),()=>ageCard(0,0,[25,35,45,55][i],.72),0,k))}},.05);LOG={sc:'I3'};T1(t,TI3+.2,['TIME IS THE PART'],96,1000,116);T1(t,q9.nob-.1,[['NOBODY CAN BUY BACK',HLG]],108,1000,232)}
ev(TI3,'whoosh',.7);ev(TI3+.4,'thud',.5);ev(q9.nob,'marker',.7);for(let i=0;i<6;i++)ev(TI3+.8+i*.5,'tick',.7);
// ================= K  next time =================
function sK(t){bg(t,[620,580,380,WARM],[1400,560,380,'rgba(80,200,140,.34)']);ground(860);cam(t,TK,TZ+.4,()=>{pop(t,TK+.5,k=>at(620,910,()=>{sprx('pot',0,0,520,{r:.01*Math.sin(t*1.7)})},0,k));if(t>TK+.8)for(let i=0;i<22;i++){const a=i*2.4,r=Math.sqrt(i/22);coin(620+Math.cos(a)*r*118,428+Math.sin(a)*r*20,52,i%8)}
 // the pot pays out, a little each month
 const s0=q9.inc-1;if(t>s0)for(let j=0;j<7;j++){const u=((t-s0)*.62-j/7);if(u<0)continue;const v=u%1;coin(mix(700,1330,v),mix(420,690,v)-90*Math.sin(v*Math.PI),56,Math.floor(t*12+j)%8)}
 for(let i=0;i<4;i++)pop(t,q9.pen+.5+i*.22,k=>at(1200+(i%2)*330,560+Math.floor(i/2)*250,()=>dayCard(0,0,'MONTH',''+(i+1),.82,.02*((i%3)-1)+.01*Math.sin(t*2+i),GRN),0,k))});
 LOG={sc:'K'};T1(t,TK+.25,['NEXT TIME: HOW DOES A POT'],88,1000,104);T1(t,q9.pen-.1,[['TURN INTO AN INCOME?',HLO]],100,1000,216);stk(t,q9.sub-.1,'SUBSCRIBE TO SEE IT DRAWN OUT',1000,330,50,{c:INK,fg:'#fff',p:q9.thanks})}
ev(TK,'whoosh',.8);ev(TK+.6,'thud',.6);for(let i=0;i<4;i++)ev(q9.pen+.55+i*.22,'pop',.5);for(let i=0;i<16;i++)ev(q9.inc-.3+i*.23,'clink',.7);ev(q9.sub,'chime',.7);
// ================= end card, 12 s, left half kept empty =================
function sZ(t){X.drawImage(paper,0,0);at(1420,360,()=>{pc(0,0,620,190,INK,3,12);X.drawImage(logo,-265,-54,530,107.7)},-.026,1+.018*Math.sin((t-TZ)*2.1));at(1712,268,()=>{X.fillStyle='#E9DFA8bb';X.fillRect(-72,-20,144,40)},.35);
 arrow(1420,638+8*Math.sin(t*3),1420,492+8*Math.sin(t*3),out(P(t,TZ+.7,.5)),ORG,0);txt('Click the logo to subscribe',1420,700,62,O,INK,'center',600);
 txt('The narration is an AI-generated voice.',1420,806,32,I,'#3a3c42','center',600);txt('General information only, not financial advice.',1420,856,32,I,'#3a3c42','center',600);LOG={sc:'Z'}}
ev(TZ,'whoosh',.6);
// ================= running order: start, scene, label (null = no furniture), slide =================
const EX='Example: £200 a month, 5% a year after fees, added monthly.',B1K='1 bundle = £1,000.';
const RUN=[[0,sA,[EX,'Two imaginary savers. '+B1K]],[W.sting[0],sting,null,0],[W.s2[0],sB1,['Example: £200 a month.'],0],[TB2,sB2,[EX,'Two imaginary savers.']],[TB3,sB3,[EX,'Two imaginary savers. '+B1K]],[W.s3[0]-.15,sC,[EX,B1K+' Rounded.'],0],[TC2,sC2,['Example: £200 a month from 25 to 35, then nothing.','5% a year after fees, added monthly. '+B1K]],[W.s4[0]-.15,sD1,[EX,'Year 1: 12 payments.']],[TD2,sD2,[EX,'Heights drawn to scale.']],[TD3,sD3,[EX,'Heights drawn to scale.']],[W.s5[0]-.15,sE,[EX,'Two imaginary savers. '+B1K]],[W.s6[0]-.15,sF,['Example: 5% a year after fees, added monthly,','until 65. £366.72 a month, shown as £367.']],[TF2,sF2,['Example: 5% a year after fees, added monthly.',B1K]],[W.s7[0]-.15,sG1,['Imaginary people.']],[TG2,sG2,[EX,'Until 65. '+B1K+' Rounded.']],[W.s8[0]-.15,sH1,['Illustration only, not real market data.']],[TH2,sH2,['Example: £200 a month, start at 25 or 35, until 65.','Growth after fees, added monthly. '+B1K]],[TH3,sH3,['Example: prices rise 2% a year for 40 years.',B1K]],[TH4,sH4,['General information. Illustration only.']],[W.s9[0]-.15,sI,[EX,'Pot from 25 to 65, year by year.']],[TI2,sI2,[EX,'Two imaginary savers. '+B1K]],[TI3,sI3,['Illustration only.']],[TK,sK,['Illustration only.']],[TZ,sZ,null]];
const DUR=W.end[1];
function draw(t){NOW=t;let i=RUN.length-1;while(t<RUN[i][0]-1e-6)i--;const [a,f,L,sl]=RUN[i],k=sl===0||i==0?1:io(P(t,a,.5));
 if(k<1){const p=RUN[i-1];p[1](t);if(p[2]){brand();note2(p[2])}const ol=LOG;X.save();X.translate(1920*(1-k),0);X.save();X.shadowColor='#0007';X.shadowBlur=40;X.fillStyle='#000';X.fillRect(0,0,1920,1080);X.restore();X.beginPath();X.rect(0,0,1920,1080);X.clip();f(t);if(L)note2(L);X.restore();LOG.prev=ol}else{f(t);if(L)note2(L)}
 if(L)brand()}
function frame(t,q=.93){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;draw(t);return cv.toDataURL('image/jpeg',q).split(',')[1]}
async function boot2(){await boot();return {DUR,EV,RUN:RUN.map(r=>[r[0],r[1].name])}}
function check(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;draw(t);return {t,...LOG}}
