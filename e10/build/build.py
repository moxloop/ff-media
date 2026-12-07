"""Figures Forward E10 "Fixed or variable: who wins when rates move?" -- full episode build.
Built from the hub tab 'Script: E10 fixed or variable' (rev 41, approved by Darran in chat 30 Nov 2026 19:37) on the
house-style kit (branch house-style, commit 8f07f90; set FF_KIT to its house-style/ folder). The kit is imported
unchanged; everything episode-specific lives here.

python3 build.py preview t1 t2 ...   contact sheet of frames (out/preview_N.jpg)
python3 build.py check                fit check every 0.25 s, camera applied (must PASS before render)
python3 build.py render               frames -> seg/cNN.mp4 (2 processes)
python3 build.py mix                  effects track, voice, ducked music, loudness -> out/e10_full.mp4
python3 build.py sheet                contact sheet, one late frame per shot
python3 build.py cues                 timeline.json and the cue report
"""
import os, sys, json, math, re, subprocess, time
sys.dont_write_bytecode = True
BD = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(BD)
KIT = os.environ.get("FF_KIT", "/home/claude/kit/house-style")
sys.path.insert(0, os.path.join(KIT, "components")); sys.path.insert(0, BD)
from kit import *                                         # noqa: F401,F403  (vlib helpers, camera, stage, HUD, fit rules)
import kit, comparisons, reveals, endcards, transitions as TR
import figures as FG
from PIL import Image, ImageDraw
import numpy as np, cv2

AUD_DIR = os.path.join(EP, "audio"); OUT = os.path.join(EP, "out"); SEG = os.path.join(BD, "seg")
os.makedirs(OUT, exist_ok=True); os.makedirs(SEG, exist_ok=True)
LEAD, HOLD, STING, ENDC, TRD = .3, 1.2, 2.6, 12.0, .8

# ---------------------------------------------------------------- narration, audio and word timing
NARR = json.load(open(os.path.join(BD, "narration.json")))
VOICED = ["s01", "s03", "s04", "s05", "s06", "s07", "s08", "s09", "s10", "s11", "s12", "s13", "s14", "s15", "s16"]
TEXT = {k: NARR[str(int(k[1:]))]["text"] for k in VOICED}
WC = {1: 90, 3: 54, 4: 127, 5: 94, 6: 123, 7: 112, 8: 114, 9: 100, 10: 124, 11: 83, 12: 16, 13: 83, 14: 85, 15: 95, 16: 23}
for k in VOICED: assert len(TEXT[k].split()) == WC[int(k[1:])], k                 # same words as the script's narration check
assert sum(WC.values()) == 1323 and not any(re.search(r"[0-9£%]", t) for t in TEXT.values())
def _run(a): return subprocess.run(a, capture_output=True, text=True)
def probe():
    p = os.path.join(SEG, "probe.json")
    if os.path.exists(p): return json.load(open(p))
    out = {}
    for k in VOICED:
        f = os.path.join(AUD_DIR, k + ".mp3"); d = float(_run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).stdout)
        e = _run(["ffmpeg", "-hide_banner", "-i", f, "-af", "silencedetect=noise=-38dB:d=0.18", "-f", "null", "-"]).stderr
        st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", e)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", e)]
        out[k] = dict(dur=d, sil=list(zip(st, en + [d] * (len(st) - len(en)))))
    json.dump(out, open(p, "w")); return out
PROBE = probe(); AUD = {k: PROBE[k]["dur"] for k in VOICED}
def _norm(w): return re.sub(r"[^a-z0-9']", "", w.lower().replace("\u2019", "'"))
def _align(k):
    """Word start times (same method as the house-style reference library): speech runs between detected pauses are
    matched to runs of words, preferring punctuation breaks; words inside a run are spaced by character count."""
    raw = TEXT[k].replace("-", " ").split(); words = [(_norm(w), w[-1] in ".,:?") for w in raw if _norm(w)]
    d = AUD[k]; sil = [s for s in PROBE[k]["sil"] if s[1] - s[0] > .05]; runs = []; t = 0.0
    for a, b in sil:
        if a - t > .12: runs.append((t, a))
        t = b
    if d - t > .12: runs.append((t, d))
    n, m = len(words), len(runs); ch = [len(w) + 1.5 for w, _ in words]; cum = [0]
    for c in ch: cum.append(cum[-1] + c)
    rate = sum(b - a for a, b in runs) / cum[-1]; INF = 1e18
    best = [[INF] * (n + 1) for _ in range(m + 1)]; bk = [[0] * (n + 1) for _ in range(m + 1)]; best[0][0] = 0
    for j in range(1, m + 1):
        rd = runs[j - 1][1] - runs[j - 1][0]
        for e in range(j, n + 1):
            pen = 0 if (e == n or words[e - 1][1]) else .6
            for s0 in range(j - 1, e):
                if best[j - 1][s0] >= INF: continue
                c = best[j - 1][s0] + (rd - rate * (cum[e] - cum[s0])) ** 2 + pen
                if c < best[j][e]: best[j][e] = c; bk[j][e] = s0
    times = [0.0] * n; e = n
    for j in range(m, 0, -1):
        s0 = bk[j][e]; a, b = runs[j - 1]; tot = cum[e] - cum[s0]
        for i in range(s0, e): times[i] = a + (b - a) * (cum[i] - cum[s0]) / tot
        e = s0
    return [w for w, _ in words], times
ALIGN = {k: _align(k) for k in VOICED}
def Wt(k, phrase, nth=1):
    """Scene-local time at which `phrase` starts being spoken (LEAD included)."""
    ws, ts = ALIGN[k]; ph = [_norm(w) for w in phrase.replace("-", " ").split()]; c = 0
    for i in range(len(ws) - len(ph) + 1):
        if ws[i:i + len(ph)] == ph:
            c += 1
            if c == nth: return LEAD + ts[i]
    raise KeyError(f"{k}: {phrase!r} not in the narration")
def We(k, phrase, nth=1):
    """Scene-local time at which `phrase` has been spoken (start of the word after it, or the clip end)."""
    ws, ts = ALIGN[k]; ph = [_norm(w) for w in phrase.replace("-", " ").split()]; c = 0
    for i in range(len(ws) - len(ph) + 1):
        if ws[i:i + len(ph)] == ph:
            c += 1
            if c == nth: j = i + len(ph); return LEAD + (ts[j] if j < len(ts) else AUD[k])
    raise KeyError(f"{k}: {phrase!r} not in the narration")
def C(k): return lambda ph, n=1: Wt(k, ph, n)

# ---------------------------------------------------------------- figures (all on-screen figures come from here)
g = FG.gbp
FIXP, TRKP, GAP, SAVE0 = g(FG.FIX_PAY, 2), g(FG.TRK_PAY, 2), g(FG.GAP, 2), g(FG.SAVE0)
assert (FIXP, TRKP, GAP, SAVE0) == ("£1,284.94", "£1,132.20", "£152.74", "£3,666")
RATE_F, RATE_T = f"{FG.FIX * 100:.2f}%", f"{FG.TRK * 100:.2f}%"; assert (RATE_F, RATE_T) == ("5.97%", "4.68%")
BANK = f"{FG.BANK * 100:.2f}%"; MARGIN = f"{(FG.TRK - FG.BANK) * 100:.2f}"; assert (BANK, MARGIN) == ("4.00%", "0.68")
RGAP = f"{(FG.FIX - FG.TRK) * 100:.1f}"; assert RGAP == "1.3"
AH = {d: round(a) for d, a in FG.AHEAD.items()}; PAYS = {d: g(v, 2) for d, v in FG.PAYS.items()}
AHEAD1 = g(AH[.01]); assert AHEAD1 == "£1,583"
BE = f"{FG.BE7:.2f}"; BE13 = f"{FG.BE13:.2f}"; PEQ = f"{FG.PEQ:.2f}"; assert (BE, BE13, PEQ) == ("1.73", "2.59", "1.31")
HEAD = g(FG.HEAD, 2); WORST = g(FG.WORST, 2); SWING = g(FG.SWING, 2); LO, HI = g(FG.LO, 2), g(FG.HI, 2)
assert (HEAD, WORST, SWING, LO, HI) == ("£916.44", "£84.22", "£346.80", "£1,022.36", "£1,369.16")
ERC, FB12 = g(FG.ERC, 2), g(FG.FB12, 2); assert (ERC, FB12) == ("£3,928.48", "£196,423.95")
assert round(FG.STEPS) == 7 and FG.STEPS < 7
P0 = g(FG.P); assert P0 == "£200,000"
SHOWN = []                                               # every on-screen string with a figure, collected for the report
def S_(s): SHOWN.append(s); return s

# ---------------------------------------------------------------- labels (LABEL-RATES and the illustration label)
LBL_RATES, LBL_ILL = "Example figures, not today's rates", "Illustration, not real returns"
_LB = {}
def label_sprite(txt):
    if txt not in _LB:
        fo = font("sb", 22); tl = int(fo.getlength(txt)); w2, h2 = tl + 32, 44
        b = panel_sprite(w2, h2, CARD, 79).copy(); ImageDraw.Draw(b).text((PAD + w2 / 2, PAD + h2 / 2), txt, font=fo, fill=MUTED, anchor="mm")
        box = (44, H - 26 - h2, 44 + w2, H - 26); tb = ImageDraw.Draw(b).textbbox((PAD + w2 / 2, PAD + h2 / 2), txt, font=fo, anchor="mm")
        tbox = (box[0] + tb[0] - PAD, box[1] + tb[1] - PAD, box[0] + tb[2] - PAD, box[1] + tb[3] - PAD)
        arr = np.asarray(b, np.float32); _LB[txt] = ((box[0] - PAD, box[1] - PAD, arr[:, :, :3], arr[:, :, 3:] / 255), box, tbox)
    return _LB[txt]

# ---------------------------------------------------------------- small drawing helpers
ROLE = {"o": ORANGE, "b": BLUE, "g": GREEN, "n": INK, "k": KRAFT}
def fg_(role): return CARD if role in ("b", "n") else INK
def cap(f, size): bb = F(f, size).getbbox("H0"); return (bb[3] - bb[1]) / S
def fit_size(s, size, f, maxw): return size if tw(s, size, f) <= maxw else size * maxw / tw(s, size, f)
def halo(d, x, y, s, size, f, fill, anchor="mm", a=1.0, on=CARD, w=4):
    if a <= .03 or not s: return
    fo = F(f, size); xy = (X(x), X(y)); d.text(xy, s, font=fo, fill=mix(on, fill, a), anchor=anchor, stroke_width=int(w * S), stroke_fill=on)
    rec("t", V._unS(d.textbbox(xy, s, font=fo, anchor=anchor)), s)
def lines(d, lt, x, y, s, size, t0, maxw, fill=INK, on=PAPER, anchor="la", gap=.95):
    ls = wrap(s, size, "c", maxw)
    for i, ln in enumerate(ls): note(d, lt, x, y + i * size * gap, ln, size, t0 + i * .12, fill, on, anchor)
    return len(ls)
def write_on(s, lt, t0, cps=30):
    return s[:int(math.ceil(len(s) * clamp((lt - t0) * cps / max(1, len(s)))))] if lt > t0 else ""
def tickmark(d, x, y, p, col=INK, w=7, k=1.0, seed=31): stroke(d, [(x - 15 * k, y - 13 * k), (x, y), (x + 30 * k, y - 36 * k)], p, col, w, seed, .6)
def bump(lt, t0, d=.7):
    u = (lt - t0) / d; return math.sin(math.pi * u) if 0 < u < 1 else 0.0
def pulse(lt, ts, amp=.07, d=.7): return 1 + amp * sum(bump(lt, t, d) for t in ts)            # QA r1 2-8: movement on an item as it is spoken again
def hop(lt, ts, h=18, d=.6): return -h * sum(bump(lt, t, d) for t in ts)
def camseq(start, moves, L, drift=.012):
    """Camera beats (QA r1 2-8, design standard: pull out / reframe to each point as it is spoken). moves: (cue, x, y, z[, secs])."""
    ks = [start]
    for mv in moves:
        t, x, y, z = mv[:4]; sec = mv[4] if len(mv) > 4 else 1.0
        if t > ks[-1][0]: ks.append((t,) + tuple(ks[-1][1:]))
        else: t = ks[-1][0]
        ks.append((t + sec, x, y, z))
    if L > ks[-1][0] + .1: ks.append((L, ks[-1][1], ks[-1][2], ks[-1][3] + drift))
    return ks
def head(d, lt, parts, size=84, y=150):
    """Anton headline, word by word. parts: (text, t0, highlight key or None)."""
    kline(d, lt, 110, y, [(t, t0, INK, hk) for t, t0, hk in parts], size, "a")

