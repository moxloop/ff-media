// Episode 15 Short B. Two glass jars, £10,000 in each. The same money pours into both; one has a tap that lets 1% a year drip out.
// 1 coin = £100, a full jar is 200 coins (£20,000, double). Everything is a function of time: frame(t) draws any moment.
const JAR=im('s_jar.png'),TAP=im('s_tap.png'),WO={wk:im('s_wk.png'),wt:im('s_wt.png'),wc:im('s_wc.png')};
const G0=1235,RATE=[F.ra,F.rb],val=(j,y)=>10000*Math.pow(1+RATE[j]/100,y),R0=x=>Math.floor(x+.5),gbp=n=>'£'+R0(n).toLocaleString('en-GB'),count=(j,y)=>Math.floor(val(j,y)/100+1e-9);
if(R0(val(0,30))!==F.a30||R0(val(1,30))!==F.b30)throw 'figures';
const BLB='#96CAFF',PEA='#FFBC68';
const C={chg:cue('charge'),adds:cue('adds'),yrs:cue('years'),watch:cue('watch'),ten:cue('ten'),both:cue('both'),grow:cue('grow'),six:cue('six',2),but:cue('but'),tap:cue('tap'),one:cue('one',2),drips:cue('drips'),year:cue('year',4),twelve:cue('twelve'),first:cue('first'),dbl:cue('doubled'),jc:cue('charge',2),still:cue('still'),takes:cue('takes'),ff:cue('fourteen'),four:cue('four'),and:cue('and'),keeps:cue('keeps'),after:cue('after'),thirty:cue('thirty'),y30:cue('years',3),first2:cue('first',2),n57:cue('fifty-seven'),wc:cue('with',2),n43:cue('forty-three'),small:cue('one',3),drip:cue('drip'),abt:cue('about',4),less:cue('less'),full:cue('full')-.12};
// ---- the year at any moment: year 12 to 14.4 for the hook, a rewind, then the run the voice describes
const KEY=[[0,12],[C.chg,12],[C.yrs+.1,14.4],[C.watch+.1,14.4],[C.watch+.85,0],[C.grow,0],[C.twelve,12],[C.dbl+.35,12],[C.four+.15,14.4],[C.and+1.2,14.4],[C.y30+.1,30],[99,30]];
function Y(t){for(let i=1;i<KEY.length;i++)if(t<KEY[i][0]){const[a,p]=KEY[i-1],[b,q]=KEY[i],k=(t-a)/(b-a);return p+(q-p)*(q<p?io(k):k)}return 30}
const REW=[KEY[3][0],KEY[4][0]],MV=[C.and-.1,C.and+1.2],swap=t=>P(t,MV[0],MV[1]-MV[0]),stage=t=>clamp((swap(t)-.17)/.66),lay=t=>swap(t)<.5?0:1,seen=t=>{const q=swap(t);return clamp(q<.5?1-q/.16:(q-.84)/.16)};
const runs=t=>{for(let i=1;i<KEY.length;i++)if(t<KEY[i][0])return KEY[i][1]>KEY[i-1][1];return false};
const yearText=y=>y>12.1-1e-6&&y<14.4+1e-6?(Math.floor(y*10+1e-6)/10).toFixed(1):String(Math.floor(y+1e-6));
// ---- where each jar stands: big and side by side, then small, three to a row
const RH=922,RCX=223,RB=942,H1_=620,H2_=325,X1=[272,718],X2=[369,515,661],BASE=[885,G0];   // picture: height, middle, foot
// the swap: labels fade out, the jars shrink then slide with nothing in front of them, then the labels come back in their new places
const jarAt=(j,n,k)=>{const u=io(clamp(k/.7)),v=io(clamp((k-.3)/.7)),h=n?H2_:mix(H1_,H2_,u);return{x:n?X2[n]:mix(X1[j],X2[0],v),y:n?BASE[j]:mix(G0,BASE[j],u),s:h/RH}};
// coin i in a jar, in picture pixels from the middle of the foot: 8 to a row, 25 rows to the double line
const PER=8,ROW=25.6,FLOOR=-196,FULL=200;const JT=[];{const q=js(31);for(let i=0;i<800;i++)JT.push([q(),q()])}
const slot=i=>{const r=Math.floor(i/PER),c=i%PER,x=(c-3.5)*43+(r%2?7:-7)+JT[i][0]*7;return[x,FLOOR-r*ROW-26*Math.pow(x/170,2)+JT[i][1]*5]};
const HEAP=[8,7,6,5,4,3,2,1];const heap=i=>{let r=0,a=i;while(a>=HEAP[r]){a-=HEAP[r];r++}return[(a-(HEAP[r]-1)/2)*42+JT[i][0]*8,FLOOR-25*ROW-r*22+JT[i][1]*4]};
const lineY=k=>G0+(FLOOR-25*ROW+13)*H1_/RH;
let BG,COIN;function off(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const Q=X,g=GP;X=c.getContext('2d');GP=null;f();X=Q;GP=g;return c}
function bake(){BG=off(1080,1920,()=>{X.drawImage(paper,0,0);[['rgba(150,202,255,.42)',X1[0]],['rgba(255,188,104,.42)',X1[1]+6]].forEach(([c,x],q)=>{X.beginPath();for(let i=0;i<=60;i++){const g=i/60*6.2832,r=1+.02*Math.sin(g*5+q)+.014*Math.sin(g*11);X.lineTo(x+Math.cos(g)*r*228,850+Math.sin(g)*r*430)}X.fillStyle=c;X.fill()})});
 COIN=off(108,72,()=>{X.translate(54,30);const e=(y,a,b,f)=>{X.beginPath();X.ellipse(0,y,a,b,0,0,7);X.fillStyle=f;X.fill()};e(15,50,20,'#5E3B0A');for(let y=14;y>0;y--)e(y,50,20,y%4<2?'#C8871F':'#A9690F');e(0,50,20,'#F4B63C');e(-1,45,17,'#FFD372');e(0,38,14,'#F4B63C');X.strokeStyle='#A9690F';X.lineWidth=2.5;X.beginPath();X.ellipse(0,0,36,13,0,0,7);X.stroke()})}
