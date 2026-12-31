// Episode 15, whole film. frame(t) draws any moment.
const YB=812,N0=x=>Math.max(0,x);
// ================= A  the hook: a race to double =================
const q1=Q(1,{basket:'basket',p1:'pounds',sav:'savings',rates:'rates',carry:'carry',which:'which',first:'first',its:"it's",shop:['shopping',2],prices:'prices',tw:'twenty',by:'by',only:'only',sev:'seventy',need:'need',about:['about',3],ts:'twenty-seven',and:['and',3],head:'head',num:'number',st:'seventy-two',lets:"let's",how:'how'});
const AS=11,AD=190,AL=1290,yrA=t=>t<q1.carry?0:t<q1.need?Math.min(20,Math.floor(20*P(t,q1.carry,q1.shop-q1.carry)+.001)):20+Math.min(7,Math.floor(7*P(t,q1.about-.1,q1.ts+.2-q1.about)+.001));
function sA(t){bg(t,[560,520,400,ORS],[1290,520,400,SKY]);ground(YB);const y=yrA(t),pr=grow(100,3.6,Math.min(y,20)),sv=grow(100,2.68,y),c={y,pr,sv};cam(t,0,W.s1[1],()=>{
 const n1=pr/5,n2=sv/5,ly=tTop(YB+18,40,AD,AS);
 dash(330,ly,1520,ly,'#1F7A4F',6);stkS('DOUBLE: £200',930,ly-46,44,{c:GRN});
 c.a=coinsT(620,YB+18,n1,'or',AD,AS);c.b=coinsT(AL,YB+18,n2,'bl',AD,AS);
 pic('basket',330,YB+20,250*(1+.04*pulse(t,.15,.6)));pic('jar',1580,YB+20,240*(1+.04*pulse(t,q1.sav-.4,.6)));
 at(620,908,()=>tag(0,0,320,118,[['£'+Math.round(pr),64,A,ORT],['+3.6% A YEAR',30,O,FOOT]],{s:4}),0,1+.05*pulse(t,q1.p1-.5,.6));at(AL,908,()=>tag(0,0,320,118,[['£'+Math.round(sv),64,A,BLT],['+2.68% A YEAR',30,O,FOOT]],{s:7}),0,1+.05*(pulse(t,q1.sav-.5,.6)+pulse(t,q1.sev,.6)));
 yc(t,955,590,y,.95,y>20?BL:ORG,pulse(t,y>=20?q1.shop:q1.carry,.5));
 if(y>=20)pop(t,q1.shop,k=>flag(t,620,tTop(YB+18,pr/5,AD,AS)+4,122,'YEAR 20',{c:ORG,k,s:-1}));if(y>=27)pop(t,q1.ts+.2,k=>flag(t,AL,tTop(YB+18,sv/5,AD,AS)+4,122,'YEAR 27',{c:BL,k,s:1}));
 who(t,t>q1.shop&&t<q1.need?'wc':'wt',1795,YB+22,430)});
 LOG={sc:'A',c};if(t<q1.rates-.6)TC(t,-1,[['TWO THINGS ARE ABOUT TO DOUBLE',HLO]],92,128,960);else if(t<q1.shop-.1)TC(t,q1.rates-.6,[['WHICH ONE GETS THERE FIRST?',HLO]],92,128,960);else if(t<q1.by-.1)TC(t,q1.shop-.1,[['THE SHOPPING! ABOUT 20 YEARS',HLO]],92,128,960);else if(t<q1.about-.2)TC(t,q1.by-.1,[['SAVINGS: ONLY £170 SO FAR',BL]],92,128,960);else if(t<q1.head-.2)TC(t,q1.about-.2,[['SAVINGS: ABOUT 27 YEARS',BL]],92,128,960);else TC(t,q1.head-.2,[['ALL FROM ONE NUMBER: 72',HLO]],96,128,960)}
ev(.05,'thud',.5);ev(.3,'chime',.5);ev(q1.p1-.5,'pop',.6);ev(q1.sav-.5,'pop',.6);ev(q1.rates-.2,'pop',.6);ev(q1.rates+.1,'pop',.6);for(let i=1;i<=20;i++)ev(q1.carry+(q1.shop-q1.carry)*i/20,'clink',.8);ev(q1.shop,'thud',.8);ev(q1.shop+.1,'chime',.8);ev(q1.sev,'marker',.8);for(let i=1;i<=7;i++)ev(q1.about-.1+(q1.ts+.3-q1.about)*i/7,'clink',1);ev(q1.ts+.3,'pop',.9);ev(q1.st,'thud',.7);
// ================= sting =================
function sting(t){const q=t-W.sting[0],e=k=>io(clamp(k));X.fillStyle=INK;X.fillRect(0,0,1920,1080);const s=1+.05*q/2.6;at(960,540,()=>{X.save();X.beginPath();X.rect(-160,-290,320*e(q/.6),330);X.clip();X.drawImage(mark,-151,-280,302,260);X.restore();const b=e((q-.5)/.6);alpha(b,()=>X.drawImage(logo,1340,0,2598,800,-292,58+30*(1-b)-34,584,180));alpha(e((q-1.1)/.6),()=>txt('Where your money is heading, drawn out.',0,262,40,I,'#B0B4BC','center',500))},0,s);LOG={sc:'sting'}}
ev(W.sting[0]+.05,'sting');
// ================= B  the sum: 72 blocks, in sixes =================
const q2=Q(2,{called:'called',st:'seventy-two',lets:"let's",take:'take',st2:['seventy-two',2],blocks:'blocks',pick:'pick',say:'say',six:'six',stack:'stack',b2:['blocks',2],sixes:'sixes',give:'give',s2:['stack',2],one:['one',2],two:'two',three:'three',keep:'keep',run:'run',out:'out',y12:'twelve',that:"that's",roughly:'roughly',dbl:'double',ten:'ten',bec:'becomes',tw:'twenty',then:'then',again:'again',another:'another',t2:['twelve',2],forty:'forty',an2:['another',2],eighty:'eighty',so:['so',2],whole:'whole',st3:['seventy-two',3],div:'divided',rate:['rate',2],years:['years',3],d3:['double',2]});
const U0=40,X0=250,Y0=800,TB2=q2.ten-.5,TB3=q2.then-.45,TB4=q2.so-.45;
// the loose tray the blocks start in: 9 rows of 8
const TRAY=pose(1180,Y0,9,40,'wo');
const laid=t=>{if(t<q2.b2-.1)return 0;const T1=[q2.b2-.1,q2.one+.05,q2.two+.05,q2.three+.05],s=(q2.y12-q2.keep-.1)/9;let n=0;for(let y=0;y<12;y++)if(t>=(y<4?[q2.b2,q2.one,q2.two,q2.three][Math.min(y,3)]:q2.keep+s*(y-3)))n=y+1;return n};
const colT=y=>y==0?q2.b2:y==1?q2.two-.05:y==2?q2.three-.05:q2.keep+(q2.y12-.78-q2.keep)*(y-2)/9;
function sB1(t){bg(t,[560,560,400,ORS],[1400,560,380,WARM]);ground(880);const c={};cam(t,W.s2[0],TB2+.5,()=>{
 ruler(X0,Y0+3,U0,15,{k:out(P(t,q2.give-.3,.8)),e:t<q2.y12?1:3});
 const nIn=Math.round(72*P(t,q2.take-.1,q2.blocks-q2.take+.2));c.tray=0;c.laid=0;let done=0;
 blkShade(t);
 for(let k=0;k<72;k++){const col=Math.floor(k/6),src=cell(TRAY,71-k),a0=colT(col)+(k%6)*.045,u=io(P(t,a0,.38));
  if(71-k>=nIn)continue;const d0=q2.take-.1+(71-k)/72*(q2.blocks-q2.take+.2),f=P(t,d0,.3),dst=[X0+(col+.5)*U0,Y0-(k%6+.5)*U0],x=mix(src[0],dst[0],u),y=mix(src[1],dst[1],u)-Math.sin(u*Math.PI)*170-(1-f*f)*260;at(x,y,()=>blk(-20,-20,40,40,u>0?'or':'wo'),Math.sin(u*Math.PI)*.8);if(u>=1)c.laid++;else if(u<=0&&f>=1)c.tray++}
 if(c.tray)box('tray',1180,Y0-360,1500,Y0);if(c.laid)box('blocks',X0,Y0-240,X0+Math.ceil(c.laid/6)*U0,Y0);
 if(t<q2.stack)stk(t,q2.take,nIn+' BLOCKS',1340,Y0+72,56,{c:CARD,p:q2.blocks+.1});
 if(t<q2.st2-.1)stk(t,q2.called,'72',560,520,230,{c:ORG,r:-.03+.01*Math.sin(t*3)});
 pop(t,q2.six-.15,k=>brk(t,X0,Y0,6,U0,'6%',{k,z:64}));if(t>q2.give)stk(t,q2.give,'1 STACK = 1 YEAR',X0+170,Y0+112,42,{c:INK,fg:'#fff'});
 for(let y=0;y<12;y++){const a=colT(y)+.45;if(t>a&&t<a+.55)alpha(1-P(t,a+.3,.25),()=>txt(''+(y+1),X0+(y+.5)*U0,Y0-262,38,A,INK))}
 pop(t,q2.y12-.05,k=>flag(t,X0+480,Y0,390,'YEAR 12',{k,z:66}));
 if(t>q2.roughly-.2)stk(t,q2.dbl-.2,'MONEY DOUBLES',1100,Y0-170,72,{c:GRN,p:q2.dbl+.2});
 who(t,t<q2.pick?'mk':t<q2.out?'mt':'mc',1700,YB+36,430)});
 LOG={sc:'B1',c};if(t<q2.lets-.1)TC(t,W.s2[0]+.2,[['THE RULE OF 72',HLO]],110,130);else if(t<q2.pick-.1)TC(t,q2.lets-.1,['TAKE 72 BLOCKS'],100,130);else if(t<q2.stack-.1)TC(t,q2.pick-.1,['PICK A YEARLY RATE: 6%'],96,130);else if(t<q2.y12-.2)TC(t,q2.stack-.1,[['STACK THEM IN SIXES',HLO]],100,130);else TC(t,q2.y12-.2,[['THE BLOCKS RUN OUT AT YEAR 12',HLO]],88,130)}