# ======================================================================== 1 hook: hooks.calc_sheet_zoom
SX0, SY0, SX1, SY1 = 500, 130, 1460, 900; LX, RX = 554, 1410
HROWS = [("2-year fix " + RATE_F, FIXP + " a month", "o"), ("Tracker " + RATE_T, TRKP + " a month", "b"),
         ("Tracker starts", GAP + " a month cheaper", None), ("If rates never move", "about " + SAVE0 + " over 2 years", None)]
HY = [318, 418, 518, 618]; HRULE, HTY = 690, 712
HVS = min(fit_size(v, 50, "o", RX - LX - tw(l, 34, "sb") - 44) for l, v, _ in HROWS); assert HVS >= 38, HVS
def s_hook(base, d, lt, cam):
    c = C("s01")
    t_same, t_152, t_if, t_3666, t_jump, t_only, t_nobody, t_one, t_big = c("same loan"), c("one hundred and fifty two"), c("if rates never move"), c("about three thousand"), c("if rates jump"), c("so the fix only wins"), c("nobody knows"), c("but one number"), c("and it's bigger")
    lift = {0: [c("fixed rate or tracker")], 1: [c("or tracker"), c("jumps with them") + .1, c("jumps with them") + .5]}
    deco(base, cam, "blobO", 330, 820, .3); deco(base, cam, "dots", 1700, 880, .15)
    panel(base, lt, (SX0, SY0, SX1, SY1), -1, CARD, sfx=None, seed=21)               # on the page from the first frame
    for yy in [y + 40 for y in HY] + [HRULE + 120, 846]: d.line([X(SX0 + 20), X(yy), X(SX1 - 20), X(yy)], fill=mix(CARD, (200, 220, 240), .7), width=2)
    d.line([X(SX0 + 30), X(SY0 + 12), X(SX0 + 30), X(SY1 - 12)], fill=mix(CARD, (255, 190, 170), 1), width=2)
    T(d, LX, 160, "FIGURES FORWARD CALCULATION", 30, "o", MUTED, on=CARD); T(d, RX, 152, "worked example", 40, "c", ORANGE, "ra", 1, CARD)
    T(d, LX, 220, S_(P0 + " · 25 years · two example deals"), 28, "sb", INK, on=CARD)
    for i, ((lab, val, role), y) in enumerate(zip(HROWS, HY)):
        t0 = -1 if i < 3 else t_if
        a = fa(lt, t0, .3)
        if i == 3: appear(lt, t0, .3, "pop")
        if a <= .03: continue
        vw = tw(val, HVS, "o"); x0 = RX - vw
        if i == 2:                                                                    # dominant swipe: "£152.74"
            w = tw(GAP, HVS, "o"); hl(d, x0, y - 30, x0 + w, y + 32, mix(CARD, HLC["o"], .95), appear(lt, t_152 + .15, .45, "marker"))
        if i == 3:                                                                    # lighter second swipe: "about £3,666"
            w = tw("about " + SAVE0, HVS, "o"); hl(d, x0, y - 26, x0 + w, y + 28, mix(CARD, HLC["o"], .55), appear(lt, t_3666 + .15, .45, "marker"))
        dyl = hop(lt, lift.get(i, []), 12, .55)
        T(d, LX, y + dyl, lab, 34, "sb", ROLE[role] if role == "b" else (232, 112, 12) if role == "o" else INK, "lm", a, CARD)
        T(d, RX, y + dyl, S_(val), HVS, "o", INK, "rm", a, CARD, dy=-10 * (1 - eout((lt - t0 - .05) / .25)))
    # same loan, same day: a bracket joining the two deals; rates jump: an arrow up by the tracker row
    p = appear(lt, t_same, .45, "marker"); stroke(d, [(SX0 + 52, HY[0] - 22), (SX0 + 40, HY[0] - 22), (SX0 + 40, HY[1] + 22), (SX0 + 52, HY[1] + 22)], p, INK, 4, 7, .6)
    arrow(d, (LX + tw(HROWS[1][0], 34, "sb") + 40, HY[1] + 26), (LX + tw(HROWS[1][0], 34, "sb") + 40, HY[1] - 34), appear(lt, t_jump + .2, .4, "marker"), BLUE, 5, .0)
    stroke(d, [(LX, HRULE + 2), ((LX + RX) / 2, HRULE - 2), (RX, HRULE + 1)], appear(lt, t_only - .2, .35, "marker"), INK, 4, 9, .8)
    ta = fa(lt, t_only, .3); appear(lt, t_only, .3, "pop")
    T(d, LX, HTY + 62, "Break-even rise", 54, "c", INK, "lm", ta, CARD)
    u = clamp((lt - t_only - .1) / .28)
    t_far = c("rise a long way"); shake = 7 * math.sin(lt * 19) * bump(lt, t_nobody + .1, 1.1)          # "?" rises, then shakes on "nobody knows"
    if u > 0: T(d, RX + shake, HTY + hop(lt, [t_far], 22, .8), "?", 112, "a", ORANGE, "ra", min(1, u * 2.2), CARD, dy=-26 * (1 - back(u)))
    chime(lt, t_one + .9); underline(d, RX - 70, RX + 4, HTY + 150, appear(lt, t_big + .2, .4, "marker"), ORANGE, 6)
    T(d, LX, 866, "Example deals at early-Nov 2026 averages", 24, "r", MUTED, "lm", fa(lt, t_if + .9), CARD)
    cut(base, lt, "house", 310, 560, 170, .9, rot=-5, disc=("k", 100), t1=t_one - .2)
def cam_hook(L):
    """Opening framing on the subtitle and rows 1-3; row 4 gets its own camera at "if rates never move"; QA r1 item 14: a visible,
    calm push in on the "?" from "But one number", settled before the sting (every row stays on-frame, fit-checked)."""
    c = C("s01"); t_if, t_one = c("if rates never move"), c("but one number")
    return camseq((0, 960, 500, 1.1), [(c("which mortgage costs less"), 960, 515, 1.15, 1.3), (t_if - .05, 960, 600, 1.14, .8),
                   (c("more over two years"), 960, 560, 1.11, 1.2), (c("if rates jump") - .3, 950, 520, 1.13, 1.0), (c("so the fix only wins"), 960, 600, 1.14, 1.0),
                   (t_one, 1025, 545, 1.27, 4.2)], L, .004)

# ======================================================================== 2 sting (unchanged)
@lru_cache(maxsize=None)
def _scaled(name, h):
    im = V._asset(name); hh = int(h * S); return im.resize((int(im.size[0] * hh / im.size[1]), hh), Image.LANCZOS)
@lru_cache(maxsize=None)
def _wordmark(h):
    im = V._asset("lockup_horizontal_on-dark").crop((1340, 0, 3938, 800)); im = im.crop(im.getbbox()); hh = int(h * S)
    return im.resize((int(im.size[0] * hh / im.size[1]), hh), Image.LANCZOS)
def s_sting(base, d, lt, cam):
    base.paste(navy_sheet(), (0, 0)); rec("c", (-160, -160, W + 160, H + 160), "sting")
    appear(lt, .05, .3, "sting")
    mark = _scaled("mark_gradient_on-dark", 260); wd = int(mark.size[0] * ease(lt / .6))
    if wd > 2: cc = mark.crop((0, 0, wd, mark.size[1])); base.paste(cc, (int(X(960) - mark.size[0] / 2), int(X(290))), cc)
    b = ease((lt - .6) / .6); wm = _wordmark(92); paste(base, wm, X(960) - wm.size[0] / 2, X(628 - 30 * (1 - b)), b)
    T(d, 960, 790, "Where your money is heading, drawn out.", 40, "r", LIGHT, "ma", ease((lt - 1.2) / .6), INK)

# ======================================================================== 3a new fact: comparisons.split_screen
def split_bg(base, lt, t0, a_role, b_role, div=960):
    ca, cb = mix(PAPER, HLC[a_role], .62), mix(PAPER, HLC[b_role], .62); p = eout((lt - t0) / .6); appear(lt, t0, .6, "whoosh")
    if p > .01: comparisons._tint(base, -BLEED, div, mix(PAPER, ca, p)); comparisons._tint(base, div, W + BLEED, mix(PAPER, cb, p))
    td = t0 + .4; pd = eout((lt - td) / .5); appear(lt, td, .5, "slide")
    if lt > td: sp = comparisons._divider(); paste(base, sp, X(div) - sp.size[0] / 2, -(1 - pd) * CH)
    return ca, cb
def s_newfact(base, d, lt, cam):
    c = C("s03"); t_rise, t_ahead, t_hl = c("rates rise a full point"), c("about one thousand five hundred"), c("one thousand five hundred")
    div = 960 + 56 * ease((lt - (t_ahead + 1.6)) / .7); appear(lt, t_ahead + 1.6, .7, "slide")
    ca, cb = split_bg(base, lt, .05, "o", "b", div)
    tag(base, lt, 480, 290, "FIX", 50, .45, ORANGE, INK, -3, "o", "pop")
    cut(base, lt, "lock", 480, 540, 210, .7, rot=3, disc=("w", 124), sfx=None)
    tag(base, lt, 1440, 290, "TRACKER +1 POINT", 50, t_rise, BLUE, CARD, 3, "o", "pop")
    cut(base, lt, "bank", 1440, 540, 210, t_rise + .25, rot=-3, disc=("w", 124), sfx=None)
    s = S_(AHEAD1 + " AHEAD"); size = 116; w = tw(s, size, "a"); h = cap("a", size); cy = 790
    if lt >= t_ahead:
        hl(d, 1440 - w / 2, cy - h / 2 - 4, 1440 + w / 2, cy + h / 2 + 14, mix(cb, HLC["g"], .95), appear(lt, t_hl + .5, .45, "marker"))
        T(d, 1440, cy, s, size * (.6 + .4 * back((lt - t_ahead) / .35)), "a", INK, "mm", min(1, (lt - t_ahead) / .15), cb)
        T(d, 1440, cy + h / 2 + 46, "over 2 years", 34, "o", mix(cb, INK, .72), "mm", fa(lt, t_ahead + .25), cb)
    appear(lt, t_ahead, .35, "pop")
    sw = tw("over 2 years", 34, "o"); gx, gy = 1440 + sw / 2 + 60, cy + h / 2 + 46                      # the green tag on B
    ga = appear(lt, t_hl + 1.0, .4, "pop")
    if ga > .02:
        rot_paste(base, panel_sprite(int(64 * S), int(64 * S), GREEN, 52, True), gx, gy, 0, .8 + .2 * back(clamp((lt - t_hl - 1.0) / .4)), min(1, ga * 2))
        tickmark(d, gx - 4, gy + 10, appear(lt, t_hl + 1.25, .3, "marker"), INK, 6, .6)
    chime(lt, t_hl + .6)
def cam_newfact(L):
    c = C("s03"); t_ahead = c("about one thousand five hundred")
    return [(0, 960, 560, 1.1), (1.4, 960, 540, 1.0), (t_ahead - .3, 1000, 560, 1.03), (t_ahead + .6, 1080, 590, 1.06), (L, 1085, 592, 1.08)]

# ======================================================================== 3b roadmap: charts.timeline_markers
RM = [("1", "What each promises", "first what each"), ("2", "Five futures", "then the same loan"), ("3", "The break-even", "then the break even"), ("4", "What the payment hides", "and finally what")]
def s_roadmap(base, d, lt, cam):
    c = C("s03"); t0 = c("first what each") - TRD
    head(d, lt, [("FIX OR", t0 + .2, None), ("FLOAT?", t0 + .45, None)], 88)
    box = (110, 290, 1810, 940); tx0, tx1, ty0, ty1 = 260, 1660, 640, 678
    pa = panel(base, lt, box, t0 + .3, seed=16)
    if pa >= 1:
        ga = fa(lt, t0 + .6, .25); graph(d, box, a=ga)
        strip(base, lt, (tx0 - 14, ty0, tx1 + 14, ty1), t0 + .8, KRAFT, .6, 18, "slide", rec=False)
        for k, (num, txt, ph) in enumerate(RM):
            tm = c(ph); appear(lt, tm, .4, "pop")
            if lt < tm: continue
            x = tx0 + (tx1 - tx0) * k / 3; dy = 520 if k % 2 == 0 else 420; gq = eout((lt - tm) / .3); e = back((lt - tm - .12) / .32)
            d.line([X(x), X(ty0 - 2), X(x), X(ty0 - 2 - (ty0 - 2 - dy) * gq)], fill=INK, width=int(4 * S))
            r = 30 * e * S
            if r > 1: d.ellipse([X(x) - r, X(dy) - r, X(x) + r, X(dy) + r], fill=FILL_[k], outline=INK, width=int(4 * S))
            if e > .6: halo(d, x, dy, num, 34, "a", fg_(ROLEK[k]), "mm", fa(lt, tm + .15, .2), FILL_[k], 0)
            w2 = tw(txt, 44, "c"); cx2 = clamp(x, box[0] + 30 + w2 / 2, box[2] - 30 - w2 / 2)
            note(d, lt, cx2, dy - 96, txt, 44, tm + .25, INK, CARD, "ma")
        lines(d, lt, 960, 760, "A simple example. General information, not advice.", 50, c("a simple example"), 1400, INK, CARD, "ma")
