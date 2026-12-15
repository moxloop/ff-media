"""E05 Shorts A, B, C: finished 9:16 videos (1080x1920, 30 fps) from the hub tab 'Script: E05 inflation', section 5,
'Shorts narration for approval (Script writer, Tue 15 Dec 2026)', approved by Darran in chat 15 Dec 2026 about 09:15 UK.

Narration: NEW lines voiced 15 Dec (Runway, Eleven v4, Alistair l30f87tf05uxyknGdDw6, default settings; ../shorts/audio, task ids in
voice_tasks.json); VERBATIM lines cut word for word from the long-video clips (../audio: A scenes 9 and 1, B scene 7, C scene 5) at the
pauses around them. Frame one to 3.0 s is the approved Shorts still build (shorts_frames.py, unchanged; frames compared in `check`).
Captions burned in (one line, Oswald 40, band y 1352-1436) and written to .srt word for word; the AI-voice disclosure is on each end
card (approved end-card still) and is the last .srt cue. Mix: voice segments levelled to one loudness, music ducked under the voice,
Episode 01 sound set; two-pass loudnorm to -16 LUFS, limiter, true peak <= -1.5 dBTP.

python3 shorts_build.py A|B|C plan | check | sheet | render        (render runs the fit check first and refuses on any problem)
"""
import os, sys, json, math, re, subprocess
if os.environ.get("PYTHONHASHSEED") != "0" or os.environ.get("FF_ORIENT") != "v":
    os.environ["PYTHONHASHSEED"] = "0"; os.environ["FF_ORIENT"] = "v"; os.execv(sys.executable, [sys.executable] + sys.argv)
sys.dont_write_bytecode = True
BD = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(BD); sys.path.insert(0, BD)
import shorts_frames as SF                      # kit, Shorts HUD at the approved position (logo y 168), frame-one layouts, end cards
from kit import *                               # noqa: F401,F403
import kit, shorts
import transitions as TRN
import figures as FG
import timing as TM                             # long-video clip word alignment (same method is used for the new clips)
from PIL import Image, ImageDraw
import numpy as np

WHICH = (sys.argv[1:] or ["A"])[0].upper(); assert WHICH in "ABC"
SHD = os.path.join(EP, "shorts"); AUDS = os.path.join(SHD, "audio"); AUDL = os.path.join(EP, "audio")
WORK = os.path.join(BD, "seg", "short" + WHICH); os.makedirs(WORK, exist_ok=True)
OUTV = os.path.join(SHD, f"e05_short{WHICH}.mp4"); OUTS = os.path.join(SHD, f"e05_short{WHICH}.srt")
g = FG.gbp; CX = SF.CX; DISCLOSURE = SF.DISCLOSURE; LBL = SF.LBL
def run(a): return subprocess.run(a, capture_output=True, text=True)
def dur(f): return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).stdout)

# ---------------- narration: hub section 5 lines, word for word ----------------
NARR = json.load(open(os.path.join(BD, "narration.json")))
CLIP = {   # NEW clips as voiced (Runway task ids in ../shorts/audio/voice_tasks.json)
    "shA_hook": "Ten thousand pounds saved. Ten years later, it buys nine thousand, one hundred and one pounds' worth. Here's where the rest goes.",
    "shA_bridge": "Here's where the other money goes.",
    "shA_end": "These are example figures: three and a half per cent inflation, against two point five three per cent interest.",
    "shB_hook": "You earned two hundred and fifty-three pounds in interest, and still ended up ninety-seven pounds short. Here's the sum.",
    "shB_end": "These are example figures, at two point five three per cent interest.",
    "shC_hook": "This twenty pound note is shrinking. In ten years, it buys what fourteen pounds eighteen buys now. Here's why.",
    "shC_end": "These are example figures, at three and a half per cent inflation. The Bank of England's target is two per cent."}
# Each Short = (clip, text) segments in order. NEW lines as approved (A's bridge reworded by Darran, chat 15 Dec about 10:55: the
# 15 Dec 09:18 clip shA_hook is used only up to "worth."; its old bridge "Here's where the rest goes." is cut off); VERBATIM lines cut
# word for word from the long-video clips (the text must sit in that scene's narration).
ORDER = {"A": [("shA_hook", "Ten thousand pounds saved. Ten years later, it buys nine thousand, one hundred and one pounds' worth."),
               ("shA_bridge", "Here's where the other money goes."),
               ("s09", "Your balance climbs to twelve thousand, eight hundred and thirty-eight pounds."),
               ("s01", "Prices just rise faster than the interest, and no statement shows it."),
               ("shA_end", CLIP["shA_end"])],
         "B": [("shB_hook", CLIP["shB_hook"]), ("s07", "The balance reads ten thousand, two hundred and fifty-three."),
               ("s07", "But over that same year, prices rose three and a half per cent. The things ten thousand pounds bought now cost ten thousand, three hundred and fifty."),
               ("shB_end", CLIP["shB_end"])],
         "C": [("shC_hook", CLIP["shC_hook"]), ("s05", "If the same shop costs more, then each pound buys a little less. That is all inflation really is: the pound, quietly shrinking."),
               ("s05", "Still a twenty. Just a smaller one."), ("shC_end", CLIP["shC_end"])]}[WHICH]
BEAT_OF = {"A": [0, 0, 0, 1, 1], "B": [0, 1, 1, 1], "C": [0, 1, 1, 2]}[WHICH]          # segment -> beat (scene) of the Short
for k, t_ in ORDER:
    full = CLIP[k] if k in CLIP else NARR[str(int(k[1:]))]["text"]; assert t_ in full, (k, t_)
    assert not re.search(r"[0-9£%]", t_)
assert len(ORDER[0][1].split()) == {"A": 17, "B": 16, "C": 17}[WHICH] + {"A": 0, "B": 3, "C": 2}[WHICH]

def _norm(w): return re.sub(r"[^a-z0-9']", "", w.lower().replace("\u2019", "'"))
def _toks(s): return [_norm(w) for w in s.replace("-", " ").split() if _norm(w)]
def _probe(f):
    e = run(["ffmpeg", "-hide_banner", "-i", f, "-af", "silencedetect=noise=-38dB:d=0.18", "-f", "null", "-"]).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", e)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", e)]
    d = dur(f); return dict(dur=d, sil=list(zip(st, en + [d] * (len(st) - len(en)))))
