// Episode 9 helpers. Main picture: a pile of £1,000 bundles, 8 to a row, drawn to scale. Blue = invested money, orange = the first ten years.
let LOG={};const EV=[];const ev=(t,k,g=1)=>EV.push([+t.toFixed(3),k,g]);const FOOT='#2c2e34',ORT='#B4520A',BLT='#0F4E8C';
const comma=n=>'£'+Math.round(n).toLocaleString('en-GB');
const pop=(t,a,f,d=.38)=>{const k=back(P(t,a,d));if(k>0)f(k)};
const ptag=(t,a,x,y,w,h,l,o={})=>pop(t,a,k=>at(x,y,()=>tag(0,0,w,h,l,o),0,k*(o.p?1+.07*pulse(t,o.p,.6):1)));
const stk=(t,a,s,x,y,z,o={})=>pop(t,a,k=>at(x,y,()=>sticker(s,0,0,z,1,o.r||0,o.c||CARD,o.fg||INK,o.f||A,o.w||400),0,k*(o.p?1+.07*pulse(t,o.p,.6):1)));
const hnd=(t,a,s,x,y,z,r=-.01,c=INK)=>hand(s,x,y+(1-out(P(t,a,.3)))*14,z,P(t,a,.3),r,c);
function cam(t,a,b,f,z=.02){const s=1+z*P(t,a,b-a);X.save();X.translate(960,600);X.scale(s,s);X.translate(-960,-600);f();X.restore()}
const LC=new Map();function layer(key,W0,H0,f){let c=LC.get(key);if(!c){if(LC.size>120)LC.delete(LC.keys().next().value);c=document.createElement('canvas');c.width=W0;c.height=H0;const o=X;X=c.getContext('2d');X.imageSmoothingQuality='high';f();X=o;LC.set(key,c)}return c}
function note2(L){const w=Math.max(...L.map(s=>meas(s,26,I,600)))+50,h=16+34*L.length;pc(48+w/2,1066-h/2,w,h,CARD,9,5,3);L.forEach((s,i)=>txt(s,72,1066-h+26+i*34-(L.length>1?2:0),26,I,'#22252b','left',600))}
const Q=(s,o)=>{const r={};for(const k in o){const v=o[k];r[k]=Array.isArray(v)?cue(s,v[0],v[1]):cue(s,v)}return r};
const bg=(t,...b)=>{X.drawImage(paper,0,0);b.forEach(q=>blob(...q,t,q[2]%7))};
const sprx=(k,x,yb,h,o={})=>{X.save();X.globalAlpha*=.32;X.fillStyle='#1a120c';X.beginPath();X.ellipse(x+h*.04,yb-2,h*(o.sw||.36),h*.045,0,0,7);X.fill();X.restore();sprite(k,x,yb,h,o)};
// ---- people: whole figures, swapped as they get older
function folk(t,k,x,yb,h,o={}){const [w,H,p]=SD[k],s=h/(H-2*p),c=layer(['f',k,h].join(),Math.ceil(w*s)+2,Math.ceil(H*s)+2,()=>X.drawImage(S[k],0,0,w*s,H*s)),u=o.walk||0,ph=t*10,dy=-Math.abs(Math.sin(ph))*h*.035*u,r=Math.sin(ph)*.04*u+(o.r||0)+.009*Math.sin(t*1.7+x)*(1-u);X.save();X.globalAlpha*=.33;X.fillStyle='#1a120c';X.beginPath();X.ellipse(x+h*.05,yb-h*.008,h*.2,h*.03,0,0,7);X.fill();X.restore();X.save();X.translate(x,yb+dy);X.rotate(r);if(o.flip)X.scale(-1,1);if(o.s)X.scale(o.s,o.s);sh(12,6,'#2a1f1455');X.drawImage(c,-c.width/2,-(H-p)*s);X.restore()}
const AF=[['f25',0],['f45',40],['f65',57]],AM=[['m35',0],['m45',43],['m65',57]];
const aged=(L,a)=>{let k=L[0][0];for(const q of L)if(a>=q[1])k=q[0];return k};
// ---- bundles
const BR=305/732,ST=.53*BR; // sprite shape, and the height of its front edge
const bun=(k,w)=>layer(['b',k,Math.round(w*10)].join(),Math.ceil(w*1.02)+2,Math.ceil(w*BR)+4,()=>X.drawImage(S[k],4,4,732,305,1,1,w,w*BR));
let NOW=0;const JT=[];{const r=rnd(91);r();for(let i=0;i<700;i++)JT.push([(r()-.5),(r()-.5)])}
const WR=(n,per=8)=>Math.ceil(Math.round(n)/per),WH=(n,w=70,per=8)=>WR(n,per)*w*ST; // rows, height of the front edges
// wall(): bundle i sits at row i/per; o.k(i) picks the colour, o.f(i) = [dx,dy,rotation,alpha] moves it, o.fall: how many of the newest are still dropping in
function wall(x,yb,n,o={}){const w=o.w||70,per=o.per||8,h=w*ST,a0=o.from||0,N=Math.round(n),cnt={};const x0=x-per*w/2;if(N<=0)return cnt;
 if(!a0&&!o.noshadow){X.save();X.globalAlpha*=.36;X.filter='blur(9px)';X.fillStyle='#2a1f14';X.fillRect(x0-6,yb-12,per*w+26,24);X.restore()}
 for(let i=a0;i<N;i++){const r=Math.floor(i/per),c=i%per,k=o.k?o.k(i):'bb';if(!k)continue;const j=JT[i%700],q=o.f?o.f(i):null;let dx=j[0]*w*.045,dy=0,rt=0,al=1;if(q){dx+=q[0];dy+=q[1];rt=q[2]||0;al=q[3]??1}if(o.fall&&n-i<o.fall){const u=clamp((n-i)/o.fall);dy-=(1-u)*(1-u)*90;al*=clamp(u*3)}
  if(al<=0)continue;cnt[k]=(cnt[k]||0)+1;const b=bun(k,w),X0=x0+c*w+dx,Y0=yb-(r+1)*h-(w*BR-h)+dy;if(al<1){X.save();X.globalAlpha*=al}if(rt){at(X0+w/2,Y0+h,()=>X.drawImage(b,-w/2,-h),rt)}else X.drawImage(b,X0-1,Y0-1);if(al>=1&&!rt){const g=1-Math.abs((c+r*.3)-((NOW%3)/3*34-4))/1.6;if(g>0){X.save();X.globalCompositeOperation='screen';X.globalAlpha*=.85*g;X.drawImage(b,X0-1,Y0-1);X.restore()}}if(al<1)X.restore()}
 return cnt}