ROLEK = ["o", "b", "n", "n"]; FILL_ = [DISC["o"], DISC["b"], KRAFT, KRAFT]
def cam_roadmap(L):
    c = C("s03"); t0 = c("first what each") - TRD
    return camseq((t0, 650, 500, 1.15), [(t0, 960, 540, 1.0, 1.9), (c("not advice") - .4, 960, 530, 1.06, 1.4)], L)

# ======================================================================== 4 what each deal is: comparisons.versus_card
VY0, VY1, VCW = 290, 880, 680
def vcard(base, d, lt, side, label, role, pic, t0, seed, pdy=0.0, pdx=0.0):
    x0 = 150 if side == "a" else 1090; cx = x0 + VCW / 2
    a = panel(base, lt, (x0, VY0, x0 + VCW, VY1), t0, CARD, seed=seed, frm=(-70 if side == "a" else 70, 0))
    if a <= .02: return cx, False
    ah = fa(lt, t0 + .22, .25)
    if ah > .02:
        hb = (x0 + 16, VY0 + 16, x0 + VCW - 16, VY0 + 90)
        paste(base, panel_sprite(int((hb[2] - hb[0]) * S), int((hb[3] - hb[1]) * S), ROLE[role], 31, False, 0), X(hb[0]) - PAD, X(hb[1]) - PAD, ah)
        rec("c", hb, "header"); T(d, cx, (hb[1] + hb[3]) / 2, label, 44, "o", fg_(role), "mm", ah, ROLE[role])
    if pic: cut(base, lt, pic, cx + pdx, VY0 + 228 + pdy, 160, t0 + .4, rot=-4 if side == "a" else 4, disc=(role, 96), sfx=None)
    return cx, True
def vs_disc(base, d, lt, t0, y=560):
    av = appear(lt, t0, .4, "pop")
    if lt >= t0:
        e = back((lt - t0) / .4); r = 74
        if e > .05:
            rot_paste(base, panel_sprite(int(2 * r * S), int(2 * r * S), INK, 12, True), 960, y, 0, e, min(1, av * 2))
            rec("c", (960 - r, y - r, 960 + r, y + r), "vs"); T(d, 960, y, "VS", 62 * e, "a", CREAM, "mm", min(1, av * 2), INK)
def s_deals(base, d, lt, cam):
    c = C("s04"); t_a, t_b = c("a fixed rate is a promise"), c("a tracker makes no promise")
    t_fa, t_fb, t_bank, t_src, t_note, t_key = c("five point nine seven"), c("four point six eight"), c("bank rate is four"), c("they match the averages"), c("in early november the average"), c("so at those rates the promise")
    deco(base, cam, "blobO", 380, 640, .3); deco(base, cam, "blobB", 1560, 640, .3)
    head(d, lt, [("A PROMISE", t_a, None), ("HAS A PRICE", t_key, "o")], 84)
    # QA r1 item 6: each card fills as it is described (sub-lines on their own words), and the pictures act out the words
    t_cant, t_out, t_follow, t_ud, t_marg, t_vary, t_ex = c("the rate can't change"), c("whatever happens outside"), c("it follows the bank"), c("up and down"), c("plus a set margin"), c("real deals vary"), c("call ours example deals")
    rattle = 6 * math.sin(lt * 26) * bump(lt, t_out + .1, .9)
    for side, lab, sub, val, role, pic, t0, tf, tsub, pv, ps, pn, pdy, pdx in (
            ("a", "2-YEAR FIX", "CAN'T CHANGE", RATE_F, "o", "lock", t_a + .3, t_fa, t_cant, [], [], [t_vary], 0, rattle),
            ("b", "TRACKER", "BANK RATE " + BANK + " + " + MARGIN, RATE_T, "b", "bank", t_b, t_fb, t_follow, [c("nought point six eight")], [t_bank, t_marg], [t_ex],
             -hop(lt, [t_ud], 16, .9), 0)):
        cx, ok = vcard(base, d, lt, side, lab, role, pic, t0, 41 if side == "a" else 43, pdy, pdx)
        if not ok: continue
        T(d, cx, VY0 + 380, S_(sub), 30 * pulse(lt, ps, .08), "o", MUTED, "mm", fa(lt, tsub), CARD)
        u = clamp((lt - tf) / .3); appear(lt, tf, .3, "pop")
        if u > 0: T(d, cx, VY0 + 470, S_(val), 116 * (.7 + .3 * back(u)) * pulse(lt, pv, .05), "a", ROLE[role], "mm", min(1, u * 2), CARD)
        note(d, lt, cx, VY0 + 528 + hop(lt, pn, 10, .6), "example deal", 36, tf + .4, MUTED, CARD, "ma")
    vs_disc(base, d, lt, t_b + .6)
    lines(d, lt, 960, 690, S_("fix about " + RGAP + " points higher"), 40 * pulse(lt, [c("above the average tracker")], .1, .8), t_note, 200, INK, PAPER, "ma")
    T(d, 960, 916, "Moneyfacts averages, 1 Nov 2026", 24, "sb", MUTED, "ma", fa(lt, t_src))
def cam_deals(L):
    c = C("s04"); t_b = c("a tracker makes no promise")
    return camseq((0, 560, 520, 1.16), [(t_b - .4, 960, 545, 1.0, 1.3), (c("plucked from the air") - .3, 960, 530, 1.05, 1.2), (c("data firm moneyfacts"), 960, 538, 1.02, 1.0),
                   (c("five point nine seven"), 880, 530, 1.05, 1.0), (c("four point six eight"), 1000, 530, 1.05, 1.0),
                   (c("so our tracker is"), 960, 545, 1.0, 1.2), (c("in early november the average"), 960, 530, 1.06, 1.2),
                   (c("so at those rates") - .2, 960, 540, 1.0, 1.4)], L, .03)

# ======================================================================== 5 the price of the promise: comparisons.split_screen
def s_price(base, d, lt, cam):
    c = C("s05"); t_a, t_fa, t_b, t_fb = c("fixed at five point"), c("it costs one thousand"), c("on the tracker"), c("one thousand one hundred and thirty")
    t_gap, t_two, t_hl, t_keep = c("the gap is"), c("over two years"), c("about three thousand"), c("to keep it simple")
    t_once, t_same = c("moves once"), c("the shape is the same")
    ca, cb = split_bg(base, lt, .05, "o", "b")
    # QA r1 item 2: both deals are on the page while "Here's the loan..." is spoken (no blank split); each side is re-stressed as it is read
    for side, cx, hd, pic, val, sub, role, on, t0, tf, rot, tp, ts_, hp in (
            ("a", 480, "FIXED " + RATE_F, "lock", FIXP, "A MONTH, GUARANTEED", "o", ca, .7, t_fa, -3, [t_a], [c("ninety four a month")], []),
            ("b", 1440, "TRACKER " + RATE_T, "bank", TRKP, "A MONTH, TO START", "b", cb, 1.5, t_fb, 3, [t_b], [], [t_once])):
        tag(base, lt, cx, 200, S_(hd), 48 * pulse(lt, tp, .07), t0, ROLE[role], fg_(role), rot, "o", "pop")
        note(d, lt, cx, 252, "example deal", 34, t0 + .4, mix(on, INK, .7), on, "ma")
        cut(base, lt, pic, cx, 452 + hop(lt, hp, 14, .8), 180, t0 + .25, rot=-rot, disc=("w", 110), sfx=None)
        if lt >= tf:
            T(d, cx, 640, S_(val), 116 * (.6 + .4 * back((lt - tf) / .35)) * pulse(lt, [t_same + (.0 if side == "a" else .35)], .05), "a", INK, "mm", min(1, (lt - tf) / .15), on)
            T(d, cx, 640 + cap("a", 116) / 2 + 36, sub, 30 * pulse(lt, ts_, .08), "o", mix(on, INK, .72), "mm", fa(lt, tf + .25), on)
        appear(lt, tf, .35, "pop")
    tag(base, lt, 960, 452, S_("gap " + GAP + " a month"), 40 * pulse(lt, [c("seventy four a month")], .07), t_gap, CARD, INK, -2, "o", "pop")
    # late line: "about £3,666 over 2 years if nothing moves", the swipe on "about £3,666"
    a1 = fa(lt, t_two, .3); s1, s2 = "about " + SAVE0, " over 2 years if nothing moves"; S_(s1 + s2)
    w1, w2 = tw(s1, 64, "a"), tw(s2, 40, "o"); x0 = 960 - (w1 + w2) / 2; yb = 838
    if a1 > .03:
        hl(d, x0, yb - cap("a", 64) - 4, x0 + w1, yb + 10, mix(PAPER, HLC["o"], .95), appear(lt, t_hl + .2, .45, "marker"))
        T(d, x0, yb, s1, 64, "a", INK, "ls", a1, dy=10 * (1 - eout((lt - t_two) / .3))); T(d, x0 + w1, yb, s2, 40, "o", INK, "ls", a1, dy=10 * (1 - eout((lt - t_two) / .3)))
    tag(base, lt, 960, 922, "one Bank move at 6 months, then held", 36, t_keep, KRAFT, INK, -1.5, "o", "pop")
def cam_price(L):
    c = C("s05")
    return camseq((0, 960, 400, 1.15), [(c("two hundred thousand"), 960, 500, 1.06, 1.1), (c("repaid over"), 960, 540, 1.0, 1.1),
                   (c("fixed at five point") - .2, 820, 540, 1.06, 1.0), (c("on the tracker") - .2, 1100, 540, 1.06, 1.0),
                   (c("the gap is") - .3, 960, 540, 1.0, 1.0), (c("over two years"), 960, 580, 1.03, 1.0), (c("sixty six pounds"), 960, 570, 1.05, 1.1),
                   (c("to keep it simple") - .2, 960, 560, 1.02, 1.1), (c("real life is messier"), 960, 540, 1.0, 1.2)], L, .02)

