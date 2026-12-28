"""Word timings for the narration (voice.mp3 -> cues.js)."""
import json,wave,re,subprocess
from pocketsphinx import Decoder
T="""Three months without pay. In our example, fifty-four hundred pounds of bills. The savings cover one month. The other two go on a credit card. Thirty-six hundred pounds, borrowed. That gets across the gap. But now the card has to be paid back. Over a year, that's twelve payments of three hundred and thirty-eight pounds. Lay them end to end, and they run past what was borrowed. The extra piece is interest. Four hundred and fifty-six pounds. So filling two missing months costs about two and a quarter. The full episode shows what sets the size of an emergency fund."""
PRE=.35   # silence before the voice
subprocess.run(['ffmpeg','-v','error','-y','-i','voice.mp3','-ac','1','-ar','16000','v16.wav'],check=True)
wf=wave.open('v16.wav');pcm=wf.readframes(wf.getnframes())
w=T.split();toks=[];own=[]
for i,x in enumerate(w):
    for p in re.sub(r"[^a-z' -]","",x.lower()).split('-'):toks.append(p);own.append(i)
d=Decoder(samprate=16000,lm=None)
for q in set(toks):
    if d.lookup_word(q) is None:print('missing',q)
d.add_word('jobseeker\'s','JH AA B S IY K ER Z')if d.lookup_word("jobseeker's") is None else 0
d.set_align_text(' '.join(toks));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
seg=[(s.word,s.start_frame/100,s.end_frame/100+.01) for s in d.seg() if not s.word.startswith(('<','['))]
assert len(seg)==len(toks)
out=[]
for i,x in enumerate(w):
    ss=[seg[j] for j in range(len(toks)) if own[j]==i];out.append([x,round(ss[0][1]+PRE,2),round(ss[-1][2]+PRE,2)])
open('cues.js','w').write('const PRE=%s,W=%s;'%(PRE,json.dumps(out)))
print(' '.join(f'{a}@{b}' for a,b,c in out),out[-1][2],wf.getnframes()/16000)
