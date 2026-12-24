import cv2,numpy as np,json
g=cv2.imread('sheet.png',-1);a=g[...,3];print(g.shape)
n,lab,st,_=cv2.connectedComponentsWithStats((a>110).astype(np.uint8))
ids=sorted([i for i in range(1,n) if st[i][4]>20000],key=lambda i:st[i][0]);assert len(ids)==5
out={}
for nm,i in zip('baby child ten teen adult'.split(),ids):
    x,y,w,h=st[i][:4];c=g[y:y+h,x:x+w].astype(np.float32);al=c[...,3:]/255*(cv2.dilate((lab[y:y+h,x:x+w]==i).astype(np.uint8),np.ones((5,5)))[...,None])
    p=c[...,:3];yy,xx=np.mgrid[0:h,0:w];q=np.pi/3.2;d=np.cos((xx+yy)*q/1.414)*np.cos((xx-yy)*q/1.414);l=p.mean(2,keepdims=True)
    p=np.clip((l+(p-l)*1.12-128)*1.06+134+d[...,None]*9,0,255)
    pad=30;S=(h+60,w+60);b=np.zeros(S,np.float32);b[pad:-pad,pad:-pad]=al[...,0]
    e=np.clip(15-cv2.distanceTransform(1-(b>=.5).astype(np.uint8),cv2.DIST_L2,5),0,1);B=np.zeros(S+(3,),np.float32);B[:]=[240,247,251];s=B[pad:-pad,pad:-pad];s[:]=p*al+s*(1-al)
    cv2.imwrite(f's_{nm}.png',np.dstack([B,e*255]).clip(0,255).astype(np.uint8));out[nm]=[S[1],S[0]]
print(out)
