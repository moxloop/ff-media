// Episode 7 Short A. One person grows up beside a door frame; the pencil marks carry the card debt.
// Everything is a function of time: frame(t) draws any moment.
const FY=1130,K=600/175,PX=446,LX=238,RX=766;       // floor, pixels per cm, door post, left and right standing places
const NM=['baby','child','ten','teen','adult'],IM={};for(const k of NM)IM[k]=im('s_'+k+'.png');
const gbp=n=>'£'+Math.round(n).toLocaleString('en-GB'),pay=p=>'£'+p.toFixed(2);
const MIN=FIG.min,HELD=FIG.held,owed=(L,m)=>m<=0?3000:L[Math.min(m,L.length)-1][1],due=(L,m)=>L[Math.min(Math.max(m-1,0),L.length-1)][0];
if(MIN.length!==341||HELD.length!==57||owed(HELD,57)!==0||owed(MIN,341)!==0)throw 'figures';
const C={born:cue('born'),first:cue('first'),amt:cue('eighty-six'),held:cue('held'),clr:cue('clear'),four:cue('four'),but:cue('but'),shr:cue('shrinks'),shr2:cue('shrinks',2),only:cue('pay'),five:cue('five'),half:cue('more'),at10:cue('at',4),ten:cue('ten'),at18:cue('at',5),e18:cue('eighteen'),its:cue('clear',2)-.18,t28:cue('twenty-eight'),same:cue('same'),stay:cue('stayed'),kept:cue('kept'),full:cue('the',LASTTHE())-.1};
function LASTTHE(){return W.filter(q=>q[0].toLowerCase()==='the').length}
// height in cm at each age, and the month reached at each moment
const lerp=(P0,x)=>{if(x<=P0[0][0])return P0[0][1];for(let i=1;i<P0.length;i++)if(x<=P0[i][0]){const[a,b]=P0[i-1],[c,d]=P0[i];return b+(d-b)*(x-a)/(c-a)}return P0.at(-1)[1]};
const cm=m=>lerp([[0,50],[57,108],[60,110],[120,139],[216,173],[341,175]],m);
const T0=C.held+.35,mL=t=>Math.floor(lerp([[T0,0],[C.four,57]],t)+1e-6);
const mRf=t=>lerp([[C.shr-.1,0],[C.five,60],[C.at10,60],[C.ten+.25,120],[C.at18,120],[C.e18+.25,216],[C.its,216],[C.t28+.1,341]],t),mR=t=>Math.floor(mRf(t)+1e-6);
const ST=[[0,0],[1,20],[2,85],[3,165],[4,270]];     // which picture from which month
function fig(k,x,h,a=1,r=0){if(a<=0)return;const i=IM[NM[k]],s=h*K/(i.height-60),w=i.width*s;alpha(a,()=>{X.save();X.translate(x,FY);X.rotate(r);sh(20,10);X.drawImage(i,-w/2,-(i.height-30)*s,w,i.height*s);X.restore()})}
function grow(x,m){let i=0;for(const[k,q]of ST)if(m>=q)i=k;const h=cm(m),q=ST[i][1],f=i?clamp((m-q)/6):1;if(f<1)fig(i-1,x,h,1-f);fig(i,x,h,f,i?.008:0)}
function card(x,y,s,r){at(x,y,()=>{X.save();sh(20,10);X.beginPath();X.roundRect(-160,-101,320,202,20);X.fillStyle=CARD;X.fill();X.restore();X.beginPath();X.roundRect(-151,-92,302,184,14);X.fillStyle='#B5402F';X.fill();tex();X.fillStyle='#3a100b';X.fillRect(-151,-66,302,34);
 X.fillStyle='#E7C56B';X.beginPath();X.roundRect(-126,-12,50,38,6);X.fill();for(let g=0;g<4;g++)for(let i=0;i<4;i++){X.fillStyle='#ffffffcc';X.beginPath();X.arc(-120+g*62+i*11,46,3.4,0,7);X.fill()}txt('CREDIT CARD',-126,74,22,O,'#fff','left',600)},r,s)}
