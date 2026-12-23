# Episode 7 thumbnails C and D: a teaspoon against a huge coin heap. Coins are lit and drawn at full size here; the spoon is cut
# again from ../first-3-min/sheet.png. No text but "28 YEARS" and the small assumptions slip. Run: python3 thumbs2.py [OUT]
import os,sys,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__));K=f'{H}/../first-3-min/';OUT=sys.argv[1] if len(sys.argv)>1 else H
W,HH=1920,1080;f32=np.float32;hexc=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],f32)
def ramp(t,stops):
    p=[a for a,_ in stops];c=np.stack([hexc(b) for _,b in stops]);t=np.clip(t,0,1);return np.dstack([np.interp(t,p,c[:,i]) for i in range(3)]).astype(f32)
GOLD=[(0,'#2b0f00'),(.18,'#7a3b00'),(.40,'#d98200'),(.60,'#ffb514'),(.78,'#ffd84d'),(.90,'#fff0a0'),(1,'#ffffff')]
STEEL=[(0,'#0b131d'),(.25,'#3a4c5e'),(.55,'#93a9ba'),(.80,'#dfeaf2'),(1,'#ffffff')]
# ---- one coin, lit as a real disc: raised rim, stamped pound sign, reeded edge
G=512;_g=Image.new('L',(G,G));ImageDraw.Draw(_g).text((G/2,G/2),'£',255,ImageFont.truetype(K+'Anton-Regular.ttf',300),anchor='mm')
yy,xx=np.mgrid[0:G,0:G].astype(f32);rr=np.hypot(xx-G/2+.5,yy-G/2+.5)/(G/2);sm=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
HM=sm(.80,.85,rr)*(1-sm(.95,1,rr))*9+cv2.GaussianBlur(np.asarray(_g,f32)/255,(0,0),3.2)*8+(sm(.70,.72,rr)-sm(.74,.76,rr))*3
GX=cv2.Sobel(HM,-1,1,0)/8;GY=cv2.Sobel(HM,-1,0,1)/8
nz_=lambda v:v/np.linalg.norm(v,axis=-1,keepdims=True)
L1=nz_(np.array([-.55,.70,.62]));L2=nz_(np.array([.75,.25,.55]))
def shade(n):
    r=2*n[...,2:3]*n-np.array([0,0,1.]);d=np.clip(n@L1,0,1);k=np.clip(r@L1,0,1);k2=np.clip(r@L2,0,1);sky=np.clip(.5+.5*r[...,1],0,1)
    return .08+.40*d+.17*sky+.34*k**7+.16*k**40+.14*k2**5
def coin(n,spin,D,t=.17):
    n=nz_(np.asarray(n,float));S=int(D*1.25)|1;v,u=np.mgrid[0:S,0:S];u=(u-S/2+.5)/(D/2);v=-(v-S/2+.5)/(D/2);nx,ny,nz=n
    z=-(nx*u+ny*v)/nz;face=u*u+v*v+z*z<=1
    # edge: ray against the cylinder wall
    A=1-nz*nz+1e-9;b=-(nx*u+ny*v)*nz;c=u*u+v*v-(nx*u+ny*v)**2-1;q=b*b-A*c;zz=(-b+np.sqrt(np.clip(q,0,None)))/A;h=nx*u+ny*v+nz*zz;edge=(q>=0)&(h<=0)&(h>=-t)&~face
    e1=nz_(np.cross([0,1.,.001],n));e2=np.cross(n,e1);c_,s_=np.cos(spin),np.sin(spin);e1,e2=c_*e1+s_*e2,-s_*e1+c_*e2
    P=np.dstack([u,v,z]);a=P@e1;bb=P@e2;mx=((a+1)*G/2-.5).astype(f32);my=((1-bb)*G/2-.5).astype(f32)
    gx=cv2.remap(GX,mx,my,1);gy=cv2.remap(GY,mx,my,1);N=nz_(n-1.05*gx[...,None]*e1+1.05*gy[...,None]*e2);T=shade(N)
    Q=np.dstack([u,v,zz]);w=Q-(Q@n)[...,None]*n;th=np.arctan2(w@e2,w@e1);E=shade(nz_(w+1e-9))*(.62+.30*np.cos(th*70));T=np.where(edge,E,T)
    al=(face|edge).astype(f32);T=np.where(T>.74,.74+(T-.74)*.42,T);return ramp(T,GOLD),al
