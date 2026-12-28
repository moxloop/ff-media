// Episode 11 Short C. 100 unemployed people sort themselves onto three steps by time out of work so far; a six-month fund reaches the first step only.
// Everything is a function of time: frame(t) draws any moment. One figure = 1 in 100.
const GOLD='#B4520A',G=F.g;if(G.reduce((a,b)=>a+b)!==100||G[1]+G[2]!==F.past)throw 'figures';
const T={};for(const k of ['big','rock'])T[k]=im('t_'+k+'.jpg');
const SRC={A:[im('s_pA.png'),376,1135],B:[im('s_pB.png'),302,1070],Ao:[im('s_pAo.png'),376,1135],Bo:[im('s_pBo.png'),302,1070]},H=112,SP={};
const C={how:cue('how'),far:cue('far'),a:cue('fifty-five'),b:cue('seventeen'),c:cue('twenty-eight'),guide:cue('common'),fund:cue('emergency'),three:cue('three'),six:cue('six',3),bills:cue('bills'),s6:cue('six',4),en:cue('enough'),these:cue('these'),but:cue('but'),f45:cue('forty-five'),past:cue('past'),so:cue('so',3),many:cue('many'),not:cue('not'),full:cue('full')-.12};
function off(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const Q=X,g=GP;X=c.getContext('2d');GP=null;X.imageSmoothingQuality='high';f();X=Q;GP=g;return c}
// ---- the steps: [surface top, surface bottom]
const S=[[575,778],[880,1002],[1078,1212]],SHADE=['#DCC398','#D3B88A','#C8AB7A'];
const jag=(y,s,j)=>{const q=js(s),P=[];for(let x=-20;x<=1180;x+=42)P.push([x,y+q()*j]);return P};
let BG,WALL,FLAT;
function band(P0,yb,col,edge){X.save();sh(14,-4,'#2a1f1455');X.beginPath();X.moveTo(-30,yb);P0.forEach(p=>X.lineTo(p[0],p[1]-7));X.lineTo(1200,yb);X.closePath();X.fillStyle=CARD;X.fill();X.restore();X.beginPath();X.moveTo(-30,yb);P0.forEach(p=>X.lineTo(p[0],p[1]+3));X.lineTo(1200,yb);X.closePath();X.fillStyle=col;X.fill();tex()}
function wall(y0,y1,s){const a=jag(y0,s,7),b=jag(y1,s+4,6).reverse();const path=p=>{X.beginPath();a.forEach((q,i)=>i?X.lineTo(q[0],q[1]-p):X.moveTo(q[0],q[1]-p));b.forEach(q=>X.lineTo(q[0],q[1]+p));X.closePath()};
 X.save();sh(12,4);path(6);X.fillStyle=CARD;X.fill();X.restore();X.save();path(0);X.clip();for(let x=-40;x<1100;x+=T.rock.width)for(let y=y0-10;y<y1+10;y+=T.rock.height*1.06)X.drawImage(T.rock,x,y,T.rock.width,T.rock.height*1.06);const g=X.createLinearGradient(0,y0,0,y1);g.addColorStop(0,'#1a120c88');g.addColorStop(.3,'#1a120c22');g.addColorStop(1,'#1a120c55');X.fillStyle=g;X.fillRect(-20,y0-20,1120,y1-y0+40);X.restore()}
function bake(){for(const k in SRC){const[i,w,h]=SRC[k];SP[k]=off(Math.ceil(H*w/h)*2,H*2,()=>X.drawImage(i,0,0,X.canvas.width,H*2))}
 BG=off(1080,1920,()=>{X.drawImage(paper,0,0);X.beginPath();for(let i=0;i<=60;i++){const g=i/60*6.2832,r=1+.017*Math.sin(g*5)+.012*Math.sin(g*11);X.lineTo(490+Math.cos(g)*r*400,640+Math.sin(g)*r*190)}X.fillStyle='rgba(168,205,232,.6)';X.fill();band(jag(S[0][0],3,8),1240,SHADE[0]);wall(S[2][1],1960,41)});
 WALL=[0,1].map(i=>off(1080,1920,()=>{X.save();X.beginPath();X.rect(0,S[i][1]-14,1080,1400);X.clip();X.fillStyle=SHADE[i+1];X.fillRect(0,S[i+1][0],1080,S[2][1]-S[i+1][0]-6);X.beginPath();X.rect(0,S[i+1][0],1080,S[2][1]-S[i+1][0]-6);tex();wall(S[i][1],S[i+1][0],17+i*9);X.restore()}))}
