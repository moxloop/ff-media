const S={};for(const k of['child','adult'])S[k]=im('s_'+k+'.png');
const FY=1130,K=600/175;                      // floor, pixels per cm
const fig=(k,x,cm)=>{const i=S[k],s=cm*K/(i.height-60),w=i.width*s;X.save();sh(20,10);X.drawImage(i,x-w/2,FY-(i.height-30)*s,w,i.height*s);X.restore()};
const gbp=n=>'£'+n.toLocaleString('en-GB');
async function go(){await Promise.all(["90px Anton","600 40px Oswald","700 40px Caveat","600 30px Inter"].map(f=>document.fonts.load(f)));await Promise.all([paper,grain,logo,...Object.values(S)].map(i=>i.decode()));
 X.drawImage(paper,0,0);
 const blob=(x,y,rx,ry,c)=>{X.beginPath();for(let i=0;i<=60;i++){const g=i/60*6.2832,r=1+.017*Math.sin(g*5)+.012*Math.sin(g*11);X.lineTo(x+Math.cos(g)*r*rx,y+Math.sin(g)*r*ry)}X.fillStyle=c;X.fill()};
 blob(238,930,190,250,'rgba(160,228,190,.62)');blob(690,850,280,340,'rgba(168,205,232,.62)');
 // floor
 X.save();sh(22,-6);X.beginPath();const q=js(77);X.moveTo(-10,FY-12);for(let x=-10;x<=1100;x+=27)X.lineTo(x,FY-12+q()*9);X.lineTo(1100,1930);X.lineTo(-10,1930);X.closePath();X.lineWidth=12;X.strokeStyle=CARD;X.stroke();X.fillStyle=KRAFT;X.fill();X.restore();tex();
 // door post with pencil height marks
 const PX=446;pc(PX,(520+FY)/2,54,FY-520,'#B8804A',5,9,3);X.fillStyle='#fff3';X.fillRect(PX-24,522,5,FY-526);X.fillStyle='#0002';X.fillRect(PX+16,522,7,FY-526);
 for(const[cm,a,v]of[[50,'born',3000],[110,'age 5',F.a5],[139,'age 10',F.a10],[173,'age 18',F.a18]]){const y=FY-cm*K;X.lineWidth=5;X.lineCap='round';X.strokeStyle=INK;X.beginPath();X.moveTo(PX-20,y+1);X.lineTo(PX+44,y-2);X.stroke();txt(a,PX+50,y-19,38,V,INK,'left',700);txt(gbp(v)+' owed',PX+50,y+19,34,O,RED,'left',600)}
 fig('child',238,108);fig('adult',766,175);
 // headline
 txt('£3,000 CARD, CLEAR',CX,340,84);hl(CX,437,meas('AT AGE 4, OR AGE 28',84)+16,86,'#FFBC68');txt('AT AGE 4, OR AGE 28',CX,439,84);
 txt('age 4',238,664,40,V,INK,'center',700);txt('£0 owed',238,713,50,O,DGRN,'center',600);
 const card=(x,w,a,b,c,s)=>{pc(x,1192,w,112,CARD,s,8,4);txt(a,x,1166,s==4?38:44,A,c);txt(b,x,1217,27,O,INK,'center',600)};
 card(256,292,'4 YEARS 9 MONTHS','£86.49, every month',DGRN,4);card(673,394,'28 YEARS 5 MONTHS','the minimum: £86.49, then less',RED,8);
 const e=['Example: 25.09% a year, no new spending. Minimum =','interest + 1%, at least £5. A comparison, not a suggestion.'],w=Math.max(...e.map(s=>meas(s,26,I,600)))+28;console.log(w);pc(490,1306,Math.min(w,760),84,CARD,9,4,3);e.forEach((s,i)=>txt(s,490,1289+i*35,26,I,'#22242a','center',600));
 const cp='Same card. Same first payment.',cw=meas(cp,50,O,500);X.fillStyle='#22232A';X.beginPath();X.roundRect(CX-cw/2-22,1358,cw+44,74,12);X.fill();txt(cp,CX,1395,50,O,CARD,'center',500);
 tag();strip();return cv.toDataURL('image/png').split(',')[1]}
