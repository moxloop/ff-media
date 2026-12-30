"""Cut the generated pictures (r_*.png, transparent) into sprites with a slight print look."""
from PIL import Image,ImageEnhance
def prep(i,c=1.12):
    a=i.getchannel('A');r=ImageEnhance.Contrast(i.convert('RGB')).enhance(c);r.putalpha(a);return r
c=Image.open('r_coin.png').convert('RGBA');h=Image.open('r_hand.png').convert('RGBA');t=Image.open('r_table.png').convert('RGBA')
prep(c.crop((103,407,413,444))).save('s_edge.png')     # one coin, side on
prep(c.crop((601,343,921,684))).resize((160,170),Image.LANCZOS).save('s_coin.png')
prep(h.crop((0,85,898,755))).save('s_hand.png')
prep(t.crop((75,258,1270,676))).save('s_table.png')