const DRAWN=[0,0];
const coin=(x,y,s,r=0)=>{const w=54*s,h=36*s;if(r){X.save();X.translate(x,y);X.rotate(r);X.drawImage(COIN,-w/2,-h*.42,w,h);X.restore()}else X.drawImage(COIN,x-w/2,y-h*.42,w,h)};
function pic(i,p){X.drawImage(i,p.x-RCX*p.s,p.y-RB*p.s,i.width*p.s,i.height*p.s)}
function floor2(k){X.fillStyle='#CDB086';X.save();sh(18,-3);X.fillRect(-30,G0-6,1140,900);X.restore();X.beginPath();X.rect(-30,G0-6,1140,900);tex();if(k>0)alpha(k,()=>{X.save();sh(12,8);X.fillStyle='#8E6337';X.fillRect(296,BASE[0]-3,440,17);X.restore();X.beginPath();X.rect(296,BASE[0]-3,440,17);tex()})}
function shadow(p){X.save();X.globalAlpha*=.30;X.fillStyle='#1a120c';X.beginPath();X.ellipse(p.x+6,p.y+1,RCX*p.s*.92,14*Math.sqrt(p.s),0,0,7);X.fill();X.restore()}
// one side: its jars, exactly count(j,y) coins, and the tap on the charged side
function side(j,t,y,k){const n=count(j,y),p0=jarAt(j,0,k);DRAWN[j]=0;const put=(a,b,f)=>{for(let i=a;i<b;i++){const[x,yy,s]=f(i);coin(x,yy,s);DRAWN[j]++}};
 const inJar=(q,p)=>i=>{const[a,b]=slot(i-q*FULL);return[p.x+a*p.s,p.y+b*p.s,p.s]};
 for(let q=0;q<3;q++){const p=jarAt(j,q,k),al=q?clamp((k-.75)/.25):1;if(al<=0)continue;alpha(al,()=>{shadow(p);X.save();sh(12,7);pic(JAR,p);X.restore()});if(q==0||k>=1)put(q*FULL,Math.min(n,(q+1)*FULL),inJar(q,p));alpha(al*.36,()=>pic(JAR,p))}
 if(k<1&&n>FULL){const p1=jarAt(j,1,1);put(FULL,n,i=>{const h=heap(i-FULL),g=slot(i-FULL),u=io(clamp(k*1.3-(i-FULL)/100));return[mix(p0.x+h[0]*p0.s,p1.x+g[0]*p1.s,u),mix(p0.y+h[1]*p0.s,p1.y+g[1]*p1.s,u)-Math.sin(u*Math.PI)*60,mix(p0.s,p1.s,u)]})}
 if(j)pic(TAP,p0)}