// dashed outline of bundles a..b of a pile: the shape that is missing
function gapBox(x,yb,a,b,o={}){const w=o.w||70,per=o.per||8,h=w*ST,L=x-per*w/2,R=x+per*w/2,ra=Math.floor(a/per),ca=a%per,rb=Math.floor(b/per),cb=b%per,y=r=>yb-r*h-(w*BR-h)*.55;if(b-a<1)return;X.save();X.beginPath();
 X.moveTo(L,y(ra+(ca?1:0)));if(ca){X.lineTo(L+ca*w,y(ra+1));X.lineTo(L+ca*w,y(ra))}X.lineTo(R,y(ra));X.lineTo(R,y(rb));if(cb){X.lineTo(L+cb*w,y(rb));X.lineTo(L+cb*w,y(rb+1));X.lineTo(L,y(rb+1))}else X.lineTo(L,y(rb));X.closePath();
 X.fillStyle=o.fill||'rgba(255,138,31,.13)';X.fill();X.setLineDash([16,12]);X.lineDashOffset=-(o.t||0)*22;X.lineWidth=5;X.lineCap='round';X.strokeStyle=o.c||ORT;X.stroke();X.restore()}
function slipN(x,y,w,h,s,c=CARD,o={}){at(x,y,()=>{pc(0,0,w,h,c,o.s||4,6,2);X.lineWidth=2.5;X.strokeStyle=o.e||'#0f121855';X.strokeRect(-w/2+7,-h/2+7,w-14,h-14);txt(s,0,2,h*.56,A,o.fg||INK);if(o.sub)txt(o.sub,0,h*.32,h*.15,O,FOOT,'center',600)},o.r||0,o.k??1)}
const drop=(t,a,d=.36)=>{const k=P(t,a,d);return k<=0?null:[-(1-k*k)*420,clamp(k*4)]};
const ageCard=(x,y,a,s=.8,lab='AGE')=>dayCard(x,y,lab,''+a,s);
const slide1=(t,ks)=>kf(t,ks);
async function boot(){await Promise.all(['40px Anton','600 40px Oswald','700 40px Caveat','600 40px Inter','400 40px Inter'].map(f=>document.fonts.load(f)));await Promise.all([paper,grain,logo,mark,...Object.values(S)].map(i=>i.decode()));X.imageSmoothingQuality='high';mkCoins();tint('dk1','#5a2f08','source-atop',.2);tint('dk2','#3f1f06','source-atop',.38);mkHeap();face('grn','#fff','#a9670f','#5b3206');return 1}
const HC=new Map();function heapC(x,yb,n,R,H,d){if(n<=0)return 0;const key=[n,R,H,d].join();let c=HC.get(key);if(!c){if(HC.size>6)HC.delete(HC.keys().next().value);c=document.createElement('canvas');c.width=2*R+160;c.height=H+R*.2+190;const o=X;X=c.getContext('2d');X.imageSmoothingQuality='high';heap(R+80,H+100,n,R,H,d,'tmp');X=o;HC.set(key,c);c.n=COUNT.tmp}X.drawImage(c,x-R-80,yb-H-100);return c.n}
function glints(t,x,yb,n,R,H,seed=1){if(n<20)return;const f=Math.cbrt(n/3000);for(let i=0;i<3;i++){const u=(t+i*.5)/1.5,k=Math.floor(u),q=u-k,r=rnd(seed*31+k*7+i*131+5);r();const h=r()*.8,s=(r()-.5)*1.5*(1-h),a=Math.sin(q*Math.PI);at(x+s*R*f,yb-h*H*f*.92-8,()=>{X.globalAlpha=a*.95;X.fillStyle='#fffbe6';X.beginPath();for(let j=0;j<8;j++){const g=j/8*6.2832,L=j%2?4:22*a;X.lineTo(Math.cos(g)*L,Math.sin(g)*L)}X.fill()},q*.6)}}
