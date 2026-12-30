"""Shortens long pauses in the narration (voice_raw.mp3 -> voice.mp3). Then plays it 6% faster, same pitch."""
import numpy as np,subprocess
SR=48000;x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice_raw.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
h=480;n=len(x)//h;e=np.sqrt((x[:n*h].reshape(n,h)**2).mean(1));q=e<e.max()*.018
KEEP=.34;out=[];i=0;cut=0
while i<n:
    j=i
    while j<n and q[j]==q[i]:j+=1
    s=x[i*h:j*h]
    if q[i]:
        L=(j-i)*h;K=int(SR*(.06 if i==0 or j==n else KEEP))
        if L>K:
            print('pause at',round(i*h/SR,2),round(L/SR,2),'->',K/SR);a=s[:K//2].copy();b=s[-(K-K//2):].copy();f=min(240,len(a),len(b));a[-f:]*=np.linspace(1,0,f);b[:f]*=np.linspace(0,1,f);s=np.r_[a,b];cut+=L-K
    out.append(s);i=j
y=np.concatenate(out);print('length',len(x)/SR,'->',len(y)/SR)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','atempo=1.06','-b:a','192k','voice.mp3'],input=y.astype(np.float32).tobytes(),check=True)
