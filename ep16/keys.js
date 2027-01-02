const BLU='rgba(168,205,232,.62)',GRNB='rgba(150,220,180,.5)';
const base=(b)=>{X.drawImage(paper,0,0);for(const [x,y,r,c] of b)blob(x,y,r,c,0,x)};
const K={
// 1 strongest: the last 24 stones of three paths
three(){base([[620,560,420,WARM],[1450,560,400,GRNB]]);
 HD([['SAME £6,000. THREE ARRIVAL TIMES.',HLO]],92,84,1060);
 const R=[['ALL AT ONCE','in month 1',17,'£14,108'],['£100 A MONTH','for 5 years',15,'£11,903'],['ALL AT ONCE','after 5 years',13,'£9,854']];
 txt('THE LAST 24 STONES OF EACH PATH',905,196,34,O,INK,'center',600);txt('INTEREST SAVED',1680,196,34,O,DGRN,'center',600);
 R.forEach(([a,b,n,v],q)=>{const y=336+q*224,x0=440,w=39,h=120;pc(225,y,330,124,CARD,q+3,7,4);txt(a,225,y-20,50,A);txt(b,225,y+32,33,O,'#4a4c52','center',600);
  X.save();sh(18,10);X.fillStyle='#5d4630';X.fillRect(x0-6,y-h/2-7,24*w+12,h+14);X.restore();X.beginPath();X.rect(x0-6,y-h/2-7,24*w+12,h+14);tex();
  for(let i=0;i<24;i++){const x=x0+i*w,p=[[x+2,y+h/2],[x+w-2,y+h/2],[x+w-2,y-h/2],[x+2,y-h/2]];if(i<24-n)slab(p,i+q*31,STN);else{X.save();X.setLineDash([8,6]);X.lineWidth=2.5;X.strokeStyle='#8fe0b6';X.fillStyle='#3a2a1c';X.beginPath();X.rect(x+4,y-h/2+2,w-8,h-4);X.fill();X.stroke();X.restore();txt(''+(i-23+n),x+w/2,y+2,23,O,'#c9f5dc','center',600)}}
  const xm=x0+(24-n/2)*w;ST(n+' STONES GONE',xm,y+h/2+22,31,GRN);txt(v,1680,y+2,112,A,DGRN)});
 ex2(['1 stone = 1 monthly payment of £1,169.18. Monthly payment unchanged.',...NOTE])},
// 2 main picture
main(){base([[560,520,400,WARM],[1560,430,360,BLU]]);ground(600,77);HD([['£6,000 NOW LIFTS 17 STONES OFF THE END',HLG]],92,80,1060);
 const G=geo(90,1450,880,250);path(G,{gone:17});sprite('hb',1690,800,430);
 yrs(G,[[0,'TODAY'],[5,'YEAR 5'],[10,'YEAR 10'],[15,'YEAR 15'],[20,'YEAR 20'],[25,'YEAR 25']]);
 const y=tower(250,618,12,150,15,'gold');ST('£6,000',250,y-62,56,ORG);
 pile(1270,612,17,170,15,GST);ST('17 MONTHS EARLIER',1270,308,46,GRN);ST('£14,108 LESS INTEREST',730,300,58,CARD,DGRN);hand('300 stones: one for every monthly payment',730,420,50,1);
 ex2(['12 stones = 1 year. 1 coin = £500.',...NOTE])},
// 3 why: one pound, counted in pennies
pound(){base([[560,560,420,GRNB],[1420,560,420,BLU]]);HD([['WHY? WATCH A SINGLE £1',HLO]],92,92,1010);
 const g=(x,n,c,l,v)=>{pound(x-330,470,190);ST(l,x-330,330,44,c);arrow(x-225,470,x-130,470,1,INK,0);const d=27,w=15,x0=x-95;for(let i=0;i<n;i++)penny(x0+(i%w)*d+d/2,800-Math.floor(i/w)*d,d-2);txt(v,x+108,262,118,A,INK);txt('interest saved',x+108,344,34,O,'#4a4c52','center',600)};
 g(520,235,GRN,'PAID IN MONTH 1','£2.35');g(1440,164,'#96CAFF','PAID AT YEAR 5','£1.64');
 ST('235 PENNIES',628,872,42);ST('164 PENNIES',1548,872,42);hand('Five fewer years to save',1110,620,44,1,-.04);
 ex2(['1 coin = 1p. Whole-mortgage average for each £1 of the £6,000.',...NOTE])},
// 4 fair check
fair(){base([[520,560,400,BLU],[1400,560,420,WARM]]);ground(830);HD([['WAITING MONEY EARNS INTEREST TOO',HLO]],92,84,1060);
 sprite('jar',330,850,470);{const r=rnd(5);r();for(let i=0;i<150;i++){const k=Math.floor(i/15);coin(200+(i%15)*18.5+r()*8,800-k*9-r()*4,44,i%3)}}ST('SAVINGS AT 2.68%',330,905,42,'#96CAFF');
 const a=tower(860,850,22,230,20,'gold'),b=tower(1330,850,11,230,20,'gold');
 ST('ABOUT £2,200',860,a-78,70);ST('ABOUT £1,070',1330,b-78,70,ORG);dash(990,a-4,1560,a-4,RED);dash(1460,b-4,1560,b-4,RED);X.fillStyle=RED;X.fillRect(1572,a-4,7,b-a);txt('ABOUT HALF',1725,(a+b)/2-34,52,A,RED);txt('THE GAP GOES',1725,(a+b)/2+28,52,A,RED);
 ST('SAVINGS IGNORED',860,905,42);ST('SAVINGS COUNTED',1330,905,42);txt('HOW FAR ALL AT ONCE BEATS MONTHLY',1120,205,36,O,INK,'center',600);
 ex2(['Money already there. 1 coin = £100, rounded. 2.68%: average easy access, December 2026. Tax left out.',...NOTE])},
// 5 allowance
allow(){base([[620,520,420,WARM],[1480,540,380,'rgba(240,170,155,.45)']]);ground(830);HD([['£25,000 AT ONCE GOES OVER THE LINE',HLO]],92,84,1060);
 const s=23,yb=850,d=300,a=tower(620,yb,25,d,s,i=>i<20?'gold':'red'),L=yb-d*.12-20*s;
 dash(380,L,468,L,INK,8);dash(772,L,860,L,INK,8);X.save();X.setLineDash([16,11]);X.lineWidth=8;X.strokeStyle=INK;X.beginPath();X.ellipse(620,L,d/2,d/2*.235,0,0,Math.PI);X.stroke();X.restore();ST('ALLOWANCE: £20,000',1080,L+4,50);ST('£5,000 OVER',1000,L-88,58,RED,'#fff');txt('£25,000',300,600,96,A);txt('paid in one go',300,672,36,O,'#4a4c52','center',600);
 for(let i=0;i<3;i++)note50(1300+i*165,590+i*6,-.08+i*.08,.95);ST('£150 CHARGE',1465,735,76,CARD,RED);hand('Here, only the part above the line is charged',1400,905,46,1);
 ex2(['1 coin = £1,000. 10% a year is common on fixed deals; example charge 3% (many are 1% to 5%).',...NOTE])},
// 6 term or payment
term(){base([[560,400,380,GRNB],[560,800,380,BLU]]);HD(['SAME £6,000. TWO WAYS',['A LENDER CAN USE IT',HLO]],82,70,1060);
 const A1=geo(60,1180,540,190),B1=geo(60,1180,900,190);path(A1,{gone:17});path(B1,{col:()=>BST});
 ST('SHORTER PATH',210,300,42,GRN);hand('same £1,169.18 stones, 17 fewer',720,306,44,1,0);ST('CHEAPER STONES',222,660,42,'#96CAFF');hand('still 300, each £35.08 less',720,666,44,1,0);
 tower(1390,560,28,150,9.5,'green');tower(1390,920,9,150,9.5,'blue');txt('£14,108',1660,400,120,A,DGRN);txt('interest saved',1660,490,36,O,'#4a4c52','center',600);txt('£4,521',1660,800,120,A,'#1c528a');txt('interest saved',1660,890,36,O,'#4a4c52','center',600);
 ex2(['1 stone = 1 monthly payment: £1,169.18 above, £1,134.10 below. 1 coin = £500, rounded.',...NOTE])}
};
function key(k){X.save();K[k]();brand();X.restore();return cv.toDataURL('image/png').split(',')[1]}