// ---- falling coins: 6 go in for every 1 that drips out
function fall(t,x,y0,y1,s,rate,seed){const g=1500,v0=60,T=(Math.sqrt(v0*v0+2*g*Math.max(1,y1-y0))-v0)/g;for(let m=Math.floor((t-T)*rate);m<=t*rate;m++){const q=t-m/rate;if(q<0||q>T||!(runs(t-q)))continue;const w=JT[((m*7+seed)%800+800)%800];alpha(clamp(q/.05),()=>coin(x+w[0]*(rate>3?70*s/.67:6),y0+v0*q+.5*g*q*q,s,w[1]*1.2))}}
const IN=13.5,OUT_=IN/6;
function pour(j,t,y,k){const n=count(j,y),q=k>=1?Math.min(2,Math.floor(n/FULL)):0,p=jarAt(j,q,k);if(k>0&&k<1)return;const lv=n-q*FULL,top=p.y+(FLOOR-Math.min(27,lv/PER)*ROW)*p.s;X.save();X.beginPath();X.rect(0,0,1080,top+6);X.clip();fall(t,p.x,k>=1?p.y-H2_-62:552,top,p.s*.95,IN,j*50+q);X.restore()}
function drip(t,k){const p=jarAt(1,0,k),x=p.x;fall(t,x,p.y-(1037-842)*p.s,p.y-24*p.s/.67-4,p.s*.95,OUT_,400)}
function chargeTag(t,k){const p=jarAt(1,0,k),z=mix(33,25,k),q=pulse(t,C.tap,.6)+pulse(t,C.drips,.6)+pulse(t,C.drip-.1,.7)+pulse(t,C.chg,.6);at(p.x,p.y-mix(16,12,k),()=>{pc(0,0,meas('1% CHARGE',z)+z*.7,z*1.4,RED,8,5,3);txt('1% CHARGE',0,z*.04,z,A,'#fff')},0,1+.14*q)}
// ---- value cards, calendar, double line
function valCard(j,t,y,k){const x=mix(X1[j],204,k),yy=mix(476,j?1070:730,k),q=j?pulse(t,C.n43,.7)+pulse(t,C.ten+.5,.6):pulse(t,C.n57,.7)+pulse(t,C.ten+.2,.6);at(x,yy,()=>{const w=mix(286,176,k),z=mix(54,47,k),d=k>.5;pc(0,d&&j?18:0,w,d?j?190:154:142,CARD,21+j,6,4);txt(j?'WITH CHARGE':'NO CHARGE',0,mix(-47,-52,k),mix(30,29,k),A,j?RED:BLU);txt(gbp(val(j,y)),0,mix(4,3,k),z);if(d){txt('+6% a year',0,45,28,I,INK,'center',600);if(j)txt('−1% charge',0,78,28,I,RED,'center',600)}else txt(j?'+6%, −1% a year':'+6% a year',0,45,28,I,INK,'center',600)},0,1+.09*q)}
function cal(t,y,k){const p=1+.1*(pulse(t,C.twelve,.5)+pulse(t,C.four+.1,.5)+pulse(t,C.y30+.05,.5)+pulse(t,C.yrs+.05,.5)),s=yearText(y);at(mix(495,805,k),mix(840,735,k),()=>{pc(0,0,128,148,CARD,6,8,3);pc(0,-52,128,44,ORG,8,0,2);txt('YEAR',0,-51,30);txt(s,0,24,s.length>3?66:84)},.012,p)}
function dbl(t,k){if(k>=1)return;alpha(1-clamp(k*3),()=>{const y=lineY();X.save();X.setLineDash([16,11]);X.lineWidth=5;X.strokeStyle=DGRN;X.beginPath();X.moveTo(120,y);X.lineTo(862,y);X.stroke();X.restore();at(495,y,()=>{pc(0,0,140,86,'#A0E4BE',5,6,3);txt('DOUBLE',0,-18,31);txt('£20,000',0,19,33)},-.012,1+.08*pulse(t,C.dbl-.05,.6)+.08*pulse(t,C.four,.6))})}
function marks(t,k){const hide=1-P(t,REW[0],.2),h=t<REW[1],a=h?hide:back(P(t,C.twelve,.3)),b=h?(t<REW[0]?back(P(t,KEY[2][0],.3)):hide):back(P(t,KEY[8][0],.3)),y=960;alpha(1-clamp(k*3),()=>{sticker('FULL: YEAR 12',X1[0],y,42,a,.02,BLB);sticker('FULL: YEAR 14.4',X1[1],y-14,38,b,-.02,ORG)});
 if(k>=1)sticker('£14,000 LESS',X2[2],1040,28,back(P(t,C.abt,.3)),-.03,CARD,RED)}
