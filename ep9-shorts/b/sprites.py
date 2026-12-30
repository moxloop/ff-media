"""Trims the two pictures and gives them a printed, white cut-out edge -> s_tree.png, s_can.png"""
from PIL import Image,ImageFilter,ImageEnhance
import numpy as np
for n,H,e in(('tree',1300,9),('can',560,7)):
    im=Image.open(n+'_raw.png').convert('RGBA');a=np.array(im);a[...,3][a[...,3]<40]=0;im=Image.fromarray(a);im=im.crop(im.getbbox());w=round(im.width*H/im.height);im=im.resize((w,H),Image.LANCZOS)
    P=e+6;C=Image.new('RGBA',(w+2*P,H+2*P));C.paste(im,(P,P));al=C.split()[3]
    m=al.point(lambda v:255 if v>90 else 0).filter(ImageFilter.MaxFilter(2*e+1))
    if n=='tree':m=m.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))
    m=m.filter(ImageFilter.GaussianBlur(1.6))
    out=Image.new('RGBA',C.size,(251,248,240,0));out.putalpha(m);rgb=ImageEnhance.Contrast(C.convert('RGB')).enhance(1.05);k=rgb.convert('RGBA');k.putalpha(al);out.alpha_composite(k);out.save(f's_{n}.png');print(n,out.size,P)
