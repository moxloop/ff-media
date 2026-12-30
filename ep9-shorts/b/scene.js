// Episode 9 Short B. Two trees are two pots: height = the pot's value at that age, to scale. Watering cans are the monthly payments: face area is to scale, 200 : 366.72.
// Everything is a function of time: frame(t) draws any moment.
const G=1106,TH=516,XL=326,XR=684,TOP=F.early[480];
if(Math.round(F.early[480])!==305204||Math.round(F.late[360])!==166452||Math.abs(F.match[360]-TOP)>.01||Math.round(F.need)!==367)throw 'figures';
const TREE=im('s_tree.png'),CAN=im('s_can.png'),TP=15,CP=13,CWID=196,BIG=Math.sqrt(F.need/200);
const C={in:cue('in'),both:cue('both'),two:cue('two'),one:cue('one'),t25:cue('twenty-five'),other:cue('other'),t35:cue('thirty-five'),by:cue('by'),t65:cue('sixty-five'),amt:cue('three'),late:cue('late'),half:cue('halfway'),so:cue('so'),rew:cue('rewind'),big:cue('bigger'),to:cue('to',2),lev:cue('level'),need:cue('three',2),mon:cue('month',3),thats:cue("that's"),ext:cue('extra'),thirty:cue('thirty'),price:cue("that's",2),full:cue('full')-.12};
// ---- the clock: age at any moment, [start, end, age from, age to]
const LEGS=[[C.in-.1,C.in+1.1,65,25],[C.one-.05,C.t35+.05,25,35],[C.t35+.45,C.amt-.15,35,65],[C.rew-.05,C.rew+1,65,35],[C.to-.05,C.mon-.1,35,65]];
const age=t=>{let a=65;for(const[s,e,p,q]of LEGS)if(t>=s){const k=P(t,s,e-s);a=mix(p,q,p>q?io(k):k)}return a};
const val=(A,m)=>{const i=clamp(Math.floor(m),0,A.length-1),j=Math.min(i+1,A.length-1);return m<=0?0:mix(A[i],A[j],m-i)};
const bigK=t=>t<C.so?1-io(P(t,C.in+.35,.6)):back(P(t,C.big-.1,.45));          // 1 = the bigger can, 0 = the £200 can
const LATE=t=>t<C.in+.9||t>=C.rew+1?F.match:F.late;
const grown=t=>LEGS.some(([s,e,p,q])=>q>p&&t>=s&&t<e);
let BG;function off(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const Q=X,g=GP;X=c.getContext('2d');GP=null;f();X=Q;GP=g;return c}
function bake(){BG=off(1080,1920,()=>{X.drawImage(paper,0,0);X.beginPath();for(let i=0;i<=60;i++){const g=i/60*6.2832,r=1+.017*Math.sin(g*5)+.012*Math.sin(g*11);X.lineTo(505+Math.cos(g)*r*392,850+Math.sin(g)*r*330)}X.fillStyle='rgba(150,202,255,.42)';X.fill();
 const q=js(8),top=p=>{X.beginPath();X.moveTo(-20,1960);for(let x=-20;x<=1110;x+=30)X.lineTo(x,G-p+q()*8);X.lineTo(1110,1960);X.closePath()};X.save();sh(16,-4);top(9);X.fillStyle=CARD;X.fill();X.restore();top(0);X.fillStyle='#B8935F';X.fill();tex()})}
function tree(x,v,sway){const h=TH*v/TOP;if(h<1)return;const s=h/1300;X.save();X.translate(x,G+4);X.rotate(sway);if(h>14)sh(12,6);X.scale(s,s);X.drawImage(TREE,-TREE.width/2+XO,-TREE.height+TP);X.restore()}
const XO=8;
// can: s is its size (1 = £200); it stands left of the trunk and tips to pour
function can(x,s,t,pour,lab){const w=CWID*s,k=w/(CAN.width-2*CP),h=(CAN.height-2*CP)*k,cx=x-22-w/2,a=pour*.42;
 at(cx,G+2-h/2-pour*30,()=>{X.save();sh(12,7);X.drawImage(CAN,-w/2-CP*k,-h/2-CP*k,CAN.width*k,CAN.height*k);X.restore();at(-w*.115,h*.2,()=>{pc(0,0,w*.40,w*.2,CARD,3,3,2);txt(lab,0,w*.006,w*.165,A,INK)})},a);
 if(pour>.6){const rx=cx+Math.cos(a)*w*.43+Math.sin(a)*h*.36,ry=G+2-h/2-pour*30+Math.sin(a)*w*.43-Math.cos(a)*h*.36,n=Math.round(9*s*s);X.fillStyle='#1277DB';for(let i=0;i<n;i++){const f=(t*2.1+i/n)%1,dx=((i*37)%19-9)*s;X.beginPath();X.ellipse(rx+6+dx*.6+f*16,ry+8+f*f*(G-ry-10),4.2,7.5,0,0,7);X.fill()}}}
