# Cuts people15.png and sheet15.png (Runway, black and white) into s_*.png, tinted in the house colours. Writes spr.js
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
g,b=comps('people15.png',6)
for s,n in zip(b,'wk wt wc mk mt mc'.split()):cut(g,s,n,900*s[3]/1301,(('#2e1503','#fff3e2') if n[0]=='w' else ('#0b2038','#ecf5ff')),border=7,dots=.05,gam=.85)
g,b=comps('sheet15.png',6,False);P=dict(zip('basket block jar book board scis'.split(),b))
for n,k,H,c in [('basket','basket',560,('#3a1a02','#ffe6c8')),('jar','jar',560,('#0b2c52','#eef7ff')),('book','book',560,('#3a2208','#f6e3bd')),('board','board',620,('#3a2208','#fffaf0')),('scis','scis',420,('#0f1218','#dfe5ea'))]:cut(g,P[k],n,H,c)
# the block: a square face, 132 px, no border, in five colours
x,y,w,h=[int(q) for q in P['block'][:4]];f=cv2.resize(g[y+4:y+h-4,x+4:x+w-4,:3].astype(np.float32),(132,132),interpolation=cv2.INTER_AREA).mean(2);lo,hi=np.percentile(f,[1,99]);t=(np.clip((f-lo)/(hi-lo),0,1)**1.15)[...,None]
for n,(d,l) in dict(wo=('#7a4a16','#f3d39a'),or_=('#9c3f00','#ffb066'),bl=('#0b4a92','#8cc6ff'),gr=('#14633f','#8fe3b6'),rd=('#7a1c10','#ff9a8a'),gy=('#6e675a','#e2dccd')).items():
    d,l=hx(d),hx(l);cv2.imwrite(f'k_{n.strip("_")}.png',(d+(l-d)*t).clip(0,255).astype(np.uint8))
import glob
for n in('hb',):
    i=cv2.imread(f's_{n}.png',-1);cv2.imwrite(f's_{n}.png',i);out[n]=[i.shape[1],i.shape[0],24]
open('spr.js','w').write('const SD='+json.dumps(out)+';');print(out)