# ======================================================================== 6 five futures: charts.diverging_bars (approved 30 Nov 2026)
DB_BOX = (110, 290, 1810, 940); DB_BASE = 640; DB_PX0, DB_PX1 = 250, 1500; DB_SCALE = 250 / max(abs(v) for v in AH.values())
FUTS = [(0, "NO CHANGE", "future one"), (.005, "+0.5", "future two"), (.01, "+1.0", "future three"), (.02, "+2.0", "future four"), (-.01, "\u22121.0", "future five")]
# QA r1 items 2-8 and 10: each bar's payment tag and total arrive as they are spoken (cue phrase, or seconds after the bar where not spoken)
FUT_PAY = ["nothing moves", "one thousand one hundred and eighty", "one thousand two hundred and forty", "one thousand three hundred and sixty", "rates fall a point"]
PAY_END = [None, "nine pounds thirty four", "pounds ninety one", "nine pounds sixteen", None]
FUT_RISE = [None, "rates rise half a point", "a full point", "two points", "rates fall a point"]
FUT_VAL = ["tracker wins by that", "two thousand six hundred and thirty", "still below the fix", "by about six hundred", "five thousand six hundred and forty"]
def fut_x(i): return DB_PX0 + (DB_PX1 - DB_PX0) / 5 * (i + .5)
def s_futures(base, d, lt, cam):
    c = C("s06"); t_fix, t_callout = c("and the fix wins"), c("four futures out of five")
    head(d, lt, [("FIVE", .3, None), ("FUTURES", .55, None)], 88)
    pa = panel(base, lt, DB_BOX, .6, seed=14)
    if pa < 1: return
    graph(d, DB_BOX, a=fa(lt, 1.0, .25))
    T(d, 150, 322, "DIFFERENCE OVER 2 YEARS", 28, "o", MUTED, a=fa(lt, 1.1), on=CARD)         # Darran 7 Dec 21:28: bars are differences
    # Darran 7 Dec 21:28: readable with sound off -- which side of the line is which (direction asserted in figures.py: + = tracker ahead)
    assert all((FG.AHEAD[dl] > 0) == (dl != .02) for dl, _, _ in FUTS)
    la = fa(lt, 1.2, .3)
    for txt, yy, col in (("TRACKER", DB_BASE - 118, BLUE), ("CHEAPER BY", DB_BASE - 72, BLUE), ("FIX", DB_BASE + 72, (214, 104, 8)), ("CHEAPER BY", DB_BASE + 118, (214, 104, 8))):
        halo(d, 1675, yy, txt, 40, "o", col, "mm", la, CARD)
    if lt >= 1.1:                                                                     # the labelled baseline
        d.line([X(DB_PX0 - 50), X(DB_BASE), X(DB_PX1 + 40), X(DB_BASE)], fill=mix(CARD, INK, fa(lt, 1.1, .3)), width=int(4 * S))
        T(d, DB_PX1 + 60, DB_BASE, "FIX = TRACKER", 28, "o", INK, "lm", fa(lt, 1.2), CARD)
    slot = (DB_PX1 - DB_PX0) / 5; bw = 150
    for i, (dl, name, ph) in enumerate(FUTS):
        tm = c(ph); x = DB_PX0 + slot * (i + .5); v = AH[dl]; hgt = abs(v) * DB_SCALE; up = v > 0
        top, bot = (DB_BASE - hgt, DB_BASE) if up else (DB_BASE, DB_BASE + hgt)
        if dl == .02:                                                                 # the scene's one moment: orange tint on the +2.0 bar
            hp = appear(lt, t_fix + .2, .45, "marker")
            if hp > .01: hl(d, x - bw / 2 - 26, DB_BASE - 18, x + bw / 2 + 26, bot + 132, mix(CARD, HLC["o"], .6), hp)
        a = charts_bar(base, lt, (x - bw / 2, top, x + bw / 2, bot), tm + .2, DISC["b"] if up else DISC["o"], 31 + i)
        if a <= .02: continue
        tv = max(tm + .3, c(FUT_VAL[i])); al = fa(lt, tv, .25); appear(lt, tv, .3, "pop")
        vs = S_(g(abs(v))); vy = top - 34 if up else bot + 30
        halo(d, x, vy, vs, 46 * (pulse(lt, [c("six hundred and sixty six")], .1) if i == 0 else 1), "a", INK, "mm", al, CARD)
        if not up: halo(d, x, vy + 50, "FIX AHEAD", 28, "o", (214, 104, 8), "mm", al, CARD)
        ly = DB_BASE + 30 if up else DB_BASE - 30
        halo(d, x, ly, name, 32 * (pulse(lt, [c(FUT_RISE[i]) + .2], .12) if i else 1), "o", INK, "mm", fa(lt, tm + .3, .25), CARD)
        # item 10: a small drawn price tag hung on each bar's label (not a bottom row under the totals heading), shown as the payment is spoken
        tp = max(tm + .5, c(FUT_PAY[i]) + (.9 if i in (0, 4) else 0)); py = (DB_BASE + 96) if up else (bot + 150); appear(lt, tp, .3, "pop")
        ap = fa(lt, tp, .3)
        if ap > .03:
            ps = S_(PAYS[dl]); hw = tw(ps, 28, "o") / 2 + 16; col = mix(CARD, MUTED, ap); yy = py + 8 * (1 - eout((lt - tp) / .3))
            d.line([X(x), X(yy - 50 if up else yy - 42), X(x), X(yy - 21)], fill=col, width=int(2 * S))
            d.rounded_rectangle([X(x - hw), X(yy - 21), X(x + hw), X(yy + 21)], radius=int(9 * S), outline=col, width=int(2 * S))
            halo(d, x, yy, ps, 28 * (pulse(lt, [c(PAY_END[i])], .12) if PAY_END[i] else 1), "o", INK, "mm", ap, CARD)
        if i != 3:                                                                    # item 11: the callout marks all four tracker-ahead bars
            tickmark(d, x + tw(vs, 46, "a") / 2 + 30, vy + 10, appear(lt, t_callout + .4 + .18 * [0, 1, 2, 0, 3][i], .3, "marker"), BLUE, 6, .6, 60 + i)
    kp = fa(lt, c(FUT_PAY[0]) + .9, .3)                                              # key: the boxed figures are the tracker's monthly payment
    if kp > .03:
        km = mix(CARD, MUTED, kp); d.rounded_rectangle([X(150), X(888), X(206), X(918)], radius=int(8 * S), outline=km, width=int(2 * S))
        halo(d, 222, 903, "= TRACKER'S MONTHLY PAYMENT", 26, "o", INK, "lm", kp, CARD)
    note(d, lt, 1640, 330, "4 of 5:", 52, t_callout, INK, CARD, "ma"); note(d, lt, 1640, 380, "tracker ahead", 52, t_callout + .15, INK, CARD, "ma")
def charts_bar(base, lt, box, t0, fill, seed):
    a = appear(lt, t0, .36, "pop")
    if lt < t0: return 0.0
    w, h = max(4, int((box[2] - box[0]) * S)), max(4, int((box[3] - box[1]) * S))
    rot_paste(base, panel_sprite(w, h, fill, seed, False, .3), (box[0] + box[2]) / 2, (box[1] + box[3]) / 2, 0, .82 + .18 * back(clamp((lt - t0) / .36)), min(1, a * 2.2))
    return a
def cam_futures(L):
    c = C("s06"); mv = [(0, 960, 540, 1.0, 1.6), (c("tracker wins by that") - .2, 900, 528, 1.04, 1.0)]
    for i, (dl, name, ph) in enumerate(FUTS[1:], 1):                                  # an easy reframe towards each future as it is named
        cx = clamp(960 + (fut_x(i) - 960) * .2, 880, 1000); mv += [(c(ph) - .2, cx, 525, 1.05, 1.0), (c(FUT_PAY[i]) - .1, cx, 535, 1.03, .9)]
        if c(FUT_VAL[i]) - .6 > c(FUT_PAY[i]) + 1.5: mv += [(c(FUT_VAL[i]) - .6, cx, 522, 1.05, .9)]
        if i < 4 and c(FUTS[i + 1][2]) - .2 > c(FUT_VAL[i]) + 2.4: mv += [(c(FUT_VAL[i]) + 1.2, cx, 532, 1.035, .9)]
    mv += [(c("four futures out of five") - .2, 960, 540, 1.0, 1.2)]
    return camseq((0, 700, 500, 1.15), mv, L, .02)

# ======================================================================== 7 the break-even: evidence.calc_sheet
def s_breakeven(base, d, lt, cam):
    c = C("s07"); t_be, t_hl = c("it's a rise of nearly"), c("nearly one and three quarter points")
    t_r1, t_r2, t_side, t_late = c("that's more than the gap"), c("six cheaper months"), c("nearly seven quarter point"), c("if the same rise came")
    x0, x1, y0, y1 = 180, 1300, 200, 900; xl, xr = x0 + 62, x1 - 56
    deco(base, cam, "blobK", 1600, 520, .25)
    a = panel(base, lt, (x0, y0, x1, y1), .15, CARD, seed=21, frm=(-70, 0))
    if a <= .02: return
    for yy in range(y0 + 150, y1 - 24, 48): d.line([X(x0 + 20), X(yy), X(x1 - 20), X(yy)], fill=mix(CARD, (200, 220, 240), a * .7), width=2)
    d.line([X(x0 + 40), X(y0 + 12), X(x0 + 40), X(y1 - 12)], fill=mix(CARD, (255, 190, 170), a), width=2)
    T(d, xl, y0 + 34, "FIGURES FORWARD CALCULATION", 28, "o", MUTED, a=fa(lt, .4), on=CARD)
    T(d, xr, y0 + 26, "worked example", 38, "c", ORANGE, "ra", fa(lt, .55), CARD)
    T(d, xl, y0 + 84, "How far must rates rise before the fix wins?", 28, "sb", INK, a=fa(lt, .65), on=CARD)
    rows = [("Gap between the rates", "about " + RGAP + " points", t_r1), ("Tracker's 6-month head start", HEAD, t_r2)]
    for i, (lab, val, t0) in enumerate(rows):
        ym = y0 + 206 + 96 * i; appear(lt, t0, .3, "marker")
        T(d, xl, ym, write_on(lab, lt, t0, 42), 32, "sb", INK, "lm", 1, CARD)
        T(d, xr, ym, S_(val), 54 * (pulse(lt, [c("nine hundred pounds")], .08) if i else 1), "a", INK, "rm", fa(lt, t0 + .3, .25), CARD, dy=8 * (1 - eout((lt - t0 - .3) / .3)))
    yr = y0 + 400; stroke(d, [(xl, yr + 2), ((xl + xr) / 2, yr - 2), (xr, yr + 1)], appear(lt, t_be - .3, .35, "marker"), INK, 4, 9, .8)
    ym = yr + 84; val = S_("about " + BE + " points"); vs = 80; w = tw(val, vs, "a"); h = cap("a", vs)
    assert xl + tw("Break-even rise", 54, "c") + 40 < xr - w, "break-even row does not fit"
    ph = appear(lt, t_hl + .25, .45, "marker")
    if ph > .01: hl(d, xr - w, ym - h / 2 - 5, xr, ym + h / 2 + 9, mix(CARD, HLC["o"], .95), ph)
    T(d, xl, ym, write_on("Break-even rise", lt, t_be, 30), 54, "c", ORANGE, "lm", 1, CARD); appear(lt, t_be + .2, .3, "pop")
    if lt > t_be + .2: T(d, xr, ym, val, vs * (.75 + .25 * back((lt - t_be - .2) / .35)), "a", INK, "rm", min(1, (lt - t_be - .2) / .15), CARD)
    chime(lt, t_hl + .6)
    T(d, xl, ym + 96, S_("move a year in: about " + BE13 + " points"), 34 * pulse(lt, [c("about two point six")], .07), "sb", MUTED, "lm", fa(lt, t_late), CARD)
    T(d, xl, y1 - 44, "Example deals; one move, then held", 22, "r", MUTED, "lm", fa(lt, .9), CARD)
    lines(d, lt, 1550, 420, S_("nearly 7 quarter-point rises in 6 months: a stress case"), 50, t_side, 380, INK, PAPER, "ma")
def cam_breakeven(L):
    c = C("s07"); t_be = c("it's a rise of nearly")
    return camseq((0, 960, 540, 1.0), [(t_be - .3, 900, 580, 1.05, 1.5), (c("below that"), 900, 610, 1.06, 1.0), (c("above it"), 900, 550, 1.06, 1.0),
                   (c("that's more than the gap") - .2, 940, 520, 1.04, 1.0), (c("because the tracker's"), 900, 545, 1.06, 1.0), (c("six cheaper months") + .3, 920, 565, 1.04, 1.0),
                   (c("a rise that size"), 1080, 520, 1.04, 1.2), (c("that's a stress case"), 1100, 545, 1.06, 1.0),
                   (c("and if the same rise came") - .2, 940, 590, 1.05, 1.0), (c("the later a rise comes"), 960, 540, 1.0, 1.4)], L, .03)

# ======================================================================== 8 paying for the rise up front: reveals.circled_figure
def s_upfront(base, d, lt, cam):
    c = C("s08"); t_card, t_fig, t_note = c("the tracker only reaches"), c("about one point three"), c("even in the two point")
    deco(base, cam, "dots", 1700, 880, .15); deco(base, cam, "blobO", 1500, 500, .3)
    # QA r1 item 4: the headline drops in word by word, the card lands as "look at the monthly payment" is spoken and its label
    # writes on with "the fix charges...", so the opening is never a still headline (a picture can be added via EXTRA_PICS, item 15)
    head(d, lt, [("THE", .3, None), ("FIX", .55, None), ("PRE-PAYS", c("the totals hide"), None), ("A RISE", c("paying for a rise"), None)], 84)
    t_land = c("look at the monthly payment") + 1.0; t_lab = c("the fix charges")
    CB = (210, 290, 1270, 850); a = panel(base, lt, CB, t_land, CARD, seed=17)
    rb = (350, 470, 1150, 760)
    if a > .02:
        LAB = "TRACKER MATCHES THE FIX AFTER A RISE OF"
        T(d, 260, 330, write_on(LAB, lt, t_lab, 9), fit_size(LAB, 40, "o", 960) * pulse(lt, [t_card + .1], .05), "o", MUTED, a=1, on=CARD)
        fig = S_("about " + PEQ + " points"); size = fit_size(fig, 170, "a", 820) * pulse(lt, [c("of about one point three in advance"), c("already paid for")], .05); fx = (CB[0] + CB[2]) / 2
        cut(base, lt, "lock", fx, 600, 190, t_land + .4, rot=-4, disc=("o", 118), sfx=None, t1=t_fig - .35)   # Darran 7 Dec: picture until the figure lands
        bx = reveals._fig(d, lt, fx, 470, fig, size, t_fig, None, None, "a", INK, CARD, "m")
        T(d, 260, 800, "example deals", 26, "r", MUTED, a=fa(lt, c("from day one")), on=CARD)
        rb = (max(CB[0] + 40, bx[0] - 46), bx[1] - 44, min(CB[2] - 40, bx[2] + 46), bx[3] + 50)
        ring(d, rb, appear(lt, t_fig + .35, .6, "marker"), ORANGE, 9, 3)
    n = lines(d, lt, 1330, 330, S_("in the +2 future the tracker is only " + WORST + " a month above the fix"), 58, t_note, 480, INK)
    arrow(d, (1400, 330 + n * 55 + 40), (rb[2] + 30, (rb[1] + rb[3]) / 2 + 30), appear(lt, t_note + .6, .45, "marker"), INK, 6, -.25)