function blkShade(){}
ev(W.s2[0],'whoosh',.5);ev(q2.st,'thud',.8);for(let i=0;i<14;i++)ev(q2.take+i*(q2.blocks-q2.take+.2)/14,'tick',.9);ev(q2.six,'pop',.8);for(let y=0;y<12;y++)for(let i=0;i<3;i++)ev(colT(y)+.3+i*.07,'tick',1);ev(q2.y12+.02,'thud',.9);ev(q2.dbl,'chime',.7);
// ---- B2  £10,000 becomes about £20,000: every coin gets a twin
function sB2(t){bg(t,[560,560,380,WARM],[1330,560,420,PALE]);ground(YB);const c={};cam(t,TB2,TB3+.5,()=>{const D=250,S1=26,k=P(t,q2.bec-.1,1.1),x1=560,xa=mix(1290,1150,io(k));
 const n=Math.round(10*P(t,TB2+.25,.7));c.a=coinsT(x1,YB+18,n,'gd',D,S1);
 // the same stack at year 12, and its double
 if(t>q2.bec-.3){const m=Math.round(10*P(t,q2.bec-.3,.3));c.b=coinsT(1150,YB+18,m,'gd',D,S1);let tw=0;for(let i=0;i<10;i++){const u=io(P(t,q2.bec+.05+i*.07,.42));if(u<=0)continue;if(u>=1){tw++;continue}}c.c=coinsT(1450,YB+18,tw,'gr',D,S1);for(let i=0;i<10;i++){const u=io(P(t,q2.bec+.05+i*.07,.42));if(u>0&&u<1){const S0=TW['gr_'+D+'_'+S1]||TW.gr,w=D*520/416,h=D*1.25*190/520;X.drawImage(S0,mix(1150,1450,u)-w/2,YB+18-D*.118-S1-i*S1-66/520*w-Math.sin(u*Math.PI)*60,w,h)}}}
 yc(t,x1,385,0,.62,ORG);if(t>q2.bec-.3)pop(t,q2.bec-.3,k=>at(1300,385,()=>dayCard(0,0,'YEAR','12',.62,-.012,GRN),0,k));
 if(t>q2.bec-.3)arrow(740,680,960,680,out(P(t,q2.bec-.3,.5)),INK,0);
 pt(t,TB2+.5,x1,898,'£10,000',ORT,64);pt(t,q2.tw-.1,1300,898,'ABOUT £20,000',DGRN,64,{p:q2.tw+.2});who(t,t>q2.tw-.1?'wc':'wk',200,YB+22,440)});
 LOG={sc:'B2',c};TC(t,TB2+.15,['AT 6%, IN 12 YEARS:'],80,92);TC(t,q2.bec,[['ONE STACK BECOMES TWO',HLG]],86,190)}
ev(TB2,'whoosh');for(let i=0;i<10;i++)ev(TB2+.3+i*.07,'clink',.9);for(let i=0;i<10;i++)ev(q2.bec+.4+i*.07,'clink',1);ev(q2.tw+.1,'chime',.8);
// ---- B3  and again, and again. One coin = £1,000, one height for all four towers
const UB=36,XB3=300,YB3=815,CB=3.9,DB=120;
function sB3(t){bg(t,[960,560,470,PALE]);ground(895);const c={};cam(t,TB3,TB4+.5,()=>{ruler(XB3,YB3+3,UB,36,{e:3});
 const n=t<q2.another-.1?12:t<q2.an2-.1?12+12*P(t,q2.another-.1,.9):24+12*P(t,q2.an2-.1,.9),nn=Math.floor(n+.001);c.n=nn;c.ar=rect72(XB3,YB3,6,UB,'or',{W:36,n:nn,k:x=>x<12?'or':x<24?'gd'&&'wo':'or'});box('blocks',XB3,YB3-6*UB,XB3+nn*UB,YB3);
 X.fillStyle='#8d6f45';X.fillRect(XB3-70,YB3-6*UB-9,36*UB+140,9);const yt=YB3-6*UB-4;c.t=[];
 [[0,10,'£10,000',TB3],[12,20,'£20,000',TB3+.1],[24,40,'£40,000',q2.forty-.35],[36,80,'£80,000',q2.eighty-.3]].forEach(([y,m,l,a],i)=>{const q=Math.round(m*(i<2?1:P(t,a-.6,.6)));if(t<a-.6&&i>1)return;c.t.push(coinsT(XB3+y*UB,yt,q,i%2?'gr':'gd',DB,CB));const ty=tTop(yt,m,DB,CB);pop(t,a,k=>at(XB3+y*UB,ty-54,()=>sticker(i?'≈ '+l:l,0,0,42,1,0,i%2?GRN:CARD),0,k*(1+.07*pulse(t,a+.3,.6))))})
 });LOG={sc:'B3',c};TC(t,TB3+.15,[[t<q2.another?'THEN IT DOES IT AGAIN':'ANOTHER 12 YEARS, ANOTHER DOUBLE',HLG]],t<q2.another?92:80,96,960)}
ev(TB3,'whoosh');for(const a of[q2.another-.1,q2.an2-.1])for(let i=0;i<12;i++)ev(a+i*.075,'tick',.8);for(const a of[q2.forty-.5,q2.eighty-.5]){for(let i=0;i<9;i++)ev(a+i*.06,'clink',1);ev(a+.6,'chime',.6)}
// ---- B4  the whole sum
function sB4(t){bg(t,[560,560,400,ORS],[1300,500,420,PALE]);ground(880);const c={};cam(t,TB4,W.s2[1]+.4,()=>{ruler(X0,Y0+3,U0,15,{e:3});c.ar=rect72(X0,Y0,6,U0,'or');c.r=6;box('blocks',X0,Y0-240,X0+480,Y0);brk(t,X0,Y0,6,U0,'6%',{z:64,k:1+.08*pulse(t,q2.rate,.6)});flag(t,X0+480,Y0,335,'YEAR 12',{z:60,k:1+.08*pulse(t,q2.years,.6)});
 sum(t,1000,350,[q2.st3-.1,q2.rate-.2,q2.years-.1],'RATE','YEARS','TO DOUBLE',{z:100,wr:250,wy:330});stk(t,q2.d3-.2,'72 ÷ 6 = 12',1330,Y0-140,84,{c:GRN,p:q2.d3+.2});who(t,'mc',1720,YB+36,420)});LOG={sc:'B4',c};TC(t,TB4+.15,[['THAT’S THE WHOLE SUM',HLO]],96,130)}
ev(TB4,'whoosh');ev(q2.st3-.1,'thud',.6);ev(q2.rate-.2,'thud',.6);ev(q2.years-.1,'thud',.7);ev(q2.d3-.1,'chime',.8);
// ================= C1  how close is it =================
const q3=Q(3,{but:'but',close:'close',check:'check',exact:'exact',three:'three',tf:'twenty-four',ex2:['exact',2],tt:'twenty-three',six:'six',tw:'twelve',el:'eleven',nine:['nine',2],lev:'level',tw2:['twelve',2],six2:['six',2],six3:['six',3],not:'not',calc:'calculator',so:'so',why:'why',st:'seventy-two',sn:'sixty-nine',but2:['but',2],neat:'neatly',twos:'twos',threes:'threes',fours:'fours',sixes:'sixes',eights:'eights',nines:'nines',tws:'twelves',ppl:'people',five:'five',yrs:['years',2],ital:'italian',book:'book',four:'fourteen'});
const XC=230,YC=810,CR=[[3,24,'23.4',W.s3[0],q3.tf,q3.tt],[6,12,'11.9',q3.six-.3,q3.tw,q3.el],[9,8,'8.0',q3.nine-.3,q3.lev,q3.lev+.6],[12,6,'6.1',q3.tw2-.3,q3.six2,q3.six3]],EX_=r=>Math.log(2)/Math.log(1+r/100),TC2=q3.so-.45,TC3=q3.ppl-.5;
function sC1(t){bg(t,[600,560,420,ORS],[1580,560,330,SKY]);ground(890);const c={};cam(t,W.s3[0],TC2+.5,()=>{ruler(XC,YC+3,U0,25,{e:3,l:0});let i=0;while(i<3&&t>=CR[i+1][3])i++;const [r,y,e,a,a1,a2]=CR[i],p=i?CR[i-1]:null;c.r=r;c.y=y;
 c.ar=p?morph(t,a,.7,pose(XC,YC,p[0],U0,'or'),pose(XC,YC,r,U0,'or')):rect72(XC,YC,3,U0,'or');const st=t>a+.7||!i;if(st)box('blocks',XC,YC-r*U0,XC+y*U0,YC);
 if(st||!i)brk(t,XC,YC,r,U0,r+'%',{k:i?back(P(t,a+.6,.3)):1,z:54});
 const ex=EX_(r)*U0;c.ex=EX_(r);if(t>a1-.1)pop(t,a1-.1,k=>flag(t,XC+y*U0,YC,r*U0+150,'RULE: '+y,{k,z:50}));
 if(t>a2-.15){const k=out(P(t,a2-.15,.35));X.save();X.setLineDash([12,9]);X.lineWidth=6;X.strokeStyle='#0B4A92';X.beginPath();X.moveTo(XC+ex,YC);X.lineTo(XC+ex,YC-(r*U0+50)*k);X.stroke();X.restore();pop(t,a2,k=>at(XC+ex,YC-r*U0-46,()=>sticker('EXACT: '+e,-(meas('EXACT: '+e,50)+50)/2-6,0,50,1,0,BL),0,k))}
 [[1480,'RATE'],[1620,'RULE'],[1770,'EXACT']].forEach(([x,l])=>txt(l,x,300,34,O,FOOT,'center',600));
 CR.forEach(([r,y,e,,a1,a2],j)=>pop(t,a1-.1,k=>at(1625,380+j*118,()=>{pc(0,0,440,100,CARD,j+4,7,3);txt(r+'%',-145,3,56,A,INK);txt(''+y,-5,3,56,A,ORT);if(t>a2)txt(e,145,3,56,A,BLT)},0,k)))
 });LOG={sc:'C1',c};if(t<q3.not-.1)TC(t,W.s3[0]+.2,['THE RULE',['AGAINST THE EXACT ANSWER',HLO]],78,96,1110);else TC(t,q3.not-.1,['NOT BAD, FOR A SUM',['WITH NO CALCULATOR',HLG]],78,96,1110)}