const woman=(t,k)=>{const q=t>=C.small-.05&&t<99?'wt':t>=C.first-.1&&t<C.jc-.3?'wc':t>=C.jc-.3&&t<C.and?'wt':t<C.chg?'wk':t<REW[0]?'wt':'wk',i=WO[q],s=(q=='wc'?232:216)/(i.height-48);at(mix(495,800,k),G0+4,()=>{X.save();;sh(9,6);X.drawImage(i,-i.width*s/2,-(i.height-24)*s,i.width*s,i.height*s);X.restore()},Math.sin(t*1.7)*.008)};
const EX=['Example: £10,000 growing 6% a year, with and without a','1% yearly charge (6% less 1% is 5%). Compounded yearly.','1 coin = £100, rounded down. Full jar = £20,000. Not a forecast.'];
function example(){pc(490,1298,730,92,CARD,9,4,3);EX.forEach((s,i)=>txt(s,490,1270+i*28,22.5,I,'#22242a','center',600))}
function H1(t,a,b,s,h,c){const e=P(t,b-.16,.16);if(t<a||e>=1)return;const z=Math.min(82,655/(meas(s,100)/100+.36));alpha(1-e,()=>{if(h!=null)hl(490,340,meas(s,z)+z*.3,z,c||PEA,out(P(t,h,.35)));alpha(a<0?1:out(P(t,a,.22)),()=>txt(s,490,342,z))})}
function heads(t){const L=[[-1,'1% CHARGE: 2+ YEARS SLOWER',.3],[C.ten-.05,'BOTH START AT £10,000',C.ten+.2],[C.both-.05,'BOTH GROW 6% A YEAR',C.six],[C.but-.05,'BUT THIS ONE HAS A TAP',C.tap],[C.one-.05,'1% DRIPS OUT EVERY YEAR',C.drips],[C.year-.05,'YEAR 12: FIRST JAR DOUBLED',C.dbl,BLB],[C.jc-.35,'WITH THE CHARGE: NOT YET',C.still],[C.takes-.05,'WITH THE CHARGE: ABOUT 14.4',C.ff],[C.and-.05,'THE GAP KEEPS GROWING',C.keeps],[C.after-.05,'AFTER 30 YEARS',C.thirty],[C.n57-.4,'NO CHARGE: £57,435',C.n57,BLB],[C.wc-.05,'WITH THE CHARGE: £43,219',C.n43],[C.small-.05,'ONE SMALL DRIP',C.drip],[C.abt-.05,'ABOUT £14,000 LESS',C.less]];
 L.forEach((q,i)=>H1(t,q[0],i==0?REW[0]+.15:i+1<L.length?L[i+1][0]+.0:C.full+.5,q[1],q[2],q[3]))}
