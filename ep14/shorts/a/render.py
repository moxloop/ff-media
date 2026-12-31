"""python3 render.py FIRST LAST OUT.mp4   renders frames FIRST..LAST-1 at 30 fps (picture only)."""
import base64,subprocess,sys,os
from playwright.sync_api import sync_playwright
a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];H=os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--no-sandbox']);pg=br.new_page();pg.goto(f'file://{H}/short.html');pg.evaluate('boot()')
    f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','zscale=min=170m:rin=full:m=709:r=limited,format=yuv420p','-c:v','libx264','-preset','medium','-crf','17','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',o],stdin=subprocess.PIPE)
    for i in range(a,b):f.stdin.write(base64.b64decode(pg.evaluate(f'frame({i/30})')))
    f.stdin.close();sys.exit(f.wait())
