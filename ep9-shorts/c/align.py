"""Word timings for the narration (voice.flac -> cues.js)."""
import json,wave,re,subprocess
from pocketsphinx import Decoder
T="""Start saving one year later, and in this example, there's seventeen thousand, one hundred and ninety-one pounds less at sixty-five. Here's why. Two hundred pounds a month goes in from twenty-five. Each stack is what one year adds. They get bigger as growth earns growth. Now start at twenty-six. Every stack moves along one year, but sixty-five stays put. The stack that falls off isn't the small one at the start. It's the biggest one, at the end. So a late start doesn't lose the first year. It loses the last. The full episode shows what ten years can do."""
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
