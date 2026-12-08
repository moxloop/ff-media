"""E10 Shorts A, B and C: audio cut points, caption cues and word marks -> cuts.json.
Narration = the long video's own final voice clips (../audio/sNN.mp3, scene 4 re-voiced 7 Dec; not used here) cut at pauses,
plus nine new clips (8 Dec: shA_cushion, shB_pay, shC_trade are the new endings) voiced from the script's section 5 Shorts table (hook line and ending, Alistair l30f87tf05uxyknGdDw6, Eleven v4
defaults). Word times: build.py's alignment (same method as the long video). Captions for reused audio are the long video's own
caption cues (pack/e10.srt), split to one line; captions for new clips follow the voiced line word for word.
Run: FF_KIT=<house-style kit> python3 short_cuts.py
"""
import os, sys, json, re, subprocess
SHD = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(SHD); BD = os.path.join(EP, "build")
sys.path.insert(0, BD); sys.dont_write_bytecode = True
import build as B

# ---- the six new clips (voiced text = Runway prompt, word for word; numbers spelled as the long narration spells them) ----
NEW = {
    "shA_hook": ("bdbcc459-1099-4bd4-8cbc-6ba4ecd27009", "One point seven three points. That's how far rates must rise before a fix beats a tracker."),
    "shA_close": ("5c9eee6c-ced1-4865-b57b-c9db704937ad", "On example deals at early-November averages, one move six months in. A stress case, not a forecast."),
    "shA_cushion": ("2d0cb0c5-9f9d-4480-a6d0-b4752829775b", "That head start is a cushion. Wiping it out takes nearly seven quarter-point rises in half a year. So the fix only pays off after a big, fast jump."),
    "shB_hook": ("457bf3d8-48ae-428a-893b-d3d58f641abe", "Same mortgage, five futures. The tracker ends five thousand, six hundred and forty-three pounds ahead, or six hundred pounds behind."),
    "shB_close": ("2d0d54b5-6af8-497b-a185-9386255e5992", "Over two years on a two hundred thousand pound example. Nobody knows which future arrives."),
    "shB_pay": ("a45d103f-8658-4a9d-b539-43ec7138b948", "So the fix's extra cost buys one thing: a payment that can't jump. Nobody knows which future arrives."),
    "shC_trade": ("e32d97e4-9b3d-469f-b995-daf0d15214aa", "That's the trade: a fix buys a steady rate, and leaving early is part of the price. The real charge is in each mortgage offer."),
    "shC_hook": ("704f41f7-a601-4127-b98d-e9e479d83128", "Three thousand, nine hundred and twenty-eight pounds to leave a fixed mortgage after one year."),
    "shC_close": ("fd1de44e-e3e3-4478-a721-a490bf4238dc", "With an example two per cent charge on a two hundred thousand pound loan. The real charge is in the mortgage offer."),
}
# script section 5 wording of each new line (what the captions show); asserted to be the same words as the voiced text
SCRIPT_LINE = {
    "shA_hook": "1.73 points. That's how far rates must rise before a fix beats a tracker.",
    "shA_close": "On example deals at early-November averages, one move six months in. A stress case, not a forecast.",
    "shA_cushion": "That head start is a cushion. Wiping it out takes nearly seven quarter-point rises in half a year. So the fix only pays off after a big, fast jump.",   # Darran 8 Dec 16:37
    "shB_hook": "Same mortgage, five futures. The tracker ends £5,643 ahead, or £600 behind.",
    "shB_close": "Over two years on a £200,000 example. Nobody knows which future arrives.",
    "shB_pay": "So the fix's extra cost buys one thing: a payment that can't jump. Nobody knows which future arrives.",   # Darran 8 Dec 20:17
    "shC_trade": "That's the trade: a fix buys a steady rate, and leaving early is part of the price. The real charge is in each mortgage offer.",   # Darran 8 Dec 20:17
    "shC_hook": "£3,928 to leave a fixed mortgage after one year.",
    "shC_close": "With an example 2% charge on a £200,000 loan. The real charge is in the mortgage offer.",
}
for k, (_, txt) in NEW.items():
    f = os.path.join(SHD, "audio", k + ".mp3"); d = float(B._run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).stdout)
    e = B._run(["ffmpeg", "-hide_banner", "-i", f, "-af", "silencedetect=noise=-38dB:d=0.18", "-f", "null", "-"]).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", e)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", e)]
    B.PROBE[k] = dict(dur=d, sil=list(zip(st, en + [d] * (len(st) - len(en))))); B.AUD[k] = d; B.TEXT[k] = txt; B.ALIGN[k] = B._align(k)

