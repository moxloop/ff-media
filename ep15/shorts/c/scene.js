// Episode 15 Short C. A credit card bill comes out of a till printer. Its length is the debt, to scale: white = the £1,000 owed at the start, red = each year's interest.
// Nothing is paid back, so the bill only gets longer, and passes the double line before year 4 is over. Everything is a function of time: frame(t) draws any moment.
const PRN=im('s_printer.png'),MAN={mk:im('s_mk.png'),mt:im('s_mt.png')};
const G0=1235,U=.29,R0=x=>Math.floor(x+.5),gbp=n=>'£'+R0(n).toLocaleString('en-GB'),val=y=>1000*Math.pow(1+F.r/100,y);
for(let i=0;i<5;i++)if(R0(val(i))!==F.tot[i])throw 'figures';
const PS=.5,PX=305,SL=G0-365*PS,PW=278,DY=SL-2000*U;   // printer scale and middle, slot, paper width, double line
const C={paid:cue('paid'),dbl0:cue('double'),yrs:cue('years'),watch:cue('watch'),card:cue('card',2),owes:cue('owes'),one:cue('one'),int:cue('interest'),r21:cue('twenty-one'),avg:cue('average'),non:cue('nothing',2),paid2:cue('paid',2),y1:cue('year',2),o1:cue('one',2),a1:cue('two'),p1:cue('pounds',2),y2:cue('year',3),more:cue('more'),now:cue('now'),ii:cue('interest',2),ii2:cue('interest',3),y3:cue('year',4),more3:cue('more',2),and:cue('and',2),y4:cue('year',5),four:cue('four',3),dbl:cue('doubled'),end:cue('end'),n:cue('two',3),n8:cue('seventy-eight'),new_:cue('new'),and2:cue('and',4),bought:cue('bought'),real:cue('real'),month:cue('every'),shows:cue('shows'),alone:cue('alone'),full:cue('full')-.12};
// ---- the year at any moment: a quick look for the hook, the bill goes back in, then the run the voice describes
const KEY=[[0,0],[.4,0],[C.yrs+.05,3.6],[C.watch+.1,3.6],[C.watch+.95,0],[C.o1,0],[C.p1,1],[C.y2+.1,1],[C.now-.05,2],[C.y3+.1,2],[C.more3+.45,3],[C.y4-.1,3],[C.dbl+.05,3.6],[C.end-.05,3.6],[C.n+.05,4],[99,4]];
const REW=[KEY[3][0],KEY[4][0]];
function Y(t){for(let i=1;i<KEY.length;i++)if(t<KEY[i][0]){const[a,p]=KEY[i-1],[b,q]=KEY[i],k=(t-a)/(b-a);return p+(q-p)*(q<p?io(k):k)}return 4}
const going=t=>{for(let i=1;i<KEY.length;i++)if(t<KEY[i][0])return KEY[i][1]!==KEY[i-1][1];return false};
const yearText=y=>y>3+1e-6&&y<4-1e-6?(Math.floor(y*10+1e-6)/10).toFixed(1):String(Math.floor(y+1e-6));
let BG,PAPER;function off(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const Q=X,g=GP;X=c.getContext('2d');GP=null;f();X=Q;GP=g;return c}
// ---- the bill: SEG[i] = [from £, to £] from the top edge down. Drawn once, long enough for year 4, then slid up out of the slot
const PINK='#F3A08F',DARK='#D9553F',SEG=[[0,1000]];for(let i=1;i<5;i++)SEG.push([val(i-1),val(i)]);
const OWN=1000*F.r/100;   // each year: £215 is interest on the £1,000 (pink, with the label, so it shows only once that year is up); the rest, dark red, is interest on earlier interest
function bill(cx,base,s,V,o={}){X.save();X.beginPath();X.rect(cx-PW*s,base-2000,PW*2*s,2000);X.clip();const top=base-V*U*s;X.translate(cx,top);X.scale(s,s);
 X.save();sh(14,6);X.fillStyle=CARD;X.fillRect(-PW/2,0,PW,V*U+30);X.restore();X.drawImage(PAPER,-PW/2,-9);X.restore();return top}
