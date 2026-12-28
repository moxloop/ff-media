// Episode 11 Short A. One gap = one month of bills. The benefit plank stops short; the emergency fund is the missing piece.
// Everything is a function of time: frame(t) draws any moment. World scale: GW pixels = £1,800, so every plank is drawn to scale.
const Y=880,DEP=150,A0=230,GW=560,J=GW*F.jsa/F.bill,G=GW-J,S2=700/(3*GW);
if(F.bill!==1800||F.jsa+F.left!==F.bill||3*F.left!==F.three||F.three!==4158||Math.abs(J/GW-F.share)>.0005)throw 'figures';
const T={};for(const k of ['w1','w3','big','post','rock'])T[k]=im('t_'+k+'.jpg');const MAN=im('s_pB.png'),MW=302,MH=1070;
const GOLD='#B4520A',gbp=n=>'£'+n.toLocaleString('en-GB');
const C={bills:cue('bills'),amt:cue('eighteen'),when:cue('when'),jsa:cue('new'),four:cue('four'),reach:cue('reaches'),less:cue('less'),one:cue('one',2),miss:cue('missing'),that:cue('that',2),job:cue('job',2),fund:cue('emergency'),m1:cue('one',3),p1:cue('piece',2),m3:cue('three',2),p3:cue('three',3),tot:cue('four',2),so:cue('so'),size:cue('size'),times:cue('times'),full:cue('full')-.18};
// ---- textures and baked pieces
function off(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;const Q=X,g=GP;X=c.getContext('2d');GP=null;f();X=Q;GP=g;return c}
// a plank seen a little from above; tint keeps the grain
function plank(w,img,col){return off(w+80,240,()=>{X.translate(40,40);const d=DEP*.6;X.save();sh(22,16,'#0a0f1488');X.fillStyle='#3a1f0c';X.fillRect(0,0,w,d+22);X.restore();X.drawImage(img,0,0,img.width*Math.min(1,w/260),img.height,0,0,w,d);X.drawImage(img,0,0,img.width,30,0,d,w,22);
 X.globalCompositeOperation='multiply';X.fillStyle=col;X.fillRect(0,0,w,d+22);X.globalCompositeOperation='source-over';X.fillStyle='#1a0d0480';X.fillRect(0,d,w,22);X.fillStyle='#fff7';X.fillRect(0,d-2,w,2);
 for(const x of[14,w-14])for(const y of[.23,.77]){X.fillStyle='#1d120a';X.beginPath();X.ellipse(x,d*y,4.6,3.4,0,0,7);X.fill()}})}
let BG,RAV,BL,BR,PJ,PG;
function rock(o,e,side){const yf=Y+DEP,q=js(side*7+31),edge=[];for(let yy=yf;yy<3560;yy+=34)edge.push([e-side*(Math.min(90,(yy-yf)*.10)+Math.abs(q())*30),yy]);
 const face=p=>{X.beginPath();X.moveTo(o,yf);X.lineTo(e+side*p,yf);edge.forEach(a=>X.lineTo(a[0]+side*p,a[1]));X.lineTo(o,3560);X.closePath()};
 X.save();sh(26,8,'#0a0f14aa');face(8);X.fillStyle=CARD;X.fill();X.restore();X.save();face(0);X.clip();const l=Math.min(o,e)-60;for(let i=0;i<4;i++){X.save();X.translate(l,yf-10+i*700+(i%2?700:0));X.scale(1,i%2?-1:1);X.drawImage(T.rock,0,0);X.restore()}
 let g=X.createLinearGradient(0,yf,0,yf+60);g.addColorStop(0,'#1a120c99');g.addColorStop(1,'#1a120c00');X.fillStyle=g;X.fillRect(l,yf,2100,60);g=X.createLinearGradient(0,yf+150,0,yf+1500);g.addColorStop(0,'#141c2500');g.addColorStop(1,'#141c25cc');X.fillStyle=g;X.fillRect(l,yf,2100,2600);X.restore();
 const top=(p,j)=>{const z=js(side+91);X.beginPath();X.moveTo(o,Y-p);for(let i=0;i<=20;i++)X.lineTo(o+(e-o)*i/20,Y-p+z()*j);for(let i=1;i<6;i++)X.lineTo(e+side*p+z()*9,Y+DEP*i/6);for(let i=20;i>=0;i--)X.lineTo(o+(e-o)*i/20,yf+p*1.3+z()*j);X.closePath()};
 X.save();sh(12,6);top(8,7);X.fillStyle=CARD;X.fill();X.restore();top(0,5);X.fillStyle='#D3B88A';X.fill();tex()}