ev(W.s3[0]-.1,'whoosh');CR.forEach(([r,y,e,a,a1,a2],i)=>{if(i)for(let j=0;j<9;j++)ev(a+.1+j*.06,'tick',.9);ev(a1,'pop',.8);ev(a2,'marker',.9)});ev(q3.calc,'chime',.7);
// ---- C2  why 72: it shares out neatly
const YD=850,SH=[[2,q3.twos],[3,q3.threes],[4,q3.fours],[6,q3.sixes],[8,q3.eights],[9,q3.nines],[12,q3.tws]];
function sC2(t){bg(t,[960,560,460,WARM]);ground(YD-10);const c={};cam(t,TC2,TC3+.5,()=>{const xc=r=>960-72/r*U0/2;let i=-1;while(i<6&&t>=SH[i+1][1]-.32)i++;
 if(t<SH[0][1]-.32){// 69 blocks, then the last three
  const n=t<q3.st-.2?72:t<q3.but2-.05?69:69+3*P(t,q3.but2-.05,.7);c.n=Math.floor(n+.001);const p=pose(960-6*U0*1.3,YD-10,6,U0*1.3,'wo');blkSh(p.x0,p.yb-6*p.U,11*p.U,6*p.U);blkSh(p.x0+11*p.U,p.yb-3*p.U,p.U,3*p.U);for(let k=0;k<72;k++){const q=cell(p,k),ex=k>=69,u=ex?(t<q3.sn-.3?1-P(t,q3.st+.5,.5):io(P(t,q3.but2-.05+(k-69)*.22,.4))):1;if(t>=q3.but2&&ex)0;const dy=ex?-(1-u)*230:0;if(ex){alpha(t<q3.but2-.1?u:1,()=>0)}at(q[0]+(ex?(1-u)*190:0),q[1]+dy,()=>blk(-p.U/2,-p.U/2,p.U,p.U,ex?'or':'wo'),ex?(1-u)*.5:0)}box('blocks',p.x0,p.yb-6*p.U,p.x0+12*p.U,p.yb);
  ptag(t,q3.sn-.2,400,560,360,150,[['ABOUT 69',72,A,'#7a4a16'],['THE EXACT MATHS',30,O,FOOT]],{r:-.01});if(t>q3.but2)stk(t,q3.but2+.7,'72',1500,560,150,{c:ORG,r:.03+.01*Math.sin(t*3)});c.p=1}
 else{const [r,a]=SH[i],A1=i?pose(xc(SH[i-1][0]),YD-10,SH[i-1][0],U0,'wo'):pose(960-240*1.3,YD-10,6,U0*1.3,'wo'),B1=pose(xc(r),YD-10,r,U0,i%2?'wo':'or');A1.set=i%2?'or':'wo';if(!i)A1.set='wo';morph(t,a-.32,.42,A1,B1);c.r=r;if(t>a+.1)box('blocks',B1.x0,B1.yb-r*U0,B1.x0+72/r*U0,B1.yb);stk(t,a-.05,72/r+' STACKS OF '+r,960,YD+74,62,{c:CARD});
  SH.slice(0,i+1).forEach(([q],j)=>pop(t,SH[j][1]-.05,k=>at(960+(j-3)*150,300,()=>{pc(0,0,116,92,j==i?HLO:CARD,j+3,6,3);txt(''+q,0,3,62,A,INK)},0,k)))}
 });LOG={sc:'C2',c};if(t<q3.but2-.1)TC(t,TC2+.15,['SO WHY 72?'],100,130);else if(t<q3.tws+.35)TC(t,q3.but2-.1,[['72 SHARES OUT NEATLY',HLO]],96,130);else TC(t,q3.tws+.35,[['NOTHING LEFT OVER',HLG]],96,130)}
ev(TC2,'whoosh');ev(q3.sn-.1,'pop',.7);for(let i=0;i<3;i++)ev(q3.but2+.3+i*.22,'clink',1);for(const [r,a] of SH){for(let i=0;i<5;i++)ev(a-.25+i*.07,'tick',1);ev(a+.1,'thud',.45)}ev(q3.tws+.5,'chime',.7);
// ---- C3  an old book
function sC3(t){bg(t,[960,560,460,ORS]);ground(YB);cam(t,TC3,W.s3[1]+.4,()=>{pic('book',800,YB+10,520,{r:.004*Math.sin(t*2)});who(t,'wk',1560,YB+22,520);rect72(832,YB-170,6,22,'wo');
 const yr=Math.round(mix(2026,1494,io(P(t,TC3+.5,q3.yrs-TC3))));at(250,420,()=>tag(0,0,300,190,[[''+(t<TC3+.5?2026:yr),104,A,ORT],['YEAR',32,O,FOOT]],{s:3,r:-.02}),0,1+.05*pulse(t,q3.yrs,.6));
 ptag(t,q3.ital-.1,250,650,330,140,[['ITALIAN MATHS BOOK',33,O,FOOT],['PRINTED 1494',52,A,INK]],{r:.01,p:q3.four+.3})});LOG={sc:'C3'};TC(t,TC3+.15,[['MORE THAN 500 YEARS OLD',HLO]],96,130)}
ev(TC3,'whoosh');for(let i=0;i<16;i++)ev(TC3+.5+i*(q3.yrs-TC3)/18,'tick',.8);ev(q3.ital,'paper',3);ev(q3.four+.3,'thud',.7);
// ================= D1  a 1% charge: the top row is snipped off =================
const q4=Q(4,{work:'work',first:'first',charge:'charge',say:'say',six:'six',takes:'takes',one:'one',leaves:'leaves',five:'five',one2:['one',2],tiny:'tiny',stack:'stack',fives:'fives',str:'stretch',ff:'fourteen',four:'four',yrs:'years',thats:["that's",1],two:'two',longer:'longer',every:'every',leave:'leave',ten:'ten',thirty:'thirty',gap:'gap',fs:'fifty-seven',six2:['six',2],ft:'forty-three',five2:['five',2],worth:'worth',shows:'shows',size:'size',yrs3:['years',4]});
const TD2=q4.leave-.5,TD3=q4.worth-1.55;
function five(t){ // the twelve snipped blocks: lift at 'takes', re-stack at 'fives'
 const up=io(P(t,q4.takes-.1,.7)),c={stay:0,moved:0};const st=t>q4.str+.95;if(st){c.ar=rect72(X0,Y0,5,U0,'or',{k:x=>x<12?'or':'bl'})}else{blkSh(X0,Y0-200,480,200);for(let k=0;k<72;k++){const cc=Math.floor(k/6),j=k%6;if(j<5){blk(X0+cc*U0,Y0-(j+1)*U0,U0,U0,'or');c.stay++}else{const u=io(P(t,q4.fives+cc*.05,.55)),y0=Y0-6*U0-up*90,q=cc<10?[X0+(12+Math.floor(cc/5)+.5)*U0,Y0-(cc%5+.5)*U0]:[X0+14.2*U0,Y0-(cc-10+.5)*2.2*U0];at(mix(X0+(cc+.5)*U0,q[0],u),mix(y0+U0/2,q[1],u)-Math.sin(u*Math.PI)*70,()=>blk(-U0/2,-U0/2,U0,U0,up>.02?'bl':'or'),Math.sin(u*Math.PI)*.6);if(u>=1)c.moved++}}}
 box('blocks',X0,Y0-(t<q4.takes?240:200),X0+(st?14.4:12)*U0,Y0);if(up>0&&t<q4.fives)box('snip',X0,Y0-6*U0-90,X0+480,Y0-6*U0-50);return c}
function sD1(t){bg(t,[560,560,400,ORS],[1420,560,380,SKY]);ground(890);let c={};cam(t,W.s4[0],TD2+.5,()=>{ruler(X0,Y0+3,U0,18,{e:3});c=five(t);const cut=t>q4.takes+.4;c.cut=cut;
 brk(t,X0,Y0,cut?5:6,U0,cut?'5%':'6%',{z:60,k:cut?back(P(t,q4.leaves-.1,.35)):1});
 flag(t,X0+480,Y0,440,'6%: 12 YEARS',{z:46,c:'#d8d2c4',s:-1});
 pop(t,q4.ff-.05,k=>flag(t,X0+14.4*U0,Y0,340,'5%: 14.4 YEARS',{z:54,c:ORG,k}));
 if(t>q4.takes-.7&&t<q4.stack-.2){const u=io(P(t,q4.takes-.7,1.2)),x=mix(1160,900,u);pop(t,q4.takes-.7,k=>{const o=.05*Math.sin(t*14)*(1-P(t,q4.takes+.5,.3));sprite('scis',x+20,Y0-120,210*k,{r:o})});box('scis',x-180,Y0-330,x+210,Y0-120)}
 if(t<q4.stack-.2)stk(t,q4.one-.3,'−1% CHARGE',1330,Y0-130,60,{c:CARD,fg:RED,p:q4.one+.2});
 if(t>q4.thats-.1){const x0=X0+480,x1=X0+14.4*U0,k=out(P(t,q4.thats,.4)),y=Y0+88;X.fillStyle=RED;X.fillRect(x0,y,(x1-x0)*k,8);X.fillRect(x0-3,y-14,7,36);if(k>=1)X.fillRect(x1-3,y-14,7,36);stk(t,q4.two-.1,'+2.4 YEARS, EVERY DOUBLING',1240,Y0+92,46,{c:CARD,fg:RED,p:q4.every})}
 who(t,t>q4.thats?'mt':'mk',1735,YB+46,410)});
 LOG={sc:'D1',c};if(t<q4.say-.1)TC(t,W.s4[0]+.2,['USE 1:',['A YEARLY CHARGE',HLO]],88,100);else if(t<q4.stack-.1)TC(t,q4.say-.1,['6% GROWTH, LESS 1%',['LEAVES 5%',HLO]],88,100);else TC(t,q4.stack-.1,['SAME 72 BLOCKS, IN FIVES:',['A LONGER ROW',HLO]],84,100)}
