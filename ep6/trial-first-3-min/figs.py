for sav,card in((.0268,.2509),):
    m=(1+card)**(1/12)-1;s=0
    for k in range(12): s=s*(1+sav/12)+200
    o=[(3000-200*k)*m for k in range(15)]
    p=1500*m/(1-(1+m)**-12)
    print(sav,card,'month rate',round(m*100,4),'sav int',round(s-2400,2),'card yr',round(3000*m*12,2),'opt2 y1',round(sum(o[:12]),2),'15m',round(sum(o),2),'pay',round(p,2),round(p*12,2),[round(x) for x in o],1000*sav,1000*card)
