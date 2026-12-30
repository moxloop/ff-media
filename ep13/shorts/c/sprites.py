"""Cut the generated pictures (r_*.png, transparent) into sprites with a slight print look."""
from PIL import Image,ImageEnhance
def prep(i,w,c=1.12,b=1.0):
    a=i.getchannel('A');r=ImageEnhance.Brightness(ImageEnhance.Contrast(i.convert('RGB')).enhance(c)).enhance(b);r.putalpha(a);return r.resize((w,round(i.height*w/i.width)),Image.LANCZOS)
prep(Image.open('r_machine.png').crop((238,119,1514,2252)),1276,1.08,1.12).save('s_machine.png')
prep(Image.open('r_box.png').crop((47,74,979,941)),932).save('s_box.png')
