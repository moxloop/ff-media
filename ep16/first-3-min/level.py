# mix.f32 -> final.f32 (stereo) at about -16 LUFS, peaks held under -1.5 dBTP
import numpy as np,subprocess,re
from scipy.ndimage import minimum_filter1d,uniform_filter1d
SR=48000;m=np.fromfile('mix.f32',np.float32).astype(float)
def lufs(x):
    p=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar','48000','-ac','2','-i','-','-af','ebur128=peak=true','-f','null','-'],input=np.repeat(x.astype(np.float32),2).tobytes(),capture_output=True).stderr.decode().split('Summary')[1];return float(re.search(r'I:\s+(\S+)',p)[1]),float(re.search(r'Peak:\s+(\S+)',p)[1])
g=1.;CE=.80
for _ in range(4):
    y=m*g;need=np.minimum(1,CE/np.maximum(abs(y),1e-9));gr=uniform_filter1d(minimum_filter1d(need,int(.03*SR)),int(.012*SR));y=y*np.minimum(gr,1);a=lufs(y);print(round(g,3),a);g*=10**((-16-a[0])/20)
np.repeat(y.astype(np.float32),2).tofile('final.f32')
