# compare takes with take B. Pitch by Praat (75-300 Hz); lively = share of voiced time 4+ semitones above the median
import sys,numpy as np,parselmouth;sys.path.insert(0,'/home/claude');from pros import load
def info(f,words,a=0,b=None):
    x=load(f);x=x[int(a*16000):int(b*16000) if b else None];s=parselmouth.Sound(x,16000);p=s.to_pitch_ac(time_step=.01,pitch_floor=65,pitch_ceiling=350,very_accurate=True,octave_cost=.02,octave_jump_cost=.6).selected_array['frequency'];p=p[p>0]
    m=np.median(p);st=12*np.log2(p/m);R=np.array([np.sqrt((x[i:i+320]**2).mean()) for i in range(0,len(x)-320,160)]);on=R>np.percentile(R,95)*.06;run=np.convolve(on,np.ones(15),'same')>0
    P=abs(np.fft.rfft(x*np.repeat(np.r_[on,on[-1:],on[-1:],on[-1:]],160)[:len(x)] if 0 else x))**2;f=np.fft.rfftfreq(len(x),1/16000);br=10*np.log10(P[(f>1500)&(f<6000)].sum()/P[(f>100)&(f<1000)].sum())
    d=len(x)/16000;return dict(dur=round(d,1),pitch=round(float(m)),sd=round(float(st.std()),2),range=round(float(np.percentile(st,95)-np.percentile(st,5)),1),lively=round(float((st>4).mean()),2),wpm=round(words/d*60),art=round(words/(run.sum()/100)*60),bright=round(float(br),1),dyn=round(float((20*np.log10(R[on])).std()),1))
