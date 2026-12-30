"""Word timings for the narration (voice.mp3 -> cues.js)."""
import json,wave,re,subprocess
from pocketsphinx import Decoder
T="""The same two bad years can end this pension pot at seventy-eight, or at eighty-four. Here are two pots, each a quarter of a million pounds at sixty-five, paying out fifteen thousand pounds a year, rising with prices. The first gets its bad years straight away. Down twenty per cent, then down ten. The falls take sixty-four thousand pounds, and it runs out at seventy-eight. The second gets the same falls at eighty. It's a smaller pot by then, so they take twenty-six thousand. It runs out at eighty-four. With no bad years, it's eighty-five. So that's seven years lost, or one. Same falls, different timing. The full episode shows why."""
PRE=.35   # silence before the voice
subprocess.run(['ffmpeg','-v','error','-y','-i','voice.mp3','-ac','1','-ar','16000','v16.wav'],check=True)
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
