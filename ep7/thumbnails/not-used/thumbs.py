# Draws both thumbnails. Copies the drawing kit from ../first-3-min to a temporary folder, so nothing there changes.
import base64,glob,os,shutil,sys,tempfile
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));O=sys.argv[1] if len(sys.argv)>1 else H;T=tempfile.mkdtemp()
for p in ['figs.js','cues.js','spr.js','lib.js','keys.js','paper_l.png','grain.png','logo.png','mark_gradient_on-dark.png']:shutil.copy(f'{H}/../../first-3-min/{p}',T)
for p in glob.glob(f'{H}/../../first-3-min/s_*.png')+[f'{H}/thumbs.js',f'{H}/thumbs.html']:shutil.copy(p,T)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto(f'file://{T}/thumbs.html');g.evaluate('bootT()')
    for k in 'AB':
        for w,s in ((1920,'master'),(1280,'1280')):open(f'{O}/E07_thumbnail_{k}_{s}.png','wb').write(base64.b64decode(g.evaluate(f"thumb('{k}',{w})").split(',')[1]))
    print(g.evaluate('({COUNT,FIRST,FLOOR,LAST})'))
shutil.rmtree(T)