ev(W.s4[0]-.1,'whoosh');ev(q4.charge,'pop',.6);ev(q4.takes-.2,'marker',1);ev(q4.takes,'paper',3);ev(q4.takes+.2,'marker',1);ev(q4.one,'thud',.6);for(let i=0;i<12;i++)ev(q4.fives+.45+i*.05,'tick',1);ev(q4.ff,'pop',.9);ev(q4.thats+.1,'marker',.9);ev(q4.two,'thud',.6);
// ---- D2  thirty years, side by side
const SD2=7.4,DD2=200;
function sD2(t){bg(t,[600,560,400,ORS],[1320,560,400,GRY]);ground(YB);const c={};cam(t,TD2,TD3+.5,()=>{const y=Math.min(30,Math.floor(30*P(t,q4.thirty-.1,q4.fs-q4.thirty-.25)+.001)),a=grow(10000,6,y),b=grow(10000,5,y);c.y=y;c.a=a;c.b=b;c.na=coinsT(610,YB+18,a/1000,'or',DD2,SD2);c.nb=coinsT(1310,YB+18,b/1000,'gy',DD2,SD2);
 yc(t,960,545,y,.95,ORG,pulse(t,q4.fs-.3,.5));at(610,906,()=>tag(0,0,350,118,[[comma(a),64,A,ORT],['6% A YEAR',30,O,FOOT]],{s:4}),0,1+.07*pulse(t,q4.fs,.6));at(1310,906,()=>tag(0,0,350,118,[[comma(b),64,A,INK],['5%, AFTER THE CHARGE',30,O,FOOT]],{s:6}),0,1+.07*pulse(t,q4.ft,.6));
 if(y>=30){const ya=tTop(YB+18,57,DD2,SD2),yb=tTop(YB+18,43,DD2,SD2),k=out(P(t,q4.ft-.2,.5));dash(730,ya,mix(730,1330,k),ya,RED);if(k>=1){X.fillStyle=RED;X.fillRect(1305,ya,10,yb-ya-24);X.fillRect(1292,ya-3,36,6)}stk(t,q4.ft+.3,'ABOUT £14,200 LESS',960,752,46,{c:CARD,fg:RED,p:q4.five2})}
 pic('scis',1640,YB+14,230);who(t,'wt',250,YB+22,430)});LOG={sc:'D2',c};if(t<q4.fs-.2)TC(t,TD2+.15,['£10,000 LEFT FOR 30 YEARS'],92,130);else TC(t,q4.fs-.2,[['THE GAP GROWS',HLO]],100,130)}
ev(TD2,'whoosh');for(let i=0;i<24;i++)ev(q4.thirty+i*(q4.fs-q4.thirty-.3)/24,'clink',.8);ev(q4.fs,'pop',.8);ev(q4.ft,'marker',.9);ev(q4.ft+.4,'thud',.8);
function sD3(t){bg(t,[560,560,400,ORS],[1420,560,380,PALE]);ground(890);let c={};cam(t,TD3,W.s4[1]+.4,()=>{ruler(X0,Y0+3,U0,18,{e:3});c.ar=rect72(X0,Y0,5,U0,'or',{k:x=>x<12?'or':'bl'});c.r=5;box('blocks',X0,Y0-200,X0+576,Y0);brk(t,X0,Y0,5,U0,'5%',{z:60});flag(t,X0+480,Y0,400,'12 YEARS',{z:46,c:'#d8d2c4',s:-1});flag(t,X0+576,Y0,340,'14.4 YEARS',{z:54});
 const bx=X0+480,y=Y0+88;X.fillStyle=RED;X.fillRect(bx,y,96,8);X.fillRect(bx-3,y-14,7,36);X.fillRect(bx+93,y-14,7,36);stk(t,q4.size-.2,'THE CHARGE = 2.4 YEARS',1230,Y0+92,54,{c:HLO,p:q4.yrs3});stk(t,q4.worth-.2,'WORTH IT? THAT DEPENDS',1310,Y0-120,50,{c:GRN});who(t,'wk',1735,YB+46,410)});LOG={sc:'D3',c};TC(t,TD3+.15,['NOW THERE’S A SIZE,',['IN YEARS',HLO]],88,100)}
ev(TD3,'whoosh');ev(q4.worth-.2,'pop',.7);ev(q4.size-.1,'chime',.7);
// ================= E1  prices: 3.6 high, twenty years long =================
const q5=Q(5,{prices:'prices',uk:'uk',rose:'rose',three:'three',cent:'cent',nov:'november',stack:'stack',b:'blocks',three2:['three',2],reach:'reach',tw:'twenty',so:'so',thou:'thousand',today:'today',ten:'ten',bas:'baskets',tw2:['twenty',2],rate:'rate',about:'about',five:'five',still:'still',just:'just',half:'half',and:['and',2],sav:'savings',avg:'average',ea:'easy-access',two:'two',cent2:['cent',2],those:'those',str:'stretch',ts:'twenty-seven',why:'why',shop:'shopping',won:'won'});
const TE2=q5.so-.45,TE3=q5.and-.45,YE=800;
function sE1(t){bg(t,[620,560,420,ORS],[1520,520,360,WARM]);ground(890);const c={};cam(t,W.s5[0],TE2+.5,()=>{ruler(X0,YE+3,U0,24,{e:4});const n=20*P(t,q5.three2-.2,q5.tw-q5.three2+.1),nn=Math.floor(n+.001);if(t>q5.stack-.2){c.ar=rect72(X0,YE,3.6,U0,'or',{n:nn});c.n=nn;if(nn)box('blocks',X0,YE-144,X0+nn*U0,YE)}
 pop(t,q5.three-.2,k=>brk(t,X0,YE,3.6,U0,'3.6%',{k,z:54}));if(nn>=20)pop(t,q5.tw,k=>flag(t,X0+800,YE,330,'YEAR 20',{k,z:62}));
 const pr=grow(100,3.6,nn);c.pr=pr;pic('basket',1560,YB+46,330*mix(1,1.0,0));at(1560,440,()=>tag(0,0,290,120,[['£'+Math.round(pr),80,A,ORT]],{s:5,r:.02*Math.sin(t*2)}),0,1+.05*pulse(t,q5.tw,.6));if(nn>=20)stk(t,q5.tw+.15,'PRICES DOUBLED',1560,325,54,{c:ORG});else if(t<q5.stack)0;
 stk(t,q5.rose,'UK PRICES: +3.6% IN A YEAR',650,430,56,{c:CARD,p:q5.three+.4});if(t<TE2)stk(t,q5.nov-.5,'YEAR TO NOVEMBER 2026',650,518,40,{c:INK,fg:'#fff'})});
 LOG={sc:'E1',c};if(t<q5.stack-.1)TC(t,W.s5[0]+.2,['USE 2:',['RISING PRICES',HLO]],88,100);else TC(t,q5.stack-.1,['IF THAT CARRIED ON:',['20 YEARS TO DOUBLE',HLO]],88,100)}
ev(W.s5[0]-.1,'whoosh');ev(q5.rose,'pop',.7);ev(q5.nov-.4,'pop',.5);for(let i=0;i<20;i++)ev(q5.three2-.2+(q5.tw-q5.three2+.1)*(i+1)/20,'tick',1);ev(q5.tw+.05,'thud',.9);
// ---- E2  what £1,000 buys, in £100 baskets
function sE2(t){bg(t,[960,560,470,WARM]);const c={};cam(t,TE2,TE3+.5,()=>{const y=Math.floor(20*P(t,q5.tw2-.1,q5.five-q5.tw2-.1)+.001),m=1000/grow(100,3.6,y),a=t>TE2+.3;c.y=y;c.m=m;
 for(let i=0;i<20;i++)note50(250+i*62+0,360+JT[i][0]*8,NG,{r:JT[i+9][0]*.05,s:i%7+2});box('notes',190,270,1500,450);stkS('£1,000',1680,360,72,{c:GRN});
 for(let i=0;i<10;i++){const x=300+(i%5)*270,yb=690+Math.floor(i/5)*230,h=180,fr=clamp(m-i),k=back(P(t,q5.today-.1+i*.07,.35));if(k<=0)continue;const [w,H,p]=SD.basket,s=h/(H-2*p)*k;
  X.save();X.globalAlpha*=.17;sprite('basket',x,yb,h*k,{shadow:0});X.restore();if(fr>0){X.save();X.beginPath();X.rect(x-w*s/2,yb-h*1.2,(w*s-2*p*s)*fr+p*s+(fr>=1?p*s+9:0),h*1.4);X.clip();sprite('basket',x,yb,h*k,{});X.restore();box('basket',x-125,yb-h,x+125,yb)}}
 at(1690,600,()=>dayCard(0,0,'YEAR',''+y,.9,-.012,ORG),0,1+.05*pulse(t,q5.five,.5));if(t>q5.ten-.2){const l=y==0?'BUYS 10':y<20?'BUYS '+m.toFixed(1):'BUYS ABOUT 5';stk(t,q5.ten-.2,l,1680,810,54,{c:y<20?CARD:ORG,p:q5.half})}});
 LOG={sc:'E2',c};if(t<q5.tw2-.1)TC(t,TE2+.15,['WHAT DOES £1,000 BUY?'],96,130);else if(t<q5.still-.2)TC(t,q5.tw2-.1,[['20 YEARS LATER…',HLO]],96,130);else TC(t,q5.still-.2,[['SAME £1,000, HALF THE SHOPPING',HLO]],88,130)}