function mark(h,a,v,k=1,e=1){const y=FY-h*K;if(k<=0)return;X.lineWidth=5;X.lineCap='round';X.strokeStyle=INK;X.beginPath();X.moveTo(PX-20,y+1);X.lineTo(PX-20+64*k,y+1-3*k);X.stroke();alpha(e,()=>{txt(a,PX+50,y-19,38,V,INK,'left',700);txt(v+' owed',PX+50,y+19,34,O,v==='£0'?DGRN:RED,'left',600)})}
const ptag=(p,x,y,k=1)=>sticker(pay(p),x,y,Math.max(24,62*Math.sqrt(p/86.49)),k,-.02,CARD);
function foot(x,w,a,b,c,z,k,s){if(k<=0)return;at(x,1192,()=>{pc(0,0,w,112,CARD,w>300?8:4,8,4);txt(a,0,-26,z,A,c);txt(b,0,25,27,O,INK,'center',600)},0,k*s)}
let BG;function bake(){BG=document.createElement('canvas');BG.width=1080;BG.height=1920;const Q=X;X=BG.getContext('2d',{alpha:false});X.drawImage(paper,0,0);
 const blob=(x,y,rx,ry,c)=>{X.beginPath();for(let i=0;i<=60;i++){const g=i/60*6.2832,r=1+.017*Math.sin(g*5)+.012*Math.sin(g*11);X.lineTo(x+Math.cos(g)*r*rx,y+Math.sin(g)*r*ry)}X.fillStyle=c;X.fill()};
 blob(238,930,190,250,'rgba(160,228,190,.62)');blob(690,850,280,340,'rgba(168,205,232,.62)');
 X.save();sh(22,-6);X.beginPath();const q=js(77);X.moveTo(-10,FY-12);for(let x=-10;x<=1100;x+=27)X.lineTo(x,FY-12+q()*9);X.lineTo(1100,1930);X.lineTo(-10,1930);X.closePath();X.lineWidth=12;X.strokeStyle=CARD;X.stroke();X.fillStyle=KRAFT;X.fill();X.restore();GP=null;tex();
 X=Q;GP=null}
function post(){pc(PX,(520+FY)/2,54,FY-520,'#B8804A',5,9,3);X.fillStyle='#fff3';X.fillRect(PX-24,522,5,FY-526);X.fillStyle='#0002';X.fillRect(PX+16,522,7,FY-526)}
const EX=['Example: 25.09% a year, no new spending. Minimum =','interest + 1%, at least £5. A comparison, not a suggestion.'];
function example(){pc(490,1306,760,84,CARD,9,4,3);EX.forEach((s,i)=>txt(s,490,1289+i*35,26,I,'#22242a','center',600))}
function endCard(t){const e=t-C.full,u=out(P(e,0,.25));if(u<=0)return;X.save();X.globalAlpha=u;X.translate(CX,790);X.scale(.95+.05*u,.95+.05*u);X.translate(-CX,-790);
 pc(CX,790,660,1040,CARD,31,10);at(CX,272,()=>{X.fillStyle='#E9DFA8cc';X.fillRect(-80,-16,160,34)},-.04);
 at(CX,392,()=>{pc(0,0,540,134,INK,3);X.drawImage(logo,-230,-46.7,460,93.4)},-.014);
 txt('WHY THE MINIMUM',CX,548,84);hl(CX,648,meas('KEEPS SHRINKING',84)+24,86,'#FFBC68',out(P(e,.3,.35)));txt('KEEPS SHRINKING',CX,650,84);
 sticker('WATCH THE FULL EPISODE',CX,768,46,back(P(e,.6,.35)),-.015);
 [[290,50],[392,108],[505,139],[632,173],[762,175]].forEach(([x,h],i)=>{const q=back(P(e,.15+i*.12,.3));if(q>0)at(x,1116,()=>{const m=IM[NM[i]],s=h*1.5/(m.height-60);X.save();sh(12,6);X.drawImage(m,-m.width*s/2,-(m.height-30)*s,m.width*s,m.height*s);X.restore()},0,q)});
 X.fillStyle='#141B3422';X.fillRect(250,1120,580,4);
 txt('The narration is an AI-generated voice.',CX,1184,25,I,INK,'center',600);txt('General information only, not financial advice.',CX,1224,25,I,INK,'center',600);X.restore()}
