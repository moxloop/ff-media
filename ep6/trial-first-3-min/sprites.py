import cv2,numpy as np,json
g=cv2.imread('sheet.png',-1);a=g[...,3]
n,lab,st,_=cv2.connectedComponentsWithStats((cv2.morphologyEx((a>110).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25)))))
b=[s for s in st[1:] if s[4]>60000];b.sort(key=lambda s:(int((s[1]+s[3]/2)>1530),s[0]));print([tuple(s) for s in b])
names='tap bucket boiler mug table door tank tree'.split()
H={'tap':620,'bucket':640,'boiler':760,'mug':560,'table':560,'door':900,'tank':640,'tree':800}
hx=lambda s:np.array([int(s[i:i+2],16) for i in(5,3,1)],float)
C=dict(tap=('#33190a','#f6b860'),bucket=('#17222e','#e4edf2'),boiler=('#33404c','#f6f3ea'),mug=('#0e3d63','#9fd0f5'),table=('#3a1d0c','#d79a5f'),door=('#1f4a3c','#b7d8c4'),tank=('#14303f','#bfdbe6'),tree=('#12331f','#8fcf7d'),bucketg=('#0f3d28','#bfe8cd'))
rng=np.random.default_rng(3);out={}
def cut(nm,s,h,key):
    x,y,w,hh=s[:4];c=g[y:y+hh,x:x+w].astype(np.float32);k=h/hh
    c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);al=c[...,3]/255;gr=c[...,:3].mean(2)
    m=al>.5;lo,hi=np.percentile(gr[m],[1,99]);t=np.clip((gr-lo)/(hi-lo+1e-6),0,1)
    t=np.clip(.04+.96*t**.9,0,1);yy,xx=np.mgrid[0:t.shape[0],0:t.shape[1]];q=np.pi/3.4
    dot=np.cos((xx+yy)*q/1.414)*np.cos((xx-yy)*q/1.414);t=np.clip(t+dot*.10*(1-abs(2*t-1)*.6),0,1)
    d,l=map(hx,C[key]);col=d+(l-d)*t[...,None]
    if nm=='tree':
        d2,l2=hx('#4a1d0c'),hx('#ee9a63');p=np.clip((yy/t.shape[0]-.665)*60,0,1)[...,None];col=col*(1-p)+(d2+(l2-d2)*t[...,None])*p
    pad=24;S=(t.shape[0]+2*pad,t.shape[1]+2*pad);big=np.zeros(S,np.float32);big[pad:-pad,pad:-pad]=al
    ns=cv2.resize(rng.normal(size=(S[0]//40+2,S[1]//40+2)).astype(np.float32),S[::-1],interpolation=cv2.INTER_CUBIC)
    solid=(big>=.5).astype(np.uint8)
    if nm!='tree':solid=solid
    dist=cv2.distanceTransform(1-solid,cv2.DIST_L2,5);edge=np.clip(10+ns*1.4-dist+.5,0,1)
    B=np.zeros(S+(3,),np.float32);B[:]=[240,247,251];i=B[pad:-pad,pad:-pad];i[:]=col*al[...,None]+i*(1-al[...,None])
    cv2.imwrite(f's_{key}.png',np.dstack([B,edge*255]).clip(0,255).astype(np.uint8));out[key]=[S[1],S[0],pad]
for nm,s in zip(names,b):cut(nm,s,H[nm],nm)
cut('bucket',b[1],640,'bucketg')
open('spr.js','w').write('const SD='+json.dumps(out)+';');print(out)
