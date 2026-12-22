import json,wave,re,subprocess
from pocketsphinx import Decoder
# Sections 6-10 only. Sections 1-5 (the approved opening) keep their timings, read from cues_opening.js.
SEC={
6:"Next comes free money. And this job doesn't have to wait its turn. In many workplaces, when you pay into a pension, the employer pays in too. Sometimes pound for pound, up to a limit. So picture one hundred pounds going into this jar. The same day, a second tap opens, and the employer's hundred goes in on top. Now put another hundred in the average savings account, and wait for it to do the same. One year. Two. Five. Ten. It takes twenty-six. The match did it by payday. Keep going for a year, and twelve hundred pounds paid in becomes twenty-four hundred, before any growth. There's a catch. It's usually locked away until later life, which is why the small bucket still matters. And not every job comes with a match this good.",
7:"Then, the big tank. The small bucket was for one bad day. This is for a bad few months. Say the job goes, and the pay stops. The rent doesn't. Nor does the food, the power, or the bus fare. In our example, that's fifteen hundred pounds, every month. The small bucket covers one month, and then it's empty. A common guide is three to six. So let's open the tank, and count. One month. Two. Three. Four. Five. Six. Nine thousand pounds, and half a year to find the next job, without borrowing a penny. It is slow to fill. The bucket already holds month one. At two hundred pounds a month, reaching three takes another fifteen months. And it won't grow much in cash. That's fine. It's there so a bad month doesn't turn into a bad year.",
8:"Only now does the tap reach the question most people start with. Where should money go for the long term? One way is to overpay a mortgage. At five per cent, every thousand pounds saves about fifty pounds a year in interest. Steady, and known in advance. The other way is to invest. Over many years, that could grow by more. It could also fall, and nobody can promise which. One is steady. One is a maybe. An earlier episode compares them. The point here is where they sit. This is the last job, not the first.",
9:"So turn the tap back to the start, and run the whole thing. Months one to eight, the buffer. Nine to twenty-three, the leak. By month thirty-eight, three months of essentials are in the tank. From there, it can keep filling towards six, or start to grow. If there's a match, that second tap can run alongside. Now, the honest limits. This order assumes the debt is expensive. At twenty-five per cent, the hole is bigger than an average savings account can ever keep up with. A cheap, fixed debt barely drips, and the order can change. It also assumes the tap runs every month. Where income comes and goes, a bigger bucket may make sense first. And if repayments are already hard to meet, free, independent debt advice will help more than any video.",
10:"Here's one for the comments. Which of these jobs do you think most people skip, and why? So, in short. First, the small bucket. Second, the leak, and any free money. Third, the big tank. Then, growth. And remember the jar under the floor? With the leak closed, nothing falls into it. Same two hundred pounds. Same places. Better order. Next time: the minimum payment. The same three thousand pound card, paid back at the minimum, and why that can take decades. Subscribe, and you'll see that one drawn out too. Thanks for watching Figures Forward, and happy new year."}
PRE={6:.7,7:.6,8:.6,9:.6,10:.6};TAIL=.35
out=json.loads(open('cues_opening.js').read()[8:-1]);off=out['off'];t0=out['s5'][1]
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
out['off']=off;open('cues.js','w').write('const W='+json.dumps(out)+';')
for n in SEC:print(n,' '.join(f"{a}@{b}" for a,b,c in out[n]))
