import cv2,numpy as np,json
g=cv2.imread('g.png',-1);print(g.shape)
a=g[...,3];H,W=a.shape
n,lab,st,_=cv2.connectedComponentsWithStats((a>128).astype(np.uint8));b=[s for s in st[1:] if s[4]>20000];b.sort(key=lambda s:(round((s[1]+s[3]/2)/(H/4)-.5),s[0]));print(b)
names='coffee cheese eggs milk bread butter tea choc'.split()
U=41;P=dict(coffee=3.90,cheese=3.40,eggs=2.75,milk=2.15,bread=1.98,butter=2.45,tea=1.95,choc=1.42)
WD=dict(coffee=300,cheese=318,eggs=322,milk=336,bread=330,butter=300,tea=316,choc=306)
# paper-tint: dark tone, light tone (BGR from hex)
hx=lambda s:np.array([int(s[i:i+2],16) for i in(5,3,1)],float)
C=dict(coffee=('#2b1a12','#d9a878'),cheese=('#5a3608','#ffd05e'),eggs=('#2c2a2a','#ecd9c0'),milk=('#1c2b44','#eaf3fb'),bread=('#4a2208','#f3bd74'),butter=('#4a4210','#fbeea6'),tea=('#4a120c','#ee8b6c'),choc=('#1d0f14','#a45a62'))
rng=np.random.default_rng(3);out={}
for nm,s in zip(names,b):
    x,y,w,h=s[:4]
    if nm=='eggs': y0=y+int(h*.455);h=y+h-y0;y=y0
    c=g[y:y+h,x:x+w].astype(float);al=c[...,3]/255;gr=c[...,:3].mean(2)
    if nm=='eggs':  # drop carton lid behind eggs
        X=np.arange(w)/w;Y=np.arange(h)[:,None]/h;al=al*(1-((Y<.27)&((X<.10)|(X>.90))))*(1-((Y<.10)&((X<.16)|(X>.84))))
    S=2.0*1.42;tw,th=int(WD[nm]*S),int(P[nm]*U*S)
    # widen from the middle so ends keep their shape
    k=th/h;e=int(w*.22);mid=tw-2*int(e*k*1.15)
    def fit(m):
        L=cv2.resize(m[:,:e],(int(e*k*1.15),th),interpolation=cv2.INTER_AREA);R=cv2.resize(m[:,-e:],(int(e*k*1.15),th),interpolation=cv2.INTER_AREA);M=cv2.resize(m[:,e:-e],(mid,th),interpolation=cv2.INTER_LINEAR);return np.hstack([L,M,R])
    gr,al=fit(gr),fit(al)
    m=al>.5;lo,hi=np.percentile(gr[m],[1,98]);t=np.clip((gr-lo)/(hi-lo),0,1);t=np.clip(.10+.90*t**.9,0,1)
    yy,xx=np.mgrid[0:t.shape[0],0:t.shape[1]];q=np.pi/6.0  # 45deg halftone
    dot=(np.cos((xx+yy)*q/1.414)*np.cos((xx-yy)*q/1.414))
    t=np.clip(t+dot*.13*(1-abs(2*t-1)*.6),0,1)
    d,l=map(hx,C[nm]);col=d+(l-d)*t[...,None]
    pad=34;big=np.zeros((th+2*pad,mid+2*int(e*k*1.15)+2*pad));B=np.full(big.shape+(3,),247.);big[pad:-pad,pad:-pad]=al
    ns=cv2.resize(rng.normal(size=(big.shape[0]//40+2,big.shape[1]//40+2)),big.shape[::-1],interpolation=cv2.INTER_CUBIC)
    dist=cv2.distanceTransform((big<.5).astype(np.uint8),cv2.DIST_L2,5);edge=np.clip(17+ns*2.2-dist+.5,0,1)
    B[...,:]=[240,247,251];in_=B[pad:-pad,pad:-pad];in_[:]=col*al[...,None]+in_*(1-al[...,None])
    o=np.dstack([B,edge*255]);cv2.imwrite(f's_{nm}.png',o.clip(0,255).astype(np.uint8));out[nm]=[pad/S,WD[nm]]
json.dump(out,open('sp.json','w'))
