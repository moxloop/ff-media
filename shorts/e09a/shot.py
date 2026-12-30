"""Stills: python3 shot.py OUT.jpg COLS WIDTH t1 t2 ...   Also writes info.json (length, events, captions)."""
import sys,base64,json,io,os,time
from PIL import Image
from playwright.sync_api import sync_playwright
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);ts=[float(x) for x in sys.argv[4:]];H=os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);pg=b.new_page();pg.on('pageerror',lambda e:print('ERR',e))
    pg.on('console',lambda m:print(m.text));pg.goto(f'file://{H}/short.html');i=pg.evaluate('boot()');json.dump(i,open('info.json','w'));t0=time.time()
    ims=[Image.open(io.BytesIO(base64.b64decode(pg.evaluate(f'frame({t})')))).convert('RGB').resize((w,w*16//9),Image.LANCZOS) for t in ts];print('s/frame',(time.time()-t0)/max(1,len(ts)))
print(i['DUR'],i['C'],i['capX']);print(*[(round(a,2),round(b,2),s) for a,b,s in i['caps']],sep='\n')
h=w*16//9;S=Image.new('RGB',(c*w,-(-len(ims)//c)*h))
for n,m in enumerate(ims):S.paste(m,(n%c*w,n//c*h))
S.save(o,quality=90)
