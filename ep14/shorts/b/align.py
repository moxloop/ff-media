"""Word timings for the narration (voice.mp3 -> cues.js)."""
import json,wave,re,subprocess
from pocketsphinx import Decoder
T="""Buying this home can beat renting it in year three, or not until year ten. Here's the same home twice. On each scale, what the buyer would walk away with, against what the renter would have saved. The renter starts ahead. Now, one change. On top, house prices rise two per cent a year. Below, they stand still. Year one. Year two. Year three, and the top scale tips. The buyer is ahead. With flat prices, the renter stays ahead, year after year, until year ten. Same home. Same mortgage. Same rent. Only house prices changed. So a break-even year is only as good as the price guess behind it. The full episode shows the sums."""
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
