"""QA round 1: the whole sentence "But now the shopping costs two hundred and sixty." is replaced, pause to pause, by voice_fix.mp3 (same voice, now ends "pounds"). -> voice_edit.wav"""
import subprocess,wave,numpy as np
SR=48000
def dec(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True,check=True).stdout,np.int16).astype(float)
x,y=dec('voice_raw.mp3'),dec('voice_fix.mp3')
env=lambda z:np.sqrt(np.convolve(z**2,np.ones(960)/960,'same'))
def quiet(t0,t1):                                      # middle of the longest silence between two times
    e=env(x)[int(t0*SR):int(t1*SR)]<130;b=(0,0);k=0
    while k<len(e):
        m=k
        while m<len(e) and e[m]:m+=1
        if m-k>b[1]-b[0]:b=(k,m)
        k=max(m,k+1)
    print('silence',round(t0+b[0]/SR,2),round(t0+b[1]/SR,2));assert b[1]-b[0]>.15*SR;return int(t0*SR)+sum(b)//2
a,b=quiet(29.7,30.5),quiet(32.6,33.4);old=x[a:b];v=np.where(env(y)>200)[0];y=y[max(0,v[0]-2400):v[-1]+4800]
lo=lambda z:np.sqrt((z[env(z)>300]**2).mean());k=lo(old)/lo(y);y*=k;f=480;y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f)
pad=np.zeros(int(.2*SR));z=np.r_[x[:a],pad,y,pad,x[b:]]
o=wave.open('voice_edit.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes(np.clip(z,-32767,32767).astype(np.int16).tobytes());o.close()
def pitch(q):
    r=[]
    for i in range(0,len(q)-4096,2400):
        w=q[i:i+4096]
        if np.sqrt((w**2).mean())<900:continue
        w=w-w.mean();c=np.correlate(w,w,'full')[4095:];j=240+np.argmax(c[240:700])
        if c[j]>.5*c[0]:r.append(SR/j)
    return round(np.median(r))
print('level x',round(k,2),'length old/new',round(len(old)/SR,2),round(len(y)/SR,2),'pitch old/new/before',pitch(old),pitch(y),pitch(x[a-3*SR:a]))