function bake(){BG=off(1080,1920,()=>{X.drawImage(paper,0,0);const blob=(x,y,rx,ry,c)=>{X.beginPath();for(let i=0;i<=60;i++){const g=i/60*6.2832,r=1+.017*Math.sin(g*5)+.012*Math.sin(g*11);X.lineTo(x+Math.cos(g)*r*rx,y+Math.sin(g)*r*ry)}X.fillStyle=c;X.fill()};blob(500,800,360,310,'rgba(168,205,232,.6)')});
 RAV=off(1080,1130,()=>{const g=X.createLinearGradient(0,0,0,1130);['#7f95a1','#4b6070','#263542','#141c25','#10171f'].forEach((c,i)=>g.addColorStop(i/4,c));X.fillStyle=g;X.fillRect(0,0,1080,1130);
  for(let L=0;L<4;L++){const q=js(60+L),yy=95+L*115;X.save();sh(16,-5,'#0a0f1480');X.beginPath();X.moveTo(-20,1140);for(let x=-20;x<=1110;x+=38)X.lineTo(x,yy+Math.sin(x*.011+L*2)*26+q()*22);X.lineTo(1110,1140);X.fillStyle=['#5d7482','#3f5361','#2a3a47','#1a2530'][L];X.fill();X.restore()}X.beginPath();X.rect(0,0,1080,1130);tex()});
 BL=off(460,2800,()=>{X.translate(160,-780);rock(-220,A0,1)});BR=off(2000,2800,()=>{X.translate(100,-780);rock(1940,0,-1)});
 PJ=plank(J,T.w3,'#7fd6a2');PG=plank(G,T.big,'#ffcf8a')}
// ---- where things are
const zk=t=>io(P(t,C.m1-.1,1.1)),wide=t=>io(P(t,C.m3-.35,.8));
const gapW=t=>GW*(1+2*wide(t)),cam=t=>{const k=zk(t);return{s:mix(1,S2,k),ax:mix(A0,130,k),y:mix(Y,850,k)}};
const DROP=[C.job-.15,C.p3-.05,C.p3+.3];
const X0=140,XE=186,X1=A0+J-48,X2=A0+J+G*.62;
function man(t){const L=[[C.when,X0,XE,.7],[C.reach-.15,XE,X1,1.1],[C.fund-.1,X1,X2,1.3],[C.so-.1,X2,A0+3*GW+66,2.6]];let x=X0,step=0;for(const[a,p,q,d]of L)if(t>=a){const k=P(t,a,d),e=k<.5?2*k*k:1-2*(1-k)*(1-k);x=mix(p,q,e);step=k<1?Math.sin((t-a)*11):0}return[x,step]}
function trestle(x,h){for(const[dy,s,a]of[[DEP*.2,.8,.45],[DEP*.6,1,0]]){X.save();sh(10,5,'#0a0f1488');X.drawImage(T.post,x-13*s,Y+dy,26*s,h);X.restore();if(a){X.fillStyle=`rgba(20,28,37,${a})`;X.fillRect(x-13*s,Y+dy,26*s,h)}const g=X.createLinearGradient(0,Y+200,0,Y+1200);g.addColorStop(0,'#141c2500');g.addColorStop(1,'#141c25');X.fillStyle=g;X.fillRect(x-14,Y+200,28,h)}}
function dash(x,w,c,a=1){if(a<=0||w<30)return;alpha(a,()=>{X.setLineDash([17,12]);X.lineWidth=6;X.lineCap='round';X.strokeStyle='#0f1218aa';X.strokeRect(x+7,Y+DEP*.18+3,w-14,DEP*.6);X.strokeStyle=c;X.strokeRect(x+7,Y+DEP*.18,w-14,DEP*.6);X.setLineDash([])})}
function drop(im0,x,t,a,dy=520){if(t<a-.32)return;const k=P(t,a-.32,.32),y=-dy*(1-k*k)+(t>a?-10*Math.abs(Math.sin((t-a)*13))*Math.exp(-(t-a)*8):0);X.drawImage(im0,x-40,Y+DEP*.18-40+y)}
function lab(x,y,w,h,r,k,L,seed=5){if(k<=0)return;at(x,y,()=>{pc(0,0,w,h,CARD,seed,7,4);for(const[s,yy,z,f,c,wt]of L)txt(s,0,yy,z,f,c,'center',wt||400)},r,k)}
const EX=['Example bills. Benefit: £95.55 a week at 25 or over, with','enough National Insurance paid, for up to 6 months.'];
function example(t){const q=1+.03*pulse(t,cue('qualify')-.1,.7);at(490,1300,()=>{X.translate(-490,-1300);pc(490,1300,756,84,CARD,9,4,3);EX.forEach((s,i)=>txt(s,490,1283+i*35,25,I,'#22242a','center',600))},0,q)}
function endCard(t){const e=t-C.full,u=out(P(e,0,.25));if(u<=0)return;X.save();X.globalAlpha=u;X.translate(CX,790);X.scale(.95+.05*u,.95+.05*u);X.translate(-CX,-790);
 pc(CX,790,660,1040,CARD,31,10);at(CX,272,()=>{X.fillStyle='#E9DFA8cc';X.fillRect(-80,-16,160,34)},-.04);
 at(CX,392,()=>{pc(0,0,540,134,INK,3);X.drawImage(logo,-230,-46.7,460,93.4)},-.014);
 txt('HOW BIG SHOULD AN',CX,548,78);hl(CX,646,meas('EMERGENCY FUND BE?',74)+22,82,'#FFBC68',out(P(e,.3,.35)));txt('EMERGENCY FUND BE?',CX,648,74);
 sticker('WATCH THE FULL EPISODE',CX,762,46,back(P(e,.6,.35)),-.015);
 const q=back(P(e,.2,.35)),k=.9;if(q>0)at(CX,1040,()=>{X.save();X.scale(k,k);X.drawImage(PJ,-GW/2-40,-40);X.drawImage(PG,-GW/2+J-40,-40);sh(12,6);X.drawImage(MAN,-20,-200,240*MW/MH,240);X.restore()},0,q);
 txt('The narration is an AI-generated voice.',CX,1204,25,I,INK,'center',600);txt('General information only, not financial advice.',CX,1244,25,I,INK,'center',600);X.restore()}