ev(TE2,'whoosh');for(let i=0;i<8;i++)ev(TE2+.3+i*.06,'paper',1.6);for(let i=0;i<10;i++)ev(q5.today-.05+i*.07,'pop',.4);for(let i=0;i<20;i++)ev(q5.tw2+(q5.five-q5.tw2)*(i+1)/20,'tick',.9);ev(q5.five,'thud',.8);ev(q5.half,'marker',.9);
// ---- E3  prices and savings on one ruler
const X3=300,U3=42,ya3=520,yb3=800;
function sE3(t){bg(t,[700,560,420,ORS],[1300,600,420,SKY]);ground(890);const c={};cam(t,TE3,W.s5[1]+.4,()=>{ruler(X3,yb3+3,U3,30,{e:5});X.fillStyle='#8d6f45';X.fillRect(X3-18,ya3,30*U3+36,8);c.a1=rect72(X3,ya3,3.6,U3,'or');box('blocks',X3,ya3-151,X3+20*U3,ya3);const n=72/2.68*P(t,q5.b?q5.those-.1:0,q5.ts-q5.those+.3);c.a2=rect72(X3,yb3,2.68,U3,'bl',{n});if(n>0)box('blocks2',X3,yb3-113,X3+n*U3,yb3);
 brk(t,X3,ya3,3.6,U3,'3.6%',{z:44});pop(t,q5.two-.2,k=>brk(t,X3,yb3,2.68,U3,'2.68%',{k,z:44,c:BLT}));dash(X3+20*U3,ya3+8,X3+20*U3,yb3-(n>=20?115:0),ORT,4);flag(t,X3+20*U3,ya3,240,'PRICES: 20 YEARS',{z:48});pop(t,q5.ts+.15,k=>flag(t,X3+72/2.68*U3,yb3,220,'SAVINGS: ABOUT 27',{k,z:48,c:BL,s:-1}));
 pic('basket',1750,ya3+8,190);pic('jar',1800,yb3+30,200);stk(t,q5.sav,'AVERAGE EASY-ACCESS SAVINGS',650,ya3+92,40,{c:BL,p:q5.ea});if(t>q5.why)pop(t,q5.won-.35,k=>at(1480,ya3-60,()=>sticker('WON',0,0,76,1,-.06,GRN),0,k))});LOG={sc:'E3',c};if(t<q5.why-.1)TC(t,TE3+.15,['PRICES AGAINST SAVINGS'],92,120);else TC(t,q5.why-.1,[['WHY THE SHOPPING WON',HLO]],96,120)}
ev(TE3,'whoosh');ev(q5.sav,'pop',.7);ev(q5.two-.1,'pop',.6);for(let i=0;i<27;i++)ev(q5.those-.1+(q5.ts-q5.those+.3)*i/27,'tick',.9);ev(q5.ts+.2,'thud',.7);ev(q5.won-.3,'chime',.8);
// ================= F1  debt: the stacks shoot up =================
const q6=Q(6,{debt:'debt',cards:'cards',int:'interest',avg:'average',to:'twenty-one',half:'half',so:'so',shoot:'shoot',up:'up',row:'row',short:'short',run:'run',about:['about',2],three:'three',half2:['half',2],take:'take',thou:'thousand',noth:'nothing',after:'after',three2:['three',2],eig:'eighteen',by:'by',end:'end',four:'four',past:'past',two:['two',1],real:'real',ask:'ask',only:'only',wi:'what-if',shows:'shows',fast:'fast'});
const TF2=q6.take-.45,XF=360,YF=830,UF=27,RC=21.48;
function sF1(t){bg(t,[520,560,420,GRY],[1400,520,380,ORS]);ground(910);const c={};cam(t,W.s6[0],TF2+.5,()=>{const u=io(P(t,q6.shoot-.35,.9)),st=t>=q6.shoot+.55,U=t<q6.shoot-.35?U0:st?UF:mix(U0,UF,u);ruler(XF,YF+3,U,Math.round(mix(24,36,u)),{e:3});
 c.ar=morph(t,q6.shoot-.35,.9,pose(XF,YF,3.6,U0,'or'),pose(XF,YF,RC,UF,'rd'));if(st){box('blocks',XF,YF-RC*UF,XF+72/RC*UF,YF);c.r=RC;brk(t,XF,YF,RC,UF,'21.48%',{k:back(P(t,q6.up-.2,.35)),z:50,c:RED});pop(t,q6.about-.1,k=>flag(t,XF+72/RC*UF,YF,250,'ABOUT 3½ YEARS',{k,z:60,c:'#f0a090'}));
  // the savings row, as a dashed shape on the same ruler
  pop(t,q6.row,k=>alpha(k,()=>{const w=72/2.68*UF,h=2.68*UF;X.save();X.setLineDash([14,10]);X.lineDashOffset=-t*18;X.lineWidth=5;X.strokeStyle='#0F4E8C';X.strokeRect(XF+93,YF-h,w-93,h);X.restore();stkS('SAVINGS: ABOUT 27',XF+w-190,YF-h/2,38,{c:BL})}))}
 else if(t<q6.shoot-.35){brk(t,XF,YF,3.6,U0,'3.6%',{z:50});box('blocks',XF,YF-144,XF+800,YF);stkS('PRICES, FROM BEFORE',XF+400,YF-190,38,{c:CARD})}
 const cx=1390,cy=430;pop(t,q6.debt,k=>{card(cx,cy,430*k,.03+.008*Math.sin(t*2));box('card',cx-220,cy-140,cx+220,cy+140)});if(t>q6.avg)stk(t,q6.to-.15,'AVERAGE RATE: 21.48%',cx,cy+205,50,{c:CARD,fg:RED,p:q6.half})});
 LOG={sc:'F1',c};if(t<q6.so-.1)TC(t,W.s6[0]+.2,['USE 3:',['CREDIT CARD DEBT',HLO]],88,100);else TC(t,q6.so-.1,['HIGHER STACKS,',['A VERY SHORT ROW',HLO]],88,100)}
ev(W.s6[0]-.1,'whoosh');ev(q6.debt,'thud',.7);ev(q6.to,'pop',.7);for(let i=0;i<14;i++)ev(q6.shoot-.2+i*.055,'tick',1.1);ev(q6.up,'thud',.8);ev(q6.about,'pop',.9);
// ---- F2  £1,000 left alone, year by year. 1 coin = £50
const DV=[1000,1215,1476,1793,2178],FD=170,FS=9.6;
function sF2(t){bg(t,[960,560,480,GRY]);ground(YB);const c={};cam(t,TF2,W.s6[1]+.4,()=>{const A0=[TF2+.3,q6.after-.1,q6.after+.35,q6.three2+.4,q6.end+.1],ly=tTop(YB+18,40,FD,FS);dash(190,ly,1480,ly,'#1F7A4F',6);stkS('DOUBLE: £2,000',380,ly-44,42,{c:GRN});c.n=[];c.v=DV.map(v=>0);DV.forEach((v,i)=>{const x=290+i*265;if(t<A0[i])return;const n=Math.round(v/50*(i==0?P(t,A0[i],.5):mix(DV[i-1]/v,1,P(t,A0[i]+.1,.4))));c.n[i]=coinsT(x,YB+18,n,'rd',FD,FS);const big=i==3||i==4||i==0;pop(t,A0[i]+.1,k=>at(x,900,()=>tag(0,0,236,106,[['YEAR '+i,28,O,FOOT],[comma(v),52,A,i==4?RED:INK]],{s:i+3}),0,k*(1+.07*pulse(t,i==3?q6.eig+.2:i==4?q6.past:-9,.6))))});
 if(t>A0[4])pop(t,q6.past-.1,k=>at(1350,ly-125,()=>sticker('PAST DOUBLE!',0,0,56,1,-.02,ORG),0,k));
 if(t<q6.real-.1){card(1690,500,330,.03+.01*Math.sin(t*2));box('card',1525,390,1855,610);stk(t,q6.noth-.1,'NOTHING PAID BACK',1690,680,38,{c:CARD,fg:RED})}else{pop(t,q6.real-.1,k=>at(1690,500,()=>tag(0,0,330,220,[['REAL CARDS ASK FOR',34,O,FOOT],['A PAYMENT',58,A,INK],['EVERY MONTH',58,A,INK]],{s:8,r:.012*Math.sin(t*2)}),0,k));stk(t,q6.wi-.2,'A WHAT-IF',1690,680,54,{c:HLO,p:q6.wi+.2})}});
 LOG={sc:'F2',c};if(t<q6.by-.1)TC(t,TF2+.15,['£1,000, LEFT ALONE'],96,130);else if(t<q6.shows-.2)TC(t,q6.by-.1,[['DOUBLED BEFORE YEAR 4 IS OUT',HLO]],92,130);else TC(t,q6.shows-.2,[['THAT RATE RUNS FAST',HLO]],100,130)}
