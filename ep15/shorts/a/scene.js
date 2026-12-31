// Episode 15 Short A. The same £100, as shopping and as savings, under two balloons. Height = pounds, drawn to scale; the calendar runs year by year.
// Everything is a function of time: frame(t) draws any moment.
const BAL=[im('s_b_or.png'),im('s_b_bl.png')],BASK=im('s_basket.png'),JAR=im('s_jar.png'),MAN={mk:im('s_mk.png'),mt:im('s_mt.png'),mc:im('s_mc.png')};
const G0=1235,PX=3.05,BX=[318,730],OH=162,EW=250,EH=292,CXM=523,VAL=[y=>100*Math.pow(1+F.rs/100,y),y=>100*Math.pow(1+F.rj/100,y)];
const yOf=v=>G0-(v-100)*PX,R0=x=>Math.floor(x+.5),whole=y=>Math.floor(y+1e-6),shown=(j,y)=>R0(VAL[j](whole(y)));
if(shown(0,20)!==F.s20||shown(1,20)!==F.j20||shown(0,27)!==F.s27||shown(1,27)!==F.j27||whole(19.99)!==19)throw 'figures';
const C={twenty:cue('twenty'),ez:cue('easy-access'),t27:cue('twenty-seven'),watch:cue('watch'),shop:cue('this'),jar:cue('this',2),h1:cue('hundred'),h2:cue('hundred',2),goes:cue('goes'),r1:cue('three'),grows:cue('grows'),r2:cue('two'),y20:cue('twenty',2),dbl:cue('doubled'),jq:cue('jar',3),h170:cue('hundred',3),y27:cue('twenty-seven',2),doubles:cue('doubles'),last:cue('last'),now:cue('now'),n260:cue('two',2),so:cue('so'),sd:cue('doubled',2),less:cue('less'),full:cue('full')-.12};
// ---- the year at any moment: a quick run for the hook, a rewind, then the run the voice describes
const KEY=[[0,0],[.7,0],[C.twenty+.1,20],[C.ez+.2,20],[C.t27+.15,27],[C.watch+.1,27],[C.watch+.85,0],[C.goes,0],[C.y20,20],[C.y27-.55,20],[C.doubles+.1,27],[99,27]];
function Y(t){for(let i=1;i<KEY.length;i++)if(t<KEY[i][0]){const[a,p]=KEY[i-1],[b,q]=KEY[i],k=(t-a)/(b-a);return p+(q-p)*(q<p?io(k):k)}return 27}
const when=y=>{for(let i=1;i<KEY.length;i++)if(i>7&&KEY[i][1]>=y&&KEY[i-1][1]<y){const[a,p]=KEY[i-1],[b,q]=KEY[i];return a+(b-a)*(y-p)/(q-p)}};
const REW=[C.watch+.1,C.watch+.85];
let BG;function off(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const Q=X,g=GP;X=c.getContext('2d');GP=null;f();X=Q;GP=g;return c}
function bake(){BG=off(1080,1920,()=>{X.drawImage(paper,0,0);[['rgba(255,188,104,.40)',BX[0]-10],['rgba(150,202,255,.42)',BX[1]+10]].forEach(([c,x],q)=>{X.beginPath();for(let i=0;i<=60;i++){const g=i/60*6.2832,r=1+.02*Math.sin(g*5+q)+.014*Math.sin(g*11);X.lineTo(x+Math.cos(g)*r*225,800+Math.sin(g)*r*430)}X.fillStyle=c;X.fill()})})}
function ground(){X.fillStyle='#CDB086';X.save();sh(18,-3);X.fillRect(-30,G0-6,1140,900);X.restore();X.beginPath();X.rect(-30,G0-6,1140,900);tex()}
function clouds(t){for(const[x0,y,s,v]of[[330,500,.9,7],[700,560,1,-6],[930,590,.75,5],[60,470,.7,6]]){const x=((x0+v*t+200)%1480+1480)%1480-200;X.save();sh(9,5,'#2a1f1430');X.fillStyle='#FBF8F0';X.beginPath();for(const[a,b,r]of[[-52,6,30],[-14,-12,40],[32,-2,34],[62,10,24]]){X.moveTo(x+(a+r)*s,y+b*s);X.arc(x+a*s,y+b*s,r*s,0,7)}X.rect(x-60*s,y+4*s,126*s,30*s);X.fill();X.restore()}}
// a measuring pole: one mark every £10, a number every £50
function pole(){const x=172,top=yOf(272);X.save();sh(8,5);X.fillStyle='#8E6337';X.fillRect(x-10,top,20,G0-top);X.restore();X.beginPath();X.rect(x-10,top,20,G0-top);tex();X.fillStyle=CARD;for(let v=100;v<=270;v+=10)X.fillRect(x-10,yOf(v)-1.5,v%50?11:20,3);for(let v=100;v<=250;v+=50)txt('£'+v,x-37,yOf(v)-(v==100?14:0),23,A,v==200?DGRN:INK)}
function dbl(t){const y=yOf(200);X.save();X.setLineDash([16,11]);X.lineWidth=5;X.strokeStyle=DGRN;X.beginPath();X.moveTo(186,y);X.lineTo(868,y);X.stroke();X.restore();}
function dblSign(t){const y=yOf(200);at(CXM,y,()=>{pc(0,0,132,82,'#A0E4BE',5,6,3);txt('DOUBLE',0,-17,30);txt('£200',0,18,34)},-.012,1+.08*pulse(t,C.dbl-.05,.6)+.08*pulse(t,C.doubles,.6)+.08*pulse(t,C.twenty,.5))}
const BO=js(5),CO=[];for(let i=0;i<30;i++)CO.push([BO()*8,BO()*5]);
// 1 coin in the jar = £10
const jarN=y=>Math.floor(shown(1,y)/10);
function jarCoins(n){for(let i=0;i<n;i++){const r=Math.floor(i/3),c=i%3,x=(c-1)*25+(r%2?5:-5)+CO[i][0]*.5,y=-19-r*15.5;X.fillStyle='#6E4710';X.beginPath();X.ellipse(x,y+3.5,16,8,0,0,7);X.fill();X.fillStyle='#F4B63C';X.beginPath();X.ellipse(x,y,16,8,0,0,7);X.fill();X.strokeStyle='#A9690F';X.lineWidth=1.6;X.beginPath();X.ellipse(x,y,11,5,0,0,7);X.stroke()}}
const cutw=(i,h)=>{const s=h/(i.height-48);return[i.width*s,i.height*s,24*s]};
function pic(i,h,sx=1){const[w,H,p]=cutw(i,h);X.drawImage(i,-w/2*sx,-H+p,w*sx,H)}
function obj(j,y,h=OH){X.save();sh(12,7);if(j){pic(JAR,h)}else pic(BASK,h);X.restore();if(j){X.save();X.scale(h/OH,h/OH);jarCoins(jarN(y));X.restore();alpha(.38,()=>pic(JAR,h))}}
function balloon(j,t,y){const v=VAL[j](y),by=yOf(v),up=clamp((v-100)/8),sw=Math.sin(t*1.15+j*2);
 X.save();X.globalAlpha*=.30*(1-clamp((v-100)/90)*.75);X.fillStyle='#1a120c';X.beginPath();X.ellipse(BX[j],G0+3,j?66:104,10,0,0,7);X.fill();X.restore();
 at(BX[j],by,()=>{const m=-OH-46,rim=j?[[-46,-150],[46,-150],[-24,-156],[24,-156]]:[[-92,-86],[92,-86],[-30,-96],[34,-96]];X.strokeStyle='#5b4126';X.lineWidth=3.5;for(const[a,b]of rim){X.beginPath();X.moveTo(a*.3,m+2);X.lineTo(a,b);X.stroke()}
  const i=BAL[j],s=EW/560;X.save();sh(16,9);X.drawImage(i,-i.width*s/2,m-i.height*s+20*s,i.width*s,i.height*s);X.restore();obj(j,y);
  const q=j?pulse(t,C.h170-.1,.7)+pulse(t,C.h2-.1,.6):pulse(t,C.n260-.05,.7)+pulse(t,C.h1-.1,.6),ly=m-EH*.60;
  at(0,ly,()=>{pc(0,0,176,126,CARD,21+j,6,4);txt(j?'SAVINGS':'SHOPPING',0,-42,29,A,j?BLU:'#A84400');txt('£'+shown(j,y),0,2,54);txt(j?'+2.68% a year':'+3.6% a year',0,44,22,I,INK,'center',600)},0,1+.13*q)},sw*.011*(.3+.7*up))}