SS=2
class Mint:
    def __init__(s):s.c={}
    def get(s,n,spin,D):
        k=(round(n[0]*7),round(n[1]*7),int(round(spin*3))%19,int(D/4))
        if k not in s.c:
            n=(k[0]/7+.02,k[1]/7+.02);m=(n[0],n[1],np.sqrt(max(.06,1-n[0]**2-n[1]**2)));D=k[3]*4+2;c,a=coin(m,k[2]/3,D*SS);z=(c.shape[1]//SS,)*2
            c=cv2.resize(c*a[...,None],z,interpolation=cv2.INTER_AREA);a=cv2.resize(a,z,interpolation=cv2.INTER_AREA);p=int(D*.35);s.c[k]=(c,a,cv2.GaussianBlur(cv2.copyMakeBorder(a,p,p,p,p,0),(0,0),D*.085),p)
        return s.c[k]
M=Mint()
def cut(shape,x,y,h,w):
    x0,y0=max(0,x),max(0,y);x1,y1=min(shape[1],x+w),min(shape[0],y+h);return None if x1<=x0 or y1<=y0 else (slice(y0,y1),slice(x0,x1),slice(y0-y,y1-y),slice(x0-x,x1-x))
def put(I,A,n,spin,D,x,y,lum=1,sh=.62):
    c,a,s,p=M.get(n,spin,D);h,w=a.shape;X,Y=int(round(x-w/2)),int(round(y-h/2))
    q=cut(A.shape,X-p+int(D*.07),Y-p+int(D*.13),*s.shape)
    if q and sh:I[q[0],q[1]]*=(1-sh*s[q[2],q[3]])[...,None]
    q=cut(A.shape,X,Y,h,w)
    if q:
        m=a[q[2],q[3]][...,None];I[q[0],q[1]]=I[q[0],q[1]]*(1-m)+c[q[2],q[3]]*np.array([lum,lum**1.3,lum**1.4],f32)*m;A[q[0],q[1]]=np.maximum(A[q[0],q[1]],m[...,0])
def heap(cx,base,R,HT,D,seed,n=3000,power=1.0,far=.0):
    """n coins on the front of a mound; drawn from the back and top to the front and foot"""
    r=np.random.default_rng(seed);I=np.zeros((HH,W,3),f32);A=np.zeros((HH,W),f32);q=np.sqrt(r.random(n));a=r.uniform(-.12,np.pi+.12,n);prof=lambda q:(1-q**power)
    px=q*np.cos(a);pz=q*np.sin(a);py=prof(q)*(1+.04*np.sin(a*5+1))+r.normal(0,.006,n)
    X=cx+px*R;Y=base-py*HT+pz*R*.17;pad=int(D)
    lay=np.argsort(pz*.55-py*.9+r.normal(0,.03,n))
    # solid body, so no paper shows between coins
    b=np.zeros((HH,W),np.uint8);t=np.linspace(0,np.pi,160);top=[(cx+u*R*.97,base-prof(abs(u))*HT*.97+6) for u in np.linspace(-1,1,161)];bot=[(cx+np.cos(v)*R*.97,base+np.sin(v)*R*.165) for v in t]
    cv2.fillPoly(b,[np.array(top+bot,np.int32)],255);I[b>0]=hexc('#5a2800');A[b>0]=1
    sl=HT/R
    for i in lay:
        nx=.42*px[i]*sl+r.normal(0,.30);ny=.62+r.normal(0,.20)-.25*pz[i];k=np.hypot(nx,ny)
        if k>.93:nx,ny=nx*.93/k,ny*.93/k
        lum=np.clip(1.10-.42*px[i]-.16*(1-py[i])*(px[i]>0)+r.normal(0,.06),.50,1.20)
        put(I,A,(nx,ny),r.normal(0,.7)%6.28,D*r.uniform(.93,1.07)*(1-far*py[i]),X[i],Y[i],lum)
    return I,A
def spoon(w,contrast=1.0):
    g=cv2.imread(K+'sheet.png',-1)[1015-4:1015+275,112-4:112+687].astype(f32);k=w/g.shape[1];g=cv2.resize(g,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC).clip(0,255)
    al=np.clip((cv2.GaussianBlur(g[...,3],(0,0),max(.6,k*.55))-128)/40+.5,0,1);t=g[...,:3].mean(2);m=al>.6;lo,hi=np.percentile(t[m],[1.5,98.5]);t=np.clip((t-lo)/(hi-lo),0,1)
    t=t+.55*(t-cv2.GaussianBlur(t,(0,0),k*2.2));t=np.clip(.5+(t-.5)*1.18*contrast+.03,0,1);y,x=np.mgrid[0:t.shape[0],0:t.shape[1]];q=np.pi/4;dot=np.cos((x+y)*q/1.414)*np.cos((x-y)*q/1.414);t=np.clip(t+dot*.035,0,1)
    return ramp(t,STEEL)*al[...,None],al
def rot(c,a,d):
    h,w=a.shape;L=int(np.hypot(h,w))+4;m=cv2.getRotationMatrix2D((w/2,h/2),d,1);m[:,2]+=(L/2-w/2,L/2-h/2);return [cv2.warpAffine(v,m,(L,L),flags=cv2.INTER_CUBIC).clip(0,255) for v in(c,a)]
def layer(c,a,x,y):
    I=np.zeros((HH,W,3),f32);A=np.zeros((HH,W),f32);q=cut(A.shape,int(x),int(y),*a.shape);I[q[0],q[1]]=c[q[2],q[3]];A[q[0],q[1]]=a[q[2],q[3]];return I,np.clip(A,0,1)
def grow(a,px):
    P=int(px)+40;b=cv2.copyMakeBorder(a,P,P,P,P,cv2.BORDER_REPLICATE);d=cv2.distanceTransform((b<.5).astype(np.uint8),cv2.DIST_L2,5);return np.clip(px-d+.5,0,1)[P:-P,P:-P]
def soft(a,s,dx,dy):
    q=cv2.resize(cv2.GaussianBlur(cv2.resize(a,(W//4,HH//4),interpolation=cv2.INTER_AREA),(0,0),s/4),(W,HH));return cv2.warpAffine(q,np.float32([[1,0,dx],[0,1,dy]]),(W,HH),borderMode=cv2.BORDER_REPLICATE)
def over(B,I,A,edge=12,shadow=((46,26,40,.55),(10,8,12,.45))):
    e=np.maximum(grow(A,edge),A) if edge else A
    for s,dx,dy,o in shadow:B*=(1-o*soft(e,s,dx,dy))[...,None]*np.array([1,1,1],f32)+(o*soft(e,s,dx,dy))[...,None]*np.array([.16,.10,.06],f32)
    B[:]=B*(1-e[...,None])+hexc('#FFFDF6')*e[...,None];B[:]=B*(1-A[...,None])+I
def paper():
    p=cv2.resize(cv2.imread(K+'paper_l.png')[...,::-1],(W,HH)).astype(f32);return np.clip((p-128)*1.05+140,0,255)
def blob(B,x,y,r,c,o,seed=1):
    t=np.linspace(0,2*np.pi,241);q=r*(1+.017*np.sin(t*5+seed)+.012*np.sin(t*11+seed));m=np.zeros((HH*2,W*2),np.uint8);cv2.fillPoly(m,[np.stack([(x+np.cos(t)*q)*2,(y+np.sin(t)*q)*2],1).astype(np.int32)],255)
    m=cv2.resize(m,(W,HH),interpolation=cv2.INTER_AREA).astype(f32)/255*o;B[:]=B*(1-m[...,None])+B/235*hexc(c)*m[...,None]
def text(B,s,x,y,z,col='#0F1218'):
    """x,y = left and top of the letters"""
    f=ImageFont.truetype(K+'Anton-Regular.ttf',z);b=f.getbbox(s);i=Image.new('L',(W,HH));ImageDraw.Draw(i).text((x-b[0],y-b[1]),s,255,font=f);a=np.asarray(i,f32)/255;over(B,hexc(col)*a[...,None],a,9,((14,8,12,.42),));return [x,y,x+b[2]-b[0],y+b[3]-b[1]]
def note(B,lines,x,y,z=25):
    f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',z);w=max(f.getlength(s) for s in lines)+32;m=Image.fromarray(B.clip(0,255).astype(np.uint8));d=ImageDraw.Draw(m);d.rectangle((x,y,x+w,y+z*1.3*len(lines)+16),fill='#FBF8F0');[d.text((x+16,y+8+z*1.3*(i+.5)),s,'#2c2e34',font=f,anchor='lm') for i,s in enumerate(lines)];B[:]=np.asarray(m,f32)
def logo(B,h=104,mx=56,my=48):
    g=cv2.imread(K+'mark_gradient_on-dark.png',-1);ys,xs=np.where(g[...,3]>20);g=g[ys.min():ys.max()+1,xs.min():xs.max()+1];g=cv2.resize(g,(int(g.shape[1]*h/g.shape[0]),h),interpolation=cv2.INTER_AREA).astype(f32);a=g[...,3]/255
    I,A=layer(g[...,2::-1]*a[...,None],a,W-mx-g.shape[1],my);over(B,I,A,7,((10,5,8,.4),))
def finish(B,name):
    gr=np.random.default_rng(4).normal(0,2.2,(HH,W,1)).astype(f32);im=(B+gr).clip(0,255).astype(np.uint8);v=cv2.GaussianBlur(im,(0,0),1.2);im=cv2.addWeighted(im,1.35,v,-.35,0)
    Image.fromarray(im).save(f'{OUT}/E07_thumbnail_{name}_master.png');Image.fromarray(cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA)).save(f'{OUT}/E07_thumbnail_{name}_1280.png')
SLIP=['The slow end: £3,000 at 25.09%,','paying only the minimum']
def five(I,A,x,y,D,seed=3):
    for dx,dy,nx,ny,s in((-.62,.05,-.15,.72,.3),(.60,-.02,.22,.70,1.2),(.05,.24,.05,.66,2.4),(-.22,-.24,-.28,.52,.1),(.30,-.34,.26,.45,6.0)):put(I,A,(nx,ny),s,D,x+dx*D,y+dy*D,1.12,.6)
def C():
    B=paper();blob(B,1330,470,640,'#7cc0f2',.80);I,A=heap(1355,925,900,1060,92,11,3000,1.12);over(B,I,A,13)
    c,a=rot(*spoon(660),4);S,Q=layer(c,a,50,545);five(S,Q,250,945,66);over(B,S,Q,10,((30,18,26,.62),(8,6,9,.5)))
    text(B,'28',70,56,400);text(B,'YEARS',70,440,232);note(B,SLIP,66,684);logo(B);finish(B,'C')
def D_():
    B=paper();blob(B,960,520,760,'#7cc0f2',.80,2);I,A=heap(1130,1030,1500,510,112,5,3000,1.5);I=cv2.GaussianBlur(I,(0,0),1.6);over(B,I,A,13)
    c,a=rot(*spoon(1500),3);S,Q=layer(c,a,60,-45);five(S,Q,470,850,165);over(B,S,Q,15,((60,34,46,.72),(14,10,14,.55)))
    text(B,'28 YEARS',64,50,392);note(B,SLIP,1464,236,24);logo(B);finish(B,'D')
if __name__=='__main__':C();D_();print('coins made',len(M.c))