def cam_upfront(L):
    c = C("s08"); t_card, t_note = c("the tracker only reaches"), c("even in the two point")
    return camseq((0, 720, 300, 1.15), [(c("look at the monthly payment") - .6, 900, 480, 1.06, 1.4), (c("from day one") - .3, 820, 520, 1.05, 1.0),
                   (t_card - .25, 960, 540, 1.0, 1.0), (c("just eighty four"), 1000, 520, 1.04, 1.0), (c("a month above the fix"), 960, 540, 1.01, 1.0), (c("so fixing today"), 900, 530, 1.05, 1.0),
                   (c("every month whether it comes"), 960, 540, 1.0, 1.0), (c("if it never comes"), 900, 520, 1.04, 1.0),
                   (c("if a bigger one comes"), 960, 540, 1.0, 1.0), (c("the fix pays for"), 920, 500, 1.04, 1.0), (c("the tracker pays only"), 1000, 530, 1.03, 1.0)], L, .02)

# ======================================================================== 9 what the budget could carry: evidence.ruler_span
RU0, RU1, RY0, RY1 = 140, 1780, 560, 672; RIN = 60
def rx(v): return RU0 + RIN + (v - 1000) * (RU1 - RU0 - 2 * RIN) / 400
def s_budget(base, d, lt, cam):
    c = C("s09"); t_rul, t_span, t_tag, t_hl, t_fix = c("across our five futures"), c("anywhere from about"), c("that's a swing"), c("three hundred and forty seven"), c("the fix is one number")
    deco(base, cam, "blobK", 1500, 330, .25); deco(base, cam, "dots", 1720, 900, .15)
    head(d, lt, [("WHAT COULD THE", .3, None), ("BUDGET CARRY?", .6, None)], 84)
    fill = (238, 208, 128); p = strip(base, lt, (RU0, RY0, RU1, RY1), t_rul, fill, 1.3, seed=61)
    if p <= .01: return
    edge = RU0 + (RU1 - RU0) * p - 8; xa, xb = rx(FG.LO), rx(FG.HI)
    ps = appear(lt, t_hl + .2, .5, "marker")
    if ps > .01: hl(d, xa, RY0 + 5, xb, RY1 - 7, mix(fill, HLC["b"], .9), ps)
    d.line([X(RU0 + 8), X(RY1 - 9), X(min(edge, RU1 - 8)), X(RY1 - 9)], fill=mix(fill, BROWN, .5), width=int(2 * S))
    for v in range(1000, 1401, 10):
        x = rx(v)
        if x > edge: break
        mj = v % 100 == 0; ln = 44 if mj else (30 if v % 50 == 0 else 18)
        d.line([X(x), X(RY0 + 3), X(x), X(RY0 + ln)], fill=INK, width=int((4 if mj else 2.2) * S))
        if mj: T(d, x, RY0 + 76, S_(g(v)), 30, "o", INK, "mm", 1, fill)
    T(d, RU0 + 6, RY1 + 22, "£ A MONTH", 30 * pulse(lt, [c("pounds a month")], .1), "o", MUTED, "la", fa(lt, t_rul + .7))
    stroke(d, [(xa, RY0 - 12), (xa, RY0 - 40), (xb, RY0 - 40), (xb, RY0 - 12)], appear(lt, t_span + .3, .5, None), BLUE, 6, 17, .8)
    for v, tt, tp_ in ((FG.LO, t_span, [c("come in cheaper")]), (FG.HI, t_span + 1.2, [c("or not"), c("budget could survive")])):
        x = rx(v); r_ = 9 * pulse(lt, tp_, .6, .7); d.ellipse([X(x) - r_ * S, X(RY0 + 56) - r_ * S, X(x) + r_ * S, X(RY0 + 56) + r_ * S], fill=mix(fill, BLUE, fa(lt, tt, .3)))
    tcx = (xa + xb) / 2; tag(base, lt, tcx, RY0 - 104, S_("TRACKER: " + SWING + " SWING"), 48, t_tag, BLUE, CARD, -2, "o", "pop")
    chime(lt, t_hl + .5)
    xf = rx(FG.FIX_PAY); pf = appear(lt, t_fix, .4, "marker")
    if pf > .01:
        stroke(d, [(xf, RY1 + 8), (xf, RY1 + 8 + 120 * pf)], 1, ORANGE, 7, 23, .3)
        d.ellipse([X(xf) - 12 * S, X(RY0 + 56) - 12 * S, X(xf) + 12 * S, X(RY0 + 56) + 12 * S], outline=ORANGE, width=int(5 * S))
    tag(base, lt, xf, RY1 + 176, S_("FIX: ONE NUMBER"), 44 * pulse(lt, [c("in every future"), c("and eighty five"), c("builder carries the risk")], .06), t_fix + .3, ORANGE, INK, 2, "o", "pop")
def cam_budget(L):
    c = C("s09"); t_rul = c("across our five futures"); xf = rx(FG.FIX_PAY); xs = (rx(FG.LO) + rx(FG.HI)) / 2
    return camseq((0, 640, 400, 1.18), [(0, 640, 450, 1.15, t_rul + .2), (t_rul + .2, 960, 540, 1.0, 1.6), (c("anywhere from about") + .3, 880, 540, 1.04, 1.0), (c("to about one thousand three"), 1000, 540, 1.04, 1.0), (c("that's a swing"), 960, 520, 1.04, 1.0),
                   (c("the fix is one number") - .2, 1000, 560, 1.04, 1.0), (c("think of a builder's quote"), 960, 540, 1.0, 1.0),
                   (c("a fixed price usually"), 960 + (xf - 960) * .12, 560, 1.05, 1.0), (c("time and materials"), 960 + (xs - 960) * .12, 520, 1.05, 1.0),
                   (c("so the question a fix"), 960, 540, 1.0, 1.2), (c("what the budget could survive"), 960, 530, 1.03, 1.2)], L, .02)

# ======================================================================== 10 the exit: reveals.stamp, then two paper tags
def s_exit(base, d, lt, cam):
    c = C("s10"); t_card, t_aside, t_fig, t_stamp, t_t1, t_t2 = c("leaving a fixed deal"), c("say it's two per cent"), c("so the charge is"), c("just to walk away"), c("that's more than the tracker"), c("any allowance for overpaying")
    deco(base, cam, "blobO", 1380, 520, .3); deco(base, cam, "dots", 190, 900, .15)
    kline(d, lt, 110, 150, [("THE", .3, INK, None), ("EXIT", c("is the exit"), INK, None)], 84, "a")
    CB = (240, 290, 1680, 760); a = panel(base, lt, CB, t_card, CARD, seed=8)
    if a > .02:
        T(d, 312, 326, "LEAVE THE FIX AFTER A YEAR", 44, "o", MUTED, a=fa(lt, t_card + .25), on=CARD)
        reveals._fig(d, lt, 312, 392, S_(ERC), 190, t_fig, None, None, "a", INK, CARD)
        note(d, lt, 316, 660, S_("example: 2% of " + FB12), 46 * pulse(lt, [c("one hundred and ninety six")], .07), t_aside, MUTED, CARD)
    appear(lt, t_stamp, .26, "pop"); u = clamp((lt - t_stamp) / .26)
    if u > 0:                                                                          # the stamp thumps again on each cost of leaving
        sc = (1 + .3 * (1 - back(u))) * pulse(lt, [c("moving house"), c("paying off a lump sum"), c("or switching")], .07, .5)
        sp = reveals._stamp_sprite("EXIT CHARGE", reveals.INKROLE["o"], 380, 150)
        rec("t", rot_paste(base, sp, 1400, 560, -8, sc, min(1, u * 3) * .93), "EXIT CHARGE")
    tag(base, lt, 820, 836, S_("more than the " + SAVE0 + " the tracker saves if nothing moves"), 38 * pulse(lt, [c("if rates never move")], .05), t_t1, KRAFT, INK, -1.5, "o", "pop")
    tag(base, lt, 1180, 934, "overpayment allowance: see the mortgage offer", 36 * pulse(lt, [c("in the mortgage offer")], .07), t_t2, CARD, INK, 1.5, "o", "pop")
def cam_exit(L):
    c = C("s10"); t_card, t_t1 = c("leaving a fixed deal"), c("that's more than the tracker")
    return camseq((0, 400, 250, 1.2), [(0, 600, 400, 1.12, t_card + .2), (t_card + 1.6, 960, 520, 1.0, 1.0),
                   (c("early repayment charge"), 860, 480, 1.05, 1.0), (c("as an example"), 820, 560, 1.06, 1.0), (c("a year into our fix"), 900, 540, 1.03, 1.0),
                   (c("is still owed"), 900, 500, 1.04, 1.0), (c("pounds forty eight"), 960, 520, 1.0, 1.0), (c("just to walk away"), 1000, 520, 1.04, 1.0), (t_t1 - .3, 960, 570, 1.0, .9),
                   (c("trackers usually have no tie in"), 960, 535, 1.04, 1.0), (c("so a fix buys certainty"), 960, 560, 1.0, 1.0),
                   (c("and gives up some flexibility"), 1000, 530, 1.04, 1.0), (c("any allowance for overpaying") - .3, 960, 570, 1.0, 1.0), (c("is written in the"), 990, 545, 1.03, 1.2)], L, .02)

# ======================================================================== 11 fair to both: charts.timeline_markers
def s_fair(base, d, lt, cam):
    c = C("s11"); t_trk, t_fix, t_end, t_svr, t_fee = c("the tracker's lower rate"), c("and the fix's higher rate"), c("when either deal ends"), c("standard variable rate"), c("fees count too")
    head(d, lt, [("WHO HOLDS", .3, None), ("THE RISK?", .55, "o")], 88)
    box = (110, 290, 1810, 760); tx0, tx1, ty0, ty1 = 220, 1560, 600, 636
    pa = panel(base, lt, box, .6, seed=16)
    if pa >= 1:
        graph(d, box, a=fa(lt, 1.0, .25)); px = lambda q: tx0 + (tx1 - tx0) * q
        up = strip(base, lt, (tx0 - 14, ty0, tx1 + 14, ty1), 1.0, KRAFT, 1.0, 18, "slide", rec=False); front = tx0 - 14 + (tx1 - tx0 + 70) * up
        for k, s in enumerate(("0", "1", "2", "3")):
            x = px(k / 3); a = clamp((front - x) / 40)
            if a > .03: d.line([X(x), X(ty1 + 2), X(x), X(ty1 + 18)], fill=mix(CARD, INK, a), width=int(4 * S)); T(d, x, ty1 + 22, s, 28, "o", MUTED, "ma", a, CARD)
        T(d, tx1 + 40, (ty0 + ty1) / 2, "YEARS", 24, "o", MUTED, "lm", fa(lt, 2.0, .3), CARD)
        for k, (q, name, role, hand, tm) in enumerate(((0, "DEAL STARTS", "n", None, 1.5), (2 / 3, "DEAL ENDS", "o", "choose again", t_end), (.86, "STANDARD VARIABLE RATE", "m", None, t_svr))):
            appear(lt, tm, .4, "pop")
            if lt < tm: continue
            x = px(q); dy = 500 if k != 1 else 420; gq = eout((lt - tm) / .3); e = back((lt - tm - .12) / .32)
            d.line([X(x), X(ty0 - 2), X(x), X(ty0 - 2 - (ty0 - 2 - dy) * gq)], fill=INK, width=int(4 * S))
            r = 19 * e * S
            if r > 1: d.ellipse([X(x) - r, X(dy) - r, X(x) + r, X(dy) + r], fill=dict(DISC, m=(190, 194, 200))[role], outline=INK, width=int(4 * S))
            w_ = tw(name, 34, "o"); cx = clamp(x, box[0] + 22 + w_ / 2, box[2] - 22 - w_ / 2)
            halo(d, cx, dy - 50, name, 34, "o", INK, "mm", fa(lt, tm + .2, .25))
            if hand:
                w2 = tw(hand, 40, "c"); note(d, lt, clamp(x, box[0] + 22 + w2 / 2, box[2] - 22 - w2 / 2), dy - 122 + hop(lt, [c("comes round again")], 12, .6), hand, 40, tm + .45, INK, CARD, "ma")
    tag(base, lt, 520, 840, "fix: lender holds it, and prices it", 38 * pulse(lt, [c("and prices it in"), c("the choice is who") + .4], .06), t_fix, ORANGE, INK, -2, "o", "pop")
    tag(base, lt, 1400, 840, "tracker: borrower holds the risk", 38 * pulse(lt, [c("of every rise"), c("the choice is who")], .06), t_trk, BLUE, CARD, 2, "o", "pop")
    tag(base, lt, 960, 936, "upfront fees count too", 36 * pulse(lt, [c("part of its true cost")], .07), t_fee, CARD, INK, -1, "o", "pop")
