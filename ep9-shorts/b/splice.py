"""New first sentence (voice_open.mp3) + everything after it from the first take (voice_raw_v1.mp3), level matched -> voice_raw.mp3"""
import numpy as np,subprocess
SR=48000;L=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
o=L('voice_open.mp3');r=L('voice_raw_v1.mp3');CUT=int(5.26*SR)   # middle of the pause after the old first sentence
def st(x):
    e=np.sqrt((x[:len(x)//480*480].reshape(-1,480)**2).mean(1));v=e[e>e.max()*.1];return np.sqrt((v**2).mean())
def f0(x):
    P=[]
    for i in range(0,len(x)-2400,1200):
        w=x[i:i+2400];w=w-w.mean()
        if np.sqrt((w**2).mean())<.03:continue
        c=np.correlate(w,w,'full')[2399:];k=np.argmax(c[160:700])+160
        if c[k]>.5*c[0]:P.append(SR/k)
    return round(float(np.median(P)),1)
a,b=st(o),st(r[:CUT]);g=b/a;print('old opening rms',b,'rest',st(r[CUT:]),'new',a,'gain dB',20*np.log10(g),'| pitch old/new/rest',f0(r[:CUT]),f0(o),f0(r[CUT:]))
e=np.abs(o)>abs(o).max()*.02;end=len(o)-np.argmax(e[::-1])+int(.08*SR);o=o[:min(end,len(o))]*g;f=960;o[-f:]*=np.linspace(1,0,f)
y=np.r_[o,np.zeros(int(.2*SR)),r[CUT:]];print('peak',abs(y).max(),'len',len(y)/SR)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','256k','voice_raw.mp3'],input=y.astype(np.float32).tobytes(),check=True)