function bake(){BG=off(1080,1920,()=>{X.drawImage(paper,0,0);X.beginPath();for(let i=0;i<=60;i++){const g=i/60*6.2832,r=1+.02*Math.sin(g*5)+.014*Math.sin(g*11);X.lineTo(400+Math.cos(g)*r*330,790+Math.sin(g)*r*440)}X.fillStyle='rgba(255,170,150,.40)';X.fill();X.fillStyle='#CDB086';X.save();sh(18,-3);X.fillRect(-30,G0-6,1140,900);X.restore();X.beginPath();X.rect(-30,G0-6,1140,900);tex()});
 const H=val(4)*U;PAPER=off(PW,H+60,()=>{X.translate(PW/2,9);X.beginPath();const n=20;for(let i=0;i<=n;i++)X.lineTo(-PW/2+PW*i/n,i%2?-8:0);X.lineTo(PW/2,H+50);X.lineTo(-PW/2,H+50);X.closePath();X.save();X.clip();X.fillStyle=CARD;X.fillRect(-PW,-20,PW*2,H+90);
  for(let i=1;i<5;i++){const a=SEG[i][0]*U,b=SEG[i][1]*U,m=b-OWN*U;X.fillStyle=PINK;X.fillRect(-PW/2,m,PW,b-m);if(m-a>1){X.fillStyle=DARK;X.fillRect(-PW/2,a,PW,m-a)}X.fillStyle='#8f2a1c';X.fillRect(-PW/2,a-1,PW,2)}
  const g=lg(-PW/2,0,PW/2,0,['rgba(40,20,10,.16)','rgba(40,20,10,0)','rgba(255,255,255,.12)','rgba(40,20,10,0)','rgba(40,20,10,.18)']);X.fillStyle=g;X.fillRect(-PW/2,-20,PW,H+90);X.restore();X.beginPath();X.rect(-PW/2,-9,PW,H+60);X.save();tex();X.restore();
  txt('CREDIT CARD BILL',0,86,33);txt('OWED AT THE START',0,130,27,O,INK,'center',600);txt('£1,000',0,192,80);txt('nothing paid back',0,256,27,I,RED,'center',600);   // the top 60 px stay blank: the double line crosses there
  for(let i=1;i<5;i++){const m=SEG[i][1]*U-OWN*U/2+6;txt('YEAR '+i+' INTEREST',-PW/2+14,m,24,A,INK,'left');txt('+£'+F.add[i],PW/2-12,m,36,A,INK,'right')}})}
F.add.unshift(0);
function printer(t,y){const k=going(t)?Math.sin(t*90)*.9:0;X.save();X.globalAlpha=.3;X.fillStyle='#1a120c';X.beginPath();X.ellipse(PX+6,G0+1,196,12,0,0,7);X.fill();X.restore();
 X.save();sh(12,7);X.drawImage(PRN,PX-410*PS+k,G0-453*PS,PRN.width*PS,PRN.height*PS);X.restore();
 DRAWN=bill(PX+k,SL,1,val(y));
 X.save();X.fillStyle='#17181b';X.fillRect(PX+k-PW/2-5,SL-1,PW+10,5);X.restore();
 at(PX-22+k,1158,()=>{pc(0,0,272,92,CARD,12,4,3);txt('21.48% A YEAR',0,-15,41,A,RED);txt('interest rate',0,27,24,I,INK,'center',600)},-.012,1+.1*pulse(t,C.r21,.8))}