def _edges(f, a, b):
    """First and last sound (-45 dB) inside [a, b] of a clip."""
    e = run(["ffmpeg", "-hide_banner", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", f, "-af", "silencedetect=noise=-45dB:d=0.05", "-f", "null", "-"]).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", e)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", e)]
    on = en[0] if st and st[0] < .02 and en else 0.0; off = st[-1] if st and (len(en) < len(st) or en[-1] >= b - a - .02) else b - a
    return a + on, a + off
SEGS = []   # dict(key, file, text, a, b (trimmed source span), ss/se (first/last sound), words [(token, source time)])
for k, txt in ORDER:
    f = os.path.join(AUDS if k in CLIP else AUDL, k + ".mp3")
    if k not in TM.ALIGN:                                        # NEW clip: aligned with the long video's method
        TM.TEXT[k] = CLIP[k]; TM.PROBE[k] = _probe(f); TM.AUD[k] = TM.PROBE[k]["dur"]; TM.ALIGN[k] = TM._align(k)
    allw, allt = TM.ALIGN[k]; tk = _toks(txt); sil = TM.PROBE[k]["sil"]; d_ = TM.AUD[k]
    i0 = next(i for i in range(len(allw)) if allw[i:i + len(tk)] == tk); i1 = i0 + len(tk)
    if i0 == 0: ss = sil[0][1] if sil and sil[0][0] < .02 else 0.0
    else: ss = max([x for x in sil if x[1] <= allt[i0] + .05], key=lambda x: x[1])[1]
    if i1 == len(allw):
        se = sil[-1][0] if sil and sil[-1][1] >= d_ - .06 else d_; b = min(d_, se + .10)
    else:
        post = min([x for x in sil if x[0] >= allt[i1 - 1]], key=lambda x: x[0]); se = post[0]; b = min(post[0] + .10, post[1] - .06)
    a = max(0.0, ss - .06)                                       # cut inside the pauses around the line
    assert i1 == len(allw) or allt[i1] >= b - .02, (k, "cut runs into the next word"); assert i0 == 0 or allt[i0 - 1] < a, (k, "cut starts inside the word before")
    ws, ts = allw[i0:i1], allt[i0:i1]; assert ws == _toks(txt), (k, "alignment words differ from the text")
    SEGS.append(dict(key=k, file=f, text=txt, a=a, b=b, ss=ss, se=se, words=list(zip(ws, ts))))

# ---------------- timeline (SHORTS-4: every slide starts >= 0.8 s after the last spoken word) ----------------
T0, TR_, DWELL, ECD = .10, .40, .85, 4.0       # first voice; paper slide; dwell after the last word before a slide; end card
if WHICH == "C": DWELL = .95                   # round 2b: C measured only 0.79-0.80 s on the placed voice at 0.85; widened (audio unchanged)
JG = {("A", 1): .45}                           # gap inside a scene (default 0.30 s; A hook -> new bridge 0.45 s, near the clip's own 0.58 s pause)
OFF, BEATS_T, TRANS = [], [0.0], []; t = T0
for i, s in enumerate(SEGS):
    if i and BEAT_OF[i] != BEAT_OF[i - 1]:
        le = OFF[-1] + SEGS[i - 1]["se"] - SEGS[i - 1]["a"]; t = round(le + DWELL + TR_, 3); TRANS.append(dict(last_word_end=le, slide_start=le + DWELL)); BEATS_T.append(t)
    elif i: t += JG.get((WHICH, i), .30)
    OFF.append(t); t += s["b"] - s["a"]
LAST_WORD = OFF[-1] + SEGS[-1]["se"] - SEGS[-1]["a"]; T_END = round(LAST_WORD + DWELL + TR_, 3); TRANS.append(dict(last_word_end=LAST_WORD, slide_start=LAST_WORD + DWELL))
BEATS_T.append(T_END); TOTAL = round(T_END + ECD, 2)
for i, tr in enumerate(TRANS):
    nxt = [j for j in range(len(SEGS)) if j and BEAT_OF[j] != BEAT_OF[j - 1]]
    tr["slide_end"] = tr["slide_start"] + TR_; tr["dwell"] = round(tr["slide_start"] - tr["last_word_end"], 2)
    tr["next_first_word"] = (OFF[nxt[i]] + SEGS[nxt[i]]["ss"] - SEGS[nxt[i]]["a"]) if i < len(nxt) else None
    assert tr["dwell"] >= .8
def cue(phrase, seg=None, nth=1, end=False):
    """Short time at which `phrase` starts (end=True: ends) being spoken."""
    ph = _toks(phrase); c = 0
    for i, s in enumerate(SEGS):
        if seg is not None and i != seg: continue
        ws = [w for w, _ in s["words"]]
        for j in range(len(ws) - len(ph) + 1):
            if ws[j:j + len(ph)] == ph:
                c += 1
                if c == nth:
                    if not end: return OFF[i] + s["words"][j][1] - s["a"]
                    jj = j + len(ph); return OFF[i] + ((s["words"][jj][1] if jj < len(ws) else s["se"]) - s["a"])
    raise KeyError(phrase)

# ---------------- captions: one line, Oswald 40, at most 620 px; text word for word ----------------
CAP_BAND = (210, 1352, 870, 1436); CAPW = 620; _CF = font("o", 40)
def _cap_chunks(words):
    out, cur = [], []
    for i, w in enumerate(words):
        t2 = " ".join(cur + [w])
        if cur and _CF.getlength(t2) > CAPW: out.append(cur); cur = [w]
        else: cur.append(w)
        if cur and w[-1] in ".:?" and i + 1 < len(words) and _CF.getlength(" ".join(cur)) > CAPW * .45: out.append(cur); cur = []
    if cur: out.append(cur)
    if len(out) > 1 and len(out[-1]) == 1:                                                      # no one-word caption line
        if _CF.getlength(" ".join(out[-2] + out[-1])) <= CAPW: out[-2] += out.pop()
        elif len(out[-2]) >= 3: out[-1].insert(0, out[-2].pop())
    return out
CAPROWS = []
for i, s in enumerate(SEGS):
    raw = s["text"].split(); tok_start = []; j = 0
    for w in raw: tok_start.append(j); j += len([p for p in w.replace("-", " ").split() if _norm(p)])
    k = 0; ch = _cap_chunks(raw)
    for n, c in enumerate(ch):
        t0 = OFF[i] + s["words"][tok_start[k]][1] - s["a"]; k += len(c)
        t1 = OFF[i] + (s["words"][tok_start[k]][1] - s["a"] if k < len(raw) else s["b"] - s["a"]) - .02
        CAPROWS.append([round(max(0, t0 - .05), 3), round(t1, 3), " ".join(c)])
for a_, b_ in zip(CAPROWS, CAPROWS[1:]): a_[1] = min(a_[1], b_[0] - .02)
assert " ".join(r[2] for r in CAPROWS) == " ".join(s["text"] for s in SEGS), "captions differ from the narration"
for r in CAPROWS: assert _CF.getlength(r[2]) <= CAPW, r
def caption_at(t):
    for a_, b_, s in CAPROWS:
        if a_ <= t < b_: return s
def draw_caption(out, s, items=None):
    x0, y0, x1, y1 = CAP_BAND; im = Image.fromarray(out); dd = ImageDraw.Draw(im, "RGBA"); bw = _CF.getlength(s) + 40
    bx = (CX - bw / 2, y0 + 6, CX + bw / 2, y1 - 6); dd.rounded_rectangle(bx, 14, fill=(15, 18, 24, 225))
    ib = dd.textbbox((0, 0), s, font=_CF, anchor="lm"); tx = CX - (ib[0] + ib[2]) / 2
    dd.text((tx, (y0 + y1) / 2), s, font=_CF, fill=CREAM, anchor="lm"); tb = dd.textbbox((tx, (y0 + y1) / 2), s, font=_CF, anchor="lm")
    if items is not None: items += [("c", bx, "caption"), ("t", tb, s)]
    return np.asarray(im)

# ---------------- small helpers ----------------
def bump(t, t0, dd=.6): u = clamp((t - t0) / dd); return math.sin(math.pi * u) ** 2 if 0 < u < 1 else 0.0
TUNE_DUR, TUNE_T0 = float(os.environ.get("FF_TD", ".10")), float(os.environ.get("FF_T0", "1.06"))
HOPS = []                                       # beat-one developments: picture hops at spoken cues
DEV = []                                        # other developments with no sound (counted in the pacing check)
MOVER_DUR = {}
_mover = SF.mover
def mover_hop(base, lt, name, p0, p1, t0, dur=.5, disc=("k", 110), rot=4):
    dur = MOVER_DUR.get(name, dur); h = -16 * sum(bump(lt, x) for x in HOPS); [appear(lt, x, .3, "pop") for x in HOPS]
    _mover(base, lt, name, p0, (p1[0], p1[1] + h, p1[2]), t0, dur, disc, rot)
SF.mover = mover_hop
STAMP_PULSE = []
_stamp = SF.stamp_v
def stamp_pulse(base, lt, text, cx, cy, t0, size=78, col=BROWN, rot=-6):
    [appear(lt, x, .3, "pop") for x in STAMP_PULSE]
    if lt < t0: return _stamp(base, lt, text, cx, cy, t0, size, col, rot)
    z = 1 + .10 * sum(bump(lt, x, .7) for x in STAMP_PULSE)
    if abs(z - 1) < .002: return _stamp(base, lt, text, cx, cy, t0, size, col, rot)
    appear(lt, t0, .2, "pop"); sz = size
    while sz > 50 and tw(text, sz, "a") + 88 > 470: sz -= 4
    b = rot_paste(base, shorts._stamp_sprite(text, sz, col, rot), cx, cy, 0, z, 1.0); rec("t", b, text)
SF.stamp_v = stamp_pulse
_fig = shorts.fig
FIG_HL = {}                                     # value -> (highlighter key, time): a swipe under a frame-one figure when it is spoken
def fig_hl(d, lt, x, ytop, v, size, t0, *a, **k):
    if isinstance(v, str) and v in FIG_HL and not k.get("hk"): k["hk"], k["t_hk"] = FIG_HL[v]
    return _fig(d, lt, x, ytop, v, size, t0, *a, **k)
shorts.fig = fig_hl
LBL_PULSE = []
def label_p(base, d, lt, y=1294, t0=-2):
    """The standard label (as shorts_frames.label), with a short pulse when the narration says "These are example figures"."""
    z = 1 + .12 * sum(bump(lt, x, .7) for x in LBL_PULSE); [appear(lt, x, .3, "pop") for x in LBL_PULSE]
    if abs(z - 1) < .002: return SF.label(base, d, lt, y, t0)
    w = tw(LBL, 28, "sb") + 36; box = (CX - w * z / 2, y - 24 * z, CX + w * z / 2, y + 24 * z)
    paste(base, panel_sprite(int(w * z * S), int(48 * z * S), CARD, 79), X(box[0]) - PAD, X(box[1]) - PAD, 1.0); rec("c", box, "label")
    T(d, CX, y, LBL, 28 * z, "sb", MUTED, "mm", 1.0, CARD)
PILL = {"Example": ((255, 214, 170), INK), "Real, standing target": ((214, 216, 220), INK)}
def pill(base, d, lt, x, y, txt, t0, size=28):
    """Small paper tag naming what a figure is (as the long video's scene 4 card). (x, y) = left end, vertical centre."""
    a = fa(lt, t0, .3)
    if a <= .03: return
    w = tw(txt, size, "sb") + 34; h = 52; fill, fg = PILL[txt]; appear(lt, t0, .3, "pop")
    paste(base, panel_sprite(int(w * S), int(h * S), fill, 7, False, .2), X(x) - PAD, X(y - h / 2) - PAD, a)
    rec("c", (x, y - h / 2, x + w, y + h / 2), "pill"); T(d, x + w / 2, y, txt, size, "sb", fg, "mm", a, fill)
def row(d, lt, y, lab, val, t0, hk=None, x0=170, x1=860, vsize=66, t_lab=None):
    """One calculation row inside a card: label left (Oswald), value right (Anton), landing at t0 (the label at t_lab if given);
    optional highlighter under the value."""
    t_lab = t0 if t_lab is None else t_lab; al = fa(lt, t_lab, .25); appear(lt, t_lab, .3, "pop" if t_lab < t0 else None)
    ct, ch = shorts.cap("a", vsize); vw = tw(val, vsize, "a")
    if al > .03: shorts.TB(d, x0, y + (ch - shorts.cap("o", 42)[1]) / 2, lab, 42, "o", MUTED, "l", al, CARD, dy=8 * (1 - al))
    a = fa(lt, t0, .25)
    if a <= .03: return
    appear(lt, t0, .3, "pop")
    if hk: hl(d, x1 - vw - 8, y + ch * .02, x1 + 8, y + ch * 1.1, mix(CARD, HLC[hk], .95), appear(lt, t0 + .3, .45, "marker"))
    sc = .7 + .3 * back((lt - t0) / .3); T(d, x1, y + ch / 2 + ch * sc / 2, val, vsize * sc, "a", INK, "rs", a, CARD)
    if a > .99: rec("b", (x0, y, x1, y + ch), "row " + lab)
def pic(base, lt, name, x, y, size, t0, hops=(), disc=("k", 110), rot=4, scale=1.0):
    appear(lt, t0, .4, "pop" if t0 > 0 else None)
    if lt < t0: return
    e = back(clamp((lt - t0) / .4)) if t0 > -1 else 1.0; h = -16 * sum(bump(lt, x_) for x_ in hops); [appear(lt, x_, .3, "pop") for x_ in hops]
    sp, bb = cut_sprite(name, int(size), rot, True, (disc[0], int(disc[1])), False); k = max(.05, e * scale)
    box = (x + bb[0] * k, y + h + bb[1] * k, x + bb[2] * k, y + h + bb[3] * k); rot_paste(base, sp, x, y + h, 0, k); rec("i", box, name); return box

def slot(base, d, lt, y, name, size0, size1, disc, rot, lab, val, t_land, hk, hops=()):
    """Round 2 (A): a picture fills the slot, centred, from the start of the scene; when its figure is spoken the picture slides left and
    shrinks and the row (label over value) lands beside it. Picture + row are one block centred on x 540."""
    _, bb1 = cut_sprite(name, int(size1), rot, True, (disc[0], int(disc[1] * size1 / size0)), False); wp = bb1[2] - bb1[0]
    wt = max(tw(lab, 42, "o"), tw(val, 66, "a")); total = wp + 36 + wt; left = CX - total / 2; x1 = left - bb1[0]; tx = left + wp + 36
    u = ease((lt - (t_land - .45)) / .45); x = CX + (x1 - CX) * u; sz = size0 + (size1 - size0) * u
    pic(base, lt, name, x, y, sz, -2, hops, (disc[0], disc[1] * sz / size0), rot)
    a = fa(lt, t_land, .25)
    if a > .03:
        appear(lt, t_land, .3, "pop"); ch = shorts.cap("a", 66)[1]; vw = tw(val, 66, "a")
        shorts.TB(d, tx, y - 62, lab, 42, "o", MUTED, "l", a, CARD, dy=8 * (1 - a))
        if hk: hl(d, tx - 8, y - 2 + ch * .02, tx + vw + 8, y - 2 + ch * 1.1, mix(CARD, HLC[hk], .95), appear(lt, t_land + .3, .45, "marker"))
        T(d, tx, y - 2 + ch, val, 66, "a", INK, "ls", a, CARD)
    if u >= .999: rec("b", (left, y - 70, left + total, y + 70), "slot " + lab)
    elif u <= .001: rec("b", (CX - 1, y - 1, CX + 1, y + 1), "slot picture " + name)   # centred on x 540 by construction

# ---------------- the beats ----------------
if WHICH == "A":
    FIG_HL[g(FG.BUYS[10])] = ("o", cue("nine thousand one hundred and one"))       # swipe on £9,101 as it is spoken
    HOPS += [cue("here's where the other money goes"), cue("thirty eight pounds")]; STAMP_PULSE += [cue("your balance climbs")]
    def a2(base, d, lt, cam):
        shorts.blob(base, cam, "blobK", 760, 1100, .12)
        box = (130, 320, 950, 1210); panel(base, lt, box, BEATS_T[1] - .45, CARD, seed=31); shorts.tape(base, CX, 320, 1.0); rec("b", box, "card")
        shorts.TB(d, CX, 366, g(FG.P) + " in an average easy-access account", 44, "o", MUTED, "m", 1, CARD, maxw=620)
        slot(base, d, lt, A_Y1, "trolley", A_S0, A_S1, ("o", 150), -4, "Prices rising", f"{FG.I * 100:.1f}% a year", T_A1, "o", (cue("prices just rise"),))
        slot(base, d, lt, A_Y2, "coins", A_S0b, A_S1, ("k", 130), 5, "Interest rate", f"{FG.R * 100:.2f}%", T_A2, "g", (cue("than the interest"), cue("no statement shows it")))
        label_p(base, d, lt)
    T_A1, T_A2 = cue("three and a half per cent inflation"), cue("two point five three per cent interest")
    A_Y1, A_Y2, A_S0, A_S0b, A_S1 = [float(x) for x in os.environ.get("FF_AL", "620,1020,300,280,250").split(",")]
    BEATS = [SF.short_a, a2]
    CUES = [("stamp BALANCE: £12,838 lands (frame one)", 1.0, None), ("highlighter on £9,101", FIG_HL[g(FG.BUYS[10])][1], "nine thousand"),
            ("stamp pulse", STAMP_PULSE[0], "your balance climbs"),
            ("row Prices rising / 3.5% a year", cue("three and a half per cent inflation"), "three and a half per cent inflation"),
            ("row Interest rate / 2.53%", cue("two point five three per cent interest"), "two point five three per cent interest")]
if WHICH == "B":
    HOPS += [cue("ninety seven pounds short"), cue("here's the sum")]
    T_BAL, T_GOODS, T_END_LINE = cue("ten thousand two hundred and fifty three"), cue("ten thousand three hundred and fifty"), cue("these are example figures")
    T_RING = cue("two point five three per cent interest")
    T_SAME, T_ROSE, T_THINGS = cue("that same year"), cue("prices rose"), cue("the things ten thousand pounds")
    _tag = SF.tag
    def tag_b(base, lt, cx, cy, text, size, t0, *a, **k):         # fit fix: frame-one row pops 0.06 s later, after the calculator has moved
        return _tag(base, lt, cx, cy, text, size, TUNE_T0 if (not isinstance(text, str) and text[0][0] == "Interest earned" and t0 == 1.0) else t0, *a, **k)
    SF.tag = tag_b
    MOVER_DUR["calculator"] = TUNE_DUR                                   # fit fix: the calculator clears the row before it lands (was 0.5 s)
    _kline = shorts.kline
    def kline_safe(d, lt, x, y, parts, size, f="a", align="l", on=PAPER, step=.07):
        """As kit kline, but a word dropping in never rises above the safe area's top (y 290) (frame-one headline)."""
        fo = F(f, size); sp_ = fo.getlength(" ") / S; items = []; cx = 0.0
        for pi, (text, t0, fill, hk) in enumerate(parts):
            for j, wd in enumerate(text.split()):
                wl_ = fo.getlength(wd) / S; items.append((pi, wd, cx, wl_, t0 + j * step, fill)); cx += wl_ + sp_
        total = cx - sp_; x0 = x - (total if align == "r" else total / 2 if align == "m" else 0)
        for pi, wd, wx, wl_, t0, fill in items:
            p = clamp((lt - t0) / .24)
            if p <= 0: continue
            dmin = 296 - (y + fo.getbbox(wd)[1] / S)                   # 6 px for the camera drift
            T(d, x0 + wx, y, wd, size, f, fill, "la", min(1, p * 2.2), on, dy=max(dmin, -24 * (1 - back(p))))
    shorts.kline = kline_safe
    def b2(base, d, lt, cam):
        shorts.blob(base, cam, "blobO", 300, 1150, .12)
        shorts.TB(d, CX, 326, "AFTER A YEAR OF INTEREST", 52, "o", INK, "m", 1, maxw=660)             # frame-one label stays on screen
        wl = tw("AFTER A YEAR OF INTEREST", 52, "o"); underline(d, CX - wl / 2, CX + wl / 2, 326 + shorts.cap("o", 52)[1] + 16, appear(lt, T_SAME, .45, "marker"), ORANGE, 6)
        box = (130, 420, 950, 1228); panel(base, lt, box, BEATS_T[1] - .45, CARD, seed=37); shorts.tape(base, CX, 420, 1.0); rec("b", box, "card")
        row(d, lt, 465, "Interest earned", g(FG.INT1), BEATS_T[1] - .45, x0=220)
        row(d, lt, 575, "Balance after a year", g(FG.BAL1), T_BAL, x0=220)
        if lt < T_GOODS:                                                 # slot 3 holds the trolley; it steps right for the label, then leaves for the value
            u3 = ease((lt - (T_THINGS - .35)) / .35); k = (1 - .2 * u3) * (1 - ease((lt - (T_GOODS - .35)) / .3))
            if k > .05: pic(base, lt, "trolley", CX + (770 - CX) * u3, 718, 88, -2, (T_ROSE,), ("o", 52), -4, scale=k)
        row(d, lt, 685, "Same goods now cost", g(FG.GOODS1), T_GOODS, "o", x0=220, t_lab=T_THINGS)
        d.line([X(180), X(785), X(900), X(785)], fill=mix(CARD, LIGHT, .9), width=int(3 * S))
        bx = shorts.fig(d, lt, CX, B_FY, g(FG.SHORT1) + " SHORT", 160, -2, INK, "m", CARD, maxw=640, snd=False); rec("b", bx, "£97 SHORT")
        if lt >= T_RING: SF.thick_ring(base, bx, appear(lt, T_RING, .6, "marker"), gap=B_GAP)       # CIRCLE-1 ring, clear of the glyphs
        note = "Example: prices up " + f"{FG.I * 100:.1f}%"; wn = tw(note, 46, "c"); _, cb = cut_sprite("calculator", 120, 5, True, ("k", 72), False)
        wc = cb[2] - cb[0]; total = wn + 30 + wc; left = CX - total / 2; cx1 = left + wn + 30 - cb[0]
        u = ease((lt - (T_ROSE - .35)) / .35); pic(base, lt, "calculator", CX + (cx1 - CX) * u, B_CY, 120, -2, (T_INT,), ("k", 72), 5)
        shorts.notes(d, lt, left, B_CY - 30, note, 46, T_ROSE, MUTED, CARD, "l", maxw=600)
        rec("b", (left, B_CY - 40, left + total, B_CY + 40) if u >= .999 else (CX - 1, B_CY, CX + 1, B_CY), "note + calculator" if u >= .999 else "calculator")
        label_p(base, d, lt)
    B_FY, B_CY = [float(x) for x in os.environ.get("FF_BL", "845,1140").split(",")]
    T_INT = cue("per cent interest")
    B_GAP = tuple(float(x) for x in os.environ.get("FF_BG", "70,70,58,58").split(","))
    BEATS = [SF.short_b, b2]
    DEV += [T_SAME, T_ROSE, T_THINGS, T_INT]
    CUES = [("row Interest earned / £253 (frame one)", 1.06, None), ("row Balance after a year / £10,253", T_BAL, "ten thousand two hundred and fifty three"),
            ("underline AFTER A YEAR OF INTEREST", T_SAME, "that same year"), ("note Example: prices up 3.5%", T_ROSE, "prices rose"),
            ("label Same goods now cost", T_THINGS, "the things ten thousand pounds"),
            ("row Same goods now cost / £10,350", T_GOODS, "ten thousand three hundred and fifty"), ("label pulse (ending)", T_END_LINE, "these are example figures"),
            ("ring on £97 SHORT", T_RING, "two point five three per cent interest")]
if WHICH == "C":
    HOPS += [cue("fourteen pounds eighteen"), cue("here's why")]
    S1, S2, S3 = cue("a little less"), cue("quietly shrinking"), cue("just a smaller one")
    T_EX, T_TG = cue("three and a half per cent inflation"), cue("the bank of england's target"); DEV += [S1, S2, cue("that is all inflation")]; T_TWO = cue("is two per cent")
    C_Y1, C_Y2, C_X1, C_X2 = [float(x) for x in os.environ.get("FF_CL", "938,1092,835,868").split(",")]
    def c2(base, d, lt, cam):
        shorts.blob(base, cam, "blobO", 760, 1150, .12)
        pic(base, lt, "trolley", CX, 470, 250, BEATS_T[1] - .45, (cue("the same shop costs more"),), ("o", 150), -4)
        k = 1 - .1 * ease((lt - S1) / .5) - .1 * ease((lt - S2) / .5) - .1 * ease((lt - S3) / .5); appear(lt, S3, .4, "pop")
        sz = 240 * k; ct, ch = shorts.cap("a", sz); T(d, CX, 790 + ch / 2, "£20", sz, "a", INK, "ms", 1, PAPER)
        cb = pic(base, lt, "coins", CX, 1075, 200, BEATS_T[1] - .45, (cue("each pound buys"),), ("k", 124), 5, scale=1 - (1 - k) * .5)
        if cb: rec("b", cb, "picture coins (scene 2)")
        label_p(base, d, lt)
    def c3(base, d, lt, cam):
        shorts.blob(base, cam, "blobO", 760, 1150, .12)
        tag(base, lt, CX, 362, "10 YEARS LATER", 50, -2, ORANGE, INK, 3, "a", None, (24, 12))
        shorts.TB(d, CX, 410, "WHAT IT BUYS, IN TODAY'S MONEY", shorts.fz("WHAT IT BUYS, IN TODAY'S MONEY", 54, "a", 520), "a", INK, "m", 1)
        shorts.fig(d, lt, CX, 490, g(FG.NOTE, 2), 190, -2, INK, "m", maxw=480, snd=False)
        shorts.notes(d, lt, CX - 2.4, 690, "at 3.5% a year", 54, -2, MUTED, al="m", maxw=440)      # glyph box centred on 540
        box = (130, 820, 950, 1175); panel(base, lt, box, BEATS_T[2] - .45, CARD, seed=44); rec("b", box, "card")
        pill(base, d, lt, 175, 880, "Example", T_EX); shorts.TB(d, 178, 920, "Our example: 3.5%", 46, "sb", (232, 112, 12), "l", fa(lt, T_EX + .1), CARD)
        pill(base, d, lt, 175, 1062, "Real, standing target", T_TG); shorts.TB(d, 178, 1102, "Bank of England target: 2%", 46, "sb", INK, "l", fa(lt, T_TG + .1), CARD)
        # Round 2b (Darran 14:20 decision 2): one picture per line slot holds the card from the start of the scene: the coins (our example)
        # and the bank (Bank of England); each steps right and shrinks as its line is spoken and lands beside it. No new words.
        for nm_, y_, t_, sz0, sz1, x1_, disc_, rot_, hop_ in (("coins", C_Y1, T_EX, 130, 96, C_X1, ("k", 80), 5, cue("these are example figures")),
                                                             ("bank", C_Y2, T_TG, 118, 90, C_X2, ("b", 72), -3, cue("at three and a half"))):
            u_ = ease((lt - (t_ - .35)) / .35); appear(lt, t_ - .35, .35, "slide")             # paper-slide sound on each picture step
            pb = pic(base, lt, nm_, CX + (x1_ - CX) * u_, y_, sz0 + (sz1 - sz0) * u_, -2, (hop_,), (disc_[0], disc_[1] * (sz0 + (sz1 - sz0) * u_) / sz0), rot_)
            if u_ <= .001: rec("b", pb, "picture " + nm_ + " (card slot)")
        wb = tw("Bank of England target: 2%", 46, "sb"); underline(d, 178, 178 + wb, 1102 + shorts.cap("sb", 46)[1] + 14, appear(lt, T_TWO, .45, "marker"), MUTED, 5)
        label_p(base, d, lt)
    BEATS = [SF.short_c, c2, c3]
    CUES = [("myth crossed out, £14.18 lands (frame one)", 1.0, None), ("£20 shrinks 1", S1, "a little less"), ("£20 shrinks 2", S2, "quietly shrinking"),
            ("£20 shrinks 3", S3, "just a smaller one"), ("Example + Our example: 3.5%", T_EX, "three and a half per cent inflation"),
            ("Real, standing target + Bank of England target: 2%", T_TG, "the bank of england's target"), ("underline under the 2% line", T_TWO, "is two per cent")]
LBL_PULSE.append(cue("these are example figures"))
assert len(BEATS) == len(BEATS_T) - 1
EC = SF.end_card(WHICH)
CAM = SF.CAM
def stage_at(i, t, fit=False):
    fn = EC if i == len(BEATS) else BEATS[i]; lt = 5.0 if i == len(BEATS) else t
    cam = kit.cam_at(CAM, (5.0 if i == len(BEATS) else t), 10) if i in (0, len(BEATS)) else (MX, MY, 1.0)   # round 2: no sway after frame one
    return stage(fn, lt, cam, None, fit)
def frame(t, fit=False, captions=True):
    starts = BEATS_T[:-1] + [T_END]; i = max(j for j, s in enumerate(starts) if t >= s or j == 0)
    nxt = starts[i + 1] if i + 1 < len(starts) else None
    if nxt is not None and t >= nxt - TR_:
        p = (t - (nxt - TR_)) / TR_; A_ = stage_at(i, t); B_ = stage_at(i + 1, nxt)
        out = np.ascontiguousarray(TRN.paper_slide(A_, B_, p, (0, 1))); items = [] if fit else None; logo = 1.0
    else:
        r = stage_at(i, t, fit); out, items = (r if fit else (r, None)); logo = 1.0
    out = kit.finish(out, logo, items)
    s = caption_at(t) if captions else None
    if s: out = draw_caption(out, s, items)
    return (out, items) if fit else out

# ---------------- checks ----------------
HUDN = None
CENTRED = {"A": {g(FG.P) + " in an average easy-access account"}, "B": {"AFTER A YEAR OF INTEREST"},
           "C": {"£20", "trolley", "10 YEARS LATER", "WHAT IT BUYS, IN TODAY'S MONEY", "£14.18", "at 3.5% a year"}}[WHICH] | {LBL}
def band2(items):
    """Largest vertical gap (y 290-1340) with no text or picture in it. Cards do not count as content (QA round 1): a blank card is empty."""
    hud = kit.hud(); bs = [b for k, b, n in items if k in "ti" and n not in ("logo", "disclaimer", hud[5]) and b[3] > 290 and b[1] < 1340 and b[1] < 1345]
    bs = [b for b in bs if not (b[1] >= 1345)]; ys = sorted((max(290, b[1]), min(1340, b[3])) for b in bs if b[1] < 1340); gap = 0; cur = 290; at = 290
    for y0, y1 in ys:
        if y0 - cur > gap: gap, at = y0 - cur, cur
        cur = max(cur, y1)
    if 1340 - cur > gap: gap, at = 1340 - cur, cur
    return round(gap), round(at)
def blocks(items):
    """Centre x of every block designed to sit on x 540: explicit block records plus the named centred texts and pictures."""
    out = {}
    for k, b, n in items:
        if k == "b" or (k in "ti" and n in CENTRED): out[n if k == "b" else ("text " if k == "t" else "picture ") + n] = round((b[0] + b[2]) / 2, 1)
    return out
def in_transition(t): return any(s0 - TR_ <= t < s0 for s0 in BEATS_T[1:])
def checks(step=.1, times=None):
    bad = {}; n = 0; gaps1, gaps2, txts, cen = [], [], set(), {}
    ts_ = times if times is not None else [round(i * step, 3) for i in range(int(TOTAL / step) + 1) if i * step < TOTAL]
    for t in ts_:
        out, items = frame(t, True); n += 1
        for s_, why in kit.fit_items(items): bad.setdefault((s_, why), round(t, 2))
        txts |= {s_ for k_, b_, s_ in items if k_ == "t" and s_}
        if in_transition(t) or t >= T_END: continue
        gp = band2(items) + (round(t, 2),)
        if t < BEATS_T[1]: gaps1.append(gp)
        else:
            gaps2.append(gp)
            for k_, v in blocks(items).items(): lo, hi = cen.get(k_, (v, v)); cen[k_] = (min(lo, v), max(hi, v))
    off = {k_: v for k_, v in cen.items() if abs(v[0] - CX) > 2 or abs(v[1] - CX) > 2}
    return dict(samples=n, problems=[f"{s_!r} {why} @{tt}s" for (s_, why), tt in sorted(bad.items(), key=lambda kv: kv[1])],
                empty_band_after_frame_one_px=max(gaps2) if gaps2 else None, empty_band_scene1_px=max(gaps1) if gaps1 else None,
                block_centres_after_frame_one=cen, blocks_off_540_by_more_than_2px=off, texts=sorted(txts))
def scene1_blocks(step=.1):
    """Round 2b (Darran 14:20): scene 1 keeps the approved frame-one camera sway; measure its true block-centre range on every frame."""
    names = {"A": [["WHAT £10,000 IN SAVINGS"], ["BUYS AFTER 10 YEARS"], ["£9,101"], ["BALANCE: £12,838"], [LBL]],
             "B": [["EARNED", "£253,", "STILL"], ["£97 SHORT"], ["AFTER A YEAR OF INTEREST"], [LBL]],
             "C": [["£14.18"], ["10 YEARS LATER"], ["WHAT IT BUYS, IN TODAY'S MONEY", "WHAT", "IT", "BUYS,", "IN", "TODAY'S", "MONEY"], ["at 3.5% a year"], [LBL]]}[WHICH]
    lo, hi = 1e9, -1e9; t = 3.0                                   # from 3.0 s (all frame-one animation landed) to the first slide
    while t < BEATS_T[1] - TR_:
        _, items = frame(t, True)
        for grp in names:
            bs = [b for k, b, n in items if k in "ti" and n in grp]
            if bs: c = (min(b[0] for b in bs) + max(b[2] for b in bs)) / 2; lo, hi = min(lo, c), max(hi, c)
        t = round(t + step, 3)
    assert 530 <= lo and hi <= 550, (lo, hi)                      # accepted range (Darran 15 Dec 14:20: 535.0-545.4 px) plus the sway's own margin
    return [round(lo, 1), round(hi, 1)]
def frame_one_blocks():
    """Frame-one blocks (approved stills; the camera sway of the approved stills applies) at 0.0, 1.0, 1.5, 3.0 s."""
    names = {"A": [["WHAT £10,000 IN SAVINGS"], ["BUYS AFTER 10 YEARS"], ["£9,101"], ["BALANCE: £12,838"], [LBL]],
             "B": [["EARNED", "£253,", "STILL"], ["£97 SHORT"], ["AFTER A YEAR OF INTEREST"], ["Interest earned", "calculator"], [LBL]],
             "C": [["£14.18"], ["10 YEARS LATER"], ["WHAT IT BUYS, IN TODAY'S MONEY", "WHAT", "IT", "BUYS,", "IN", "TODAY'S", "MONEY"], ["at 3.5% a year"], [LBL]]}[WHICH]
    out = {}
    for t in (0.0, 1.0, 1.5, 3.0):
        _, items = frame(t, True)
        for grp in names:
            bs = [b for k, b, n in items if k in "ti" and n in grp]
            if bs: out.setdefault(" + ".join(grp[:3]), []).append(round((min(b[0] for b in bs) + max(b[2] for b in bs)) / 2, 1))
    return out
def ring_clearance(t):
    """B: smallest distance (px) from the orange ring stroke to the dark ink of "£97 SHORT", measured on the frame."""
    import cv2
    out = frame(t, captions=False); bx = [b for k, b, n in frame(t, True)[1] if k == "b" and n == "£97 SHORT"][0]
    x0, y0, x1, y1 = int(bx[0] - 120), int(max(bx[1] - 110, 792)), int(bx[2] + 120), int(min(bx[3] + 100, 1060)); reg = out[y0:y1, x0:x1].astype(int)
    gx0, gy0, gx1, gy1 = int(bx[0] - 6 - x0), int(bx[1] - 6 - y0), int(bx[2] + 6 - x0), int(bx[3] + 12 - y0)
    ink = np.zeros(reg.shape[:2], np.uint8); ink[gy0:gy1, gx0:gx1] = (reg[gy0:gy1, gx0:gx1].sum(axis=2) < 200); ring = (reg[:, :, 0] > 170) & (reg[:, :, 2] < 140) & (reg[:, :, 0] - reg[:, :, 2] > 70)
    dt = cv2.distanceTransform(1 - ink, cv2.DIST_L2, 5); return round(float(dt[ring].min()), 1), int(ring.sum())
def pacing_table():
    return [dict(transition=f"scene {i + 1} -> {'end card' if i == len(TRANS) - 1 else 'scene ' + str(i + 2)}", last_word_end=round(tr["last_word_end"], 2),
                 slide_start=round(tr["slide_start"], 2), slide_end=round(tr["slide_end"], 2), dwell_s=tr["dwell"],
                 next_first_word=round(tr["next_first_word"], 2) if tr["next_first_word"] else None) for i, tr in enumerate(TRANS)]
def still_times():
    st = {"f1_0.0": 0.0, "f1_1.0": 1.0, "f1_1.5": 1.5, "f1_3.0": 3.0}
    for i, tr in enumerate(TRANS):
        st[f"tr{i + 1}_before"] = round(tr["slide_start"] - 1 / 30, 3); st[f"tr{i + 1}_after"] = round(tr["slide_end"] + 1 / 30, 3)
    t = 4.0
    while t < T_END - .2:
        if not in_transition(t): st[f"every2s_{t:.1f}"] = round(t, 2)
        t += 2.0
    for n_, tc, _ in CUES: st["cue_" + re.sub(r"[^A-Za-z0-9]+", "_", n_)[:28]] = round(tc + .7, 2)
    st["endcard"] = round(T_END + 1.0, 2); return dict(sorted(st.items(), key=lambda kv: kv[1]))
ALLOWED = {"General information, not financial advice", LBL, "Example", "Real, standing target", "AFTER A YEAR OF INTEREST", "Interest earned", "£253",
           "Balance after a year", "£10,253", "Same goods now cost", "£10,350", "£97 SHORT", "Prices rising", "3.5% a year", "Interest rate", "2.53%",
           "£10,000 in an average easy-access account", "WHAT £10,000 IN SAVINGS", "BUYS AFTER 10 YEARS", "£9,101", "BALANCE: £12,838",
           "EARNED £253, STILL", "short of where", "you started", "PEOPLE SAY", "A £20 NOTE IS", "ALWAYS WORTH £20", "MYTH", "10 YEARS LATER",
           "WHAT IT BUYS, IN TODAY'S MONEY", "£14.18", "at 3.5% a year", "£20", "Our example: 3.5%", "Bank of England target: 2%"}
ALLOWED |= {w for x in ("EARNED £253, STILL", "WHAT IT BUYS, IN TODAY'S MONEY") for w in x.split()} | {"Example: prices up 3.5%"}
def pacing():
    """Times at which something new lands (cues, slides) and the longest spell with nothing new, per Short (end card excluded)."""
    V.COLLECT = []
    for i, fn in enumerate(BEATS):
        base = Image.new("RGB", (CW, CH), PAPER); fn(base, ImageDraw.Draw(base), 9999.0, (MX, MY, 1))
    ev = sorted({round(e[0], 2) for e in V.COLLECT + [(x, None, 0) for x in DEV] if 0 <= e[0] < T_END}); V.COLLECT = None
    ev = sorted(set(ev) | {round(x, 2) for x in BEATS_T[1:-1]}); pts = [0.0] + ev + [T_END]
    gaps = [(round(b - a, 2), a) for a, b in zip(pts, pts[1:])]; return ev, max(gaps)

# ---------------- audio ----------------
VOL = dict(whoosh=.5, pop=.40, ticks=.4, chime=.55, marker=.5, slide=.45)
def sfx_events():
    V.COLLECT = []; ev = []
    for i, fn in enumerate(BEATS):
        V.COLLECT = []; base = Image.new("RGB", (CW, CH), PAPER); fn(base, ImageDraw.Draw(base), 9999.0, (MX, MY, 1))
        a_, b_ = BEATS_T[i], BEATS_T[i + 1]
        ev += [(t0, nm, dd) for t0, nm, dd in V.COLLECT if nm in VOL and a_ - .05 <= t0 < b_ - .3]
    V.COLLECT = None; ev += [(s0 - TR_ * .55, "whoosh", 0) for s0 in BEATS_T[1:]]; ev.sort(); out = []
    for e in ev:
        if not any(e[1] == o[1] and abs(e[0] - o[0]) < dict(marker=.5, slide=.4).get(e[1], .25) for o in out): out.append(e)
    return out
def seg_loudness(f, a, b):
    e = run(["ffmpeg", "-hide_banner", "-nostats", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", f, "-af", "ebur128", "-f", "null", "-"]).stderr
    return float(re.search(r"I:\s+(-?[0-9.]+) LUFS", e[e.rindex("Summary:"):]).group(1))
def mix_audio():
    hs = os.path.join(KIT_DIR, "sfx"); sd = WORK
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{hs}/whoosh.mp3", "-af", "atrim=0.08:0.62,asetpts=PTS-STARTPTS,atempo=1.9,highpass=f=2400,lowpass=f=9000,afade=t=in:d=0.03,afade=t=out:st=0.16:d=0.12,volume=1.6", f"{sd}/marker.wav"])
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{hs}/whoosh.mp3", "-af", "atempo=0.7,highpass=f=300,lowpass=f=1500,afade=t=in:d=0.08,afade=t=out:st=0.5:d=0.5,volume=1.2", f"{sd}/slide.wav"])
    src = lambda nm: f"{sd}/{nm}.wav" if nm in ("marker", "slide") else f"{hs}/{nm}.mp3"
    ev = sfx_events(); ins, filt, lab = [], [], []
    for j, (tt, nm, dd) in enumerate(ev):
        ins += ["-i", src(nm)]; ms = int(max(0, tt) * 1000)
        filt.append(f"[{j}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={ms}|{ms},volume={VOL[nm]}[s{j}]"); lab.append(f"[s{j}]")
    filt.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0,apad=whole_dur={TOTAL:.2f}[out]")
    open(f"{sd}/sfx_filter.txt", "w").write(";".join(filt))
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex_script", f"{sd}/sfx_filter.txt", "-map", "[out]", "-t", f"{TOTAL:.2f}", f"{sd}/sfx.wav"])
    lev = [seg_loudness(s["file"], s["a"], s["b"]) for s in SEGS]; REF = -20.0                # every voice segment levelled to one loudness
    ins, filt, lab = [], [], []
    for i, s in enumerate(SEGS):
        ins += ["-ss", f"{s['a']:.3f}", "-to", f"{s['b']:.3f}", "-i", s["file"]]; ms = int(round(OFF[i] * 1000)); L = s["b"] - s["a"]
        filt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={REF - lev[i]:.2f}dB,afade=t=in:d=0.03,afade=t=out:st={L - .05:.3f}:d=0.05,adelay={ms}|{ms}[c{i}]"); lab.append(f"[c{i}]")
    n = len(SEGS); ins += ["-stream_loop", "-1", "-i", f"{hs}/music.mp3", "-i", f"{sd}/sfx.wav"]
    filt.append("".join(lab) + f"amix=inputs={n}:normalize=0,apad=whole_dur={TOTAL:.2f},asplit=2[v1][v2]")
    filt.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{TOTAL:.2f},asetpts=PTS-STARTPTS,volume=0.12,afade=t=in:d=1,afade=t=out:st={TOTAL - 1.2:.2f}:d=1.2[m]")
    filt.append("[m][v2]sidechaincompress=threshold=0.02:ratio=10:attack=30:release=600[duck]")
    filt.append(f"[v1][duck][{n + 1}:a]amix=inputs=3:normalize=0,atrim=0:{TOTAL:.2f}[o]")
    raw = f"{sd}/premix.wav"
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(filt), "-map", "[o]", "-ar", "48000", raw])
    e = run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"]).stderr
    m = json.loads(e[e.rindex("{"):e.rindex("}") + 1])
    ln = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    fin = f"{sd}/final.wav"
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", f"{ln},aresample=192000,alimiter=limit=0.79:attack=1:release=60:level=false,aresample=48000", "-ar", "48000", fin])
    from collections import Counter
    return fin, dict(effects=len(ev), by_kind=dict(Counter(x[1] for x in ev)), voice_segment_LUFS_before=[round(x, 1) for x in lev], voice_level_LUFS=REF)
def voice_stem():
    """Voice only, as placed and levelled in the mix (for measuring the dwell and the joins)."""
    lev = [seg_loudness(x["file"], x["a"], x["b"]) for x in SEGS]; ins, filt, lab = [], [], []
    for i, x in enumerate(SEGS):
        ins += ["-ss", f"{x['a']:.3f}", "-to", f"{x['b']:.3f}", "-i", x["file"]]; ms = int(round(OFF[i] * 1000)); L = x["b"] - x["a"]
        filt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=mono,volume={-20.0 - lev[i]:.2f}dB,afade=t=in:d=0.03,afade=t=out:st={L - .05:.3f}:d=0.05,adelay={ms}[c{i}]"); lab.append(f"[c{i}]")
    filt.append("".join(lab) + f"amix=inputs={len(SEGS)}:normalize=0,apad=whole_dur={TOTAL:.2f}[o]"); out = os.path.join(WORK, "voice_stem.wav")
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(filt), "-map", "[o]", "-t", f"{TOTAL:.2f}", out]); return out
def dwell_measured():
    """SHORTS-4 measured on the placed voice: last sound (-50 dB) before each slide, slide start, dwell; plus the largest sample step at each join."""
    st = voice_stem(); e = run(["ffmpeg", "-hide_banner", "-i", st, "-af", "silencedetect=noise=-50dB:d=0.15", "-f", "null", "-"]).stderr
    ss = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", e)]; rows = []
    for i, tr in enumerate(TRANS):
        last = max(x for x in ss if x <= tr["slide_start"] + .01); rows.append(dict(transition=pacing_table()[i]["transition"], last_sound_end=round(last, 3),
                                                                                  slide_start=round(tr["slide_start"], 3), dwell_s=round(tr["slide_start"] - last, 3)))
    import wave
    w = wave.open(st); n = w.getnframes(); a = np.frombuffer(w.readframes(n), np.int16).astype(np.float32) / 32768; sr = w.getframerate()
    steps = []
    for i, x in enumerate(SEGS):
        for tt in (OFF[i], OFF[i] + x["b"] - x["a"]):
            j = int(tt * sr); seg = a[max(0, j - 960): j + 960]; steps.append(round(float(np.abs(np.diff(seg)).max()) if len(seg) > 2 else 0.0, 4))
    return rows, max(steps)
