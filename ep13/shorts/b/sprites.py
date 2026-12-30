"""Cuts the bought picture sheet (sheet_raw.png) into the candle top, plain wax, brass dish (whole and front lip) and storm cloud."""
from PIL import Image,ImageFilter
import numpy as np
S=Image.open('sheet_raw.png').convert('RGBA');a=np.array(S);a[...,3][a[...,3]<40]=0;S=Image.fromarray(a)
S.crop((212,500,576,760)).save('s_cap.png')          # rim centre is at y 68 of this cut
S.crop((216,762,572,1190)).convert('RGB').save('s_wax.png')
def edge(im,e):
    P=e+6;C=Image.new('RGBA',(im.width+2*P,im.height+2*P));C.paste(im,(P,P));al=C.split()[3]
    m=al.point(lambda v:255 if v>90 else 0).filter(ImageFilter.MaxFilter(2*e+1)).filter(ImageFilter.GaussianBlur(1.4))
    o=Image.new('RGBA',C.size,(251,248,240,0));o.putalpha(m);o.alpha_composite(C);return o
d=S.crop((748,743,1467,1041));edge(d,17).save('s_dish.png')
f=np.array(d);y,x=np.mgrid[:f.shape[0],:f.shape[1]];inn=(((x-289)/283.)**2+((y-129)/73.)**2)<1;f[...,3][inn|(y<129)|(x>578)]=0
P=23;C=Image.new('RGBA',(d.width+2*P,d.height+2*P));C.paste(Image.fromarray(f),(P,P));C.save('s_dishf.png')
edge(S.crop((1525,667,2241,1054)),15).save('s_cloud.png')
