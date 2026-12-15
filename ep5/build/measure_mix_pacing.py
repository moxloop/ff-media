import os,sys,json,subprocess,re,wave; os.environ['PYTHONHASHSEED']='0'; os.environ['FF_ORIENT']='v'; sys.argv=['x','C']; sys.path.insert(0,'.')
import shorts_build as SB, numpy as np
W_=SB.WORK; hs=os.path.join(SB.KIT_DIR,'sfx'); T=SB.TOTAL
lev=[SB.seg_loudness(s["file"],s["a"],s["b"]) for s in SB.SEGS]; ins,filt,lab=[],[],[]
for i,s in enumerate(SB.SEGS):
    ins+=["-ss",f"{s['a']:.3f}","-to",f"{s['b']:.3f}","-i",s["file"]]; ms=int(round(SB.OFF[i]*1000)); L=s["b"]-s["a"]
    filt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={-20.0-lev[i]:.2f}dB,afade=t=in:d=0.03,afade=t=out:st={L-.05:.3f}:d=0.05,adelay={ms}|{ms}[c{i}]"); lab.append(f"[c{i}]")
n=len(SB.SEGS); ins+=["-stream_loop","-1","-i",f"{hs}/music.mp3","-i",f"{W_}/sfx.wav"]
filt.append("".join(lab)+f"amix=inputs={n}:normalize=0,apad=whole_dur={T:.2f},anull[v2]")
filt.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{T:.2f},asetpts=PTS-STARTPTS,volume=0.12,afade=t=in:d=1,afade=t=out:st={T-1.2:.2f}:d=1.2[m]")
filt.append("[m][v2]sidechaincompress=threshold=0.02:ratio=10:attack=30:release=600[duck]")
filt.append(f"[duck][{n+1}:a]amix=inputs=2:normalize=0,atrim=0:{T:.2f}[o]")
subprocess.check_call(["ffmpeg","-y","-loglevel","error"]+ins+["-filter_complex",";".join(filt),"-map","[o]","-ar","48000",f"{W_}/nonvoice_premix.wav"])
def rd(p): w=wave.open(p); a=np.frombuffer(w.readframes(w.getnframes()),np.int16 if w.getsampwidth()==2 else np.int32).astype(np.float64); a/= (32768 if w.getsampwidth()==2 else 2**31); return a.reshape(-1,w.getnchannels()).mean(axis=1)
# final mix from the mp4 itself
mix=rd(f"{W_}/final.wav")                                # the mastered mix that is muxed into the mp4
raw=subprocess.run(["ffmpeg","-v","error","-i",SB.OUTV,"-ac","1","-ar","48000","-f","s16le","-"],capture_output=True).stdout
enc=np.frombuffer(raw,np.int16).astype(np.float64)/32768; L_=min(len(enc),len(mix))
seg_=slice(48000*5,48000*7); cc=[np.dot(enc[seg_.start+o:seg_.stop+o],mix[seg_]) for o in range(-2000,2001)]; ENC_OFF=int(np.argmax(cc))-2000
pre=rd(f"{W_}/premix.wav"); nv=rd(f"{W_}/nonvoice_premix.wav")
def lag(a,b):
    N=2**22; c=np.fft.irfft(np.fft.rfft(a,N)*np.conj(np.fft.rfft(b,N))); i=int(np.argmax(np.abs(c))); return i if i<N//2 else i-N
LAG=lag(mix,pre); mix=mix[LAG:] if LAG>0 else mix                 # the limiter's resampling delays the master by LAG samples
m=min(len(mix),len(pre),len(nv)); mix,pre,nv=mix[:m],pre[:m],nv[:m]
g=np.dot(mix,pre)/np.dot(pre,pre); res=mix-g*nv          # voice as it sits in the final mix (music + effects removed)
hop=480; k=m//hop; env=20*np.log10(np.sqrt((res[:k*hop].reshape(k,hop)**2).mean(axis=1))+1e-12); tt=np.arange(k)*hop/48000
rows=[]
for p in SB.pacing_table():
    ss=p['slide_start']; v=np.where((tt<ss)&(env>-50))[0]; last=float(tt[v[-1]]+hop/48000)
    rows.append(dict(transition=p['transition'],last_voice_in_mix=round(last,3),slide_start=ss,dwell_s=round(ss-last,3),next_first_word=p['next_first_word']))
fit=float(np.sqrt(((mix-g*pre)**2).mean())/np.sqrt((mix**2).mean()))
print(json.dumps(dict(master_lag_samples=LAG, mp4_vs_mix_offset_samples=ENC_OFF, gain=round(g,3),premix_fit_residual=round(fit,4),pacing_on_final_mix=rows)))
