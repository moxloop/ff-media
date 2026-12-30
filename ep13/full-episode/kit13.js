// Episode 13 helpers. Main picture: one glass pension pot (1 coin = £1,000, counted) paying a stack of coins onto each age of a ruler, 65 to 100.
const AX=a=>95+(a-65)*48.6,BASE=890,TH=6.6; // slot centre for an age, floor of the stacks, height of one coin
const K=n=>Math.round(n/1000);
// the sum itself, as in figs.py
function run(start,ret=[],g=.05,pot=250000,last=100){let age=65,w=start,i=0;const R=[];while(age<=last){if(pot<w-1e-9){R.push({age,pot,inc:w,paid:0});return R}const r=i<ret.length?ret[i]:g,after=pot-w,end=after*(1+r);R.push({age,pot,inc:w,after,end,r,paid:1});pot=end;w*=1.025;age++;i++}return R}
const outAge=R=>R[R.length-1].paid?null:R[R.length-1].age;
const R15=run(15000),R20=run(20000),R12=run(12500),R10=run(10000,[],.03),BADK=[...Array(16).keys()].map(k=>run(15000,[...Array(k).fill(.05),-.2,-.1]));
// ---- the pot
const PRF=[[0,118],[34,172],[110,212],[210,220],[300,200],[362,152],[396,132],[432,132],[470,146]];
const hw=y=>{let i=0;while(i<PRF.length-2&&y>PRF[i+1][0])i++;const p=PRF[Math.max(0,i-1)],a=PRF[i],b=PRF[i+1],q=PRF[Math.min(PRF.length-1,i+2)],u=clamp((y-a[0])/(b[0]-a[0])),m1=(b[1]-p[1])/2,m2=(q[1]-a[1])/2;return (2*u**3-3*u*u+1)*a[1]+(u**3-2*u*u+u)*m1+(-2*u**3+3*u*u)*b[1]+(u**3-u*u)*m2};
const PC=[];{const r=rnd(77);r();let row=0;while(PC.length<290){const y=17+row*10.7,w=hw(y)-33,c=Math.floor(2*w/47)+(row%2);for(let i=0;i<c&&PC.length<290;i++)PC.push([-w+2*w*(c>1?i/(c-1):.5)+(r()-.5)*10,-y+(r()-.5)*4,[0,1,2,6][Math.floor(r()*4)],row]);row++}}
const potTop=n=>-(17+(PC[Math.max(0,Math.min(289,Math.round(n)-1))][3])*10.7);
function potPath(p=0){X.beginPath();for(let y=0;y<=470;y+=6)X.lineTo(hw(y)+p,-y);for(let y=470;y>=0;y-=6)X.lineTo(-hw(y)-p,-y);X.closePath()}
// o.green: how many of the top coins are new growth; o.lab: paper label on the neck
function pot(t,x,yb,s,n,o={}){const N=Math.max(0,Math.round(n));at(x,yb,()=>{X.save();X.globalAlpha*=.34;X.fillStyle='#1a120c';X.beginPath();X.ellipse(16,-2,190,17,0,0,7);X.fill();X.restore();
 X.save();sh(22,10);potPath(9);X.fillStyle=CARD;X.fill();X.restore();potPath();X.fillStyle='#c6dbe1';X.fill();tex();X.fillStyle='#33566633';X.beginPath();X.ellipse(0,-470,146,24,0,0,7);X.fill();
 X.save();potPath(-3);X.clip();for(let i=0;i<N;i++){const c=PC[i],set=o.green&&i>=N-o.green?VAR.gr:o.tint&&i>=o.tint[0]&&i<o.tint[1]?VAR[o.tint[2]]:CN;cset(set,c[0],c[1],54,c[2]);const g=1-Math.abs(c[0]/46+c[3]*.35-((t%3.2)/3.2*26-7))/1.5;if(g>0){X.save();X.globalCompositeOperation='screen';X.globalAlpha*=.6*g;cset(set,c[0],c[1],54,c[2]);X.restore()}}X.restore();
 X.save();potPath();X.clip();X.fillStyle='#ffffff4a';X.beginPath();X.ellipse(-150,-215,15,120,.10,0,7);X.fill();X.beginPath();X.ellipse(-112,-230,5,100,.10,0,7);X.fill();X.fillStyle='#17324026';X.beginPath();X.ellipse(196,-190,34,210,-.05,0,7);X.fill();X.restore();
 potPath();X.lineWidth=5;X.strokeStyle='#4f7482';X.stroke();X.beginPath();X.ellipse(0,-470,146,24,0,0,7);X.lineWidth=11;X.strokeStyle='#8fb0ba';X.stroke();X.lineWidth=3;X.strokeStyle='#4f7482';X.stroke();
 if(o.lab){at(0,-412,()=>{pc(0,0,o.lw||270,70,CARD,6,5,3);txt(o.lab,0,2,o.lz||50,A,o.lc||INK)},-.012)}},o.r||0,s);return N}