function endCard(t){const e=t-C.full,u=out(P(e,0,.25));if(u<=0)return;X.save();X.globalAlpha=u;X.translate(CX,790);X.scale(.95+.05*u,.95+.05*u);X.translate(-CX,-790);
 pc(CX,790,660,1040,CARD,31,10);at(CX,272,()=>{X.fillStyle='#E9DFA8cc';X.fillRect(-80,-16,160,34)},-.04);
 at(CX,392,()=>{pc(0,0,540,134,INK,3);X.drawImage(logo,-230,-46.7,460,93.4)},-.014);
 txt('A 1% YEARLY CHARGE',CX,538,62);const s='MEANS A LONGER WAIT';hl(CX,630,meas(s,70)+22,82,PEA,out(P(e,.3,.35)));txt(s,CX,632,70);
 sticker('WATCH THE FULL EPISODE',CX,738,46,back(P(e,.6,.35)),-.015);
 txt('EXAMPLE: YEARS TO DOUBLE AT 6% GROWTH',CX,826,31,O,INK,'center',600);
 [[0,CX-150,'ABOUT 12','NO CHARGE'],[1,CX+150,'ABOUT 14.4','1% CHARGE']].forEach(([j,x,v,l])=>{const p={x,y:1062,s:205/RH};pic(JAR,p);for(let i=0;i<FULL;i++){const[a,b]=slot(i);coin(x+a*p.s,1062+b*p.s,p.s)}alpha(.36,()=>pic(JAR,p));if(j)pic(TAP,p);at(x,1128,()=>{pc(0,0,250,112,j?PEA:BLB,41+j,5,3);txt(l,0,-32,28,A);txt(v,0,17,54)})});
 txt('The narration is an AI-generated voice.',CX,1222,25,I,INK,'center',600);txt('General information only, not financial advice.',CX,1260,25,I,INK,'center',600);X.restore()}
function draw(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(BG,0,0);const gone=P(t,C.full-.16,.15),y=Y(t),k=stage(t);
 if(gone<1){floor2(k);alpha(1-gone,()=>{alpha(seen(t),()=>woman(t,lay(t)));for(const j of[0,1]){pour(j,t,y,k);side(j,t,y,k)}drip(t,k);alpha(seen(t),()=>{const K=lay(t);dbl(t,K);chargeTag(t,k);cal(t,y,K);for(const j of[0,1])valCard(j,t,y,K);marks(t,K)});example()})}else floor2(0);
 strip();if(gone<1)alpha(1-gone,()=>{tag();heads(t)});
 if(t>=C.full)endCard(t);captions(t)}
const EV=[['whoosh',.3,.6],['pop',KEY[2][0],.9],['whoosh',REW[0],1],['pop',C.ten+.2,.6],['pop',C.ten+.5,.6],['whoosh',C.grow,.6],['thud',C.tap,.7],['thud',C.twelve,1],['pop',C.twelve+.05,.7],['chime',C.dbl,.4],['thud',KEY[8][0],1],['pop',KEY[8][0]+.05,.7],['whoosh',MV[0],1],['thud',C.y30+.1,.9],['pop',C.n57,.7],['pop',C.n43,.7],['sting',C.less,.5],['pop',C.abt,.7],['whoosh',C.full,.9],['pop',C.full+.6,.7],['chime',C.full+1.1,.5]];
{let last=12;for(let f=1;f<DUR*30;f++){const y=Y(f/30),n=Math.floor(y+1e-6);if(n>last&&f/30>REW[1])EV.push(['tick',f/30,.9]);last=n}}
async function boot(){await Promise.all([paper,grain,logo,JAR,TAP,...Object.values(WO)].map(i=>i.decode()).concat(['400 20px Anton','500 20px Oswald','600 20px Oswald','700 20px Caveat','600 20px Inter'].map(f=>document.fonts.load(f))));X.imageSmoothingQuality='high';bake();
 const box=CAPS.map(c=>c[2].reduce((a,q)=>a+meas(q[0],50,O,500)+13,-13)+38),lb=LAST.map(l=>meas(l[0],33,O,500)+38);
 return{DUR,C,EV:EV.sort((a,b)=>a[1]-b[1]),caps:CAPS.map(c=>[c[0],c[1],c[2].map(q=>q[0]).join(' ')]).concat(LAST.map(l=>[l[1],l[2],l[0]])),capX:[540-Math.max(...box,...lb)/2,540+Math.max(...box,...lb)/2]}}
function frame(t){draw(t);return cv.toDataURL('image/jpeg',.93).slice(23)}
