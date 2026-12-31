# Cuts people14.png and sheet14.png (Runway, black and white) into s_*.png, tinted in the house colours. Writes spr.js
import cv2,numpy as np,json
hx=lambda s:np.array([int(s[i:i+2],16) for i in(5,3,1)],float);rng=np.random.default_rng(3);out={}
def comps(f,n,row=True):
    g=cv2.imread(f,-1)
    pass
    a=g[...,3];k,lab,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx((a>110).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3)) if row else np.ones((9,9))))
    b=[list(s)+[i+1] for i,s in enumerate(st[1:]) if s[4]>20000];comps.lab=lab;print(f,g.shape,len(b));assert len(b)==n;b.sort(key=lambda s:(0 if row else int(s[1]+s[3]/2>g.shape[0]/2),s[0]));return g,b
def cut(g,s,nm,H,cols,border=9,dots=.10,gam=.9,pad=24):
    x,y,w,h=[int(q) for q in s[:4]];x0,y0=max(0,x-3),max(0,y-3);c=g[y0:y+h+3,x0:x+w+3].astype(np.float32);c[...,3]*=cv2.dilate((comps.lab[y0:y+h+3,x0:x+w+3]==s[5]).astype(np.uint8),np.ones((3,3)));k=H/h
    pm=c.copy();pm[...,:3]*=c[...,3:]/255;pm=cv2.resize(pm,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);al=(pm[...,3]/255).clip(0,1);gr=(pm[...,:3].mean(2)/np.maximum(al,.02)).clip(0,255)
    m=al>.5;lo,hi=np.percentile(gr[m],[1,99]);t=np.clip((gr-lo)/(hi-lo),0,1)**gam
    yy,xx=np.mgrid[0:t.shape[0],0:t.shape[1]];q=np.pi/3.4;dot=np.cos((xx+yy)*q/1.414)*np.cos((xx-yy)*q/1.414);t=np.clip(t+dot*dots*(1-abs(2*t-1)*.6),0,1)
    d,l=map(hx,cols);col=d+(l-d)*t[...,None];S=(t.shape[0]+2*pad,t.shape[1]+2*pad);big=np.zeros(S,np.float32);big[pad:-pad,pad:-pad]=al
    ns=cv2.resize(rng.normal(size=(S[0]//40+2,S[1]//40+2)).astype(np.float32),S[::-1],interpolation=cv2.INTER_CUBIC);dist=cv2.distanceTransform(1-(big>=.5).astype(np.uint8),cv2.DIST_L2,5);edge=np.clip(border+ns*1.2-dist+.5,0,1)
    B=np.zeros(S+(3,),np.float32);B[:]=[240,247,251];i=B[pad:-pad,pad:-pad];a=al[...,None];i[:]=col*a+i*(1-a)
    cv2.imwrite(f's_{nm}.png',np.dstack([B,edge*255]).clip(0,255).astype(np.uint8));out[nm]=[S[1],S[0],pad]
g,b=comps('people14.png',6)
for s,n in zip(b,'bk bc bp rk rc rp'.split()):cut(g,s,n,900*s[3]/1301,(('#2e1503','#fff3e2') if n[0]=='b' else ('#0b2038','#ecf5ff')),border=7,dots=.05,gam=.85)
g,b=comps('sheet14.png',6,False);P=dict(zip('house gauge grate sign van boxes'.split(),b))
for n,k,H,c in [('hb','house',620,('#4a1c00','#ffc48a')),('hr','house',620,('#06264d','#b4d8ff')),('hn','house',620,('#17191d','#f3efe6')),('gauge','gauge',760,('#3a2408','#fffaf0')),('grate','grate',420,('#0f1218','#aeb6bf')),('sign','sign',620,('#3a2208','#e8c89a')),('van','van',480,('#0f3d2c','#c9f0dc')),('boxes','boxes',480,('#4a2c0c','#f0d3a2'))]:cut(g,P[k],n,H,c)
for n in('key','tin','letter','boiler'):
    i=cv2.imread(f's_{n}.png',-1);out[n]=[i.shape[1],i.shape[0],24]
open('spr.js','w').write('const SD='+json.dumps(out)+';');print(out)
