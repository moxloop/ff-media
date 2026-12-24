import json,base64,re
from figs import run,ym
m,h=run(),run(held=86.49)
F=dict(first=m[0][0],a5=round(m[59][3]),a10=round(m[119][3]),a18=round(m[215][3]),n=len(m),nh=len(h),i=round(sum(x[1] for x in m)),ih=round(sum(x[1] for x in h)))
assert F==dict(first=86.49,a5=1641,a10=898,a18=342,n=341,nh=57,i=5433,ih=1909) and h[0][0]==86.49,F
src=open('short.html').read();lib=src[src.index("const INK"):src.index("// a bundle of notes")].replace("import","import")
hl=src[src.index("function sticker"):src.index("// ---- captions")]
open('key.html','w').write('<!doctype html><meta charset=utf8><canvas id=c width=1080 height=1920></canvas><script>const cv=document.getElementById("c");let X=cv.getContext("2d",{alpha:false});'+lib+hl+'const F='+json.dumps(F)+';'+open('key.js').read()+'</script>')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);pg=b.new_page();pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto('file:///home/claude/s7a/key.html');open('/mnt/user-data/outputs/E07_ShortA_key_picture.png','wb').write(base64.b64decode(pg.evaluate('go()')))
