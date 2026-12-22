import json,wave,re
from pocketsphinx import Decoder
T="""Nobody touches this twenty-pound note for ten years. It still loses nearly six pounds. Here's how. Today, twenty pounds buys all of this. Now let prices rise three and a half per cent a year. The note stays the same height. The shopping doesn't. Year one, there goes the chocolate. Year three, the tea. Year six, the butter. Ten years on, that same note buys what fourteen pounds eighteen buys today. That's inflation. The number on the note never changes. What it buys does. And savings that grow slower than prices? They shrink the same way. The full episode shows what that does to a savings pot."""
w=T.split(); toks=[];own=[]
for i,x in enumerate(w):
    for p in re.sub(r"[^a-z' -]","",x.lower()).split('-'): toks.append(p);own.append(i)
wf=wave.open('v16.wav');pcm=wf.readframes(wf.getnframes())
d=Decoder(samprate=16000,lm=None)
for t in set(toks):
    if d.lookup_word(t) is None: print('missing',t)
d.set_align_text(' '.join(toks));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
seg=[(s.word,s.start_frame/100,s.end_frame/100+.01) for s in d.seg() if not s.word.startswith(('<','['))]
assert len(seg)==len(toks),(len(seg),len(toks))
out=[]
for i,x in enumerate(w):
    ss=[seg[j] for j in range(len(toks)) if own[j]==i]
    out.append(dict(w=x,s=round(ss[0][1],3),e=round(ss[-1][2],3)))
open('cues.js','w').write('const WORDS='+json.dumps(out)+';')
print(' '.join(f"{o['w']}@{o['s']}" for o in out),out[-1]['e'])