def cam_fair(L):
    c = C("s11")
    return camseq((0, 650, 480, 1.18), [(0, 960, 540, 1.0, 1.9), (c("the tracker's lower rate"), 1010, 545, 1.03, 1.0), (c("the borrower carries"), 1000, 530, 1.05, 1.0), (c("and the fix's higher rate"), 910, 545, 1.03, 1.0),
                   (c("lender carries that risk"), 900, 530, 1.04, 1.0), (c("when either deal ends") - .2, 980, 520, 1.03, 1.0),
                   (c("standard variable rate"), 1000, 530, 1.04, 1.0), (c("fees count too") - .2, 960, 545, 1.0, 1.0),
                   (c("someone always holds the risk"), 960, 530, 1.03, 1.2)], L, .02)

# ======================================================================== 12 question: comparisons.versus_card (question layout)
def s_question(base, d, lt, cam):
    c = C("s12"); t_c, t_f, t_why = c("certainty"), c("flexibility"), c("and why")
    deco(base, cam, "blobO", 380, 640, .3); deco(base, cam, "blobB", 1560, 640, .3)
    head(d, lt, [("IN A MORTGAGE,", .3, None), ("WHICH MATTERS MORE?", c("which matters more"), "o")], 84)
    for side, lab, role, pic, t0 in (("a", "CERTAINTY", "o", "lock", t_c - .3), ("b", "FLEXIBILITY", "b", "house", t_f - .3)):
        cx, ok = vcard(base, d, lt, side, lab, role, None, t0, 41 if side == "a" else 43)
        if ok: cut(base, lt, pic, cx, VY0 + 300, 220, t0 + .3, rot=-4 if side == "a" else 4, disc=(role, 130), sfx=None)
    vs_disc(base, d, lt, t_f + .2)
    note(d, lt, 960, 912, "And why? Tell us in the comments.", 56, t_why, INK, PAPER, "ma")
def cam_question(L): return [(0, 700, 470, 1.12), (1.4, 960, 540, 1.0), (L, 960, 545, 1.03)]

# ======================================================================== 13 limits: endcards.recap_cards
def s_limits(base, d, lt, cam):
    c = C("s13"); ts = [c("our two rates match"), c("we let the bank"), c("we compared two years")]; t_note = c("in four of our five")
    global LIM_HOP, LIM_TILT
    LIM_HOP = [[c("real deals depend")], [c("in reality it moves")], [c("and left out fees"), c("not what's left owing")]]
    LIM_TILT = [[c("and they change often")], [c("in both directions")], []]
    deco(base, cam, "blobO", 400, 600, .3); deco(base, cam, "blobB", 1520, 600, .3)
    head(d, lt, [("HONEST", .3, None), ("LIMITS", .55, "o")], 84)
    cards = (("Example rates", "REAL DEALS VARY"), ("One move, then held", "REAL RATES STEP"), ("Two years, no fees", "WHAT'S PAID, NOT OWED"))
    w, h = 450, 400; n = 3
    for i, (text, fig) in enumerate(cards):
        t0 = ts[i]; appear(lt, t0, .5, "slide")
        if lt < t0: continue
        u = clamp((lt - t0) / .5); e = back(u); k = i - 1; cx = 960 + k * 560; cy = 548 - (22 if k == 0 else 0)
        deg = -4.5 * k + (0 if k else 1.5) + (1 - e) * 10 * (1 if k <= 0 else -1); cy += 90 * (1 - e)
        cy += hop(lt, LIM_HOP[i], 16, .6); deg += 2.5 * math.sin(lt * 9) * sum(bump(lt, tt, .9) for tt in LIM_TILT[i])
        sp, boxes = endcards._recap_card(i + 1, text, fig, INK, w, h); rot_paste(base, sp, cx, cy, deg, 1.0, min(1, u * 2.5))
        rec("c", endcards._rbox((-w / 2, -h / 2, w / 2, h / 2), cx, cy, deg), f"card {i + 1}")
        for b, s in boxes: rec("t", endcards._rbox(b, cx, cy, deg), s)
    note(d, lt, 960, 832 + hop(lt, [c("these totals flatter the fix")], 10, .7), "in 4 of 5 futures the tracker also owes less", 58, t_note, INK, PAPER, "ma")   # QA r1 item 12: no underline
def cam_limits(L):
    c = C("s13")
    return camseq((0, 700, 450, 1.16), [(0, 960, 540, 1.0, 1.3), (c("match early november"), 900, 530, 1.04, 1.0), (c("we let the bank"), 960, 540, 1.0, 1.0),
                   (c("move once and hold"), 980, 530, 1.03, 1.0), (c("we compared two years"), 1000, 540, 1.04, 1.0), (c("in four of our five") - .3, 960, 545, 1.0, 1.0), (c("owing a little less"), 940, 530, 1.03, 1.0),
                   (c("so if anything"), 960, 535, 1.03, 1.2)], L, .02)

# ======================================================================== 14 three numbers: endcards.recap_checklist + FOC-1 focus on line 3
CL = ((("The gap today", GAP + " a month", "o")), ("The rise that wipes it out", "about " + BE + " points", "n"), ("The highest payment", HI + " (+2 future)", "b"))
for _l in CL: S_(_l[1])
CLX0, CLY0, CLX1, CLY1 = 170, 300, 1360, 880
def focus_u(lt):
    c = C("s14"); a, b = c("three the highest payment"), We("s14", "three hundred and sixty nine pounds")
    return ease((lt - a) / .6) * (1 - ease((lt - b - .3) / .6)), a, b
def s_three(base, d, lt, cam):
    c = C("s14"); ts = [c("one the gap"), c("two the rise"), c("three the highest")]; t_free = c("free independent guidance")
    global CL_PULSE; CL_PULSE = [c("here about one hundred"), c("here nearly one and three"), -99]
    deco(base, cam, "blobG", 1620, 620, .25); deco(base, cam, "dots", 1740, 230, .15)
    head(d, lt, [("THREE", .3, None), ("NUMBERS", .55, None)], 84)
    a = panel(base, lt, (CLX0, CLY0, CLX1, CLY1), .7, CARD, seed=27, frm=(0, 60)); fu, _, _ = focus_u(lt)
    stepy = (CLY1 - CLY0 - 60) / 3; geo = []
    if a > .02:
        for i, (pre, fig, role) in enumerate(CL):
            ym = CLY0 + 30 + stepy * (i + .5); t0 = ts[i]; al = fa(lt, t0, .3); bx = CLX0 + 60
            if i: d.line([X(CLX0 + 50), X(ym - stepy / 2), X(CLX1 - 50), X(ym - stepy / 2)], fill=mix(CARD, (200, 220, 240), a * .8), width=2)
            stroke(d, [(bx, ym - 26), (bx + 52, ym - 27), (bx + 53, ym + 26), (bx + 1, ym + 27), (bx, ym - 26)], fa(lt, c("three numbers") + .15 * i, .4), INK, 4, 40 + i, .9)
            sz, fz = 44, 62 * pulse(lt, [CL_PULSE[i]], .07); sp = tw(" ", sz, "o") * 1.4; segs = [(pre, "o", sz, INK), (fig, "a", fz, ROLE[role])]
            tot = sum(tw(s, z, f) for s, f, z, _ in segs) + sp; k = min(1, (CLX1 - 50 - (bx + 96)) / tot)
            geo.append((ym, bx, k, segs, sp, al, t0, i))
            dim = .55 * fu if i != 2 else 0.0
            if i == 2 and fu > .01: al = al * (1 - fu)                       # line 3 is drawn by the focus layer while in focus
            x = bx + 96; base_y = ym + cap("o", sz * k) / 2
            for s, f, z, col in segs:
                w = tw(s, z * k, f)
                if f == "a" and i == 2:
                    ph = appear(lt, t0 + .55, .4, "marker")
                    if ph > .01 and fu < .99: hl(d, x, base_y - cap("a", z * k) - 5, x + w, base_y + 8, mix(CARD, HLC["b"], .95 * (1 - fu)), ph)
                T(d, x, base_y, s, z * k, f, mix(col, CARD, dim), "ls", al, CARD, dy=10 * (1 - eout((lt - t0) / .3))); x += w + sp * k
            stroke(d, [(bx + 8, ym - 4), (bx + 24, ym + 16), (bx + 66, ym - 42)], appear(lt, t0 + .25, .35, "marker"), mix(GREEN, CARD, dim), 10, 50 + i, .7)
    cut(base, lt, "calculator", 1620, 560, 190, 1.0, rot=4, disc=("g", 118), sfx=None)
    lines(d, lt, 1620, 740, "free, independent mortgage guidance exists", 40, t_free, 330, MUTED, PAPER, "ma")
    chime(lt, ts[-1] + .6)
    if fu > .01 and len(geo) == 3:                                             # FOC-1: line 3 grows towards the sheet's centre
        ym, bx, k, segs, sp, al, t0, i = geo[2]; sc = 1 + .22 * fu; cyf = (CLY0 + CLY1) / 2 + 10
        if fu > .02:                                                           # dim the rest of the sheet
            ov = Image.new("RGBA", (int((CLX1 - CLX0 - 40) * S), int((CLY1 - CLY0 - 40) * S)), CARD + (int(225 * fu),)); base.paste(ov, (int(X(CLX0 + 20)), int(X(CLY0 + 20))), ov)
        tot = sum(tw(s, z * k * sc, f) for s, f, z, _ in segs) + sp * k * sc
        x = (bx + 96) + ((CLX0 + CLX1) / 2 - tot / 2 - (bx + 96)) * fu; yc = ym + (cyf - ym) * fu; base_y = yc + cap("o", segs[0][2] * k * sc) / 2
        hb = cap("a", segs[1][2] * k * sc); band = Image.new("RGBA", (int((tot + 80) * S), int((hb + 70) * S)), CARD + (int(255 * min(1, fu * 1.6)),))
        base.paste(band, (int(X(x - 40)), int(X(base_y - hb - 40))), band)              # QA r1 item 9: nothing shows through behind the enlarged line
        for s, f, z, col in segs:
            w = tw(s, z * k * sc, f)
            if f == "a": hl(d, x, base_y - cap("a", z * k * sc) - 5, x + w, base_y + 8, mix(CARD, HLC["b"], .95), 1.0)
            T(d, x, base_y, s, z * k * sc, f, col, "ls", 1.0, CARD); x += w + sp * k * sc
def cam_three(L):
    c = C("s14"); _, a, b = focus_u(0)
    return camseq((0, 720, 430, 1.15), [(0, 960, 540, 1.0, 1.3), (c("three numbers") - .2, 930, 510, 1.03, 1.0), (c("one the gap"), 900, 480, 1.04, 1.0),
                   (c("tracker payments today"), 940, 500, 1.04, 1.0), (c("two the rise"), 930, 520, 1.04, 1.0), (c("wipe that gap out"), 960, 530, 1.03, 1.0),
                   (a - .3, 960, 540, 1.0, 1.0), (c("if rates went the wrong way"), 960, 535, 1.03, 1.4), (c("about one thousand three hundred"), 960, 540, 1.0, 1.4),
                   (c("free independent guidance") - .2, 1000, 530, 1.03, 1.0), (c("is also available"), 960, 540, 1.0, 1.2)], L, .01)

# ======================================================================== 15 in short: reveals.circled_figure
def s_inshort(base, d, lt, cam):
    c = C("s15"); t_card, t_fig, t_note = c("the tracker stays cheaper"), c("nearly one and three quarter"), c("that's how far")
    deco(base, cam, "dots", 1700, 880, .15); deco(base, cam, "blobB", 1500, 500, .3)
    # QA r1 item 3: title words on "fixed rate or tracker / which costs less", card and footer on "on our example", label written
    # on as the comparison is read; camera beats back to each title word on "Cheaper can't be known... Affordable can."
    kline(d, lt, 110, 150, [("CHEAPER?", c("which costs less"), INK, None), ("OR", c("on our example") - .2, INK, None), ("AFFORDABLE?", c("on our example") + .1, INK, None)], 84, "a")
    CB = (210, 290, 1270, 850); a = panel(base, lt, CB, c("a two year fix costs") + .9, CARD, seed=17); rb = (350, 470, 1150, 760)
    if a > .02:
        T(d, 260, 330, write_on("BREAK-EVEN RISE", lt, c("a month more than"), 6), 42 * pulse(lt, [t_card], .06), "o", MUTED, a=1, on=CARD)
        fig = S_("about " + BE + " points"); size = fit_size(fig, 170, "a", 820) * pulse(lt, [c("stress case not a forecast")], .05)
        cut(base, lt, "house", (CB[0] + CB[2]) / 2, 600, 190, c("a two year fix costs") + 1.3, rot=4, disc=("b", 118), sfx=None, t1=t_fig - .65)   # Darran 7 Dec
        bx = reveals._fig(d, lt, (CB[0] + CB[2]) / 2, 470, fig, size, t_fig - .3, None, None, "a", INK, CARD, "m")
        T(d, 260, 800, "Example deals, 2 years", 26, "r", MUTED, a=fa(lt, c("a two year fix costs") + 1.4), on=CARD)
        rb = (max(CB[0] + 40, bx[0] - 46), bx[1] - 44, min(CB[2] - 40, bx[2] + 46), bx[3] + 50)
        ring(d, rb, appear(lt, t_fig + .3, .6, "marker"), BLUE, 9, 3)
    n = lines(d, lt, 1330, 372, "below: tracker; above: fix", 64, t_note, 470, INK)
    arrow(d, (1400, 372 + n * 61 + 40), (rb[2] + 30, (rb[1] + rb[3]) / 2 + 30), appear(lt, t_note + .5, .45, "marker"), INK, 6, -.25)