function draw(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(BG,0,0);
 // everything but the background leaves before the end card arrives; the information strip never moves
 const gone=P(t,C.full-.16,.15);strip();if(gone<1)alpha(1-gone,()=>{
 const b=(q,a=.05)=>1+a*pulse(t,q,.6);post();
 // opening: the card and the baby, then the baby drops to true size against the door frame
 const set=io(P(t,C.first-.45,.45)),mv=io(P(t,C.held-.05,.4)),cd=1-P(t,C.held-.1,.25);
 if(cd>0)alpha(cd,()=>{card(LX,900,.86*(1+.02*Math.sin(t*2)),-.05);sticker('£3,000 OWED',LX,1040,44,b(C.born-.4,.08),-.02,CARD,RED);
  const k=back(P(t,C.amt-.1,.35));if(k>0){ptag(86.49,LX,690,k);alpha(k>.5?1:0,()=>txt('first minimum',LX,622,42,V,INK,'center',700))}});
 mark(50,'born','£3,000',out(P(t,C.first-.2,.3)),P(t,C.first-.05,.2));
 // left: £86.49 held. The baby steps across the frame and grows until the card is clear
 if(t<C.held-.05)fig(0,mix(690,RX,set),mix(118,50,set));
 else if(t<C.held+.35)fig(0,mix(RX,LX,mv),50);
 else{const m=mL(t),d=m>=57;grow(LX,m);const a=P(t,C.held+.35,.2);
  if(t<C.but)alpha(a*(1-P(t,C.but-.3,.25)),()=>ptag(86.49,LX,585));
  alpha(a,()=>{txt(m<12?'under 1':'age '+Math.floor(m/12),LX,664,40,V,INK,'center',700);at(LX,713,()=>txt(gbp(owed(HELD,m))+' owed',0,0,d?50:44,O,d?DGRN:RED,'center',600),0,d?b(C.four,.14):1)});
  foot(256,292,'4 YEARS 9 MONTHS','£86.49, every month',DGRN,38,back(P(t,C.four,.35)),b(C.stay,.03))}
 // right: only the minimum. The mark climbs the frame, the debt and the payment fall with it
 const rA=back(P(t,C.but,.35));if(rA>0){const m=mR(t),mf=mRf(t),h=cm(mf);
  if(m<1&&rA<1)fig(0,RX,50*rA);else grow(RX,mf);
  for(const[k,q]of[[60,'age 5'],[120,'age 10']])if(mf>k)mark(cm(k),q,gbp(owed(MIN,k)),1,clamp((h*K-cm(k)*K-70)/14));
  if(mf>0){if(mf>=216)mark(cm(216),'age 18',gbp(owed(MIN,216)));else mark(h,m<12?'under 1':'age '+Math.floor(m/12),gbp(owed(MIN,m)),1,clamp((h*K-50*K-70)/14))}
  const p=due(MIN,m),top=FY-h*K,ta=1-P(mf,170,35);if(ta>0)alpha(ta,()=>{const y=top-32-26*Math.sqrt(p/86.49);ptag(p,RX,y,rA);alpha(clamp((top-700)/50),()=>txt('minimum',RX,y-62,38,V,INK,'center',700))});
  const f=t>=C.t28+.1;foot(673,394,f?'28 YEARS 5 MONTHS':'AGE '+Math.floor(m/12),f?'the minimum: £86.49, then less':'minimum now: '+pay(p),RED,44,back(P(t,C.only-.1,.35)),b(C.t28+.1,.03)*b(C.kept,.03))}
 example();tag();
 head(t,-1,C.first-.05,'£3,000 CARD DEBT','THE DAY A BABY IS BORN',{a2:-1,h1:.1,z:73});
 head(t,C.first-.02,C.held-.05,'THE FIRST MINIMUM','IS £86.49',{z:84,a2:C.amt-.1,h2:C.amt+.1});
 head(t,C.held-.02,C.but-.05,'HELD AT £86.49','CLEAR AT AGE 4',{z:84,a2:C.clr-.05,h2:C.four});
 head(t,C.but-.02,C.only-.05,'THE DEBT SHRINKS,','SO DOES THE MINIMUM',{z:76,h2:C.shr+.1});
 head(t,C.only-.02,C.at10-.05,'ONLY THE MINIMUM','OVER HALF OWED AT 5',{z:76,a2:C.half-.05,h2:C.half+.2});
 head(t,C.at10-.02,C.at18-.05,'ONLY THE MINIMUM','STILL PAYING AT 10',{z:84,a1:-1,a2:C.ten-.05,h2:C.ten+.1});
 head(t,C.at18-.02,C.its-.05,'ONLY THE MINIMUM','STILL PAYING AT 18',{z:84,a1:-1,a2:C.e18-.05,h2:C.e18+.1});
 head(t,C.its-.02,C.same-.05,'ONLY THE MINIMUM','CLEAR AT AGE 28',{z:84,a1:-1,a2:C.its+.1,h2:C.t28+.1});
 head(t,C.same-.02,C.full+.5,'£3,000 CARD, CLEAR','AT AGE 4, OR AGE 28',{z:82,h2:C.same+.5})});
 if(t>=C.full)endCard(t);captions(t)}
