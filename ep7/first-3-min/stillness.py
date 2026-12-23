import subprocess,numpy as np
p=subprocess.Popen(['ffmpeg','-v','error','-i','/mnt/user-data/outputs/e07_first3/E07_first_3_minutes.mp4','-vf','scale=480:270,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE);a=[];L=None
while True:
    b=p.stdout.read(480*270)
    if len(b)<480*270:break
    x=np.frombuffer(b,np.uint8).astype(np.int16);a.append(99 if L is None else int((abs(x-L)>10).sum()));L=x
m=np.array(a)>=20;print('near-still share',round(1-m.mean(),3));r=[];s=None
for i,v in enumerate(list(m)+[True]):
    if not v and s is None:s=i
    if v and s is not None:r.append((round((i-s)/30,2),round(s/30,1)));s=None
print(sorted(r,reverse=True)[:10])
