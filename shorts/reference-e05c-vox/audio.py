import numpy as np,json,subprocess
SR=48000;I=json.load(open('info.json'));E=I['EV'];C=I['C'];N=int(I['DUR']*SR)
def load(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
v=np.zeros(N);x=load('voice.mp3');v[:len(x)]=x[:N]
s=np.zeros(N);rng=np.random.default_rng(1)
def put(a,t,g=1):
    i=int(max(t,0)*SR);n=min(len(a),N-i)
    if n>0:s[i:i+n]+=a[:n]*g
T=lambda d:np.arange(int(d*SR))/SR
def tone(f,d,dec,h=.25):
    t=T(d);return (np.sin(2*np.pi*f*t)+h*np.sin(4*np.pi*f*t))*np.exp(-t*dec)*np.minimum(1,t/.003)
def thud(f=95):
    t=T(.25);return np.sin(2*np.pi*(f*t-f*.35*t*t*3))*np.exp(-t*20)+.25*np.convolve(rng.normal(size=len(t)),np.ones(24)/24,'same')*np.exp(-t*60)*3
def beep(f):
    t=T(.09);return np.sin(2*np.pi*f*t)*np.minimum(1,np.minimum(t/.004,(.09-t)/.01))
who=load('whoosh.mp3');who/=abs(who).max();pop=load('pop.mp3');pop/=abs(pop).max()
sc=[0,2,4,5,7,9,11,12]
for k,t in enumerate(E['land']): put(thud(85+5*k),t,.33);put(beep(880*2**(sc[k]/12)),t+.03,.085)
for t in E['year']: put(tone(2100,.05,90),t,.10)
for t in E['fall']:
    q=T(.75);f=950*np.exp(-q*1.7);put(who,t-.05,.22);put(np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,q/.02)*np.exp(-q*3),t+.05,.075);put(thud(65),t+.85,.3)
put(who,E['slam']-.15,.2);put(thud(60),E['slam']+.15,.6)
for t in(E['rew1'],E['rew2'],E['sav'],E['end']):put(who,t,.22)
put(pop,E['rise'],.25);put(pop,E['infl'],.25)
for d,f in((0,1047),(.11,1319),(.22,1568)):put(tone(f,1.1,4),E['rev']+.02+d,.09)
for d,f in((0,784),(.12,1047)):put(tone(f,1.2,3.5),E['end']+1.05+d,.07)
m=load('music.mp3')[:N];m=m*np.minimum(1,np.arange(N)/SR/.3)*np.clip((N/SR-np.arange(N)/SR)/1.6,0,1)
env=np.sqrt(np.convolve(v**2,np.ones(12000)/12000,'same'));g=.105/(1+env*9)
mix=v*1.55+s+m*g
mix.astype(np.float32).tofile('mix.f32')