// ---- coins standing in a stack; count is exact
function stack(x,yb,n,o={}){const d=o.d||46,th=o.th||TH*d/46,set=o.set||CN,N=Math.max(0,Math.round(n));if(N&&!o.ns){X.save();X.globalAlpha*=.3;X.fillStyle='#1a120c';X.beginPath();X.ellipse(x+5,yb-1,d*.56,d*.17,0,0,7);X.fill();X.restore()}const gl=1-Math.abs(x-((NOW%2.8)/2.8*2300-190))/75;for(let i=0;i<N;i++){const j=JT[(i*7+Math.abs(Math.round(x)))%700],X1=x+j[0]*d*.07,Y1=yb-d*.17-i*th,v=[0,0,1,0][i%4];cset(set,X1,Y1,d,v);if(gl>0){X.save();X.globalCompositeOperation='screen';X.globalAlpha*=.75*gl;cset(set,X1,Y1,d,v);X.restore()}}return N}
function ring(x,yb,d=46,c='#4d3a1e',k=1){if(k<=0)return;alpha(k,()=>{X.save();X.setLineDash([6,5]);X.lineWidth=d>60?4:3;X.strokeStyle=c;X.beginPath();X.ellipse(x,yb-7,d*.44,d*.15,0,0,7);X.stroke();X.restore()})}
function ruler(y=930,o={}){const a0=AX(65)-34,a1=AX(100)+34;pc((a0+a1)/2,y,a1-a0,60,'#D9BE8E',12,8,3);for(let a=65;a<=100;a++){X.fillStyle=INK;const m=a%5==0;X.fillRect(AX(a)-(m?2.5:1.2),y-30,m?5:2.4,m?20:12)}for(let a=65;a<=100;a+=5)txt(''+a,AX(a),y+10,32,O,INK,'center',600)}
// a flag planted at the first age the pot can't pay in full
function flag(t,a,age,l,o={}){const k=back(P(t,a,.4));if(k<=0)return;const x=o.x??AX(age),h=o.h||430,z=o.z||74,W1=meas(l,z),W2=o.sub?meas(o.sub,27,O,600):0,w=Math.max(W1,W2)+44,H=z*1.22+(o.sub?38:8);alpha(o.al??1,()=>{X.save();sh(6,4);X.fillStyle=INK;X.fillRect(x-4,mix(BASE,h,Math.min(1,k)),8,BASE-mix(BASE,h,Math.min(1,k)));X.restore();
 at(x,h,()=>{pc(w/2+2,H/2,w,H,o.c||ORG,l.length+7,6,4);txt(l,w/2+2,z*.66,z,A,o.fg||INK);if(o.sub)txt(o.sub,w/2+2,z*1.22+12,27,O,o.fg||INK,'center',600)},.012*Math.sin(t*2.4+age),k*(o.p?1+.08*pulse(t,o.p,.6):1))})}
const woman=a=>a<74?'w65':a<89?'w80':'w95',man=a=>a<74?'h65':a<89?'h80':'h95';
const FH={w65:1,w80:.97,w95:.89,h65:1,h80:.985,h95:.94};
const who=(t,k,x,yb,h,o)=>folk(t,k,x,yb,h*FH[k],o);
// money left in the pot after u years, smooth between birthdays
const left=(R,u)=>{const i=Math.min(R.length-1,Math.floor(u)),a=R[i];if(!a.paid)return a.pot;const f=u-i;return f<.4?mix(a.pot,a.after,f/.4):mix(a.after,a.end,(f-.4)/.6)};
const bal=(R,u)=>{const i=Math.min(R.length-1,Math.floor(u+1e-9)),a=R[i];return Math.abs(u-Math.round(u))<1e-6||!a.paid?a.pot:a.after};
// the main picture: shelf, pot, person, ruler, one stack for every year paid. u = years done
const PX=292,PY=660;
function mainPic(t,R,u,o={}){let c={pot:0,st:[]};const B0=o.bal??bal(R,Math.min(u,R.length-1)),n=K(B0);
 // coins in the air, behind the pot and the shelf
 if(o.fly&&u<R.length-1&&u>0){const x1=AX(65+Math.floor(u));for(let j=0;j<7;j++){const q=(t*1.7+j/7)%1,x=mix(PX,x1,q),y=mix(225,BASE-70,q*q)-260*q*(1-q);coin(x,y,42,Math.floor(t*13+j*3)%8)}}
 if(!o.noshelf){plank(PY,30,-60,725);c.pot=pot(t,PX,PY+4,.9,n,{lab:o.lab===undefined?comma(B0):o.lab,lc:o.lc,green:o.green});if(o.who!==0)who(t,woman(65+Math.min(u,R.length-1)),612,PY+6,o.fh||360,{})}
 ruler();for(let a=65;a<=100;a++)ring(AX(a),BASE,46,o.rc||'#4d3a1e',o.rk===undefined?1:clamp(o.rk*36-(a-65)));
 const M=Math.min(R.length,Math.ceil(u-1e-6));for(let i=0;i<M;i++){if(!R[i].paid)break;const q=clamp((u-i)/.55),N=K(R[i].inc),set=o.set||CN;c.st[i]=stack(AX(65+i),BASE,Math.round(N*q),{set});}
 return c}
// flat strips for the balance chart
function strip(x,w,y,h,c1,c2){if(h<.5)return;X.fillStyle='#0f121833';X.fillRect(x+5,y+4,w,h-2);X.fillStyle=c1;X.fillRect(x,y,w,h);if(h>10){X.fillStyle='#ffffff30';X.fillRect(x+3,y+3,5,h-3);X.fillStyle=c2;X.fillRect(x+w-5,y,5,h)}}
function rain(t,x,y,w,h,k){alpha(k,()=>{X.strokeStyle='#28517a';X.lineWidth=4;X.lineCap='round';for(let i=0;i<14;i++){const u=(t*1.9+i*.618)%1,q=x-w/2+w*rnd(i*7+3+Math.floor(t*1.9+i*.618)*31)();X.globalAlpha=k*Math.sin(u*Math.PI);X.beginPath();X.moveTo(q,y+h*u);X.lineTo(q-7,y+h*u+22);X.stroke()}})}
const _boot=boot;boot=async function(){await _boot();tint('gr','#1fa866','source-atop',.5);tint('bl','#2f86d6','source-atop',.62);tint('gy','#8d8a84','source-atop',.62);tint('rd','#c63a2b','source-atop',.55);face('two','#fff','#c3cad0','#5b6268','£2');return 1};
