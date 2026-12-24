// Figures Forward Shorts drawing kit, from Episode 6 Short C
const cv=document.getElementById('c');let X=cv.getContext('2d',{alpha:false});
const INK='#141B34',CARD='#FBF8F0',KRAFT='#CDB086',ORG='#FF8A1F',RED='#C63A2B',DGRN='#1F7A4F',BLU='#0F62B8';
const A='Anton',O='Oswald',V='Caveat',I='Inter',CX=540;
const im=n=>{const i=new Image();i.src=n;return i},paper=im('paper.png'),grain=im('grain.png'),logo=im('logo.png');let GP;
// figures, checked before anything is drawn
const YRS=26,POT=k=>Math.round(100*Math.pow(1.0268,k));
if(POT(26)!==199||POT(27)<=200||100+100!==200||POT(26)-100!==99)throw 'figures';
const js=s=>{let a=s*9301+49297;return()=>{a=(a*16807+11)%2147483647;return a/2147483647-.5}};
function txt(s,x,y,z,f=A,c=INK,al='center',w=400){X.font=`${w} ${z}px ${f}`;X.textAlign=al;X.textBaseline='middle';X.fillStyle=c;X.fillText(s,x,y);return X.measureText(s).width}
const meas=(s,z,f=A,w=400)=>{X.font=`${w} ${z}px ${f}`;return X.measureText(s).width};
function poly(x,y,w,h,s,j=5){const q=js(s),P=[],n=Math.max(2,Math.round(w/70)),k=Math.max(1,Math.round(h/70));for(let i=0;i<n;i++)P.push([x-w/2+w*i/n,y-h/2+q()*j]);for(let i=0;i<k;i++)P.push([x+w/2+q()*j,y-h/2+h*i/k]);for(let i=0;i<n;i++)P.push([x+w/2-w*i/n,y+h/2+q()*j]);for(let i=0;i<k;i++)P.push([x-w/2+q()*j,y+h/2-h*i/k]);X.beginPath();P.forEach((p,i)=>i?X.lineTo(...p):X.moveTo(...p));X.closePath()}
function sh(b=16,o=8,c='#2a1f1466'){X.shadowColor=c;X.shadowBlur=b;X.shadowOffsetX=o*.6;X.shadowOffsetY=o}
function tex(){X.save();X.clip();X.globalCompositeOperation='multiply';GP=GP||X.createPattern(grain,'repeat');X.fillStyle=GP;X.fillRect(-3000,-3000,6000,6000);X.restore()}
function pc(x,y,w,h,col,s=1,o=8,j=5){X.save();sh(o*2,o);poly(x,y,w,h,s,j);X.fillStyle=col;X.fill();X.restore();poly(x,y,w,h,s,j);tex()}
const at=(x,y,f,r=0,s=1)=>{X.save();X.translate(x,y);X.rotate(r);if(s!==1)X.scale(s,s);f();X.restore()};
function hl(x,y,w0,h,c,k=1){if(k<=0)return;x-=w0/2*(1-k);const w=w0*k;X.save();X.globalCompositeOperation='multiply';X.fillStyle=c;X.beginPath();X.moveTo(x-w/2,y-h/2+5);X.lineTo(x+w/2,y-h/2-3);X.lineTo(x+w/2+6,y+h/2-4);X.lineTo(x-w/2+5,y+h/2+4);X.fill();X.restore()}
const lg=(x0,y0,x1,y1,st)=>{const g=X.createLinearGradient(x0,y0,x1,y1);st.forEach((c,i)=>g.addColorStop(i/(st.length-1),c));return g};
// a shape with a white cut-out edge, then its fill and grain
function cut(path,fill,e=9){X.save();sh(16,8);path();X.lineJoin='round';X.lineWidth=e*2;X.strokeStyle=CARD;X.stroke();X.fillStyle=CARD;X.fill();X.restore();inner(path,fill)}
function inner(path,fill){path();X.fillStyle=fill;X.fill();path();tex()}
function tag(){at(224,198,()=>{pc(0,0,228,62,INK,3);X.drawImage(logo,-98,-20,196,40)},-.026);at(330,166,()=>{X.fillStyle='#E9DFA8bb';X.fillRect(-38,-11,76,22)},.35)}
function strip(){pc(658,187,424,40,INK,4,5,3);txt('General information, not financial advice',658,188,20.5,I,'#fff','center',600)}
// ---- time helpers
const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x,mix=(a,b,k)=>a+(b-a)*k,P=(t,a,d)=>clamp((t-a)/d),out=k=>1-Math.pow(1-k,3),io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;
const back=k=>k<=0?0:k>=1?1:1+2.7*Math.pow(k-1,3)+1.7*Math.pow(k-1,2),wob=(t,a,f,d)=>t<a?0:Math.sin((t-a)*f)*Math.exp(-(t-a)*d),pulse=(t,a,d=.7)=>Math.sin(P(t,a,d)*Math.PI);
const alpha=(a,f)=>{if(a<=0)return;X.save();X.globalAlpha*=a;f();X.restore()};
const cue=(w,n=1)=>{for(const q of W)if(q[0].toLowerCase().replace(/[^a-z'-]/g,'')===w&&--n===0)return q[1];throw 'cue '+w};
const VEND=W[W.length-1][2],LAST=[['The narration is an AI-generated voice.',VEND+.2,VEND+1.9],['General information only, not financial advice.',VEND+1.9,VEND+3.9]],DUR=Math.round((VEND+3.9)*30)/30;
// ---- headline
function head(t,a,b,l1,l2,o={}){const e=P(t,b-.18,.18);if(t<a||e>=1)return;alpha(1-e,()=>{const z=o.z||90,y=l2?346:398,one=(s,y,q,h)=>{const k=out(P(t,q,.26));if(k<=0)return;if(h!=null)hl(CX,y-2,meas(s,z)+z*.36,z,'#FFBC68',out(P(t,h,.35)));alpha(k,()=>txt(s,CX,y-(1-k)*24,z))};one(l1,y,o.a1??a,o.h1);if(l2)one(l2,y+103,o.a2??a+.1,o.h2)})}
function sticker(s,x,y,z,k,r=0,c=ORG,fg=INK,f=A,w=400){if(k<=0)return;at(x,y,()=>{pc(0,0,meas(s,z,f,w)+z*.8,z*1.36,c,s.length+3,6,3);txt(s,0,z*.03,z,f,fg,'center',w)},r,k)}
// ---- captions: short groups, broken at punctuation
// £ on screen, "pounds" in the voice: spoken amounts become one caption word that lasts as long as the words it stands for
const CW=[];{const F=[[['three','thousand','pounds'],'£3,000'],[['eighty-six','pounds','forty-nine'],'£86.49'],[['eight','hundred','and','ninety-eight','pounds'],'£898'],[['three','hundred','and','forty-two'],'£342']],n=q=>q[0].toLowerCase().replace(/[^a-z'-]/g,'');for(let i=0;i<W.length;){const f=F.find(f=>f[0].every((x,k)=>W[i+k]&&n(W[i+k])===x));if(f){const z=W[i+f[0].length-1];CW.push([f[1]+(/[.,:]$/.exec(z[0])||[''])[0],W[i][1],z[2]]);i+=f[0].length}else CW.push(W[i++])}}
const GR=[];{let g=[];for(const w of CW){if(g.length&&[...g,w].map(q=>q[0]).join(' ').length>30){GR.push(g);g=[]}g.push(w);if(/[.,:]$/.test(w[0])){GR.push(g);g=[]}}if(g.length)GR.push(g);for(let i=GR.length-1;i>0;i--)if(GR[i].length==1&&!/[.,:]$/.test(GR[i-1].at(-1)[0])&&GR[i-1].length>2)GR[i].unshift(GR[i-1].pop())}
const CAPS=GR.map((g,i)=>[g[0][1]-.05,i+1<GR.length?Math.min(GR[i+1][0][1]-.05,g.at(-1)[2]+.6):g.at(-1)[2]+.15,g]);
const capBox=[];
function pill(W0){X.fillStyle='#22232A';X.beginPath();X.roundRect(CX-W0/2-19,1358,W0+38,74,12);X.fill()}
function captions(t){for(const [s,a,b] of LAST)if(t>=a&&t<b){const w=meas(s,33,O,500);pill(w);txt(s,CX,1395,33,O,CARD,'center',500)}
 const c=CAPS.find(c=>t>=c[0]&&t<c[1]);if(!c)return;const z=50,sp=13,g=c[2],w=g.map(q=>meas(q[0],z,O,500)),W0=w.reduce((a,b)=>a+b,0)+sp*(g.length-1);pill(W0);let x=CX-W0/2;g.forEach((q,i)=>{const on=t>=q[1]-.04&&t<(g[i+1]?g[i+1][1]-.04:q[2]+.3);txt(q[0],x,1395,z,O,on?'#FFB45E':CARD,'left',500);x+=w[i]+sp})}
