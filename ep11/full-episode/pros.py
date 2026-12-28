import numpy as np,subprocess,sys
def load(f,ss=None,t=None):
    a=['ffmpeg','-v','error']+(['-ss',str(ss)] if ss else [])+['-i',f]+(['-t',str(t)] if t else [])+['-ac','1','-ar','16000','-f','f32le','-']
    return np.frombuffer(subprocess.run(a,capture_output=True).stdout,np.float32).astype(float)
def stat(x):
    H=160;W=640;R=[];F=[]
    for i in range(0,len(x)-W,H):
        q=x[i:i+W];R.append(np.sqrt((q**2).mean()));q=q-q.mean();f=np.fft.rfft(q*np.hanning(W),2048);ac=np.fft.irfft(abs(f)**2)[:300];ac/=ac[0]+1e-12
        k=40+int(np.argmax(ac[40:230]));F.append(16000/k if ac[k]>.5 else np.nan)
    R=np.array(R);F=np.array(F);on=R>np.percentile(R,95)*.06;F[~on]=np.nan
    m=np.nanmedian(F);st=12*np.log2(F/m);st[abs(st)>14]=np.nan
    # pauses >.15s
    runs=[];c=0
    for o in on:
        if o:
            if c>=15:runs.append(c/100)
            c=0
        else:c+=1
    db=20*np.log10(R[on]);return dict(dur=round(len(x)/16000,1),f0=round(m),pitchSD=round(np.nanstd(st),2),p10_90=round(np.nanpercentile(st,90)-np.nanpercentile(st,10),1),dbSD=round(db.std(),1),pauses=len(runs),pauseshare=round(sum(runs)/(len(x)/16000),2))
if __name__=='__main__':
    for f in sys.argv[1:]:print(f[-28:],stat(load(f)))
