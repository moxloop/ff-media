# Draws the wood and rock textures in code (no bought pictures), then prints them in the house cut-out style.
import cv2,numpy as np,json
R=np.random.default_rng(11)
def nz(h,w,sy,sx):return cv2.resize(R.normal(size=(max(2,int(h/sy))+3,max(2,int(w/sx))+3)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
def tint(t,d,l,dots=.10):
    h,w=t.shape;yy,xx=np.mgrid[0:h,0:w];q=np.pi/3.4;dot=np.cos((xx+yy)*q/1.414)*np.cos((xx-yy)*q/1.414)
    t=np.clip(t+dot*dots*(1-abs(2*t-1)*.6),0,1)[...,None];f=lambda s:np.array([int(s[i:i+2],16) for i in(5,3,1)],float);return (f(d)+(f(l)-f(d))*t).clip(0,255).astype(np.uint8)
def wood(w,h,ring=11):
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);v=yy+nz(h,w,60,420)*15+nz(h,w,24,160)*3
    kn=[(R.uniform(.12,.88)*w,R.uniform(.25,.75)*h,R.uniform(9,16)) for _ in range(max(1,w//420))];dk=np.zeros((h,w),np.float32)
    for kx,ky,kr in kn:
        d=np.sqrt(((xx-kx)/2.4)**2+(yy-ky)**2);v+=np.sign(yy-ky)*kr*1.7*np.exp(-(d/(kr*2.2))**2);dk+=.55*np.exp(-(d/kr)**4)
    t=.63+.13*np.sin(v*2*np.pi/ring+nz(h,w,50,300))+.05*np.sin(v*2*np.pi/4.3)+nz(h,w,1.6,70)*.06+nz(h,w,60,300)*.05-dk
    t-=.35*np.clip(1-np.minimum(yy,h-1-yy)/7,0,1);t-=.3*np.clip(1-np.minimum(xx,w-1-xx)/6,0,1);return np.clip(t,0,1)
for i in range(6):cv2.imwrite(f't_w{i}.jpg',tint(wood(600,130),'#4a260c','#f0c88d'),[1,96])
cv2.imwrite('t_big.jpg',tint(wood(1600,210,17),'#4a260c','#f0c88d'),[1,96])
cv2.imwrite('t_post.jpg',cv2.rotate(tint(wood(900,60,9)*.8,'#3a1f0c','#d9ab70'),cv2.ROTATE_90_CLOCKWISE),[1,96])
h,w=700,2000
s=np.zeros((h,w),np.float32);y=0;warp=nz(h,w,150,260)*16+nz(h,w,30,60)*5
yy,xx=np.mgrid[0:h,0:w].astype(np.float32);v=yy+warp
b=v/46;f=b-np.floor(b);lay=R.uniform(-.13,.13,64)[(np.floor(b).astype(int)+20)%64]
t=.52+lay+.22*(1-f)-.38*np.exp(-(f/.07)**2)+nz(h,w,5,9)*.05+nz(h,w,2,2)*.04+nz(h,w,40,30)*.07
for x0 in R.uniform(0,w,70):
    y0=R.uniform(0,h);ln=R.uniform(30,90);t-=.3*np.exp(-((xx-x0-nz(h,w,14,2000)*5)/2.2)**2)*((yy>y0)&(yy<y0+ln))
t-=.16*(yy/h);cv2.imwrite('t_rock.jpg',tint(np.clip(t,0,1),'#2b2019','#d8bd92'),[1,95])
# people: trim, soft shadow added when drawn
out={}
for n in 'AB':
    im=cv2.imread(f'person{n}.png',-1);ys,xs=np.where(im[...,3]>60);c=im[ys.min():ys.max()+1,xs.min():xs.max()+1];out['p'+n]=[c.shape[1],c.shape[0],0]
    a=c[...,3:].astype(np.float32)/255;g=c[...,:3].astype(np.float32);cv2.imwrite(f's_p{n}.png',c)
    for k,(d,l) in dict(o=('#5a2205','#ffb066'),r=('#4d0f08','#f29a86'),b=('#13293d','#cfe4f2')).items():
        t=(g.mean(2)/255);q=tint(t,d,l,0);cv2.imwrite(f's_p{n}{k}.png',np.dstack([q,c[...,3]]));out['p'+n+k]=out['p'+n]
open('spr.js','w').write('const SD='+json.dumps(out)+';')
