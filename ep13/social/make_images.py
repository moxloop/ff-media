"""E13 Facebook images, 1080x1350. Run from this folder: python3 make_images.py"""
from PIL import Image, ImageDraw, ImageFont
BG=Image.open('lockup.png').getpixel((0,0)); CARD=(30,33,48); CREAM=(245,243,236); GREY=(182,184,196)
ORANGE=(255,138,31); BLUE=(22,139,255); LINE=(70,73,90)
def F(s,w='Regular'): return ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)

def ages(inc,g):
    b,i,age=250000.0,inc,65
    while age<=100:
        if b<i-1e-9: return age
        b=(b-i)*(1+g); i*=1.025; age+=1
    return 101

FOOTER='Illustrative. General information only, not financial advice.'

def T(d,xy,s,f,c=CREAM,a='ls'):
    assert f.size>=32 or s==FOOTER,(s,f.size)
    d.text(xy,s,font=f,fill=c,anchor=a)
    l,t,r,b=d.textbbox(xy,s,font=f,anchor=a); assert l>=60 and r<=1020 and b<=1330,(s,l,r,b)

def base():
    im=Image.new('RGB',(1080,1350),BG); im.paste(Image.open('lockup.png'),(60,50))
    return im,ImageDraw.Draw(im)

def foot(d,y,lines):
    for k,s in enumerate(lines): T(d,(72,y+k*41),s,F(32),GREY)
    T(d,(540,1320),FOOTER,F(28),GREY,'ms')

def launch():
    im,d=base()
    T(d,(72,200),'£250,000 pension pot at 65',F(58,'Bold'))
    T(d,(66,385),'Gone at 85',F(172,'Bold'))
    T(d,(72,460),'taking £15,000 a year',F(48,'Bold'),ORANGE)
    T(d,(72,515),'All three incomes below rise 2.5% a year.',F(38))
    rows=[(12500,BLUE),(15000,ORANGE),(20000,CREAM)]
    x0,x1=104,860; X=lambda a:x0+(x1-x0)*(a-65)/(91-65)
    for k,(inc,c) in enumerate(rows):
        y=565+k*165; end=ages(inc,.05)
        d.rounded_rectangle((72,y,1008,y+145),22,fill=CARD)
        T(d,(104,y+55),f'£{inc:,} a year',F(40,'Bold'),c)
        d.rounded_rectangle((x0,y+85,X(end),y+117),8,fill=c)
        T(d,(976,y+117),str(end),F(64,'Bold'),CREAM,'rs')
    T(d,(104,1085),'65',F(32),GREY); T(d,(976,1085),'Runs out at age',F(32),GREY,'rs')
    foot(d,1145,['Example: 5% steady growth a year after fees. Before tax.',
                 'No State Pension, other income or tax-free cash.',
                 'Not a forecast: investments can fall as well as rise.'])
    im.save('e13_launch_post.png')

def grid():
    im,d=base()
    T(d,(72,200),'£250,000 pension pot at 65',F(58,'Bold'))
    T(d,(66,385),'82 v 85',F(172,'Bold'))
    T(d,(72,455),'£20,000 a year with 7% growth: gone at 82.',F(36,'Bold'),ORANGE)
    T(d,(72,505),'£12,500 a year with 3% growth: lasts to 85.',F(36,'Bold'),BLUE)
    d.rounded_rectangle((72,560,1008,1000),24,fill=CARD)
    T(d,(104,615),'Age the pot runs out',F(32,'SemiBold'),GREY)
    cols=[(570,.03),(760,.05),(950,.07)]
    T(d,(104,690),'Year one income',F(32,'SemiBold'),GREY)
    for x,g in cols: T(d,(x,690),f'{int(g*100+.5)}%',F(42,'Bold'),CREAM,'rs')
    for k,inc in enumerate((12500,15000,20000)):
        y=725+k*90
        d.line((104,y,976,y),fill=LINE,width=2)
        T(d,(104,y+60),f'£{inc:,}',F(40,'Bold'))
        for x,g in cols:
            a=ages(inc,g); s='past 100' if a>100 else str(a)
            c=ORANGE if (inc,g)==(20000,.07) else BLUE if (inc,g)==(12500,.03) else CREAM
            T(d,(x,y+60),s,F(40,'Bold'),c,'rs')
    T(d,(72,1055),'Here a bigger income can outweigh better growth.',F(36,'SemiBold'))
    T(d,(72,1105),'But £20,000 pays £7,500 more in year one than £12,500.',F(34,'SemiBold'))
    foot(d,1175,['Columns: steady growth a year after fees. Before tax.',
                 'Incomes rise 2.5% a year. No State Pension or tax-free cash.',
                 'Not a forecast: investments can fall as well as rise.'])
    im.save('e13_image_post.png')

launch(); grid()
