"""Cut the generated pictures (r_*.png, Runway, transparent) into sprites with a print look and a white cut-out edge."""
from PIL import Image,ImageEnhance,ImageFilter,ImageChops
def cut(i,e,c=1.12):
    p=e+4;b=Image.new('RGBA',(i.width+2*p,i.height+2*p));b.paste(i,(p,p));a=b.getchannel('A').point(lambda v:0 if v<24 else v)
    r=ImageEnhance.Contrast(b.convert('RGB')).enhance(c).convert('RGBA');r.putalpha(a)
    m=a.filter(ImageFilter.GaussianBlur(e*.55)).point(lambda v:min(255,int(v*7)))
    o=Image.new('RGBA',b.size,(251,248,240,0));o.putalpha(ImageChops.lighter(m,a));o.alpha_composite(r);return o,p
s=Image.open('r_scale.png').convert('RGBA');h=Image.open('r_house.png').convert('RGBA').crop((205,152,819,873));t=Image.open('r_items.png').convert('RGBA')
pan=s.copy();pan.paste((0,0,0,0),(0,392,864,1152));body=s.copy();body.paste((0,0,0,0),(0,0,864,376))
cut(pan,11)[0].save('s_pan.png');cut(body,11)[0].save('s_body.png');cut(h,16)[0].save('s_house.png')
for n,b,e in(('boiler',(327,472,672,1171),24),('slates',(1062,487,1657,1044),36),('tap',(1977,491,2421,1046),24)):cut(t.crop(b),e)[0].save(f's_{n}.png')
