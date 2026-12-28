# word timings: python align1.py file.mp3 text.txt -> file.json
import sys,re,json,wave,subprocess
from pocketsphinx import Decoder
f,t=sys.argv[1:3];T=open(t).read();w=T.split();subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ac','1','-ar','16000','t.wav'],check=True)
pcm=wave.open('t.wav');pcm=pcm.readframes(pcm.getnframes());toks=[];own=[]
for i,x in enumerate(w):
    for p in re.sub(r"[^a-z' -]","",x.lower()).split('-'):toks.append(p);own.append(i)
d=Decoder(samprate=16000,lm=None)
for q in set(toks):
    if d.lookup_word(q) is None:print('missing',q)
d.set_align_text(' '.join(toks));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
s=[(a.start_frame/100,a.end_frame/100+.01) for a in d.seg() if not a.word.startswith(('<','['))];assert len(s)==len(toks)
L=[[x,min(s[j][0] for j in range(len(toks)) if own[j]==i),max(s[j][1] for j in range(len(toks)) if own[j]==i)] for i,x in enumerate(w)]
json.dump(L,open(f[:-4]+'.json','w'));
print(f,'gaps after sentences:',[(L[i][0],round(L[i+1][1]-L[i][2],2)) for i in range(len(L)-1) if re.search(r'[.?:!]$',L[i][0])])
