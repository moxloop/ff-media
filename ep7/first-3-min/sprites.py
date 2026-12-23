import cv2,numpy as np,json
g=cv2.imread('sheet.png',-1);a=g[...,3];print(g.shape)
n,lab,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx((a>110).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15))))
b=[s for s in st[1:] if s[4]>20000];b.sort(key=lambda s:(int((s[1]+s[3]/2)>765),s[0]));print([tuple(map(int,s)) for s in b])
names='shovel scoop spoon tea cake letter'.split()
W=dict(shovel=980,scoop=860,spoon=820,tea=760,cake=640,letter=600)
hx=lambda s:np.array([int(s[i:i+2],16) for i in(5,3,1)],float)
STEEL=('#17222e','#e9f1f5');OR=('#5a2205','#ffa652')
C=dict(shovel=STEEL,scoop=STEEL,spoon=STEEL,tea=STEEL,cake=('#7a4a3a','#fff6ec'),letter=('#5d4320','#fbf3df'))
# handles are orange from this share of the width on (steel to the left)
HX=dict(shovel=.615,scoop=.665,spoon=.52,tea=.52)
rng=np.random.default_rng(3);out={}
for nm,s in zip(names,b):
    x,y,w,hh=s[:4];c=g[y:y+hh,x:x+w].astype(np.float32);k=W[nm]/w
    c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LANCZOS4).clip(0,255);al=c[...,3]/255;gr=c[...,:3].mean(2)
    m=al>.5;lo,hi=np.percentile(gr[m],[1,99]);t=np.clip((gr-lo)/(hi-lo+1e-6),0,1);t=np.clip(.04+.96*t**.9,0,1)
    yy,xx=np.mgrid[0:t.shape[0],0:t.shape[1]];q=np.pi/3.4;dot=np.cos((xx+yy)*q/1.414)*np.cos((xx-yy)*q/1.414);t=np.clip(t+dot*.10*(1-abs(2*t-1)*.6),0,1)
    d,l=map(hx,C[nm]);col=d+(l-d)*t[...,None]
    if nm in HX:
        d2,l2=map(hx,OR);u=xx/t.shape[1]-(yy/t.shape[0]-.5)*(.0 if nm!='shovel' else .12);p=np.clip((u-HX[nm])*60,0,1)[...,None];col=col*(1-p)+(d2+(l2-d2)*np.clip(t*1.15,0,1)[...,None])*p
    pad=24;S=(t.shape[0]+2*pad,t.shape[1]+2*pad);big=np.zeros(S,np.float32);big[pad:-pad,pad:-pad]=al
    ns=cv2.resize(rng.normal(size=(S[0]//40+2,S[1]//40+2)).astype(np.float32),S[::-1],interpolation=cv2.INTER_CUBIC)
    dist=cv2.distanceTransform(1-(big>=.5).astype(np.uint8),cv2.DIST_L2,5);edge=np.clip(9+ns*1.4-dist+.5,0,1)
    B=np.zeros(S+(3,),np.float32);B[:]=[240,247,251];i=B[pad:-pad,pad:-pad];i[:]=col*al[...,None]+i*(1-al[...,None])
    cv2.imwrite(f's_{nm}.png',np.dstack([B,edge*255]).clip(0,255).astype(np.uint8));out[nm]=[S[1],S[0],pad]
open('spr.js','w').write('const SD='+json.dumps(out)+';');print(out)
# proof
H=max(v[1] for v in out.values());rows=[]
for nm in names:
    im=cv2.imread(f's_{nm}.png',-1).astype(np.float32);al=im[...,3:]/255;p=im[...,:3]*al+np.array([150,190,210])*(1-al);p=p.astype(np.uint8);h,w=p.shape[:2]
    for gx in range(0,w,100):cv2.line(p,(gx,0),(gx,h),(0,0,255),1);cv2.putText(p,str(gx),(gx,12),0,.4,(0,0,0),1)
    for gy in range(0,h,100):cv2.line(p,(0,gy),(w,gy),(0,0,255),1)
    q=np.zeros((820,1040,3),np.uint8);q[:h,:w]=p[:820,:1040];rows.append(q)
cv2.imwrite('proof.jpg',np.vstack([np.hstack(rows[:3]),np.hstack(rows[3:])]))
