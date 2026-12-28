"""Word timings for the narration (voice.mp3 -> cues.js)."""
import json,wave,re,subprocess
from pocketsphinx import Decoder
T="""This gap is one month of bills. In our example, eighteen hundred pounds. When a job ends, New Style Jobseeker's Allowance can help. At twenty-five or over, for those who qualify, it's about four hundred and fourteen pounds a month. That reaches less than a quarter of the way. One thousand, three hundred and eighty-six pounds is missing. That missing piece is the job of an emergency fund. One month without pay, one piece. Three months, three pieces. Four thousand, one hundred and fifty-eight pounds. So the size of the fund is the missing piece, times the months without pay. The full episode shows how long that can be."""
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