let DRAWN=0;
function dblLine(t,y){const over=val(y)>=2000,q=pulse(t,C.dbl,.6)+pulse(t,C.dbl0,.6);X.save();X.setLineDash([16,11]);X.lineWidth=5;X.strokeStyle=DGRN;X.beginPath();X.moveTo(118,DY);X.lineTo(622,DY);X.stroke();X.restore();at(742,DY,()=>{pc(0,0,236,82,over?ORG:'#A0E4BE',5,6,3);txt(over?'PAST DOUBLE':'DOUBLE',0,-17,over?31:33);txt('2 × £1,000 = £2,000',0,20,21,I,INK,'center',600)},-.012,1+.09*q)}
function owed(t,y){const v=R0(val(y)),q=pulse(t,C.one,.7)+pulse(t,C.n8,.7)+pulse(t,C.p1,.5);at(700,606,()=>{pc(0,0,320,142,CARD,21,6,4);txt('OWED NOW',0,-48,31,A,RED);txt(gbp(v),0,5,66);txt(v>1000?'£1,000 debt + '+gbp(v-1000)+' interest':'£1,000 debt, no interest yet',0,52,20.5,I,INK,'center',600)},0,1+.08*q)}
function cal(t,y){const s=yearText(y),p=1+.1*(pulse(t,C.p1,.5)+pulse(t,C.now,.5)+pulse(t,C.dbl,.5)+pulse(t,C.n,.5)+pulse(t,C.yrs,.5));at(610,772,()=>{pc(0,0,150,150,CARD,6,8,3);pc(0,-54,150,42,ORG,8,0,2);txt('YEARS GONE',0,-53,27);txt(s,0,23,s.length>2?72:84)},.012,p)}
function card(t){const q=pulse(t,C.card,.7);at(612,932,()=>{X.save();sh(12,6);X.fillStyle=CARD;X.beginPath();X.roundRect(-94,-60,188,120,14);X.fill();X.restore();X.save();X.beginPath();X.roundRect(-88,-54,176,108,10);X.fillStyle='#B83A2C';X.fill();X.beginPath();X.roundRect(-88,-54,176,108,10);tex();X.fillStyle='#3a0f0a';X.fillRect(-88,-40,176,22);X.fillStyle='#E6BE62';X.beginPath();X.roundRect(-72,-6,30,22,4);X.fill();X.restore();txt('CREDIT CARD',-72,36,24,O,CARD,'left',600)},.03,1+.1*q)}
function none(t){const q=pulse(t,C.paid,.7)+pulse(t,C.paid2,.8)+pulse(t,C.alone,.7);at(612,1068,()=>{pc(0,0,196,112,RED,14,6,3);txt('NOTHING',0,-23,42,A,'#fff');txt('PAID BACK',0,25,42,A,'#fff')},-.02,1+.12*q)}
const man=t=>{const i=MAN[(t>=C.watch+.5&&t<C.more)?'mk':'mt'],s=470/(i.height-48);at(792,G0+4,()=>{X.save();sh(9,6);X.drawImage(i,-i.width*s/2,-(i.height-24)*s,i.width*s,i.height*s);X.restore()},Math.sin(t*1.7)*.007)};
const EX=['Example: £1,000 at 21.48% (average on card balances charged','interest, Oct 2026). Compounded yearly, no fees, nothing bought.','Bill length to scale. Dark red = interest on the interest.'];
function example(){pc(490,1298,740,92,CARD,9,4,3);EX.forEach((s,i)=>txt(s,490,1270+i*28,22,I,'#22242a','center',600))}
function H1(t,a,b,s,h,c){const e=P(t,b-.16,.16);if(t<a||e>=1)return;const z=Math.min(80,655/(meas(s,100)/100+.36));alpha(1-e,()=>{if(h!=null)hl(490,340,meas(s,z)+z*.3,z,c||'#FFBC68',out(P(t,h,.35)));alpha(a<0?1:out(P(t,a,.22)),()=>txt(s,490,342,z))})}
const HD=[[-1,'DEBT CAN DOUBLE IN UNDER 4 YEARS',-1],[C.card-.15,'THIS CARD OWES £1,000',C.one],[C.int-.15,'INTEREST: 21.48% A YEAR',C.r21],[C.non-.05,'NOTHING IS PAID BACK',C.paid2],[C.y1-.05,'YEAR 1 ADDS £215',C.a1],[C.y2-.05,'YEAR 2 ADDS MORE: £261',C.more],[C.now-.05,'INTEREST ON THE INTEREST',C.ii,'#F08A78'],[C.y3-.05,'YEAR 3 ADDS MORE: £317',C.more3],[C.and-.05,'BEFORE YEAR 4 IS OVER...',C.four],[C.dbl-.05,'THE DEBT HAS DOUBLED',C.dbl],[C.end-.2,'4 YEARS: £1,000 IS NOW £2,178',C.n],[C.and2-.05,'NOTHING NEW WAS BOUGHT',C.bought],[C.real-.05,'REAL CARDS: A PAYMENT EVERY MONTH',C.month],[C.shows-.3,'THIS IS THE INTEREST ALONE',C.alone]];
function heads(t){HD.forEach((q,i)=>H1(t,q[0],i==0?REW[0]+.3:i+1<HD.length?HD[i+1][0]:C.full+.5,q[1],q[2],q[3]))}
function endCard(t){const e=t-C.full,u=out(P(e,0,.25));if(u<=0)return;X.save();X.globalAlpha=u;X.translate(CX,790);X.scale(.95+.05*u,.95+.05*u);X.translate(-CX,-790);
 pc(CX,790,660,1040,CARD,31,10);at(CX,272,()=>{X.fillStyle='#E9DFA8cc';X.fillRect(-80,-16,160,34)},-.04);
 at(CX,392,()=>{pc(0,0,540,134,INK,3);X.drawImage(logo,-230,-46.7,460,93.4)},-.014);
 txt('LEFT ALONE, CARD DEBT CAN',CX,534,56);const s='DOUBLE IN UNDER 4 YEARS';hl(CX,622,meas(s,64)+22,76,'#FFBC68',out(P(e,.3,.35)));txt(s,CX,624,64);
 sticker('WATCH THE FULL EPISODE',CX,726,46,back(P(e,.6,.35)),-.015);
 txt('EXAMPLE: 21.48% A YEAR, NOTHING PAID BACK',CX,806,30,O,INK,'center',600);
 const B=1088,k=.38;X.save();X.fillStyle='#1a120c44';X.fillRect(CX-240,B,480,4);X.restore();
 [[CX-140,1000,'AT THE START','£1,000'],[CX+140,val(4),'AFTER 4 YEARS','£2,178']].forEach(([x,v,l,n],j)=>{bill(x,B,k,v);at(x,1142,()=>{pc(0,0,236,92,j?'#FFBC68':'#E9E3D3',41+j,5,3);txt(l,0,-25,26,A);txt(n,0,16,46)})});
 txt('The narration is an AI-generated voice.',CX,1224,25,I,INK,'center',600);txt('General information only, not financial advice.',CX,1262,25,I,INK,'center',600);X.restore()}