// ---- 100 people: where each starts and which place on which step they take
const rn=(()=>{let a=77;return()=>{a=(a*16807)%2147483647;return a/2147483647}})();rn();rn();
const PEO=[];{const ROWS=[[14,14,14,13],[9,8],[14,14]],FT=[[638,681,724,767],[946,990],[1150,1196]],place=[];
 ROWS.forEach((R,g)=>R.forEach((n,j)=>{for(let i=0;i<n;i++)place.push([g,340+37.6*i+(j%2?14:0),FT[g][j]])}));
 for(let i=0;i<100;i++){const[g,x,y]=place[i],c=i%20,r=Math.floor(i/20);PEO.push({i,g,k:rn()>.5?'A':'B',fl:rn()>.5,x0:136+37.4*c+(r%2?9:0),y0:770+r*100+(rn()-.5)*7,x1:x+(rn()-.5)*5,y1:y+(rn()-.5)*4,d:rn()})}}
if([0,1,2].some(g=>PEO.filter(p=>p.g===g).length!==G[g]))throw 'crowd';
const T0=[C.a-.35,C.b-.35,C.b-.2];
function people(t){const tint=P(t,C.f45-.05,.35);const L=PEO.map(p=>{const k=P(t,T0[p.g]+p.d*.5,.75),e=io(k);return{p,x:mix(p.x0,p.x1,e),y:mix(p.y0,p.y1,e),hop:k>0&&k<1?Math.abs(Math.sin(k*9.42))*9:0}}).sort((a,b)=>a.y-b.y);
 for(const{p,x,y,hop}of L){const b=p.g===0?9*pulse(t,C.these-.1+p.d*.35,.4):10*pulse(t,C.f45+p.d*.35,.45),w=SP[p.k].width/2,go=k=>X.drawImage(SP[k],-w/2,-H,w,H);X.save();X.translate(x,y);X.fillStyle='#1a120c44';X.beginPath();X.ellipse(2,-1,16,4,0,0,7);X.fill();X.translate(0,-hop-b);if(p.fl)X.scale(-1,1);go(p.k);if(p.g&&tint>0)alpha(tint,()=>go(p.k+'o'));X.restore()}}
// ---- the fund: six planks, one for each month of bills, along the edge of the first step
const PL=i=>i<3?C.three-.15+i*.12:C.six-.05+(i-3)*.12;
function planks(t){for(let i=0;i<6;i++){const a=PL(i);if(t<a-.25)continue;const k=P(t,a-.25,.25),w=122.5,x=122+i*w+w/2-2,y=816-(t<a?170*(1-k*k):5*Math.abs(Math.sin((t-a)*14))*Math.exp(-(t-a)*9));alpha(P(t,a-.25,.1),()=>at(x,y,()=>{X.save();sh(10,7,'#0a0f1488');X.fillStyle='#3a1f0c';X.fillRect(-w/2+1,-27,w-2,62);X.restore();X.drawImage(T.big,i*40,0,Math.min(300,T.big.width-i*40),T.big.height,-w/2+1,-27,w-2,54);X.globalCompositeOperation='multiply';X.fillStyle='#ffe3b5';X.fillRect(-w/2+1,-27,w-2,54);X.globalCompositeOperation='source-over';X.fillStyle='#fff3dfb8';X.fillRect(-w/2+13,-18,w-26,35);txt('month '+(i+1),0,0,27,O,INK,'center',600)}))}}
function lab(x,y,w,h,r,k,L,seed=5){if(k<=0)return;at(x,y,()=>{pc(0,0,w,h,CARD,seed,7,4);for(const[s,yy,z,f,c,wt]of L)txt(s,0,yy,z,f,c,'center',wt||400)},r,k)}
const EX=['ONS, Aug to Oct 2026. 1 figure = 1 in 100 unemployed','people. Time so far, not how long any gap will last.'];
function example(){pc(490,1300,756,84,CARD,9,4,3);EX.forEach((s,i)=>txt(s,490,1283+i*35,25,I,'#22242a','center',600))}
function endCard(t){const e=t-C.full,u=out(P(e,0,.25));if(u<=0)return;X.save();X.globalAlpha=u;X.translate(CX,790);X.scale(.95+.05*u,.95+.05*u);X.translate(-CX,-790);
 pc(CX,790,660,1040,CARD,31,10);at(CX,272,()=>{X.fillStyle='#E9DFA8cc';X.fillRect(-80,-16,160,34)},-.04);
 at(CX,392,()=>{pc(0,0,540,134,INK,3);X.drawImage(logo,-230,-46.7,460,93.4)},-.014);
 txt('HOW BIG SHOULD AN',CX,548,78);hl(CX,646,meas('EMERGENCY FUND BE?',74)+22,82,'#FFBC68',out(P(e,.3,.35)));txt('EMERGENCY FUND BE?',CX,648,74);
 sticker('WATCH THE FULL EPISODE',CX,762,46,back(P(e,.6,.35)),-.015);
 const q=back(P(e,.2,.35));if(q>0)at(CX,1130,()=>{const r=js(5);for(let i=0;i<20;i++){const o=i>=11,k=(PEO[i].k)+(o?'o':''),h=205,w=h*SP[k].width/SP[k].height,x=-262+(i%10)*56+(i>9?18:0)+(o?10:0),y=i>9?0:-48;X.drawImage(SRC[k][0],x-w/2,y-h,w,h)}},0,q);
 txt('The narration is an AI-generated voice.',CX,1204,25,I,INK,'center',600);txt('General information only, not financial advice.',CX,1244,25,I,INK,'center',600);X.restore()}