const EV=[['pop',.12,.5],['whoosh',C.first-.45,.6],['tick',C.first-.1,1],['pop',C.amt-.05,.8],['whoosh',C.held-.05,.8],['chime',C.four,.8],['pop',C.four+.05,.6],['pop',C.but,.7],['pop',C.only-.05,.5],['tick',C.five,1.4],['whoosh',C.at10,.45],['tick',C.ten+.25,1.4],['whoosh',C.at18,.45],['tick',C.e18+.25,1.4],['sting',C.t28+.1,.55],['pop',C.stay,.6],['pop',C.kept,.6],['whoosh',C.full,.9],['pop',C.full+.6,.7],['chime',C.full+1.1,.5]];
// one soft tick for each birthday that passes; it stops when the age stops
for(let f=1,p=0,q=0;f<DUR*30;f++){const t=f/30,a=Math.floor(mL(t)/12),c=Math.floor(mR(t)/12);if(a>p){EV.push(['tick',t,.6]);p=a}if(c>q){EV.push(['tick',t,.45]);q=c}}
async function boot(){await Promise.all([paper,grain,logo,...Object.values(IM)].map(i=>i.decode()).concat(['400 20px Anton','500 20px Oswald','600 20px Oswald','700 20px Caveat','600 20px Inter'].map(f=>document.fonts.load(f))));bake();
 const box=CAPS.map(c=>c[2].reduce((a,q)=>a+meas(q[0],50,O,500)+13,-13)+38),lb=LAST.map(l=>meas(l[0],33,O,500)+38);
 return{DUR,C,EV:EV.sort((a,b)=>a[1]-b[1]),caps:CAPS.map(c=>[c[0],c[1],c[2].map(q=>q[0]).join(' ')]).concat(LAST.map(l=>[l[1],l[2],l[0]])),capX:[540-Math.max(...box,...lb)/2,540+Math.max(...box,...lb)/2]}}
function frame(t){draw(t);return cv.toDataURL('image/jpeg',.93).slice(23)}
