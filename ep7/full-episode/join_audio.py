# Approved sound up to 2:36.7 as it is, then a 0.6 s crossfade (after the last word) into the new mix at one fixed gain.
import numpy as np,subprocess,sys
SR=48000;a=np.fromfile('appr.f32',np.float32).astype(float);m=np.fromfile('mix.f32',np.float32).astype(float);g=float(sys.argv[1])
def lufs(x):
    p=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar','48000','-ac','1','-i','-','-af','pan=stereo|c0=c0|c1=c0,ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode().split('Summary')[1];import re
    return re.search(r'I:\s+(\S+)',p)[1],re.search(r'Peak:\s+(\S+)',p)[1]
from scipy.ndimage import minimum_filter1d,uniform_filter1d
# same kind of peak limit as the approved part (its peaks stop at 0.79 on this scale); 5 ms look-ahead, smooth recovery
CE=.785;y=m*g;need=np.minimum(1,CE/np.maximum(abs(y),1e-9));gr=uniform_filter1d(minimum_filter1d(need,int(.03*SR)),int(.012*SR));y=y*np.minimum(gr,1);i,j=int(156.7*SR),int(157.3*SR);k=np.linspace(0,1,j-i);y[:i]=a[:i];y[i:j]=a[i:j]*np.cos(k*np.pi/2)**2+y[i:j]*np.sin(k*np.pi/2)**2
print('approved part',lufs(y[:i]),'last 25 s of it',lufs(y[i-25*SR:i]),'first 25 s after',lufs(y[int(159.4*SR):int(184.4*SR)]),'new part',lufs(y[int(159*SR):int(353*SR)]),'all',lufs(y))
y=(y/np.sqrt(2)).astype(np.float32);print('final file scale: peak',abs(y).max());np.repeat(y,2).tofile('final.f32')