function draw(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(BG,0,0);const gone=P(t,C.full-.16,.15),y=Y(t);
 if(gone<1)alpha(1-gone,()=>{printer(t,y);dblLine(t,y);man(t);cal(t,y);card(t);none(t);owed(t,y);example()});
 strip();if(gone<1)alpha(1-gone,()=>{tag();heads(t)});
 if(t>=C.full)endCard(t);captions(t)}
const EV=[['whoosh',REW[0],1],['pop',C.one,.6],['pop',C.r21,.7],['thud',C.paid2,.8],['thud',C.p1,.8],['thud',C.now-.05,.8],['pop',C.ii2,.6],['thud',KEY[10][0],.8],['thud',C.dbl+.05,1.2],['pop',C.dbl+.1,.8],['thud',C.n+.05,1],['pop',C.n8,.7],['pop',C.month,.5],['sting',C.alone,.5],['whoosh',C.full,.9],['pop',C.full+.6,.7],['chime',C.full+1.1,.5]];
for(let i=1;i<KEY.length-1;i++)if(KEY[i][1]>KEY[i-1][1])for(let q=KEY[i-1][0];q<KEY[i][0];q+=.085)EV.push(['tick',q,.75]);   // the printer
async function boot(){await Promise.all([paper,grain,logo,PRN,...Object.values(MAN)].map(i=>i.decode()).concat(['400 20px Anton','500 20px Oswald','600 20px Oswald','700 20px Caveat','600 20px Inter'].map(f=>document.fonts.load(f))));X.imageSmoothingQuality='high';bake();
 const box=CAPS.map(c=>c[2].reduce((a,q)=>a+meas(q[0],50,O,500)+13,-13)+38),lb=LAST.map(l=>meas(l[0],33,O,500)+38);
 return{DUR,C,EV:EV.sort((a,b)=>a[1]-b[1]),caps:CAPS.map(c=>[c[0],c[1],c[2].map(q=>q[0]).join(' ')]).concat(LAST.map(l=>[l[1],l[2],l[0]])),capX:[540-Math.max(...box,...lb)/2,540+Math.max(...box,...lb)/2]}}
function frame(t){draw(t);return cv.toDataURL('image/jpeg',.93).slice(23)}
