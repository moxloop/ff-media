import json,wave,re,subprocess,sys
from pocketsphinx import Decoder
SEC={
1:"This bucket is somebody's savings. Two hundred pounds goes in, every month. After a year, it has earned thirty pounds in interest. But look underneath. The same person owes three thousand pounds on a credit card. And over that same year, the card has taken six hundred and seventy-eight. Thirty pounds in. Six hundred and seventy-eight out. Nobody did anything reckless. The money just went to the right places, in the wrong order.",
2:"It's the last day of the year, and a lot of people are about to promise to sort their money out. The hard part is knowing where to start. So here's one tap, running at two hundred pounds a month. And here's everything that money could do. A small bucket. A leak to fix. Free money, if there's any on offer. A big tank. And something that grows. We'll take them in a widely used order. It isn't personal advice, and some won't apply to everyone.",
3:"First, why does the order matter at all? Take one thousand pounds, and count what it adds in a year, in pound coins. In an average savings account: twenty-seven pounds. That's a stack shorter than a mug. Use it to overpay a five per cent mortgage, and it saves fifty. Clear a credit card at about twenty-five per cent, and it saves two hundred and fifty-one. Nearly as tall as a kitchen table. And if an employer matches pension payments, pound for pound? One thousand. That stack is taller than the door. Same money. Same year. Four very different jobs.",
4:"So the tallest stack goes first? Not quite. The first job is the smallest bucket. It's a buffer: about one month of essentials, in cash, where it's easy to reach. In our example, fifteen hundred pounds. It earns almost nothing. That's fine. This is what it's for. One cold Tuesday, the boiler breaks. The repair is fifteen hundred pounds. With the buffer, the bucket empties, the bill is paid, and the heating comes back on. Without it, the bill goes on a card. That's twelve payments, of a hundred and forty pounds eighty-two. Stack them up, and the same boiler costs sixteen hundred and ninety. A hundred and ninety pounds extra, for not having a bucket.",
5:"At two hundred pounds a month, that bucket is full in eight months. So the tap moves along, to the one with the hole. This time, the money doesn't pour over the top of the leak. It closes it. The card's interest still gets paid. But every month, another two hundred pounds comes off the debt, and the hole gets smaller. Fifty-six pounds leaks out in the first month. By month twelve, it's fifteen. And in month fifteen, it stops. Left alone, the card took six hundred and seventy-eight pounds in a year. This way, it's four hundred and twenty-nine. And from here on, the whole two hundred pounds a month is free for the next job."}
PRE={1:.25,2:.35,3:.55,4:.6,5:.6};STING=2.6;TAIL=.35
t0=0;out={};off={}
for n,T in SEC.items():
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'v{n}.mp3','-ac','1','-ar','16000',f'v{n}.wav'],check=True)
    wf=wave.open(f'v{n}.wav');N=wf.getnframes();pcm=wf.readframes(N);dur=N/16000
    w=T.split();toks=[];own=[]
    for i,x in enumerate(w):
        for p in re.sub(r"[^a-z' -]","",x.lower()).split('-'):toks.append(p);own.append(i)
    d=Decoder(samprate=16000,lm=None)
    for q in sorted(set(toks)):
        if d.lookup_word(q) is None:print('missing',q)
    d.set_align_text(' '.join(toks));d.start_utt();d.process_raw(pcm,full_utt=True);d.end_utt()
    seg=[(s.word,s.start_frame/100,s.end_frame/100+.01) for s in d.seg() if not s.word.startswith(('<','['))]
    assert len(seg)==len(toks)
    off[n]=round(t0+PRE[n],3);L=[]
    for i,x in enumerate(w):
        ss=[seg[j] for j in range(len(toks)) if own[j]==i];L.append([x,round(ss[0][1]+off[n],2),round(ss[-1][2]+off[n],2)])
    out[n]=L;end=max(L[-1][2],off[n]+dur-.35)+TAIL;print(n,'starts',round(t0,2),'voice',off[n],'ends',round(end,2),dur)
    out[f's{n}']=[round(t0,3),round(end,3)];t0=end
    if n==1:out['sting']=[round(t0,3),round(t0+STING,3)];t0+=STING
out['off']=off;open('cues.js','w').write('const W='+json.dumps(out)+';')
for n in SEC:print(n,' '.join(f"{a}@{b}" for a,b,c in out[n]))