function lab(x,y,w,h,r,k,L,seed=5){if(k<=0)return;at(x,y,()=>{pc(0,0,w,h,CARD,seed,7,4);for(const[s,yy,z,f,c,wt]of L)txt(s,0,yy,z,f,c,'center',wt||400)},r,k)}
const AX=a=>mix(190,790,(a-25)/40);
function clock(t){const a=age(t),y=1252;X.save();X.lineCap='round';X.lineWidth=9;X.strokeStyle='#5d4526';X.beginPath();X.moveTo(AX(25),y);X.lineTo(AX(65),y);X.stroke();X.strokeStyle=INK;if(a>25){X.beginPath();X.moveTo(AX(25),y);X.lineTo(AX(a),y);X.stroke()}for(const q of[25,35,65]){X.fillStyle=INK;X.beginPath();X.arc(AX(q),y,10,0,7);X.fill();}X.restore();
 at(AX(a),y,()=>{pc(0,0,140,50,ORG,4,5,3);txt('AGE '+Math.floor(a+1e-6),0,2,36,A,INK)})}
const EX=['Example: 5% a year after fees, added monthly.','Paid in every month until 65. Not a forecast.'];
function example(){pc(CX-50,1316,640,70,CARD,9,4,3);EX.forEach((s,i)=>txt(s,CX-50,1301+i*31,24.5,I,'#22242a','center',600))}
function level(k,c=INK){if(k<=0)return;const y=G-TH-2;X.save();X.strokeStyle=c;X.lineWidth=6;X.lineCap='round';X.setLineDash([18,14]);X.beginPath();X.moveTo(150,y);X.lineTo(150+712*k,y);X.stroke();X.restore()}
function gapArrow(k){if(k<=0)return;const y0=G-TH*F.late[360]/TOP-14,y1=G-TH+10;X.save();X.strokeStyle=RED;X.lineWidth=9;X.lineCap='round';X.lineJoin='round';const y=mix(y0,y1,k);X.beginPath();X.moveTo(XR,y0);X.lineTo(XR,y);if(k>.9){X.moveTo(XR-20,y1+22);X.lineTo(XR,y1);X.lineTo(XR+20,y1+22);X.moveTo(XR-20,y0-22);X.lineTo(XR,y0);X.lineTo(XR+20,y0-22)}X.stroke();X.restore()}
function endCard(t){const e=t-C.full,u=out(P(e,0,.25));if(u<=0)return;X.save();X.globalAlpha=u;X.translate(CX,790);X.scale(.95+.05*u,.95+.05*u);X.translate(-CX,-790);
 pc(CX,790,660,1040,CARD,31,10);at(CX,272,()=>{X.fillStyle='#E9DFA8cc';X.fillRect(-80,-16,160,34)},-.04);
 at(CX,392,()=>{pc(0,0,540,134,INK,3);X.drawImage(logo,-230,-46.7,460,93.4)},-.014);
 txt('START AT 25 OR AT 35:',CX,548,72);hl(CX,646,meas('BOTH ON ONE CHART',74)+22,82,'#FFBC68',out(P(e,.3,.35)));txt('BOTH ON ONE CHART',CX,648,74);
 sticker('WATCH THE FULL EPISODE',CX,762,46,back(P(e,.6,.35)),-.015);
 const q=back(P(e,.2,.35));if(q>0)at(CX,1146,()=>{X.scale(.56,.56);X.translate(-505,-G);X.save();tree(XL,TOP,0);tree(XR,TOP,0);can(XL,1,t,0,'£200');can(XR,BIG,t,0,'£367');X.restore()},0,q);
 txt('The narration is an AI-generated voice.',CX,1210,25,I,INK,'center',600);txt('General information only, not financial advice.',CX,1250,25,I,INK,'center',600);X.restore()}
