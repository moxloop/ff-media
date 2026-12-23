"""Voice, music and effects -> mix.f32 (48 kHz mono). Events come from info.json, written by shot.py."""
import numpy as np,json,subprocess
SR=48000;I=json.load(open('info.json'));N=int(I['DUR']*SR);PRE=.35
def load(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
v=np.zeros(N);x=load('voice.mp3');i=int(PRE*SR);n=min(len(x),N-i);v[i:i+n]=x[:n]
s=np.zeros(N);rng=np.random.default_rng(1);T=lambda d:np.arange(int(d*SR))/SR
def put(a,t,g):
    i=int(max(t,0)*SR);n=min(len(a),N-i)
    if n>0:s[i:i+n]+=a[:n]*g
def thud():
    t=T(.25);return np.sin(2*np.pi*(80*t-28*t*t*3))*np.exp(-t*20)+.25*np.convolve(rng.normal(size=len(t)),np.ones(24)/24,'same')*np.exp(-t*60)*3
def hiss():   # steam from the broken boiler, fading out before the repair is paid
    t=T(4.1);x=rng.normal(size=len(t));x=x-np.convolve(x,np.ones(12)/12,'same');return x*np.minimum(1,t/.15)*np.clip((4.1-t)/.9,0,1)*(.7+.3*np.sin(2*np.pi*1.7*t))
B={k:load(k+'.mp3') for k in('whoosh','pop','chime','sting','ticks')}
for k in B:B[k]/=abs(B[k]).max()
a=int(np.argmax(abs(B['ticks'])>.3));a=max(0,a-int(.004*SR));t=T(.09);B['tick']=B['ticks'][a:a+len(t)]*np.minimum(1,(.09-t)/.03)   # one tick from the set
for k,t,g in I['EV']:
    if k=='hiss':put(hiss(),t,.012*g)
    elif k=='thud':put(thud(),t,.34*g)
    else:put(B[k],t,{'whoosh':.2,'pop':.2,'chime':.2,'sting':.32,'tick':.13}[k]*g)
m=load('music.mp3')[:N];m=m*np.minimum(1,np.arange(N)/SR/.3)*np.clip((N/SR-np.arange(N)/SR)/1.6,0,1)
c=np.cumsum(np.r_[0,v**2]);w=12000;env=np.sqrt(np.maximum(0,(c[np.minimum(N,np.arange(N)+w//2)]-c[np.maximum(0,np.arange(N)-w//2)])/w))
(v*1.55+s+m*.105/(1+env*9)).astype(np.float32).tofile('mix.f32')
for lab,q in(('voice',v*1.55),('effects',s),('music',m*.105/(1+env*9))):print(lab,'rms dB',round(20*np.log10(np.sqrt((q**2).mean())+1e-9),1))
