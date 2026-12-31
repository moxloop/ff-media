"""Cuts the new sheet (Runway) into lorry, house and booth; the blue lorry is the same picture with its orange paint turned blue. Each gets a clean white cut-out edge."""
from PIL import Image,ImageFilter,ImageEnhance
import numpy as np
from scipy import ndimage as nd
a=np.array(Image.open('sheet_raw.png').convert('RGBA'));print(a.shape)
lab,n=nd.label(a[...,3]>150);sz=nd.sum(np.ones(lab.shape),lab,range(1,n+1));big=np.argsort(sz)[-3:]+1
obs=[]
for i in big:
    ys,xs=np.where(lab==i);obs.append((ys.min(),xs.min(),ys.max()+1,xs.max()+1,i))
obs.sort();names=['lorry']+[k for _,k in sorted(zip([o[1] for o in obs[1:]],['house','booth']))]
E=7
def edge(im,name):
    P=E+5;C=Image.new('RGBA',(im.width+2*P,im.height+2*P));C.paste(im,(P,P));al=C.split()[3]
    m=al.point(lambda v:255 if v>90 else 0).filter(ImageFilter.MaxFilter(2*E+1)).filter(ImageFilter.GaussianBlur(1.4))
    o=Image.new('RGBA',C.size,(251,248,240,0));o.putalpha(m);k=ImageEnhance.Contrast(C.convert('RGB')).enhance(1.1).convert('RGBA');k.putalpha(al);o.alpha_composite(k);o.save(f's_{name}.png');print(name,o.size,P)
for (y0,x0,y1,x1,i),name in zip(sorted(obs,key=lambda o:(o[0]>1000 or o[0]>700,o[1])),['lorry','house','booth']):
    c=a[y0:y1,x0:x1].copy();c[...,3]=np.where(lab[y0:y1,x0:x1]==i,c[...,3],0)
    im=Image.fromarray(c);W={'lorry':1000,'house':560,'booth':440}[name];im=im.resize((W,round(im.height*W/im.width)),Image.LANCZOS);edge(im,name)
    if name=='lorry':
        p=np.array(im);h=np.array(im.convert('RGB').convert('HSV')).astype(int);cab=(np.arange(p.shape[1])>p.shape[1]*.62)[None,:]
        q=cab&(h[...,0]<28)&(h[...,1]>48)&(h[...,2]>88);k=nd.gaussian_filter(q.astype(float),1)[...,None]
        h2=h.copy();h2[...,0]=148;h2[...,1]=np.clip(h[...,1]*.95,0,255);rgb=np.array(Image.fromarray(h2.astype(np.uint8),'HSV').convert('RGB'))
        p[...,:3]=(p[...,:3]*(1-k)+rgb*k).astype(np.uint8);edge(Image.fromarray(p),'lorry_b')
