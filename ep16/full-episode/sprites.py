# Cuts people16.png and sheet16.png (Runway, black and white) into s_*.png, tinted in the house colours. Writes spr.js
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
g,b=comps('people16.png',6)
ref=b[0][3] # one scale for everyone: the first woman's height
T={'a':('#3a1703','#fff0dd'),'b':('#2a2410','#fbf3da'),'c':('#3a1420','#ffeee8')} # a = all at once (warm orange), b = monthly (sand), c = waits (plum). No blue: blue means investing
for s,n in zip(b,'aw ac bc bt cw cs'.split()):cut(g,s,n,900*s[3]/ref,T[n[0]],border=7,dots=.05,gam=.85)
g,b=comps('sheet16.png',6,False);P=dict(zip('cot barrow box slab bay gate'.split(),b))
for n,H,c in [('cot',600,('#3a1508','#ffdcae')),('barrow',380,('#14301f','#c9e8d2')),('box',520,('#33240f','#f3e3bd')),('bay',520,('#0f2e18','#cfe6a4')),('gate',420,('#33200c','#f8e6c4'))]:cut(g,P[n],n,H,c)
# the stone: a real sandstone slab, 160 px, in grey-brown, green (lifted) and red
x,y,w,h=[int(q) for q in P['slab'][:4]];f=cv2.resize(g[y+40:y+h-40,x+40:x+w-40,:3].astype(np.float32),(160,160),interpolation=cv2.INTER_AREA).mean(2);lo,hi=np.percentile(f,[1,99]);t=(np.clip((f-lo)/(hi-lo),0,1))[...,None]
for n,(d,l) in dict(st=('#857966','#e2d8c4'),gr=('#2f9a66','#a8ecca')).items():
    d,l=hx(d),hx(l);cv2.imwrite(f'k_{n}.png',(d+(l-d)*t).clip(0,255).astype(np.uint8))
g,b=comps('sheet16b.png',6,False);P=dict(zip('safe crate clerk shop fact offc'.split(),b)) # the savings safe, the lender's clerk, and what goes in the E17 crate (blue = investing)
for n,H,c in [('safe',560,('#1d1a17','#efe6d3')),('crate',460,('#2c1a0a','#f0cf9a')),('clerk',940,('#17181c','#f3ece0')),('shop',420,('#0b2f57','#d6ebff')),('fact',460,('#0b2f57','#d6ebff')),('offc',500,('#0b2f57','#d6ebff'))]:cut(g,P[n],n,H,c,**({'border':7,'dots':.05,'gam':.85} if n=='clerk' else {}))
open('spr.js','w').write('const SD='+json.dumps(out)+';');print(out)
