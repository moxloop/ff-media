"""Trims the two pictures and gives them a printed, white cut-out edge -> s_jar.png, s_tap.png"""
from PIL import Image,ImageFilter,ImageEnhance
import numpy as np
for n,H,e in(('jar',760,9),('tap',420,8)):
    a=np.array(Image.open(n+'_raw.png').convert('RGBA'));al=Image.fromarray(np.where(a[...,3]>60,255,0).astype(np.uint8)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(5))
    box=al.getbbox();im=Image.fromarray(a).crop(box);w=round(im.width*H/im.height);im=im.resize((w,H),Image.LANCZOS);P=e+6
    C=Image.new('RGBA',(w+2*P,H+2*P));C.paste(im,(P,P));al=C.split()[3]
    m=al.point(lambda v:255 if v>90 else 0).filter(ImageFilter.MaxFilter(2*e+1)).filter(ImageFilter.GaussianBlur(1.6))
    out=Image.new('RGBA',C.size,(251,248,240,0));out.putalpha(m);k=ImageEnhance.Contrast(C.convert('RGB')).enhance(1.12).convert('RGBA');k.putalpha(al);out.alpha_composite(k);out.save(f's_{n}.png');print(n,out.size,P,box)
