"""Two sentences of voice_raw.mp3 are replaced, pause to pause, by re-voiced ones (same voice): "After thirty years, the first jar holds..." (voice_fix2.mp3) and "With the charge, about forty-three thousand pounds." (voice_fix.mp3). -> voice_edit.wav"""
import subprocess,wave,numpy as np
SR=48000
def dec(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True,check=True).stdout,np.int16).astype(float)
x=dec('voice_raw.mp3')
env=lambda z:np.sqrt(np.convolve(z**2,np.ones(960)/960,'same'))
def quiet(t0,t1):                                      # middle of the longest silence between two times
    e=env(x)[int(t0*SR):int(t1*SR)]<130;b=(0,0);k=0
    while k<len(e):
        m=k
        while m<len(e) and e[m]:m+=1
        if m-k>b[1]-b[0]:b=(k,m)
        k=max(m,k+1)
    print('silence',round(t0+b[0]/SR,2),round(t0+b[1]/SR,2));assert b[1]-b[0]>.15*SR;return int(t0*SR)+sum(b)//2
def pitch(q):
    r=[]
    for i in range(0,len(q)-4096,2400):
        w=q[i:i+4096]
        if np.sqrt((w**2).mean())<900:continue
        w=w-w.mean();c=np.correlate(w,w,'full')[4095:];j=240+np.argmax(c[240:700])
        if c[j]>.5*c[0]:r.append(SR/j)
    return round(np.median(r))
z=x
for name,p0,p1 in(('voice_fix.mp3',(32.95,33.5),(35.8,36.6)),('voice_fix2.mp3',(28.0,28.7),(32.95,33.5))):   # the later line first, so earlier times stay true
    y=dec(name);a,b=quiet(*p0),quiet(*p1);old=x[a:b];v=np.where(env(y)>200)[0];y=y[max(0,v[0]-2400):v[-1]+4800]
    lo=lambda q:np.sqrt((q[env(q)>300]**2).mean());k=lo(old)/lo(y);y*=k;f=480;y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f)
    pad=np.zeros(int(.2*SR));z=np.r_[z[:a],pad,y,pad,z[b:]]
    print(name,'level x',round(k,2),'length old/new',round(len(old)/SR,2),round(len(y)/SR,2),'pitch old/new',pitch(old),pitch(y))
o=wave.open('voice_edit.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes(np.clip(z,-32767,32767).astype(np.int16).tobytes());o.close()
