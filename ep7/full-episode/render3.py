# render.py FIRST LAST OUT.mp4 : renders frames [FIRST,LAST) at 30 fps
import base64,subprocess,sys
from playwright.sync_api import sync_playwright
a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);pg=br.new_page();pg.goto('file:///home/claude/e07/full.html');pg.evaluate('boot3()')
    f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','ultrafast','-crf','8','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',o],stdin=subprocess.PIPE)
    for i in range(a,b):f.stdin.write(base64.b64decode(pg.evaluate(f'frame2({i/30})')))
    f.stdin.close();sys.exit(f.wait())
