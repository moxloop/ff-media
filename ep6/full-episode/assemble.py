"""Joins re-rendered segments (seg_A.mp4, from segs.json) into the master p1+p2 by frame number, adds final.wav, encodes once.
Clips are decoded one after another into a single encoder, so memory stays low."""
import json,subprocess
S=json.load(open('segs.json'));T=1920*1080*3//2;L=[];c=0
def keep(a,b):
    for f,o,e in(('p1.mp4',0,6198),('p2.mp4',6198,12396)):
        x,y=max(a,o),min(b,e)
        if x<y:L.append((f,x-o,y-x))
for a,b in S: keep(c,a);L.append((f'seg_{a}.mp4',0,b-a));c=b
keep(c,12396);assert sum(l[2] for l in L)==12396
E=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s','1920x1080','-framerate','30','-i','-','-i','final.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','19.5','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','256k','-ac','2','-movflags','+faststart','E06_full_episode.mp4'],stdin=subprocess.PIPE)
for f,s,n in L:
    d=subprocess.Popen(['ffmpeg','-v','error','-i',f,'-vf',f'trim=start_frame={s}:end_frame={s+n}','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=subprocess.PIPE)
    k=0
    while k<n:
        b=d.stdout.read(T)
        if len(b)<T:raise SystemExit(f'{f}: short at {k} of {n}')
        E.stdin.write(b);k+=1
    d.kill();d.wait()
E.stdin.close();raise SystemExit(E.wait())