def sil_after(k, t):
    """Cut point in the pause that ends a phrase (t = start of the next word or the clip end): 0.12 s into the pause."""
    if t >= B.AUD[k] - .05: return B.AUD[k]
    c = [(abs(b - t), a, b) for a, b in B.PROBE[k]["sil"] if a < t + .1 and b > t - .4]
    if not c: return t - .05
    _, a, b = min(c); return min(b - .02, a + .12)
def sil_before(k, t):
    """Cut point in the pause before the word starting at t: 0.1 s before the word (never before the pause start)."""
    c = [(abs(b - t), a, b) for a, b in B.PROBE[k]["sil"] if b < t + .3 and b > t - .4]
    if not c: return max(0.0, t - .08)
    _, a, b = min(c); return max(a, b - .1)
L = B.LEAD
w = lambda k, ph, n=1: B.Wt(k, ph, n) - L
e = lambda k, ph, n=1: B.We(k, ph, n) - L
def seg(k, first=None, last=None):
    a = 0.0 if first is None else sil_before(k, w(k, first)); b = None if last is None else sil_after(k, e(k, last)); return [k, round(a, 3), None if b is None else round(b, 3)]

# ---- long-video caption cues, mapped to clip-local times ----
TL = json.load(open(os.path.join(BD, "timeline.json")))["scenes"]
def _ts(s): h, m, r = s.split(":"); sec, ms = r.split(","); return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000
CUES = []
for blk in open(os.path.join(EP, "pack", "e10.srt")).read().strip().split("\n\n"):
    ln = blk.split("\n"); a, b = ln[1].split(" --> "); a, b = _ts(a), _ts(b)
    for k, (s0, dur) in TL.items():
        if k.startswith("s") and k[1:].isdigit() and s0 <= a < s0 + dur: CUES.append((k, a - s0 - L, b - s0 - L, ln[2:]))

def caps_for(clip):
    k, a, b = clip; b = B.AUD[k] if b is None else b
    if k in NEW:                                                   # new clip: one cue per sentence, from the script's line
        ws, ts = B.ALIGN[k]; sent = re.split(r"(?<=[.?])\s+", SCRIPT_LINE[k]); vs = re.split(r"(?<=[.?])\s+", NEW[k][1]); out = []; i = 0
        for s, v in zip(sent, vs):
            n = len([x for x in v.replace("-", " ").split() if B._norm(x)]); out.append([ts[i], ts[i + n - 1] + .45 if i + n < len(ts) else b, [re.sub(r"(\d)%", r"\1 per cent", s)]]); i += n   # "per cent" in captions
        return out
    return [[ca, min(cb, b), lines] for kk, ca, cb, lines in CUES if kk == k and ca >= a - .08 and cb <= b + .45]

