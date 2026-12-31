"""Cuts balloon_raw.png (Runway, black and white) into an orange and a blue balloon with a white cut-out edge."""
from PIL import Image,ImageFilter
import numpy as np
im=Image.open('balloon_raw.png').convert('RGBA');im=im.crop(im.split()[3].point(lambda v:255 if v>60 else 0).getbbox());W=560;im=im.resize((W,round(im.height*W/im.width)),Image.LANCZOS)
a=np.array(im).astype(float);g=a[...,:3].mean(2);m=a[...,3]>200;lo,hi=np.percentile(g[m],[1,99]);t=(np.clip((g-lo)/(hi-lo),0,1)**.9)[...,None]
P=20;E=11;hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],float)
for n,d,l in(('or','#7a2f00','#ffc489'),('bl','#0a3468','#b4d8ff')):
    d,l=hx(d),hx(l);c=Image.fromarray(np.dstack([d+(l-d)*t,a[...,3:]]).astype(np.uint8),'RGBA');C=Image.new('RGBA',(W+2*P,im.height+2*P));C.paste(c,(P,P));al=C.split()[3]
    e=al.point(lambda v:255 if v>90 else 0).filter(ImageFilter.MaxFilter(2*E+1)).filter(ImageFilter.GaussianBlur(1.4));o=Image.new('RGBA',C.size,(251,248,240,0));o.putalpha(e);o.alpha_composite(C);o.save(f's_b_{n}.png');print(o.size)