function draw(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(BG,0,0);
 const gone=P(t,C.full-.16,.15),pu=(q,a=.06)=>1+a*pulse(t,q,.6);
 [C.a-.35,C.b-.35].forEach((a,i)=>{const k=io(P(t,a,.7));if(k>0){X.save();X.beginPath();X.rect(0,0,1080*k,1920);X.clip();X.drawImage(WALL[i],0,0);X.restore()}});
 planks(t);people(t);
 strip();if(gone<1)alpha(1-gone,()=>{const o=t>=C.f45;
 lab(212,676,204,164,-.02,back(P(t,C.a-.05,.3))*pu(C.these),[['55',-24,88,A,INK],['up to 6 months',46,24,I,INK,600]],7);
 lab(212,940,204,128,.015,back(P(t,C.b-.05,.3))*pu(C.f45),[['17',-16,72,A,o?GOLD:INK],['6 to 12 months',38,24,I,INK,600]],9);
 lab(212,1140,204,128,-.012,back(P(t,C.c-.05,.3))*pu(C.f45+.2),[['28',-16,72,A,o?GOLD:INK],['over a year',38,24,I,INK,600]],8);
 example();tag();
 head(t,-1,C.a-.3,'100 UNEMPLOYED PEOPLE','HOW LONG SO FAR?',{z:82,a1:-1,a2:-1,h2:C.how});
 head(t,C.a-.25,C.b-.3,'55 IN 100','UP TO 6 MONTHS',{z:84,h2:C.a+1.2});
 head(t,C.b-.25,C.c-.3,'17 IN 100','6 TO 12 MONTHS',{z:84,h2:C.b+1.1});
 head(t,C.c-.25,C.guide-.1,'28 IN 100','OVER A YEAR',{z:84,h2:C.c+1.1});
 head(t,C.guide-.05,C.s6-.1,'COMMON FUND GUIDE:','3 TO 6 MONTHS OF BILLS',{z:80,a2:C.three-.2,h2:C.three});
 head(t,C.s6-.05,C.but-.1,'6 MONTHS OF BILLS','ENOUGH SO FAR FOR 55',{z:80,a2:C.en,h2:C.these});
 head(t,C.but-.05,C.so-.1,'17 + 28 = 45 IN 100','ALREADY PAST 6 MONTHS',{z:80,a2:C.past-.6,h2:C.past});
 head(t,C.so-.05,C.full+.5,'A 6-MONTH FUND COVERS','MANY GAPS, NOT ALL',{z:80,a2:C.many-.1,h2:C.not})});
 if(t>=C.full)endCard(t);captions(t)}
const EV=[['pop',.3,.5],['whoosh',C.a-.35,.7],['pop',C.a,.7],['whoosh',C.b-.35,.7],['pop',C.b,.7],['pop',C.c,.8],['chime',C.these,.6],['sting',C.f45,.5],['pop',C.past,.6],['chime',C.not,.5],['whoosh',C.full,.9],['pop',C.full+.6,.7],['chime',C.full+1.1,.5]];
for(let i=0;i<6;i++)EV.push(['thud',PL(i),.6]);for(let k=0;k<5;k++){EV.push(['tick',C.a-.2+k*.2,.8]);EV.push(['tick',C.b-.2+k*.2,.8])}
async function boot(){await Promise.all([paper,grain,logo,...Object.values(SRC).map(a=>a[0]),...Object.values(T)].map(i=>i.decode()).concat(['400 20px Anton','500 20px Oswald','600 20px Oswald','700 20px Caveat','600 20px Inter'].map(f=>document.fonts.load(f))));X.imageSmoothingQuality='high';bake();
 const box=CAPS.map(c=>c[2].reduce((a,q)=>a+meas(q[0],50,O,500)+13,-13)+38),lb=LAST.map(l=>meas(l[0],33,O,500)+38);
 return{DUR,C,EV:EV.sort((a,b)=>a[1]-b[1]),caps:CAPS.map(c=>[c[0],c[1],c[2].map(q=>q[0]).join(' ')]).concat(LAST.map(l=>[l[1],l[2],l[0]])),capX:[540-Math.max(...box,...lb)/2,540+Math.max(...box,...lb)/2]}}
function frame(t){draw(t);return cv.toDataURL('image/jpeg',.93).slice(23)}