ev(TF2,'whoosh');for(let i=0;i<10;i++)ev(TF2+.35+i*.05,'clink',.9);for(const a of[q6.after,q6.after+.45,q6.three2+.5,q6.end+.2])for(let i=0;i<5;i++)ev(a+i*.07,'clink',1);ev(q6.past,'thud',.9);ev(q6.real,'pop',.6);ev(q6.wi,'chime',.5);
// ================= G1  backwards: fix the years, find the rate =================
const q7=Q(7,{sum:'sum',back:'backwards',dbl:'double',ten:'ten',yrs:'years',st:'seventy-two',div:'divided',ten2:['ten',2],so:'so',sev:'seven',two:['two',1],cent:'cent',every:'every',single:'single',now:'now',brk:'break',at:'at',st2:['seventy-two',2],cent2:['cent',2],rule:'rule',one:'one',yr:['year',2],but:'but',add:'add',thou:'thousand',get:'get',svt:'seventeen',hun:'hundred',not:'not',dbl2:['double',2],so2:['so',2],est:'estimate',works:['works',2],best:'best',ev:'everyday'});
const TG2=q7.now-.45,TG3=q7.so2-.45,UG=50,XG=340,YG=800;
function sG1(t){bg(t,[600,560,420,PALE],[1420,520,380,ORS]);ground(890);const c={};cam(t,W.s7[0],TG2+.5,()=>{ruler(XG,YG+3,UG,12,{e:1});pop(t,q7.ten-.1,k=>flag(t,XG+10*UG,YG,470,'DOUBLE BY YEAR 10',{k,z:50,s:1}));
 // the 72 blocks fill ten years, level by level, until they run out 7.2 high
 const n=72*P(t,q7.st-.1,q7.sev-q7.st-.1),full=Math.floor(n/10+1e-6);c.n=Math.floor(n);if(t>=q7.sev-.2){c.ar=rect72(XG,YG,7.2,UG,'or');box('blocks',XG,YG-360,XG+500,YG)}else if(n>0){blkSh(XG,YG-Math.max(1,full)*UG,Math.min(10,n)*UG,Math.max(1,full)*UG);for(let k=0;k<Math.floor(n);k++)blk(XG+(k%10)*UG,YG-(Math.floor(k/10)+1)*UG,UG,UG,'or');box('blocks',XG,YG-Math.ceil(n/10)*UG,XG+500,YG)}
 pop(t,q7.sev-.1,k=>brk(t,XG,YG,7.2,UG,'7.2%',{k,z:58}));sum(t,1390,540,[W.s7[0]+.5,q7.ten2-.2,q7.sev-.1],'10','7.2%','A YEAR',{z:84,wr:190,wy:260,rl:'YEARS'})});
 LOG={sc:'G1',c};TC(t,W.s7[0]+.2,['IT WORKS BACKWARDS, TOO:'],84,100);TC(t,q7.dbl-.2,[['WANT TO DOUBLE IN 10 YEARS?',HLO]],84,200)}
ev(W.s7[0]-.1,'whoosh');ev(q7.ten,'pop',.8);for(let i=0;i<20;i++)ev(q7.st+i*(q7.sev-q7.st-.2)/20,'tick',1);ev(q7.sev,'thud',.8);ev(q7.single,'chime',.6);
// ---- G2  break it: one stack, 72 high. 1 coin = £200
const GD=190,GS=5.2;
function sG2(t){bg(t,[330,560,300,ORS],[1240,560,440,GRY]);ground(YB);const c={};cam(t,TG2,TG3+.5,()=>{const n=Math.floor(72*P(t,q7.brk-.2,q7.st2-q7.brk+.4)+.001),U=9.4,wv=.012*Math.sin(t*2.6)*P(t,q7.st2,1);c.n=n;at(330,YB+14,()=>{for(let i=0;i<n;i++)blk(-U*1.6,-(i+1)*U,U*3.2,U,i%2?'or':'wo')},wv);box('tower',300,YB+14-72*U,360,YB+14);
 stk(t,q7.st2-.1,'72% = 72 HIGH',330,872,40,{c:CARD});stk(t,q7.one-.1,'RULE: 1 YEAR',330,936,40,{c:ORG});
 if(t>q7.but-.2){const a0=Math.round(50*P(t,q7.but-.1,.6)),a1=t<q7.get-.3?0:Math.round(50+36*P(t,q7.get,q7.hun-q7.get));c.a=coinsT(880,YB+18,a0,'gd',GD,GS);if(a1){coinsT(0,0,0,'gr',GD,GS);c.b=coinsT(1300,YB+18,a1,'gd',GD,GS,{k:i=>(i<50?'gd':'gr')+'_'+GD+'_'+GS})}const ly=tTop(YB+18,100,GD,GS);dash(740,ly,1480,ly,'#1F7A4F',6);stkS('DOUBLE: £20,000',880,ly-44,42,{c:GRN});ptag(t,q7.thou-.1,880,906,300,114,[['£10,000',60,A,ORT],['START',30,O,FOOT]]);ptag(t,q7.svt,1300,906,330,114,[['£17,200',60,A,ORT],['1 YEAR LATER, AT 72%',30,O,FOOT]],{p:q7.hun});
  if(t>q7.not-.1){const yt=tTop(YB+18,86,GD,GS);X.fillStyle=RED;X.fillRect(1424,ly+4,9,yt-ly-4);X.fillRect(1411,ly,36,6);X.fillRect(1411,yt-3,36,6);stk(t,q7.not-.05,'£2,800 SHORT',1590,(ly+yt)/2,46,{c:CARD,fg:RED,p:q7.dbl2})}}
 who(t,t>q7.not-.1?'mt':'mk',1720,YB+22,400)});
 LOG={sc:'G2',c};if(t<q7.not-.1)TC(t,TG2+.15,[['LET’S TRY TO BREAK IT',HLO]],96,130);else TC(t,q7.not-.1,[['THAT’S NOT DOUBLE!',HLO]],104,130)}
ev(TG2,'whoosh');for(let i=0;i<24;i++)ev(q7.brk-.1+i*(q7.st2-q7.brk+.4)/24,'tick',1);ev(q7.one,'pop',.8);for(let i=0;i<8;i++)ev(q7.but+i*.07,'clink',.9);for(let i=0;i<10;i++)ev(q7.get+(q7.hun-q7.get)*i/10,'clink',1);ev(q7.not,'thud',.9);
// ---- G3  best at everyday rates
const G3=[['2%','36','35.0'],['6%','12','11.9'],['12%','6','6.1'],['21.48%','3.4','3.6'],['72%','1','1.3']];
function sG3(t){bg(t,[640,560,420,PALE],[1500,560,340,ORS]);cam(t,TG3,W.s7[1]+.4,()=>{G3.forEach(([r,a,b],i)=>pop(t,TG3+.3+i*.2,k=>at(330+i*315,560,()=>{const gd=i<3;pc(0,0,284,430,CARD,i+3,9,4);pc(0,-155,284,110,i<3?HLG:'#f0b3a8',i+8,2,3);txt(r,0,-152,66,A,INK);txt('RULE',-66,-60,30,O,FOOT,'center',600);txt('EXACT',66,-60,30,O,FOOT,'center',600);txt(a,-66,10,66,A,ORT);txt(b,66,10,66,A,BLT);txt('YEARS',0,82,28,O,FOOT,'center',600);const s=1+.05*Math.sin(t*3+i);at(0,152,()=>txt(gd?'CLOSE':'DRIFTS',0,0,48,A,gd?DGRN:RED),0,s)},.006*Math.sin(t*2+i),k)));
 stk(t,q7.best-.1,'BEST AT EVERYDAY RATES',645,870,54,{c:GRN,p:q7.ev})});LOG={sc:'G3'};TC(t,TG3+.15,[['IT’S AN ESTIMATE',HLO]],104,130)}
ev(TG3,'whoosh');for(let i=0;i<5;i++)ev(TG3+.3+i*.2,'paper',2.6);ev(q7.best,'chime',.7);
// ================= H  the honest limits =================
const q8=Q(8,{honest:'honest',lim:'limits',real:'real',move:'move',bank:'bank',aims:'aims',two:'two',cent:'cent',speed:'speed',ts:'thirty-six',dbl:'double',sav:'savings',vary:'vary',dec:'december',one:'one-year',four:'four',cent2:['cent',2],by:'by',rule:'rule',six:'sixteen',weve:"we've",tax:'tax',six2:['six',1],ex:'example',fore:'forecast',inv:'investments',fall:'fall',and:['and',3],lump:'lump',alone:'alone',noth:'nothing',added:'added',noth2:['nothing',2],taken:'taken',out:['out',2]});
const XH=250,YH=800,TH2=q8.sav-.45,TH3=q8.weve-.45,TH4=q8.and-.45;
function sH1(t){bg(t,[620,560,420,WARM],[1400,560,420,SKY]);ground(890);const c={};cam(t,W.s8[0],TH2+.5,()=>{const f=t>q8.cent-.35;ruler(XH,YH+3,U0,36,{e:4,l:0});c.ar=morph(t,q8.cent-.35,.8,pose(XH,YH,3.6,U0,'or'),pose(XH,YH,2,U0,'or'));const st=t>q8.cent+.45;c.r=st?2:3.6;box('blocks',XH,YH-(st?80:144),XH+(st?1440:800),YH);
 brk(t,XH,YH,f?2:3.6,U0,f?'2%':'3.6%',{z:f?50:54,k:st?1:f?0:1});if(!f)flag(t,XH+800,YH,280,'20 YEARS',{z:54,c:'#d8d2c4'});pop(t,q8.ts-.1,k=>flag(t,XH+1440,YH,300,'ABOUT 36 YEARS',{k,z:62,s:-1}));
 if(t>q8.bank-.2)stk(t,q8.aims,'BANK OF ENGLAND TARGET: 2%',700,420,58,{c:CARD,p:q8.two});else stk(t,q8.real,'RATES GO UP AND DOWN',700,460,56,{c:CARD,r:.02*Math.sin(t*4)})});LOG={sc:'H1',c};if(t<q8.bank-.1)TC(t,W.s8[0]+.2,[['THE HONEST LIMITS',HLO]],100,130);else TC(t,q8.bank-.1,['LOWER INFLATION,',['MORE YEARS TO DOUBLE',HLO]],84,100)}
