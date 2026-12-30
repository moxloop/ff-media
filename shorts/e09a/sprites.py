"""Cuts the new pictures to size. The snowball's own light is evened out so it can turn while the light stays still."""
import sys,numpy as np
from PIL import Image,ImageFilter
D=sys.argv[1]
for n in sys.argv[2:]:
    m=Image.open(f'{D}/{n}.png').convert('RGBA');a=np.array(m);a[a[...,3]<12]=0;m=Image.fromarray(a);m=m.crop(m.getchannel('A').point(lambda v:255*(v>40)).getbbox())
    if n=='ball':
        w=min(m.size);cx,cy=m.width/2,m.height/2;r=w/2*.955;m=m.crop((int(cx-r),int(cy-r),int(cx+r),int(cy+r))).resize((960,960),Image.LANCZOS)
        g=np.array(m.convert('RGB')).astype(float);b=np.array(m.convert('RGB').filter(ImageFilter.GaussianBlur(110))).astype(float)
        o=np.clip((g/b.clip(1)-1)*1.75*225+np.array([226,235,242]),0,255).astype('uint8');m=Image.fromarray(o)
    else:
        if n!='tree':
            q=np.array(m).astype(float);l=q[...,:3].mean(-1,keepdims=True);q[...,:3]=np.clip((l-110)*1.15+128,0,255)*np.array([1,.985,.95]);m=Image.fromarray(q.clip(0,255).astype('uint8'))
        m.thumbnail((900,900),Image.LANCZOS)
    m.save(f's_{n}.png');print(n,m.size)