def cam_inshort(L):
    c = C("s15"); t_card = c("the tracker stays cheaper")
    return camseq((0, 560, 260, 1.2), [(c("which costs less") - .3, 620, 300, 1.15, 1.0), (c("a two year fix costs") - .6, 860, 470, 1.06, 1.2),
                   (c("a month more than"), 820, 520, 1.05, 1.0), (c("from day one"), 900, 500, 1.04, 1.0), (t_card - .45, 960, 540, 1.0, 1.0), (c("is far enough"), 1000, 530, 1.04, 1.0),
                   (c("stress case not a forecast"), 940, 530, 1.04, 1.0), (c("what the fix really sells"), 900, 520, 1.05, 1.0),
                   (c("paid for up front"), 960, 540, 1.0, 1.0), (c("cheaper can't be known"), 820, 470, 1.05, 1.0), (c("affordable can"), 1000, 470, 1.05, 1.0)], L, .0)

# ======================================================================== 16 next time (fallback: reveals.stamp, 'NEXT TIME') and the end card
def s_next(base, d, lt, cam):
    c = C("s16"); t_title, t_stamp = c("next time"), c("why savings can shrink")
    deco(base, cam, "blobG", 1500, 560, .3)
    CB = (160, 300, 1340, 780); a = panel(base, lt, CB, .3, CARD, seed=8)
    if a > .02:
        s = "WHY SAVINGS SHRINK"; size = fit_size(s, 170, "a", 1040)
        reveals._fig(d, lt, 230, 360, s, size, t_title + .2, None, None, "a", INK, CARD)
    appear(lt, t_stamp + .5, .26, "pop"); u = clamp((lt - t_stamp - .5) / .26)
    if u > 0:
        sc = 1 + .3 * (1 - back(u)); sp = reveals._stamp_sprite("NEXT TIME", reveals.INKROLE["g"], 360, 140)
        rec("t", rot_paste(base, sp, 1010, 650, -8, sc, min(1, u * 3) * .93), "NEXT TIME")
    cut(base, lt, "piggybank", 1620, 540 + hop(lt, [c("the balance goes up"), c("the balance goes up") + .55], 16, .5), 220, .8, rot=5, disc=("g", 130))
def cam_next(L):
    c = C("s16")
    return camseq((0, 760, 520, 1.1), [(0, 960, 540, 1.0, 1.3), (c("even while the balance"), 1040, 535, 1.03, 1.0), (c("subscribe so you"), 960, 540, 1.0, 1.0),
                   (c("thanks for watching"), 940, 530, 1.03, 1.4)], L, .0)
DISCLOSURE = "The narration is an AI-generated voice. General information only, not financial advice."
def s_end(base, d, lt, cam):
    l1, l2 = DISCLOSURE.split(". ", 1); endcards.end_card(base, d, lt, cam, line1=l1 + ".", line2=l2)
def cam_end(L): return [(0, 960, 540, 1.0), (L, 960, 540, 1.0)]

# ---------------------------------------------------------------- timeline: scenes and shots
def sdur(k): return LEAD + AUD[k] + HOLD
SCENES = []; _t = 0.0
for k, dur in [("s01", sdur("s01")), ("sting", STING)] + [(k, sdur(k)) for k in VOICED[1:-1]] + [("s16", max(11.0, sdur("s16"))), ("end", ENDC)]:
    SCENES.append(dict(k=k, start=_t, dur=dur)); _t += dur
TOTAL = _t; SBY = {s["k"]: s for s in SCENES}
# shot: (scene key, draw fn, camera fn, start offset in the scene, label, logo)
R, I_ = LBL_RATES, LBL_ILL
SHOTDEF = [("s01", s_hook, cam_hook, 0, R, True), ("sting", s_sting, None, 0, None, False),
           ("s03", s_newfact, cam_newfact, 0, R, True), ("s03", s_roadmap, cam_roadmap, "first what each", None, True),
           ("s04", s_deals, cam_deals, 0, R, True), ("s05", s_price, cam_price, 0, R, True), ("s06", s_futures, cam_futures, 0, I_, True),
           ("s07", s_breakeven, cam_breakeven, 0, R, True), ("s08", s_upfront, cam_upfront, 0, R, True), ("s09", s_budget, cam_budget, 0, R, True),
           ("s10", s_exit, cam_exit, 0, R, True), ("s11", s_fair, cam_fair, 0, None, True), ("s12", s_question, cam_question, 0, None, True),
           ("s13", s_limits, cam_limits, 0, R, True), ("s14", s_three, cam_three, 0, R, True), ("s15", s_inshort, cam_inshort, 0, R, True),
           ("s16", s_next, cam_next, 0, None, True), ("end", s_end, cam_end, 0, None, False)]
# QA r1 item 15 (HELD for Darran): pictures for scenes that have none. Fill this to add them without touching the scene code:
# shot name -> [(picture, x, y, size, cue phrase or scene seconds, disc role)], drawn after the scene, fit-checked like everything else.
EXTRA_PICS = {}
def _with_pics(fn, k, name):
    def w(base, d, lt, cam):
        fn(base, d, lt, cam)
        for j, (pic, x, y, size, cue, role) in enumerate(EXTRA_PICS.get(name, [])):
            cut(base, lt, pic, x, y, size, Wt(k, cue) if isinstance(cue, str) else cue, rot=(-4, 4)[j % 2], disc=(role, int(size * .62)), sfx=None)
    w.__name__ = fn.__name__; return w
SHOTS = []
for k, fn, cf, off, lab, logo in SHOTDEF:
    sc = SBY[k]; o = off if isinstance(off, (int, float)) else Wt(k, off)
    if EXTRA_PICS.get(fn.__name__[2:]): fn = _with_pics(fn, k, fn.__name__[2:])
    SHOTS.append(dict(k=k, fn=fn, cf=cf, start=sc["start"] + o, scene_start=sc["start"], label=lab, logo=logo, name=fn.__name__[2:]))
for i, sh in enumerate(SHOTS):
    sh["end"] = SHOTS[i + 1]["start"] if i + 1 < len(SHOTS) else TOTAL; L = sh["end"] - sh["scene_start"]
    sh["cam"] = sh["cf"](L) if sh["cf"] else [(0, 960, 540, 1.0), (L, 960, 540, 1.07)]
    sh["dir"] = (1, 0) if i % 2 == 0 else (0, 1)
def shot_at(t):
    for i, sh in enumerate(SHOTS):
        if sh["start"] <= t < sh["end"]: return i
    return len(SHOTS) - 1

# ---------------------------------------------------------------- frames
def render_shot(i, t, fit=False):
    sh = SHOTS[i]; lt = t - sh["scene_start"]; cam = cam_at(sh["cam"], lt, sh["end"] - sh["scene_start"])
    return stage(sh["fn"], lt, cam, None, fit, seed=i + 1)
def overlays(out, i, t, items=None, a_lab=None, logo=None):
    sh = SHOTS[i]; lt0 = t - sh["start"]
    lg = (1.0 if i == 0 else ease(lt0 / .3)) if sh["logo"] else 0.0
    out = kit.finish(out, lg if logo is None else logo, items)
    if sh["label"]:
        al = 1.0 if a_lab is None else a_lab
        spr, box, tbox = label_sprite(sh["label"]); kit._put(out, spr, al)
        if items is not None and al > .5: items += [("c", box, "label"), ("t", tbox, sh["label"])]
    return out
def _put_clip(out, spr, ox, oy, xmax, ymax):
    """Paste a HUD sprite shifted by (ox, oy), keeping only the part left of xmax and above ymax."""
    x, y, rgb, al = spr; x, y = x + ox, y + oy; h, w = rgb.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(xmax, x + w, W), min(ymax, y + h, H)
    if x1 <= x0 or y1 <= y0: return
    r = rgb[y0 - y:y1 - y, x0 - x:x1 - x]; a_ = al[y0 - y:y1 - y, x0 - x:x1 - x]; reg = out[y0:y1, x0:x1].astype(np.float32)
    out[y0:y1, x0:x1] = (reg * (1 - a_) + r * a_).astype(np.uint8)
def frame(t, fit=False):
    i = shot_at(t); sh = SHOTS[i]
    if i + 1 < len(SHOTS) and t >= sh["end"] - TRD:                                     # paper slide: the next sheet slides over this one
        p = (t - (sh["end"] - TRD)) / TRD; nx = SHOTS[i + 1]
        a = render_shot(i, t); b = render_shot(i + 1, nx["start"])
        out = TR.paper_slide(a, b, p, sh["dir"])
        la = (1 - p) * (1.0 if sh["logo"] else 0) + p * (1.0 if nx["logo"] else 0)
        out = kit.finish(np.ascontiguousarray(out), la, None)
        # QA r1 item 13: each corner label rides on its own sheet (the old one is covered by the incoming sheet, the new one slides in
        # with it), so two labels never cross-fade on top of each other
        e = ease(p); dx, dy = int(sh["dir"][0] * W * (1 - e)), int(sh["dir"][1] * H * (1 - e))
        if sh["label"]: _put_clip(out, label_sprite(sh["label"])[0], 0, 0, dx if dx else W, dy if dy else H)
        if nx["label"]: _put_clip(out, label_sprite(nx["label"])[0], dx, dy, W, H)
        return (out, []) if fit else out
    r = render_shot(i, t, fit); out, items = r if fit else (r, None)
    out = overlays(out, i, t, items)
    return (out, items) if fit else out

# ---------------------------------------------------------------- checks
def _fit_part(ts):
    bad = {}
    for t in ts:
        _, items = frame(t, True)
        for s, why in kit.fit_items(items): bad.setdefault((s, why), t)
    return bad
def fit_check(step=.25, t0=0.0, t1=None):
    ts = [i * step for i in range(int(math.ceil((TOTAL if t1 is None else t1) / step))) if i * step >= t0]; n = len(ts)
    from multiprocessing import Pool
    with Pool(2) as p: parts = p.map(_fit_part, [ts[j::2] for j in range(2)])
    bad = {}
    for pr in parts:
        for kk, tt in pr.items():
            if kk not in bad or tt < bad[kk]: bad[kk] = tt
    for (s, why), tt in sorted(bad.items(), key=lambda kv: kv[1]):
        sh = SHOTS[shot_at(tt)]; print(f"FIT FAIL {sh['name']} @{tt:.2f}s (scene {tt - sh['scene_start']:.2f}): {s!r} {why}")
    print(f"fit check ({n} sampled times, camera applied):", "PASS" if not bad else f"{len(bad)} problems"); return not bad, n
SCRIPT_SCREEN = [P0 + " · 25 years · two example deals", "2-year fix 5.97%", "£1,284.94 a month", "Tracker 4.68%", "£1,132.20 a month", "£152.74 a month cheaper",
                 "about £3,666 over 2 years", "£1,583 AHEAD", "BANK RATE 4.00% + 0.68", "5.97%", "4.68%", "fix about 1.3 points higher", "FIXED 5.97%", "TRACKER 4.68%",
                 "gap £152.74 a month", "about £3,666 over 2 years if nothing moves", "£3,666", "£2,637", "£1,583", "£600", "£5,643", "£1,189.34", "£1,247.91", "£1,369.16",
                 "£1,022.36", "about 1.3 points", "£916.44", "about 1.73 points", "move a year in: about 2.59 points", "nearly 7 quarter-point rises in 6 months: a stress case",
                 "about 1.31 points", "in the +2 future the tracker is only £84.22 a month above the fix", "TRACKER: £346.80 SWING", "£3,928.48", "example: 2% of £196,423.95",
                 "more than the £3,666 the tracker saves if nothing moves", "£152.74 a month", "£1,369.16 (+2 future)"]
def drawn_texts():
    """Every text string each shot draws (final state), in draw order."""
    out = {}
    for sh in SHOTS:
        V.FIT = []; base = Image.new("RGB", (CW, CH), PAPER); sh["fn"](base, ImageDraw.Draw(base), 9999.0, (960, 540, 1))
        out[sh["name"]] = [n for k_, b_, n in V.FIT if k_ == "t" and n]; V.FIT = None
    return out
