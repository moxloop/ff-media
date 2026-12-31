"""Cuts the bought picture sheet (sheet_raw.png) into house, beam and pan. The rings are taken off the beam; the scene draws the cords."""
from PIL import Image,ImageFilter
import numpy as np
S=Image.open('sheet_raw.png').convert('RGBA');a=np.array(S);a[...,3][a[...,3]<40]=0;S=Image.fromarray(a)
def edge(im,e,w):
    P=e+6;C=Image.new('RGBA',(im.width+2*P,im.height+2*P));C.paste(im,(P,P));al=C.split()[3]
    m=al.point(lambda v:255 if v>90 else 0).filter(ImageFilter.MaxFilter(2*e+1)).filter(ImageFilter.GaussianBlur(1.4))
    o=Image.new('RGBA',C.size,(251,248,240,0));o.putalpha(m);o.alpha_composite(C);print(im.size,o.size);return o.resize((round(o.width*w),round(o.height*w)),Image.LANCZOS)
edge(S.crop((88,139,1051,1647)),24,.5).save('s_house.png')
b=np.array(S.crop((1113,379,2251,538)));y=np.arange(b.shape[0])[:,None];x=np.arange(b.shape[1])[None];b[...,3][(y>81)&((x<100)|(x>1038))]=0
edge(Image.fromarray(b),11,.7).save('s_beam.png')
p=S.crop((1254,1222,2112,1384));p=p.resize((p.width,int(p.height*.8)));edge(p,17,.5).save('s_pan.png')