function draw(t){X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(BG,0,0);
 const c=cam(t),b=A0+gapW(t),sx=x=>c.ax+(x-A0)*c.s,sy=c.y,gone=P(t,C.full-.16,.15),pu=(q,a=.05)=>1+a*pulse(t,q,.6);
 X.drawImage(RAV,0,sy+40*c.s);
 X.save();X.translate(c.ax-A0*c.s,sy-Y*c.s);X.scale(c.s,c.s);
 const n=1+2*wide(t),ch=t<C.one?CARD:'#FF8F7A';
 X.drawImage(BL,-160,780);X.drawImage(BR,b-100,780);
 // supports stand at every join, once something rests on them
 const ju=P(t,C.jsa-.05,.12);if(ju>0)alpha(ju,()=>trestle(A0+J-14,2600));
 for(let i=1;i<3;i++){const a=clamp(n-i);if(a>0)alpha(a,()=>{trestle(A0+i*GW,2600);trestle(A0+i*GW+J-14,2600)})}
 if(t<C.jsa)dash(A0,GW,CARD);else dash(A0+J,G,ch,1-P(t,DROP[0]-.1,.12));
 for(let i=1;i<3;i++)dash(A0+i*GW+J,G,'#FF8F7A',clamp((n-i-.4)/.5)*(1-P(t,DROP[i]-.1,.12)));
 drop(PJ,A0,t,C.jsa,520);drop(PG,A0+J,t,DROP[0]);
 for(let i=1;i<3;i++){const a=clamp((n-i-.3)/.4);alpha(a,()=>X.drawImage(PJ,A0+i*GW-40,Y+DEP*.18-40));drop(PG,A0+i*GW+J,t,DROP[i],900)}
 X.restore();
 // the far side
 {const px=sx(b)+26*Math.max(c.s,.8),yb=sy+20*c.s,top=mix(690,672,zk(t));const bx=Math.min(816,px+14);X.save();sh(8,4);X.drawImage(T.post,px-8,top,16,yb-top+14);X.restore();at(bx,top,()=>{pc(-4,0,200,62,CARD,6,6,3)},-.02);at(bx-19,top,()=>txt('PAY RESTARTS',0,1,25,O,INK,'center',600),-.02)}
 {const[x,st]=man(t),h=330*mix(c.s,c.s*1.35,zk(t)),w=h*MW/MH,tee=t>C.less&&t<C.fund?.035*wob(t,C.reach+.95,9,1.6):0;X.save();X.translate(sx(x),sy+(DEP*.18+DEP*.36)*c.s-Math.abs(st)*8*c.s);X.fillStyle='#1a120c55';X.beginPath();X.ellipse(4,-2,w*.42,w*.09,0,0,7);X.fill();X.rotate(st*.018+tee);sh(14,7);X.drawImage(MAN,-w/2,-h,w,h);X.restore()}
 strip();if(gone<1)alpha(1-gone,()=>{const u=1-P(t,C.m1-.15,.2),z=P(t,C.m1+.7,.3),ty=1108;
 // labels under the bridge
 if(u>0)alpha(u,()=>{const f=1-P(t,C.jsa-.1,.15);
  if(f>0)alpha(f,()=>lab(510,ty,400,132,-.012,pu(C.amt,.06),[['£1,800',-15,70,A,INK],['example: one month of bills',44,27,I,INK,600]]));
  lab(262,ty,296,132,-.018,back(P(t,C.jsa,.3))*pu(C.four,.06),[['£414 A MONTH',-21,48,A,DGRN],['New Style Jobseeker’s',22,23,I,INK,600],['Allowance',48,23,I,INK,600]],7);
  const m=back(P(t,C.one-.05,.3));if(m>0){const g=t>=DROP[0];lab(604,ty,348,132,.012,m*pu(g?C.fund:C.miss,.06),[[g?'£1,386':'£1,386 MISSING',-16,g?64:54,A,g?GOLD:RED],[g?'from the emergency fund':'every month without pay',42,26,I,INK,600]],9)}});
 if(z>0)for(let i=0;i<3;i++){const k=i?back(P(t,DROP[i],.3)):z,x=130+700*(i+.5)/3;alpha(i?clamp((n-i-.3)/.4):z,()=>txt('month '+(i+1),x,992,42,V,CARD,'center',700));if(k>0)lab(x,ty-22,214,118,[-.02,.012,-.01][i],k,[['£1,386',-14,54,A,GOLD],['+ £414 benefit',38,24,I,DGRN,600]],5+i)}
 const q=back(P(t,C.tot-.05,.35));lab(420,598,560,150,-.012,q*pu(C.times,.04),[['£4,158',-13,84,A,GOLD],['emergency fund for 3 months: 3 × £1,386',52,26,I,INK,600]],11);
 example(t);tag();
 head(t,-1,C.jsa-.35,'THE JOB ENDS.','THE BILLS DON’T.',{z:92,a1:-1,a2:-1,h2:.15});
 head(t,C.jsa-.2,C.reach-.05,'JOBSEEKER’S ALLOWANCE','ABOUT £414 A MONTH',{z:80,a2:C.four-.1,h2:C.four+.1});
 head(t,C.reach-.02,C.one-.05,'IT REACHES LESS THAN','A QUARTER OF THE WAY',{z:80,h2:C.less+.4});
 head(t,C.one-.02,C.that-.05,'EVERY MONTH','£1,386 IS MISSING',{z:88,h2:C.miss});
 head(t,C.that-.02,C.m1-.05,'THE MISSING PIECE','IS THE FUND’S JOB',{z:88,a2:C.job-.1,h2:C.fund});
 head(t,C.m1-.02,C.m3-.05,'1 MONTH WITHOUT PAY','1 PIECE',{z:80,a2:C.p1-.3,h2:C.p1-.1});
 head(t,C.m3-.02,C.so-.05,'3 MONTHS WITHOUT PAY','3 PIECES',{z:80,a2:C.p3-.05,h2:C.p3+.1});
 head(t,C.so-.02,C.full+.5,'SIZE OF THE FUND =','MISSING PIECE × MONTHS',{z:78,h2:C.times})});
 if(t>=C.full)endCard(t);captions(t)}