def _nz(s): return re.sub(r"\s+", " ", s.replace("\u2019", "'")).strip()
DARRAN_721 = {"DIFFERENCE OVER 2 YEARS"}   # Darran's change in chat, Mon 7 Dec 2026 21:28 (noted on the Script tab)
def figures_report():
    """(1) every on-screen figure the script lists is drawn, word for word; (2) every drawn string carrying a digit or a
    pound sign appears word for word in the script's scene plan (ruler tick labels excepted: generated from the asserted scale)."""
    plan = _nz(open(os.path.join(BD, "script_scene_plan.txt")).read()); dt = drawn_texts()
    joined = {k: _nz(" ".join(v)) for k, v in dt.items()}; allj = " | ".join(joined.values())
    for s in SCRIPT_SCREEN: assert _nz(s) in allj, f"script figure not drawn as written: {s!r}"
    ticks = {g(v) for v in range(1000, 1401, 100)}; n = 0
    for k, v in dt.items():
        for s in v:
            if re.search(r"[0-9£]", s) and s not in ticks and s not in DARRAN_721:
                assert _nz(s) in plan, f"{k}: drawn text not in the script: {s!r}"; n += 1
    for s in (LBL_RATES, LBL_ILL): assert s in plan
    return len(SCRIPT_SCREEN), n
# ---------------------------------------------------------------- sound
def sfx_events():
    ev = []
    for i, sh in enumerate(SHOTS):
        V.COLLECT = []; base = Image.new("RGB", (CW, CH), PAPER); d = ImageDraw.Draw(base)
        sh["fn"](base, d, 9999.0, (960, 540, 1))
        for t0, nm, dd in V.COLLECT:
            ta = sh["scene_start"] + t0
            if sh["start"] - .05 <= ta < sh["end"] - .3: ev.append((ta, nm, dd))
        if i: ev.append((sh["start"] - TRD * .55, "whoosh", 0))
    V.COLLECT = None; ev.sort(); out = []; gap = dict(marker=.5, slide=.4)
    for e in ev:
        if not any(e[1] == o[1] and abs(e[0] - o[0]) < gap.get(e[1], .25) for o in out): out.append(e)
    return out
VOL = dict(whoosh=.5, pop=.45, ticks=.4, chime=.55, sting=.9, marker=.5, slide=.45)
def mix_audio(mux=True):
    x = os.path.join(KIT, "sfx"); sd = SEG
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{x}/whoosh.mp3", "-af", "atrim=0.08:0.62,asetpts=PTS-STARTPTS,atempo=1.9,highpass=f=2400,lowpass=f=9000,afade=t=in:d=0.03,afade=t=out:st=0.16:d=0.12,volume=1.6", f"{sd}/marker.wav"])
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{x}/whoosh.mp3", "-af", "atempo=0.7,highpass=f=300,lowpass=f=1500,afade=t=in:d=0.08,afade=t=out:st=0.5:d=0.5,volume=1.2", f"{sd}/slide.wav"])
    src = lambda nm: f"{sd}/{nm}.wav" if nm in ("marker", "slide") else f"{x}/{nm}.mp3"
    ev = sfx_events(); ins, filt, lab = [], [], []
    for j, (tt, nm, dd) in enumerate(ev):
        ins += ["-i", src(nm)]; ms = int(max(0, tt) * 1000)
        trim = f"atrim=0:{dd:.2f},afade=t=out:st={max(0, dd - .15):.2f}:d=0.15," if nm == "ticks" else ""
        filt.append(f"[{j}:a]{trim}aformat=sample_rates=48000:channel_layouts=stereo,adelay={ms}|{ms},volume={VOL[nm]}[s{j}]"); lab.append(f"[s{j}]")
    filt.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0,apad=whole_dur={TOTAL:.2f}[out]")
    sfxw = f"{sd}/sfx_track.wav"; open(f"{sd}/sfx_filter.txt", "w").write(";".join(filt))
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex_script", f"{sd}/sfx_filter.txt", "-map", "[out]", "-t", f"{TOTAL:.2f}", sfxw])
    ins, filt, lab = [], [], []
    for i, k in enumerate(VOICED):
        ins += ["-i", os.path.join(AUD_DIR, k + ".mp3")]; ms = int((SBY[k]["start"] + LEAD) * 1000)
        filt.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={ms}|{ms}[a{i}]"); lab.append(f"[a{i}]")
    nv = len(VOICED); ins += ["-stream_loop", "-1", "-i", f"{x}/music.mp3", "-i", sfxw]; mi, si = nv, nv + 1
    filt.append("".join(lab) + f"amix=inputs={nv}:normalize=0,apad=whole_dur={TOTAL:.2f},asplit=2[v1][v2]")
    filt.append(f"[{mi}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{TOTAL:.2f},asetpts=PTS-STARTPTS,volume=0.12,afade=t=in:d=2,afade=t=out:st={TOTAL-1.5:.2f}:d=1.5[mus]")
    filt.append("[mus][v2]sidechaincompress=threshold=0.02:ratio=10:attack=30:release=600[duck]")
    filt.append(f"[v1][duck][{si}:a]amix=inputs=3:normalize=0,atrim=0:{TOTAL:.2f}[aout]")
    pre = f"{sd}/premix.wav"
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(filt), "-map", "[aout]", "-ar", "48000", pre])
    # two-pass linear loudnorm to -16 LUFS, then a true-peak limiter (house method for final files)
    e = _run(["ffmpeg", "-hide_banner", "-i", pre, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"]).stderr
    m = json.loads(e[e.rindex("{"):e.rindex("}") + 1])
    ln = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    fin = f"{sd}/final_audio.wav"
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", pre, "-af", f"{ln},aresample=192000,alimiter=limit=0.79:attack=1:release=60:level=false,aresample=48000", "-ar", "48000", fin])
    if not mux: return fin, len(ev)
    silent = f"{sd}/silent.mp4"; open(f"{sd}/list.txt", "w").write("".join(f"file '{sd}/c{j:02d}.mp4'\n" for j in range(NCH)))
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{sd}/list.txt", "-c", "copy", silent])
    outp = os.path.join(OUT, "e10_full.mp4")
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", fin, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                           "-t", f"{TOTAL:.2f}", "-movflags", "+faststart", outp])
    from collections import Counter
    cnt = Counter(e_[1] for e_ in ev); print("master", round(TOTAL, 2), "s,", len(ev), "sound effects", dict(cnt)); return outp, len(ev), dict(cnt)
def loudness(path):
    e = _run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-filter_complex", "ebur128=peak=true", "-f", "null", "-"]).stderr
    tail = e[e.rindex("Summary:"):]; I_ = float(re.search(r"I:\s+(-?[0-9.]+) LUFS", tail).group(1)); tp = float(re.search(r"Peak:\s+(-?[0-9.]+) dBFS", tail).group(1))
    return I_, tp

# ---------------------------------------------------------------- render
NCH = 24
def render_chunk(j):
    n = round(TOTAL * FPS); n0, n1 = n * j // NCH, n * (j + 1) // NCH; out = os.path.join(SEG, f"c{j:02d}.mp4")
    if os.path.exists(out) and os.path.exists(out + ".done"): return out
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-threads", "1", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for f in range(n0, n1): p.stdin.write(np.ascontiguousarray(frame(f / FPS)).tobytes())
    p.stdin.close(); p.wait(); open(out + ".done", "w").write("ok"); return out
def render_range(args):
    j, f0, f1 = args; out = os.path.join(SEG, f"o{j:02d}.mp4")
    if os.path.exists(out + ".done"): return out
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-threads", "1", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for f in range(f0, f1): p.stdin.write(np.ascontiguousarray(frame(f / FPS)).tobytes())
    p.stdin.close(); p.wait(); open(out + ".done", "w").write("ok"); return out
def opening(t_end, nparts=8):
    """Darran's review of the opening (7 Dec): frames 0..t_end with the final mix trimmed to match; review copy in out/."""
    n = round(t_end * FPS); parts = [(j, n * j // nparts, n * (j + 1) // nparts) for j in range(nparts)]
    from multiprocessing import Pool
    tile2()
    with Pool(2) as p: segs = p.map(render_range, parts, chunksize=1)
    fin, nev = mix_audio(mux=False); sd = SEG
    open(f"{sd}/olist.txt", "w").write("".join(f"file '{x}'\n" for x in segs))
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{sd}/olist.txt", "-c", "copy", f"{sd}/opening_silent.mp4"])
    outp = os.path.join(OUT, "e10_opening_review.mp4")
    pl = os.path.join(sd, "x264p")                                                     # two-pass 3.5 Mb/s keeps the review file under 100 MB
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{sd}/opening_silent.mp4", "-c:v", "libx264", "-preset", "medium", "-b:v", "3500k", "-pass", "1",
                           "-passlogfile", pl, "-an", "-f", "null", "-"])
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{sd}/opening_silent.mp4", "-i", fin, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium",
                           "-b:v", "3500k", "-pass", "2", "-passlogfile", pl, "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
                           "-af", f"afade=t=out:st={t_end - .6:.2f}:d=0.6", "-t", f"{t_end:.2f}", "-movflags", "+faststart", outp])
    return outp
def cues():
    s1 = SBY["s01"]["start"]
    rep = dict(TOTAL=round(TOTAL, 2), scenes={s["k"]: [round(s["start"], 2), round(s["dur"], 2)] for s in SCENES},
               shots={sh["name"]: [round(sh["start"], 2), round(sh["end"], 2)] for sh in SHOTS},
               T1_first_evidence=round(s1 + Wt("s01", "one hundred and fifty two"), 2), T2_hook_end=round(s1 + LEAD + AUD["s01"], 2),
               T3_roadmap_end=round(SBY["s03"]["start"] + LEAD + AUD["s03"], 2), T4_first_payoff=round(SBY["s06"]["start"] + Wt("s06", "four futures out of five"), 2),
               T5_second_reveal=round(SBY["s08"]["start"], 2), T6_question=round(SBY["s12"]["start"], 2),
               FOC1_focus=[round(SBY["s14"]["start"] + focus_u(0)[1], 2), round(SBY["s14"]["start"] + focus_u(0)[2], 2)],
               question_at_pct=round(100 * SBY["s12"]["start"] / (TOTAL - ENDC), 1), voice_seconds=round(sum(AUD.values()), 2))
    json.dump(rep, open(os.path.join(BD, "timeline.json"), "w"), indent=1); return rep
def sheet(ts, path, cols=2, w=640):
    h = w * 9 // 16; ims = [Image.fromarray(frame(t)).resize((w, h), Image.LANCZOS) for t in ts]
    sh = Image.new("RGB", (cols * w, h * ((len(ims) + cols - 1) // cols)), INK)
    for j, im in enumerate(ims): sh.paste(im, ((j % cols) * w, (j // cols) * h))
    sh.save(path, quality=88); return path

if __name__ == "__main__":
    mode = (sys.argv[1:] or ["cues"])[0]
    if mode == "preview":
        ts = [float(a) for a in sys.argv[2:]]; print(sheet(ts, os.path.join(OUT, "preview.jpg"), 2, 960))
    elif mode == "check":
        a = [float(x) for x in sys.argv[2:4]]; print("figures:", figures_report(), "script figures drawn and asserted"); ok, n = fit_check(.25, *a); sys.exit(0 if ok else 1)
    elif mode == "render":
        ok, n = fit_check()
        if not ok: sys.exit("fit check failed: fix before rendering")
        from multiprocessing import Pool
        t0 = time.time(); tile2()
        with Pool(2) as p: p.map(render_chunk, range(NCH), chunksize=1)
        print("render seconds", round(time.time() - t0))
    elif mode == "mix":
        outp, n, cnt = mix_audio(); I_, tp = loudness(outp); print(f"loudness {I_} LUFS, true peak {tp} dBTP")
        json.dump(dict(cues(), sfx=n, sfx_by_type=cnt, loudness_LUFS=I_, true_peak_dBTP=tp), open(os.path.join(BD, "timeline.json"), "w"), indent=1)
    elif mode == "sheet":
        print(sheet([sh["end"] - (1.0 if sh["name"] not in ("sting",) else .6) for sh in SHOTS], os.path.join(OUT, "contact_sheet.jpg")))
    elif mode == "cues": print(json.dumps(cues(), indent=1))
    elif mode == "opening":
        te = SHOTS[[sh["name"] for sh in SHOTS].index("futures")]["end"]; ok, n = fit_check(.25, 0, te)
        if not ok: sys.exit("fit check failed: fix before rendering")
        t0 = time.time(); print(opening(te), "render seconds", round(time.time() - t0))
    elif mode == "time":
        t0 = time.time(); [frame(float(a)) for a in sys.argv[2:]]; print("s/frame", (time.time() - t0) / max(1, len(sys.argv) - 2))
