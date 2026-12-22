import subprocess,numpy as np
D=0
for f,o in(('p1.mp4',0),('p2.mp4',6198)):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f,'-vf','scale=480:270,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
    a=[];L=None if not o else last
    while True:
        b=p.stdout.read(480*270)
        if len(b)<480*270:break
        x=np.frombuffer(b,np.uint8).astype(np.int16)
        a.append(0 if L is None else (abs(x-L)>10).sum());L=x
    last=L;D=np.r_[D,a] if o else np.array(a)
np.save('/tmp/d.npy',D)
n=int(401.2*30);m=D[:n]>=20   # at least 20 of 129,600 points change
for lab,a,b in(('opening',0,5430),('rest',5430,n)):
    q=m[a:b];print(lab,'near-still share',round(1-q.mean(),3));r=[];s=None
    for i,v in enumerate(q):
        if not v and s is None:s=i
        if v and s is not None:r.append((i-s,s+a));s=None
    r.sort(reverse=True);print([(round(k/30,2),round(s/30,1)) for k,s in r[:8]])