KIT_DIR = os.environ.get("FF_KIT", os.path.join(os.path.dirname(EP), "house-style"))

def ts(x): ms = int(round(x * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
def srt():
    rows = [(a_, b_, s_) for a_, b_, s_ in CAPROWS] + [(T_END, TOTAL, DISCLOSURE)]
    open(OUTS, "w").write("\n".join(f"{i}\n{ts(a_)} --> {ts(b_)}\n{s_}\n" for i, (a_, b_, s_) in enumerate(rows, 1)))
    txt = re.sub(r"\s+", " ", " ".join(b.split("\n", 2)[2] for b in open(OUTS).read().strip().split("\n\n")))
    assert txt == " ".join(s["text"] for s in SEGS) + " " + DISCLOSURE; return len(rows)
def _chunk(args):
    j, f0, f1 = args; p = os.path.join(WORK, f"v{j:02d}.mp4")
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-threads", "1", "-pix_fmt", "yuv420p", p], stdin=subprocess.PIPE)
    for f in range(f0, f1): pr.stdin.write(np.ascontiguousarray(frame(f / FPS)).tobytes())
    pr.stdin.close(); pr.wait(); return p
def render():
    from multiprocessing import Pool
    nf = int(round(TOTAL * FPS)); NC = 6; parts = [(j, nf * j // NC, nf * (j + 1) // NC) for j in range(NC)]
    with Pool(2) as pool: segs = pool.map(_chunk, parts, chunksize=1)
    lst = os.path.join(WORK, "list.txt"); open(lst, "w").write("".join(f"file '{x}'\n" for x in segs))
    silent = os.path.join(WORK, "silent.mp4"); subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent])
    fin, mrep = mix_audio()
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", fin, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                           "-ar", "48000", "-t", f"{TOTAL:.2f}", "-movflags", "+faststart", OUTV])
    return mrep
def measure():
    rep = {}; d_ = dur(OUTV); rep["duration_s"] = round(d_, 2)
    pr = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-of", "json", OUTV]).stdout)["streams"]
    v = [s for s in pr if s["codec_type"] == "video"][0]; a = [s for s in pr if s["codec_type"] == "audio"][0]
    rep["video"] = f"{v['codec_name']} {v['width']}x{v['height']} {v['r_frame_rate']} {v['pix_fmt']}"; rep["audio"] = f"{a['codec_name']} {a['sample_rate']} Hz {a['channels']} ch"
    e = run(["ffmpeg", "-hide_banner", "-nostats", "-i", OUTV, "-filter_complex", "ebur128=peak=true", "-f", "null", "-"]).stderr; tail = e[e.rindex("Summary:"):]
    rep["loudness_LUFS"] = float(re.search(r"I:\s+(-?[0-9.]+) LUFS", tail).group(1)); rep["true_peak_dBTP"] = float(re.search(r"Peak:\s+(-?[0-9.]+) dBFS", tail).group(1))
    ps = {}                                       # approved stills against the render (region above the caption band)
    for nm, t in [("t0.0s", 0.0), ("t1.0s", 1.0), ("t1.5s", 1.5), ("t3.0s", 3.0), ("endcard", T_END + 1.0)]:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", OUTV, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        fr = np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.float32)[:1340]
        st = np.asarray(Image.open(os.path.join(SHD, "stills", f"e05_short{WHICH}_{nm}.jpg")), np.float32)[:1340]
        ps[nm] = round(10 * math.log10(255 ** 2 / max(((fr - st) ** 2).mean(), 1e-9)), 1)
    rep["approved_stills_vs_render_psnr_dB"] = ps; return rep

def plan():
    return dict(total_s=TOTAL, end_card_s=ECD, beats=BEATS_T, segments=[dict(key=s["key"], src=f"{s['a']:.2f}-{s['b']:.2f}", at=round(OFF[i], 2), len=round(s["b"] - s["a"], 2), text=s["text"]) for i, s in enumerate(SEGS)],
                cues=[(n, round(t_, 2), w_ and round(cue(w_), 2)) for n, t_, w_ in CUES], captions=len(CAPROWS) + 1, logo_box=[round(x, 1) for x in kit.hud()[2]])
def sheet(path, times):
    ims = [Image.fromarray(frame(t)).resize((270, 480), Image.LANCZOS) for t in times]; cols = min(6, len(ims)); rows_ = (len(ims) + cols - 1) // cols
    sh = Image.new("RGB", (270 * cols, 480 * rows_), INK); dd = ImageDraw.Draw(sh)
    for j, im in enumerate(ims): sh.paste(im, (270 * (j % cols), 480 * (j // cols))); dd.text((270 * (j % cols) + 6, 480 * (j // cols) + 4), f"{times[j]:.2f}s", fill=(255, 60, 60))
    sh.save(path, quality=88); return path
if __name__ == "__main__":
    m = (sys.argv[2:] or ["plan"])[0]
    if m == "plan": print(json.dumps(plan(), indent=1, ensure_ascii=False))
    elif m == "check":
        c = checks(); ev, mx = pacing(); c["unlisted_texts"] = [s_ for s_ in c.pop("texts") if s_ not in ALLOWED and s_ not in {r[2] for r in CAPROWS} and s_ not in DISCLOSURE and s_ not in SF.NEXT[WHICH] and s_ not in " ".join(SF.wrap(DISCLOSURE, 40, "sb", 640))]
        c["longest_spell_without_development_s"] = mx; print(json.dumps(c, indent=1, ensure_ascii=False))
    elif m == "stills":
        od = os.path.join(SHD, "stills_r2"); os.makedirs(od, exist_ok=True); st = still_times(); rows_ = []
        for n_, t in st.items():
            fr = frame(t); pth = os.path.join(od, f"e05_short{WHICH}_{n_}_t{t:05.2f}s.jpg"); Image.fromarray(fr).save(pth, quality=92)
            _, items = frame(t, True); rows_.append(dict(still=os.path.basename(pth), t=t, fit_problems=len(kit.fit_items(items)), empty_band_px=band2(items)[0] if not in_transition(t) and t < T_END else None))
        ims = [Image.open(os.path.join(od, r["still"])).resize((216, 384), Image.LANCZOS) for r in rows_]; cols = 8; rr = (len(ims) + cols - 1) // cols
        sh = Image.new("RGB", (216 * cols, 384 * rr), INK); dd = ImageDraw.Draw(sh)
        for j, im in enumerate(ims): sh.paste(im, (216 * (j % cols), 384 * (j // cols))); dd.text((216 * (j % cols) + 4, 384 * (j // cols) + 3), f"{rows_[j]['t']:.2f}s", fill=(255, 60, 60))
        sh.save(os.path.join(od, f"e05_short{WHICH}_r2_sheet.jpg"), quality=86)
        c = checks(); ev, mx = pacing()
        c["unlisted_texts"] = [s_ for s_ in c.pop("texts") if s_ not in ALLOWED and s_ not in {r[2] for r in CAPROWS} and s_ not in DISCLOSURE and s_ not in SF.NEXT[WHICH]]
        rep = dict(short=WHICH, total_s=TOTAL, end_card_s=ECD, beats=BEATS_T, pacing_SHORTS4=pacing_table(), stills=rows_, checks_every_0_1s=c,
                   longest_spell_without_development_s=mx, frame_one_block_centres=frame_one_blocks(), logo_box=[round(x, 1) for x in kit.hud()[2]],
                   cues=[(n_, round(t_, 2), w_ and round(cue(w_), 2)) for n_, t_, w_ in CUES], captions=[[round(a_, 2), round(b_, 2), s_] for a_, b_, s_ in CAPROWS],
                   segments=plan()["segments"])
        if WHICH == "B": rep["ring_clearance_px_at"] = {f"{t:.2f}": ring_clearance(t) for t in (T_RING + .7, T_END - .6)}
        json.dump(rep, open(os.path.join(od, f"e05_short{WHICH}_r2_stills_checks.json"), "w"), indent=1, ensure_ascii=False)
        print(json.dumps({k_: rep[k_] for k_ in ("total_s", "pacing_SHORTS4", "longest_spell_without_development_s", "frame_one_block_centres")}, ensure_ascii=False))
        print(json.dumps({k_: v for k_, v in c.items()}, ensure_ascii=False)); print(rep.get("ring_clearance_px_at"))
    elif m == "sheet":
        ts_ = [0.0, 1.0, 1.5, 3.0] + [x for b in BEATS_T[1:-1] for x in (b + .3,)] + [c_[1] + .6 for c_ in CUES[1:]] + [T_END + 1.0]
        print(sheet(os.path.join(WORK, "sheet.jpg"), sorted(set(round(x, 2) for x in ts_))))
    elif m == "render":
        c = checks(); assert not c["problems"], c["problems"]; ev, mx = pacing()
        mrep = render(); n = srt(); rep = measure(); rep.update(mrep); rep.update(plan()); rep["caption_cues_incl_disclosure"] = n
        rep["fit_check"] = dict(samples=c["samples"], problems=0)
        rep["longest_spell_without_development_s"] = mx; rep["pacing_SHORTS4"] = pacing_table(); dm, js = dwell_measured()
        rep["dwell_measured_on_placed_voice"] = dm; rep["join_max_sample_step"] = js; rep["scene1_block_centres_px"] = scene1_blocks()
        rep["empty_band_after_scene1_px"] = c["empty_band_after_frame_one_px"]; rep["blocks_off_540_by_more_than_2px"] = c["blocks_off_540_by_more_than_2px"]
        rep.pop("largest_empty_band_px", None); rep.pop("content_centre_px", None)
        json.dump(rep, open(os.path.join(SHD, f"e05_short{WHICH}_checks.json"), "w"), indent=1, ensure_ascii=False); print(json.dumps(rep, indent=1, ensure_ascii=False))
