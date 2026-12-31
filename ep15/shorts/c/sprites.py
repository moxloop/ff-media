"""Cuts printer_raw.png (Runway, black and white) out with a white cut-out edge -> s_printer.png"""
from PIL import Image,ImageFilter
import numpy as np
im=Image.open('printer_raw.png').convert('RGBA');bb=im.split()[3].point(lambda v:255 if v>60 else 0).getbbox();print('box',bb);im=im.crop(bb);W=780;im=im.resize((W,round(im.height*W/im.width)),Image.LANCZOS)
a=np.array(im).astype(float);a[...,:3]=np.clip((a[...,:3]/255)**.82*255*1.12,0,255);P=20   # lifted a little, so it reads on the paper background
C=Image.new('RGBA',(W+2*P,im.height+2*P));C.paste(Image.fromarray(a.astype(np.uint8),'RGBA'),(P,P));al=C.split()[3]
e=al.point(lambda v:255 if v>90 else 0).filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.GaussianBlur(1.4));o=Image.new('RGBA',C.size,(251,248,240,0));o.putalpha(e);o.alpha_composite(C);o.save('s_printer.png');print(o.size)