function yearTag(j,n,k){if(k<=0)return;sticker('YEAR '+n,BX[j],yOf(200)+58,46,k,j?.02:-.02,j?'#96CAFF':ORG)}
function marks(t,y){const hide=1-P(t,REW[0],.2),hook=t<REW[1];if(hook){yearTag(0,20,t<REW[0]?back(P(t,KEY[2][0],.3)):hide);yearTag(1,27,t<REW[0]?back(P(t,KEY[4][0],.3)):hide)}else{yearTag(0,20,back(P(t,KEY[8][0],.3)));yearTag(1,27,back(P(t,KEY[10][0],.3)))}
 const k=back(P(t,C.n260+.75,.3));if(k>0)at(BX[0],yOf(230)+1,()=>{pc(0,0,232,106,CARD,17,6,4);txt('£'+(F.s27-F.j27)+' MORE',0,-20,46,A,RED);txt('THAN THE SAVINGS',0,29,28,A,INK)},.015,k)}
function cal(t,y){const n=whole(y),p=1+.10*(pulse(t,C.y20,.5)+pulse(t,C.y27,.5));at(CXM,660,()=>{pc(0,0,128,148,CARD,6,8,3);pc(0,-52,128,44,ORG,8,0,2);txt('YEAR',0,-51,30);txt(String(n),0,24,84)},.012,p)}
function man(t){const k=t>=C.so-.05?'mt':t>=C.dbl-.1&&t<C.y27-.5||t>=C.twenty&&t<C.ez?'mc':'mk',i=MAN[k];at(CXM,G0+4+Math.sin(t*2.1)*1,()=>{X.save();sh(9,6);pic(i,k=='mt'?212:218);X.restore()},Math.sin(t*1.7)*.008)}
const EX=['Example: prices +3.6% a year (CPI, year to Nov 2026), savings','+2.68% (average easy access, Dec 2026), if both rates held.','Compounded yearly. 1 coin = £10, rounded down. Not a forecast.'];
function example(){pc(490,1298,730,92,CARD,9,4,3);EX.forEach((s,i)=>txt(s,490,1270+i*28,22.5,I,'#22242a','center',600))}
// ---- headlines: one line across the top while the balloons are low, two short lines on the right once the shopping is up there
function H1(t,a,b,s,h,o={}){const e=P(t,b-.16,.16);if(t<a||e>=1)return;const z=Math.min(80,640/(meas(s,100)/100+.36));alpha(1-e,()=>{if(h!=null)hl(CX-50,340,meas(s,z)+z*.3,z,o.c||'#FFBC68',out(P(t,h,.35)));alpha(a<0?1:out(P(t,a,.22)),()=>txt(s,CX-50,342,z))})}
function H2(t,a,b,s1,s2,a2,h){const e=P(t,b-.16,.16);if(t<a||e>=1)return;const z=q=>Math.min(56,370/(meas(q,100)/100+.2)),x=678;alpha(1-e,()=>{alpha(out(P(t,a,.22)),()=>txt(s1,x,318,z(s1)));if(t>=a2){hl(x,373,meas(s2,z(s2))+14,50,'#FFBC68',out(P(t,h??a2,.3)));alpha(out(P(t,a2,.22)),()=>txt(s2,x,375,z(s2)))}})}
function heads(t){
 H1(t,-1,KEY[3][0]+.05,'PRICES DOUBLE: ABOUT 20 YEARS',.3);
 H2(t,KEY[3][0]+.05,REW[0]+.15,'SAVINGS DOUBLE:','ABOUT 27 YEARS',KEY[3][0]+.4,C.t27);
 H1(t,C.shop-.05,C.goes-.25,'BOTH START AT £100',C.h1);
 H1(t,C.goes-.2,C.grows-.2,'SHOPPING: +3.6% A YEAR',C.r1);
 H1(t,C.grows-.15,C.y20-.3,'SAVINGS: +2.68% A YEAR',C.r2,{c:'#96CAFF'});
 H1(t,C.y20-.25,C.jq-.15,'YEAR 20: SHOPPING DOUBLED',C.dbl);
 H1(t,C.jq-.1,C.y27-.45,'SAVINGS? ONLY £170',C.h170,{c:'#96CAFF'});
 H2(t,C.doubles-.1,C.now-.2,'YEAR 27:','SAVINGS DOUBLE',C.doubles,C.doubles+.15);
 H2(t,C.now-.15,C.so-.1,'BUT SHOPPING','COSTS £260',C.n260-.1);
 H2(t,C.so,C.full+.5,'DOUBLED, BUT','IT BUYS LESS',C.less-.45,C.less)}