const EV=[['pop',C.amt-.05,.6],['thud',C.jsa,1],['pop',C.four,.6],['tick',C.reach+.05,1],['tick',C.reach+.35,1],['tick',C.reach+.65,1],['pop',C.one,.7],['thud',DROP[0],1.2],['chime',C.fund,.6],['tick',C.fund+.1,1],['tick',C.fund+.4,1],['tick',C.fund+.7,1],['whoosh',C.m1-.1,.8],['whoosh',C.m3-.35,.7],['thud',DROP[1],1.2],['thud',DROP[2],1.2],['sting',C.tot,.55],['chime',C.so+2.4,.7],['pop',C.times,.5],['whoosh',C.full,.9],['pop',C.full+.6,.7],['chime',C.full+1.1,.5]];
for(let k=0;k<8;k++)EV.push(['tick',C.so+.1+k*.3,.8]);
async function boot(){await Promise.all([paper,grain,logo,MAN,...Object.values(T)].map(i=>i.decode()).concat(['400 20px Anton','500 20px Oswald','600 20px Oswald','700 20px Caveat','600 20px Inter'].map(f=>document.fonts.load(f))));X.imageSmoothingQuality='high';bake();
 const box=CAPS.map(c=>c[2].reduce((a,q)=>a+meas(q[0],50,O,500)+13,-13)+38),lb=LAST.map(l=>meas(l[0],33,O,500)+38);
 return{DUR,C,EV:EV.sort((a,b)=>a[1]-b[1]),caps:CAPS.map(c=>[c[0],c[1],c[2].map(q=>q[0]).join(' ')]).concat(LAST.map(l=>[l[1],l[2],l[0]])),capX:[540-Math.max(...box,...lb)/2,540+Math.max(...box,...lb)/2]}}
function frame(t){draw(t);return cv.toDataURL('image/jpeg',.93).slice(23)}