function draw(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(BG,0,0);
 const a=age(t),m=(a-25)*12,L=LATE(t),g=grown(t),b=bigK(t),s=mix(1,BIG,b),gone=P(t,C.full-.16,.15),sw=g?Math.sin(t*5)*.012:0;
 const vE=val(F.early,m),vL=val(L,m-120),short=t>=C.t65&&t<C.rew-.05,lv=short?out(P(t,C.t65+.1,.5)):t>=C.rew-.05&&t<C.to?1:t<C.in-.1||t>=C.to?1:0;
 if(gone<1)alpha(1-gone,()=>{level(lv);tree(XL,vE,sw);tree(XR,vL,-sw);
  const pr=(x,q)=>{for(const[s0,e,p,r]of LEGS)if(r>p&&t>=s0-.12&&t<e+.1&&(x||r!==0)&&(x===0||p>=35))return Math.min(P(t,s0-.12,.2),1-P(t,e-.12,.22));return 0};
  can(XL,1,t,pr(0),'£200');can(XR,s,t,pr(1),b>.5?'£367':'£200');
  if(short)gapArrow(out(P(t,C.half-.2,.4)));
  const tg=(x,y,s1,k,c)=>lab(x,y,214,92,x<500?-.02:.018,k,[[s1,-12,48,A,c],['pot at 65',29,24,I,INK,600]],7);
  const open=1-P(t,C.in-.15,.12),ye=G-TH*.70;
  tg(XL,ye,'£305,204',Math.max(open,t>=C.amt-.1&&t<C.rew-.05?back(P(t,C.amt-.1,.3)):0,t>=C.mon-.1?back(P(t,C.mon-.05,.3)):0),INK);
  tg(XR,ye,'£305,204',Math.max(open,t>=C.mon-.1?back(P(t,C.mon+.05,.3)):0),INK);
  if(short)tg(XR,G-TH*.38,'£166,452',back(P(t,C.late-.05,.3)),RED);
  // under the ground: who pays what
  const pu=(q)=>1+.07*pulse(t,q,.6),big=b>.5;
  lab(XL-10,1172,318,96,-.008,pu(C.two),[['£200 A MONTH',-15,45,A,INK],['starting at 25',28,27,I,INK,600]],5);
  lab(XR+2,1172,318,96,.008,big?pu(t<C.so?.3:C.need):pu(C.two),[[big?'£367 A MONTH':'£200 A MONTH',-15,45,A,big?'#B4520A':INK],['starting at 35',28,27,I,INK,600]],6);
  clock(t);example();
  sticker('+£167 A MONTH',XR-74,888,40,t>=C.thats?back(P(t,C.thats+.1,.35)):0,-.03)});
 strip();if(gone<1)alpha(1-gone,()=>{tag();
 const Q1='START SAVING AT 35, NOT 25:',Q2='£367 A MONTH, NOT £200';
 head(t,-1,C.in-.1,Q1,Q2,{z:86,a1:-1,a2:-1,h2:.5});
 head(t,C.in-.05,C.one-.1,'WHAT IF BOTH PUT IN','£200 A MONTH?',{z:86,a2:C.both,h2:C.two});
 head(t,C.one-.05,C.by-.1,'ONE STARTS AT 25,','THE OTHER AT 35',{z:86,a2:C.other-.1,h2:C.t35});
 head(t,C.by-.05,C.late-.15,'BY 65, THE EARLY POT','IS £305,204',{z:86,a2:C.amt-.1,h2:C.amt+.2});
 head(t,C.late-.1,C.so-.1,'THE LATE POT IS','JUST OVER HALF OF THAT',{z:86,a2:C.half-.75,h2:C.half});
 head(t,C.so-.05,C.to-.1,'BACK TO 35, WITH','A BIGGER CAN',{z:86,a2:C.big-.2,h2:C.big});
 head(t,C.to-.05,C.thats-.1,'TO FINISH LEVEL:','£367 A MONTH',{z:86,a2:C.need-.15,h2:C.need});
 head(t,C.thats-.05,C.price-.1,'£167 EXTRA A MONTH','FOR 30 YEARS',{z:86,a2:C.thirty-.3,h2:C.thirty});
 head(t,C.price-.05,C.full+.5,Q1,Q2,{z:86,h2:C.price+.6})});
 if(t>=C.full)endCard(t);captions(t)}
const EV=[['pop',.5,.6],['whoosh',C.in-.05,.9],['pop',C.two,.6],['pop',C.t25,.5],['pop',C.t35,.7],['chime',C.amt,.5],['pop',C.late,.6],['thud',C.half,.8],['whoosh',C.rew-.05,.9],['pop',C.big,.9],['sting',C.mon,.5],['pop',C.thats+.1,.8],['pop',C.price+.6,.6],['whoosh',C.full,.9],['pop',C.full+.6,.7],['chime',C.full+1.1,.5]];
for(const[s,e,p,q]of LEGS)if(q>p)for(let k=p+5;k<=q;k+=5)EV.push(['tick',mix(s,e,(k-p)/(q-p)),1]);
async function boot(){await Promise.all([paper,grain,logo,TREE,CAN].map(i=>i.decode()).concat(['400 20px Anton','500 20px Oswald','600 20px Oswald','700 20px Caveat','600 20px Inter'].map(f=>document.fonts.load(f))));X.imageSmoothingQuality='high';bake();
 const box=CAPS.map(c=>c[2].reduce((a,q)=>a+meas(q[0],50,O,500)+13,-13)+38),lb=LAST.map(l=>meas(l[0],33,O,500)+38);
 return{DUR,C,EV:EV.sort((a,b)=>a[1]-b[1]),caps:CAPS.map(c=>[c[0],c[1],c[2].map(q=>q[0]).join(' ')]).concat(LAST.map(l=>[l[1],l[2],l[0]])),capX:[540-Math.max(...box,...lb)/2,540+Math.max(...box,...lb)/2]}}
function frame(t){draw(t);return cv.toDataURL('image/jpeg',.93).slice(23)}