function endCard(t){const e=t-C.full,u=out(P(e,0,.25));if(u<=0)return;X.save();X.globalAlpha=u;X.translate(CX,790);X.scale(.95+.05*u,.95+.05*u);X.translate(-CX,-790);
 pc(CX,790,660,1040,CARD,31,10);at(CX,272,()=>{X.fillStyle='#E9DFA8cc';X.fillRect(-80,-16,160,34)},-.04);
 at(CX,392,()=>{pc(0,0,540,134,INK,3);X.drawImage(logo,-230,-46.7,460,93.4)},-.014);
 txt('SAVINGS CAN DOUBLE',CX,538,62);const s='AND STILL BUY LESS';hl(CX,630,meas(s,74)+22,84,'#FFBC68',out(P(e,.3,.35)));txt(s,CX,632,74);
 sticker('WATCH THE FULL EPISODE',CX,738,46,back(P(e,.6,.35)),-.015);
 txt('EXAMPLE: £100 EACH, AFTER 27 YEARS',CX,838,34,O,INK,'center',600);
 [[0,CX-150,F.s27,'SHOPPING'],[1,CX+150,F.j27,'SAVINGS']].forEach(([j,x,v,l])=>{at(x,1040,()=>obj(j,27));at(x,1118,()=>{pc(0,0,232,116,j?'#96CAFF':'#FFBC68',41+j,5,3);txt(l,0,-33,28,A);txt('£'+v,0,18,62)})});
 txt('The narration is an AI-generated voice.',CX,1222,25,I,INK,'center',600);txt('General information only, not financial advice.',CX,1260,25,I,INK,'center',600);X.restore()}
