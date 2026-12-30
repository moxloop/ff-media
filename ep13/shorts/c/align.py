"""Word timings for the narration (voice.flac -> cues.js)."""
import json,wave,re,subprocess
from pocketsphinx import Decoder
T="""In this example, a pension of fifteen thousand pounds a year at sixty-five has to become twenty-one thousand, seven hundred and twenty-four pounds by eighty. Just to buy the same things. Here's why. Say this machine sells one year of living. At sixty-five, it takes fifteen coins, a thousand pounds each. Now prices rise, by two and a half per cent a year. Each rise lands on top of the last. By eighty, fifteen coins aren't enough. The same box needs nearly seven more. So the income goes up, but the life it pays for doesn't. It has to grow, just to stand still. The full episode shows how long a pension pot can keep that up."""
PRE=.35   # silence before the voice
subprocess.run(['ffmpeg','-v','error','-y','-i','voice.flac','-ac','1','-ar','16000','v16.wav'],check=True)
wf=wave.open('v16.wav');pcm=wf.readframes(wf.getnframes())
w=T.split();toks=[];own=[]
for i,x in enumerate(w):
    for p in re.sub(r"[^a-z' -]","",x.lower()).split('-'):toks.append(p);own.append(i)
d=Decoder(samprate=16000,lm=None)
for q in set(toks):
    if d.lookup_word(q) is None:print('missing',q)
d.set_align_text(' '.join(toks));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
seg=[(s.word,s.start_frame/100,s.end_frame/100+.01) for s in d.seg() if not s.word.startswith(('<','['))]
assert len(seg)==len(toks)
out=[]
for i,x in enumerate(w):
    ss=[seg[j] for j in range(len(toks)) if own[j]==i];out.append([x,round(ss[0][1]+PRE,2),round(ss[-1][2]+PRE,2)])
open('cues.js','w').write('const PRE=%s,W=%s;'%(PRE,json.dumps(out)))
print(' '.join(f'{a}@{b}' for a,b,c in out),out[-1][2],wf.getnframes()/16000)