SHORTS = {
    "A": dict(clips=[seg("shA_hook"), seg("s01", "same loan", "a month cheaper"), seg("s01", "if rates jump", "rise a long way"),
                     seg("s07", None, "six months in"), seg("s07", "below that", "the fix is"), seg("s07", "that's more than", "head start"), seg("shA_cushion")],   # ending "The cushion" (Darran 8 Dec 16:37) replaces shA_close
              marks=dict(h_far=w("shA_hook", "that's how far"), h_before=w("shA_hook", "before a fix"), gap=w("s01", "one hundred and fifty two"), cheaper=w("s01", "a month cheaper"), trk=w("s01", "the tracker starts"), jump=w("s01", "if rates jump"), jumps=w("s01", "jumps with them"),
                         fixwins=w("s01", "so the fix only wins"), longway=w("s01", "a long way"), tip=w("s07", "so where's"), be=w("s07", "nearly one and three"),
                         sixm=w("s07", "six months in"), below=w("s07", "below that"), above=w("s07", "above it"), gap13=w("s07", "the gap between"),
                         head=w("s07", "six cheaper months"), nine=w("s07", "nine hundred"), hs_end=e("s07", "head start"),
                         c_cush=w("shA_cushion", "a cushion"), c_seven=w("shA_cushion", "nearly seven"), c_jump=w("shA_cushion", "so the fix"), c_big=w("shA_cushion", "big fast jump"))),
    "B": dict(clips=[seg("shB_hook"), seg("s01", "if rates never move", "more over two years"), seg("s06"), seg("shB_pay")],
              marks=dict(h_behind=w("shB_hook", "or six hundred"), h_tracker=w("shB_hook", "the tracker ends"), h_ahead=w("shB_hook", "ahead"), never=w("s01", "if rates never move"), fixcosts=w("s01", "the fix costs"),
                         k3666=w("s01", "three thousand six hundred"),
                         f=[w("s06", "future one"), w("s06", "future two"), w("s06", "future three"), w("s06", "future four"), w("s06", "future five")],
                         pay=[w("s06", "nothing moves"), w("s06", "one thousand one hundred and eighty"), w("s06", "one thousand two hundred and forty"),
                              w("s06", "one thousand three hundred and sixty"), w("s06", "rates fall a point")],
                         val=[w("s06", "tracker wins by that"), w("s06", "two thousand six hundred and thirty"), w("s06", "still below the fix"),
                              w("s06", "by about six hundred"), w("s06", "five thousand six hundred and forty")],
                         fixwins=w("s06", "and the fix wins"), four=w("s06", "four futures out of five"),
                         c_cost=w("shB_pay", "extra cost"), c_pay=w("shB_pay", "a payment that"), c_nobody=w("shB_pay", "nobody knows"))),
    "C": dict(clips=[seg("shC_hook"), seg("s10", "leaving a fixed deal", "repayment charge"), seg("s10", "say it's two", "walk away"),
                     seg("s10", "trackers usually", "can all cost more"), seg("shC_trade")],
              marks=dict(h_leave=w("shC_hook", "to leave a fixed"), leave=w("s10", "leaving a fixed deal"), erc=w("s10", "early repayment charge"), say=w("s10", "say it's two"), year=w("s10", "a year into our fix"), c196=w("s10", "about one hundred and ninety"),
                         owed=w("s10", "is still owed"), charge=w("s10", "so the charge is"), walk=w("s10", "just to walk away"),
                         tie=w("s10", "trackers usually"), cert=w("s10", "buys certainty"), flex=w("s10", "some flexibility"), house=w("s10", "moving house"),
                         lump=w("s10", "lump sum"), switch=w("s10", "switching if rates"), cost=w("s10", "can all cost more"),
                         c_trade=w("shC_trade", "the trade"), c_steady=w("shC_trade", "a steady rate"), c_price=w("shC_trade", "part of the price"), c_real=w("shC_trade", "the real charge"))),
}
for name, sp in SHORTS.items():
    sp["caps"] = [caps_for(c) for c in sp["clips"]]
    for c, cc in zip(sp["clips"], sp["caps"]): assert cc, (name, c)
out = dict(shorts=SHORTS, voice={k: v[0] for k, v in NEW.items()}, voiced_text={k: v[1] for k, v in NEW.items()}, script_line=SCRIPT_LINE)
json.dump(out, open(os.path.join(SHD, "cuts.json"), "w"), indent=1)
for n, sp in SHORTS.items(): print(n, sp["clips"]); [print("   ", c) for cc in sp["caps"] for c in cc]
