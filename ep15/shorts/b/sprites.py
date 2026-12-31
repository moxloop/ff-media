"""Cuts jar_raw.png (Runway, black and white) into the glass jar without its tap (s_jar.png) and the tap alone (s_tap.png), on the same canvas, with a white cut-out edge."""
from PIL import Image,ImageFilter,ImageDraw
import numpy as np
im=Image.open('jar_raw.png').convert('RGBA');a=np.array(im).astype(float)
Q=[(223,235),(255,212),(370,212),(405,240),(500,185),(800,122),(850,130),(878,180),(860,235),(820,262),(520,310),(430,322),(402,350),(400,385),(470,420),(520,500),(530,580),(515,670),(445,768),(412,965),(380,982),(240,982),(212,962),(185,765),(120,700),(90,580),(110,470),(160,405),(228,378)]
Q=[(380+x/6,680+y/6) for x,y in Q]
S=4;m=Image.new('L',(im.width*S,im.height*S));ImageDraw.Draw(m).polygon([(x*S,y*S) for x,y in Q],fill=255);m=m.resize(im.size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(.6))
tap=a.copy();tap[...,3]=np.array(m)
jar=a.copy();x0,x1=392,532
for y in range(692,852):   # the glass behind the tap, carried across from either side
    l,r=a[y,x0-6:x0,:3].mean(0),a[y,x1:x1+6,:3].mean(0);k=np.linspace(0,1,x1-x0)[:,None];jar[y,x0:x1,:3]=l*(1-k)+r*k
M=Image.fromarray(jar.astype(np.uint8),'RGBA');box=(209,95,655,1057)   # 20 px margin
C=M.crop(box);al=C.split()[3];e=al.point(lambda v:255 if v>90 else 0).filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1.2))
o=Image.new('RGBA',C.size,(251,248,240,0));o.putalpha(e);o.alpha_composite(C);o.save('s_jar.png');Image.fromarray(tap.astype(np.uint8),'RGBA').crop(box).save('s_tap.png');print(o.size)