ev(W.s8[0]-.1,'whoosh');ev(q8.real,'pop',.6);ev(q8.aims,'pop',.7);for(let i=0;i<12;i++)ev(q8.cent-.25+i*.06,'tick',1);ev(q8.ts,'thud',.8);
function sH2(t){bg(t,[960,600,470,SKY]);ground(890);const c={};cam(t,TH2,TH3+.5,()=>{ruler(X3,yb3+3,U3,30,{e:5});X.fillStyle='#8d6f45';X.fillRect(X3-18,ya3,30*U3+36,8);c.a1=rect72(X3,ya3,2.68,U3,'bl');box('blocks',X3,ya3-113,X3+1128,ya3);const n=72/4.59*P(t,q8.four-.2,q8.cent2-q8.four+.4);c.a2=rect72(X3,yb3,4.59,U3,'gr',{n});if(n>0)box('blocks2',X3,yb3-193,X3+n*U3,yb3);
 brk(t,X3,ya3,2.68,U3,'2.68%',{z:44,c:BLT});pop(t,q8.four-.3,k=>brk(t,X3,yb3,4.59,U3,'4.59%',{k,z:44,c:DGRN}));flag(t,X3+72/2.68*U3,ya3,215,'EASY ACCESS: ABOUT 27',{z:44,c:BL,s:-1});pop(t,q8.six-.1,k=>flag(t,X3+72/4.59*U3,yb3,250,'ONE-YEAR FIXED: ABOUT 16',{k,z:44,c:GRN}));pic('jar',1805,yb3+30,215)});LOG={sc:'H2',c};TC(t,TH2+.15,[['SAVINGS RATES VARY',BL]],96,120)}
ev(TH2,'whoosh');for(let i=0;i<16;i++)ev(q8.four-.1+i*(q8.cent2-q8.four+.3)/16,'tick',1);ev(q8.six,'pop',.9);
function sH3(t){bg(t,[960,600,470,ORS]);const c={};cam(t,TH3,TH4+.5,()=>{const x0=330,w=960,y0=790,h=440;pc(810,600,1100,560,CARD,9,12,4);X.strokeStyle='#0f121822';X.lineWidth=2;for(let i=0;i<=10;i++){X.beginPath();X.moveTo(290+i*104,350);X.lineTo(290+i*104,850);X.stroke();X.beginPath();X.moveTo(290,350+i*50);X.lineTo(1330,350+i*50);X.stroke()}
 const k=P(t,TH3+.3,q8.ex-TH3),k2=P(t,q8.ex+.2,q8.fall-q8.ex+.3),sm=u=>y0-h*(Math.pow(4,u)-1)/3*.85,wb=u=>sm(u)+(1-Math.pow(1-u,3))*(70*Math.sin(u*13)+38*Math.sin(u*31))+(u>.72?170*Math.sin((u-.72)/.28*Math.PI*.8):0);const ln=(f,k,c,d)=>{X.save();X.setLineDash(d||[]);X.lineWidth=9;X.lineCap='round';X.lineJoin='round';X.strokeStyle=c;X.beginPath();for(let i=0;i<=120*k;i++)X.lineTo(x0+w*i/120,f(i/120));X.stroke();X.restore();if(k>0)coin(x0+w*k,f(k),46,Math.floor(t*8)%8)};ln(sm,k,ORG);if(k2>0)ln(wb,k2,'#C63A2B',[18,14]);box('chart',290,350,1330,850);
 stk(t,q8.six2-.1,'6%: AN EXAMPLE, NOT A FORECAST',810,940,46,{c:ORG,p:q8.fore});stk(t,q8.inv,'INVESTMENTS CAN FALL',1620,560,40,{c:CARD,fg:RED,p:q8.fall});
 pop(t,q8.tax-.3,k=>at(1620,400,()=>tag(0,0,360,130,[['LEFT OUT:',32,O,FOOT],['TAX',72,A,INK]],{s:5,r:.015*Math.sin(t*2)}),0,k))});LOG={sc:'H3',c};TC(t,TH3+.15,[['REAL LIFE IS BUMPIER',HLO]],100,130);LOG.sc='H3'}
ev(TH3,'whoosh');ev(q8.tax-.2,'pop',.7);ev(q8.six2,'pop',.6);ev(q8.inv,'marker',.9);ev(q8.fall,'thud',.7);
function sH4(t){bg(t,[960,560,440,WARM]);ground(YB);const c={};cam(t,TH4,W.s8[1]+.4,()=>{c.n=coinsT(960,YB+18,Math.round(10*P(t,TH4+.3,.7)),'gd',300,34);pt(t,q8.lump-.1,960,902,'ONE LUMP SUM',ORT,56,{p:q8.alone});
 for(const[a,x,s,l]of[[q8.noth,420,1,'NOTHING ADDED'],[q8.noth2,1500,-1,'NOTHING TAKEN OUT']])pop(t,a-.1,k=>{at(x,560,()=>{for(let i=0;i<3;i++){const v=(t*.7+i/3)%1;alpha(.85*Math.sin(v*Math.PI),()=>coin(s>0?mix(-150,60,v):mix(-60,150,v),30*Math.sin(v*3),110,(Math.floor(t*7)+i)%8))}X.lineWidth=20;X.lineCap='round';X.strokeStyle=RED;const q=out(P(t,a+.25,.3));X.beginPath();X.moveTo(-95,-95);X.lineTo(-95+190*q,-95+190*q);X.stroke();if(q>=1){const q2=out(P(t,a+.5,.25));X.beginPath();X.moveTo(95,-95);X.lineTo(95-190*q2,-95+190*q2);X.stroke()}},0,k);stkS(l,x,745,48,{c:CARD})})});LOG={sc:'H4',c};TC(t,TH4+.15,[['ONE LUMP SUM, LEFT ALONE',HLO]],92,130)}
ev(TH4,'whoosh');for(let i=0;i<10;i++)ev(TH4+.35+i*.07,'clink',.9);for(const a of[q8.noth,q8.noth2]){ev(a+.25,'marker',1);ev(a+.5,'marker',1)}
// ================= J  the comment question =================
const qa=Q(9,{one:'one',com:'comments',every:'every',sav:'savings',adv:'advert',have:'have',show:'show',yrs:'years',yrs2:['years',2],dbl:'double',not:'not',rate:'rate',so:'so',short:'short',div:'divide',st:'seventy-two',pct:'percentage',six:'six',tw:'twelve',prices:'prices',twenty:'twenty',card:'card',under:'under',a:'a',pct2:['percentage',2],hard:'hard',num:'number',easy:'easy',next:'next',spare:'spare',mort:'mortgage',pay:'pay',all:'all',once:'once',or:'or',bit:'bit',month:'month',sub:'subscribe',thanks:'thanks'});
const TJ2=qa.so-.45,TJ3=qa.pct2-.5,TK=qa.next-.45,TZ=W.end[0];
function sJ(t){bg(t,[960,560,440,SKY]);ground(YB);cam(t,W.s9[0],TJ2+.5,()=>{pic('board',620,YB+22,560);pic('board',1300,YB+22,560);at(620,500,()=>tag(0,0,276,240,[['SAVINGS',38,O,FOOT],['2.68%',88,A,BLT],['A YEAR',38,O,FOOT]],{s:4,r:-.01}),0,1+.03*Math.sin(t*2.2));pop(t,qa.yrs-.2,k=>at(1300,500,()=>tag(0,0,276,240,[['DOUBLES IN ABOUT',31,O,FOOT],['27',112,A,DGRN],['YEARS',38,O,FOOT]],{s:7,r:.01}),0,k*(1+.03*Math.sin(t*2.2+2))));stk(t,qa.not-.1,'JUST THE RATE?',620,902,54,{c:BL,p:qa.rate});stk(t,qa.dbl-.2,'OR THE YEARS, TOO?',1300,902,54,{c:GRN,p:qa.rate+.5});who(t,'wt',240,YB+22,460);who(t,'mt',1700,YB+22,460)});
 LOG={sc:'J'};TC(t,W.s9[0]+.2,['SHOULD EVERY SAVINGS ADVERT'],78,98,1010);TC(t,qa.have-.2,[['HAVE TO SHOW THE YEARS?',HLO]],84,196,1010)}
ev(W.s9[0]-.1,'whoosh');ev(qa.adv,'pop',.6);ev(qa.yrs,'pop',.8);ev(qa.rate+.3,'chime',.6);
// ---- in short: the same blocks at three rates, one scale
const UJ=27,XJ=360,YJ=830;
function sJ2(t){bg(t,[640,560,420,ORS],[1440,560,380,WARM]);ground(910);const c={};cam(t,TJ2,TJ3+.5,()=>{const a1=qa.prices-.3,a2=qa.card-.3,L=pose(XJ,YJ,6,UJ,'or'),M=pose(XJ,YJ,3.6,UJ,'or'),R3=pose(XJ,YJ,RC,UJ,'rd');ruler(XJ,YJ+3,UJ,30,{e:3});if(t<a1)c.ar=rect72(XJ,YJ,6,UJ,'or');else if(t<a2)c.ar=morph(t,a1,.7,L,M);else c.ar=morph(t,a2,.8,M,R3);const s=t<a1?0:t<a1+.7?-1:t<a2?1:t<a2+.8?-1:2;c.s=s;if(s>=0){const r=[6,3.6,RC][s];box('blocks',XJ,YJ-r*UJ,XJ+72/r*UJ,YJ);brk(t,XJ,YJ,r,UJ,['6%','3.6%','21.48%'][s],{z:50,c:s==2?RED:ORT});const a=[qa.tw,qa.twenty,qa.under][s];pop(t,a-.1,k=>flag(t,XJ+72/r*UJ,YJ,s==2?300:s==1?230:300,['12 YEARS','PRICES: 20 YEARS','CARD DEBT: UNDER 4 YEARS'][s],{k,z:58,c:s==2?'#f0a090':ORG}))}
 if(t<qa.six-.1)sum(t,1000,440,[qa.st-.1,qa.pct-.2,qa.yrs2-.1],'RATE','YEARS','TO DOUBLE',{z:96,wr:250,wy:330});});LOG={sc:'J2',c};if(t<qa.six-.1)TC(t,TJ2+.15,[['IN SHORT',HLO]],110,130);else TC(t,qa.six-.1,['72 ÷ RATE',['= YEARS TO DOUBLE',HLO]],78,92)}