function draw(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(BG,0,0);const gone=P(t,C.full-.16,.15),y=Y(t);clouds(t);ground();
 if(gone<1)alpha(1-gone,()=>{dbl(t);pole();cal(t,y);man(t);marks(t,y);for(const j of[0,1])balloon(j,t,y);dblSign(t);example()});
 strip();if(gone<1)alpha(1-gone,()=>{tag();heads(t)});
 if(t>=C.full)endCard(t);captions(t)}
const EV=[['whoosh',.6,.7],['pop',KEY[2][0],.8],['pop',KEY[4][0],.8],['whoosh',REW[0],1],['pop',C.h1-.1,.6],['pop',C.h2-.1,.6],['whoosh',C.goes,.6],['thud',KEY[8][0],1],['pop',KEY[8][0]+.05,.7],['pop',C.h170,.6],['whoosh',KEY[9][0],.6],['thud',KEY[10][0],1],['pop',KEY[10][0]+.05,.7],['pop',C.n260+.75,.7],['sting',C.less,.5],['whoosh',C.full,.9],['pop',C.full+.6,.7],['chime',C.full+1.1,.5]];
for(let n=1;n<=27;n++)EV.push(['tick',when(n),.9]);
async function boot(){await Promise.all([paper,grain,logo,BASK,JAR,...BAL,...Object.values(MAN)].map(i=>i.decode()).concat(['400 20px Anton','500 20px Oswald','600 20px Oswald','700 20px Caveat','600 20px Inter'].map(f=>document.fonts.load(f))));X.imageSmoothingQuality='high';bake();
 const box=CAPS.map(c=>c[2].reduce((a,q)=>a+meas(q[0],50,O,500)+13,-13)+38),lb=LAST.map(l=>meas(l[0],33,O,500)+38);
 return{DUR,C,EV:EV.sort((a,b)=>a[1]-b[1]),caps:CAPS.map(c=>[c[0],c[1],c[2].map(q=>q[0]).join(' ')]).concat(LAST.map(l=>[l[1],l[2],l[0]])),capX:[540-Math.max(...box,...lb)/2,540+Math.max(...box,...lb)/2]}}
function frame(t){draw(t);return cv.toDataURL('image/jpeg',.93).slice(23)}
