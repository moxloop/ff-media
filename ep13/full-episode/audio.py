import numpy as np,json,subprocess,re
SR=48000;I=json.load(open('info.json'));N=int(I['DUR']*SR);W=json.load(open('cues_all.json'))
def load(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
v=np.zeros(N);lv=lambda x:np.sqrt((x[abs(x)>.01]**2).mean());SECS=[np.fromfile(f'n{n}.f32',np.float32).astype(float) for n in W['off']];REF=np.median([lv(x) for x in SECS])  # every section at the same voice level
for n,o in W['off'].items():
    x=np.fromfile(f'n{n}.f32',np.float32).astype(float);x*=REF/lv(x);i=int(o*SR);m=min(len(x),N-i);v[i:i+m]+=x[:m]
s=np.zeros(N);rng=np.random.default_rng(1);T=lambda d:np.arange(int(d*SR))/SR
def put(a,t,g):
    i=int(max(t,0)*SR);n=min(len(a),N-i)
    if n>0:s[i:i+n]+=a[:n]*g
def clink():
    t=T(.16);f=rng.uniform(2900,4300);return (np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.51*t)+.35*np.sin(2*np.pi*f*2.27*t))*np.exp(-t*rng.uniform(32,50))*np.minimum(1,t/.001)
def thud():
    t=T(.25);return np.sin(2*np.pi*(80*t-28*t*t*3))*np.exp(-t*20)+.25*np.convolve(rng.normal(size=len(t)),np.ones(24)/24,'same')*np.exp(-t*60)*3
def noise(d,k,e):
    t=T(d);x=rng.normal(size=len(t));x=x-np.convolve(x,np.ones(k)/k,'same');return x*np.sin(np.pi*np.minimum(1,t/d))**e
B={k:load(k+'.mp3') for k in('whoosh','pop','chime','sting')}
tk=load('ticks.mp3');i=int(np.argmax(abs(tk)>.3*abs(tk).max()));B['tick']=tk[max(0,i-60):i+2400]*np.linspace(1,0,min(2400+60,i+2400-max(0,i-60)))**2
for k in B:B[k]=B[k]/abs(B[k]).max()
for t,k,g in I['EV']:
    if k=='clink':put(clink(),t+rng.uniform(-.02,.02),.05*g)
    elif k=='thud':put(thud(),t,.34*g)
    elif k=='paper':put(noise(.16,14,1.5),t,.035*g)
    elif k=='marker':put(noise(.32,8,.7),t,.03*g)
    else:put(B[k],t,{'whoosh':.2,'pop':.2,'chime':.20,'sting':.5,'tick':.12}[k]*g)
m=load('music.mp3');X_=int(3*SR);L_=len(m)
if N>L_: # carry the same music on under the longer video with a 3 s crossfade
    f=np.sin(np.linspace(0,np.pi/2,X_));o=np.zeros(N+L_);p=0;o[:L_]=m
    while p+L_<N:
        p+=L_-X_;o[p:p+X_]*=f[::-1];y=m.copy();y[:X_]*=f;y=y[:len(o)-p];o[p:p+len(y)]+=y
    m=o
m=m[:N];m=m*np.minimum(1,np.arange(N)/SR/.3)*np.clip((N/SR-np.arange(N)/SR)/1.6,0,1)
c=np.cumsum(np.r_[0,v**2]);w=12000;env=np.sqrt(np.maximum(0,(c[np.minimum(N,np.arange(N)+w//2)]-c[np.maximum(0,np.arange(N)-w//2)])/w))
# three spoken ages QA found hard to catch: lift the voice 2 dB, drop the music and effects
W3=[next(q for i,q in enumerate(W[s]) if q[0].lower().startswith(w) and (i<1 or W[s][i-1][0].lower().rstrip('.,')==p)) for s,w,p in(('3','eighty','by'),('6','eighty','by'),('10','eighty-five','at'))]
lift=np.zeros(N)
for _,p0,p1 in W3:print('clearer:',_,p0);lift[int((p0-.35)*SR):int((p1+.15)*SR)]=1
lift=np.convolve(np.pad(lift,2400,'edge'),np.ones(4801)/4801,'valid');v=v*(1+.26*lift);s=s*(1-.7*lift);duck=1-.6*lift
sg=np.ones(N);a,b=[int(q*SR) for q in W['sting']];sg[a:b]=.4;sg=np.convolve(np.pad(sg,2400,'edge'),np.ones(4801)/4801,'valid')
s.astype(np.float32).tofile('sfx.f32');(v*1.55).astype(np.float32).tofile('vox.f32')
(v*1.55+s+m*.105/(1+env*9)*sg*duck).astype(np.float32).tofile('mix.f32')