ev(TJ2,'whoosh');ev(qa.st,'thud',.6);ev(qa.pct,'thud',.6);ev(qa.tw,'pop',.8);for(const a of[qa.prices-.2,qa.card-.2])for(let i=0;i<8;i++)ev(a+i*.07,'tick',1);ev(qa.twenty,'pop',.8);ev(qa.under,'thud',.8);
// ---- a percentage against a number of years
const J3=[['2.68%',72/2.68,'ABOUT 27','bl'],['3.6%',20,'20','or'],['6%',12,'12','gr'],['21.48%',72/21.48,'UNDER 4','rd']];
function sJ3(t){bg(t,[960,560,460,PALE]);const c={};cam(t,TJ3,TK+.5,()=>{const U=40,x0=560;J3.forEach(([r,y,l,s],i)=>{const yy=350+i*138;pop(t,TJ3+.25+i*.12,k=>at(400,yy,()=>{pc(0,0,250,96,CARD,i+3,7,3);txt(r,0,3,58,A,INK)},.012*Math.sin(t*2.5+i),k));const n=y*io(P(t,qa.num-.2+i*.13,.75));if(n>0){blkSh(x0,yy-U/2,n*U,U);for(let q=0;q<n;q++){const w=Math.min(1,n-q);blk(x0+q*U,yy-U/2,U*w,U,s,w,1)}box('bar',x0,yy-U/2,x0+n*U,yy+U/2)}if(n>=y-.001)stk(t,qa.num+.55+i*.13,l,x0+y*U+28+(meas(l,46)+46)/2,yy,46,{c:CARD})});ruler(x0,880,U,30,{e:5,k:out(P(t,qa.num-.3,.6)),l:0})});LOG={sc:'J3',c};TC(t,TJ3+.15,['A PERCENTAGE IS HARD TO PICTURE.'],78,98,1010);TC(t,qa.num-.1,[['A NUMBER OF YEARS IS EASY',HLG]],80,196,1010)}
ev(TJ3,'whoosh');for(let i=0;i<4;i++)ev(TJ3+.3+i*.12,'paper',2.2);for(let i=0;i<14;i++)ev(qa.num-.1+i*.08,'tick',1);ev(qa.easy+.2,'chime',.7);
// ================= K  next time =================
function sK(t){bg(t,[560,580,390,ORS],[1360,580,390,SKY]);ground(YB);const c={};cam(t,TK,TZ+.4,()=>{pic('hb',960,YB+20,330);c.a=coinsT(420,YB+18,Math.round(24*P(t,qa.all-.3,.6)),'gd',220,17);const n=Math.floor(12*P(t,qa.or,qa.month-qa.or+.4)+.001);c.b=2*n;for(let i=0;i<n;i++)coinsT(1310+(i%6)*92,YB+18-(i<6?150:0),2,'gd',84,17);if(n>0){X.fillStyle='#8d6f45';X.fillRect(1255,YB+18-150,580,8)}
 stk(t,qa.once-.3,'ALL AT ONCE?',420,898,60,{c:ORG,p:qa.once+.2});stk(t,qa.bit-.1,'A BIT EACH MONTH?',1540,898,60,{c:BL,p:qa.month});stk(t,qa.sub-.1,'SUBSCRIBE TO SEE IT DRAWN OUT',960,400,54,{c:INK,fg:'#fff',p:qa.thanks})});LOG={sc:'K',c};TC(t,TK+.2,['NEXT TIME: SPARE MONEY'],84,104,1000);TC(t,qa.mort-.4,[['FOR THE MORTGAGE',HLO]],92,212,1000)}
ev(TK,'whoosh',.8);for(let i=0;i<12;i++)ev(qa.all-.25+i*.05,'clink',.9);for(let i=0;i<12;i++)ev(qa.or+(qa.month-qa.or+.4)*(i+1)/12,'clink',.9);ev(qa.sub,'chime',.7);
// ================= end card, 12 s, left half kept empty =================
function sZ(t){X.drawImage(paper,0,0);at(1420,360,()=>{pc(0,0,620,190,INK,3,12);X.drawImage(logo,-265,-54,530,107.7)},-.026,1+.018*Math.sin((t-TZ)*2.1));at(1712,268,()=>{X.fillStyle='#E9DFA8bb';X.fillRect(-72,-20,144,40)},.35);
 arrow(1420,638+8*Math.sin(t*3),1420,492+8*Math.sin(t*3),out(P(t,TZ+.7,.5)),ORG,0);txt('Click the logo to subscribe',1420,700,62,O,INK,'center',600);
 txt('The narration is an AI-generated voice.',1420,806,32,I,'#3a3c42','center',600);txt('General information only, not financial advice.',1420,856,32,I,'#3a3c42','center',600);LOG={sc:'Z'}}
ev(TZ,'whoosh',.6);
// ================= running order: start, scene, label (null = no furniture; may depend on t), slide =================
const CY='compounded yearly',B1='1 block = 1% for 1 year.';
const RUN=[[0,sA,['Prices +3.6%: year to November 2026. Savings 2.68%: average easy access,','December 2026. If both held, compounded yearly. 1 coin = £5, rounded.']],[W.sting[0],sting,null,0],[W.s2[0],sB1,['Example rate: 6% a year, compounded yearly.',B1],0],[TB2,sB2,['Example: 6% a year, compounded yearly. 1 coin = £1,000.','Exact figure after 12 years: £20,122.']],[TB3,sB3,['Example: 6% a year, compounded yearly. 1 coin = £1,000, by the rule.','Exact: £20,122, £40,489 and £81,473.']],[TB4,sB4,['Example rate: 6% a year, compounded yearly.',B1]],[W.s3[0]-.15,sC1,['Example rates, compounded yearly. '+B1]],[TC2,sC2,['72 blocks every time.']],[TC3,sC3,['Luca Pacioli’s Summa, printed in Venice in 1494.']],[W.s4[0]-.15,sD1,['Example: 6% growth, 1% yearly charge, compounded yearly.','Not a forecast. '+B1]],[TD2,sD2,['Example: £10,000, 6% growth, 1% yearly charge, compounded','yearly. Not a forecast. 1 coin = £1,000, rounded.']],[TD3,sD3,['Example: 6% growth, 1% yearly charge, compounded yearly.','Not a forecast. '+B1]],[W.s5[0]-.15,sE1,['3.6%: UK prices (CPI), year to November 2026 (ONS).','If it held, compounded yearly. '+B1]],[TE2,sE2,['Example: £100 baskets, prices +3.6% a year (CPI, year to','November 2026), if it held, compounded yearly.']],[TE3,sE3,['3.6%: CPI, year to November 2026. 2.68%: average easy access,','December 2026. If both held, compounded yearly.']],[W.s6[0]-.15,sF1,['21.48%: average on cards charging interest, October 2026.','Compounded yearly. Rule 3.4 years, exact 3.6.']],[TF2,sF2,['Example: 21.48% a year, compounded yearly, nothing paid, no fees.','1 coin = £50, rounded.']],[W.s7[0]-.15,sG1,['Compounded yearly. Exact answer: 7.18%. '+B1]],[TG2,sG2,['Example: 72% a year, compounded yearly. Exact: 1.3 years.','1 coin = £200. The 72 blocks are drawn flatter to fit.']],[TG3,sG3,['Years to double, compounded yearly.']],[W.s8[0]-.15,sH1,['Rates held steady, compounded yearly. '+B1]],[TH2,sH2,['Averages, December 2026 (Moneyfacts). By the rule,','if the rates held, compounded yearly.']],[TH3,sH3,['Illustration, not real returns.']],[TH4,sH4,['Illustration only.']],[W.s9[0]-.15,sJ,['Imaginary adverts. 2.68%: average easy access, December 2026.']],[TJ2,sJ2,['Rates as before, if they held, compounded yearly.',B1]],[TJ3,sJ3,['Years to double by the rule, compounded yearly.']],[TK,sK,['Illustration only.']],[TZ,sZ,null]];
const DUR=W.end[1],LB=(L,t)=>typeof L=='function'?L(t):L;
function draw(t){NOW=t;let i=RUN.length-1;while(t<RUN[i][0]-1e-6)i--;const [a,f,L,sl]=RUN[i],k=sl===0||i==0?1:io(P(t,a,.5));
 if(k<1){const p=RUN[i-1];p[1](t);if(p[2]){brand();note2(LB(p[2],t))}const ol=LOG;X.save();X.translate(1920*(1-k),0);X.save();X.shadowColor='#0007';X.shadowBlur=40;X.fillStyle='#000';X.fillRect(0,0,1920,1080);X.restore();X.beginPath();X.rect(0,0,1920,1080);X.clip();f(t);if(L)note2(LB(L,t));X.restore();LOG.prev=ol}else{f(t);if(L)note2(LB(L,t))}
 if(L)brand()}
function frame(t,q=.93){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;draw(t);return cv.toDataURL('image/jpeg',q).split(',')[1]}
async function boot2(){await boot();return {DUR,EV,RUN:RUN.map(r=>[r[0],r[1].name])}}
function check(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;PB=[];draw(t);return {t,...LOG,pb:PB}}
