"""E08 Short C (finding the yearly fee on your own pension). Built on the approved Short B/A harness (build_pots_B.py, build_e08_shorts.py).

Voice (Darran approved 30 Nov 2026 16:32, proposal e08/shorts/shortC_proposal.md at 0ce6f02): two NEW lines (Alistair l30f87tf05uxyknGdDw6,
Eleven v4 defaults, one take each: hook 100 characters, closing 119 characters = 2 credits) and the round-1 clip audio/e08_shortC_c1_s13.wav reused
for the bridge and the middle (one continuous cut from 0.10 s to 20.85 s, words unchanged; the natural pause between bridge and middle is kept).
Cue times are clip-local seconds from forced alignment (pocketsphinx) of the voiced clips.
Usage: python3 build_pots_C.py vtimes | vcheck | vstills t.. | vaudio | vrender | vsheet
"""
import os, sys, math, json, subprocess
OUTH = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, OUTH)
os.environ["FF_HS"] = os.environ.get("FF_HS", "/home/claude/hs/house-style")
import build_pots_B as PB                       # Short B harness (pill, dashed, ...); importing runs nothing
import build_e08_shorts as BM
from build_e08_shorts import *
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

WORKC = os.environ.get("FF_WORK_C", "/home/claude/work/c2"); os.makedirs(WORKC, exist_ok=True)
AUD = os.path.join(OUTH, "audio")

# ---------------- figures (all already accepted; re-derived and asserted) ----------------
assert FIG["GAP"] == "£46,547" and FIG["FEE"] == "1.00%"
assert round(100 * 46_547 / 199_149, 2) == 23.37

# =====================================================================================================
# Audio timeline. Clip-local alignment seconds -> Short seconds.
# =====================================================================================================
def _dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
HOOK_RAW = os.path.join(AUD, "e08_shortC_hook_raw.mp3"); CLOS_RAW = os.path.join(AUD, "e08_shortC_closing_raw.mp3"); C1 = os.path.join(AUD, "e08_shortC_c1_s13.wav")
HOOK_D, CLOS_D = _dur(HOOK_RAW), _dur(CLOS_RAW)
C1_A, C1_B = 0.10, 20.85                         # reuse cut of the round-1 clip (clip seconds); starts inside the pre-roll, ends in the pause after "asked"
LEAD = 0.12                                      # lead-in before the hook clip (the clip's own first word starts about 0.06 s in)
HOOK_OFF = LEAD
MID_PLACE = 9.50                                 # Short second at which the cut of the reused clip begins
CO = MID_PLACE - C1_A                            # Short time = CO + clip-local second of the reused clip
CLOS_OFF = MID_PLACE + (C1_B - C1_A) + .35
NARR_END = CLOS_OFF + CLOS_D
END_GAP_C, END_DUR_C = .35, 3.4
END_T = NARR_END + END_GAP_C; TOTAL = round(END_T + END_DUR_C, 2)
def HK(x): return HOOK_OFF + x
def MD(x): return CO + x
def Cl(x): return CLOS_OFF + x

CAPC = [(HK, .05, 1.60, "A 1 per cent pension fee"), (HK, 1.66, 5.45, "can cost you £46,547"), (HK, 5.50, 6.85, "over forty years."),
        (HK, 7.10, 8.30, "The number to check"), (HK, 8.36, 9.30, "is your own fee."),
        (MD, .26, 1.52, "So, where's the number?"), (MD, 1.79, 3.84, "On a yearly pension statement,"), (MD, 3.84, 5.43, "or in the provider's app,"),
        (MD, 5.43, 7.17, "look for a line called something like"), (MD, 7.17, 9.68, "total charges, ongoing charges,"),
        (MD, 9.81, 11.63, "or annual management charge."), (MD, 12.05, 13.55, "It's shown as a percentage,"), (MD, 13.68, 15.48, "and often in pounds too."),
        (MD, 15.48, 17.17, "If there are several, add them up."), (MD, 17.58, 18.87, "If it can't be found,"), (MD, 18.87, 20.80, "the provider has to say when asked."),
        (Cl, 0.0, 1.97, "That line is your pension fee."), (Cl, 2.30, 3.35, "At 1 per cent,"), (Cl, 3.42, 4.86, "a fee can quietly take"),
        (Cl, 4.90, 6.80, "nearly a quarter of your pension."), (Cl, 7.05, 8.20, "Check your fees.")]
for _, _, _, _s in CAPC:
    for bad in ("%", "ISA", "SIPP", "401", "".join(map(chr, (109, 111, 120, 108, 111, 111, 112)))): assert bad.lower() not in _s.lower(), _s
def captions_C():
    rows = [(f(a), f(b), s) for f, a, b, s in CAPC]
    for (a0, b0, _), (a1, _, _) in zip(rows, rows[1:]): assert b0 <= a1 + .02, (b0, a1)
    return rows
def srt_C():
    def ts(t):
        ms = int(round(t * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    rows = captions_C() + [(END_T, TOTAL - .05, BM.DISCLOSURE)]
    return "\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n{s}\n" for i, (a, b, s) in enumerate(rows, 1))

# transitions (slide up, eout, 0.5 s) start 0.25 s before the word that opens the next slide
TRS = [(MD(.28) - .25, "hook", "where"),            # on the spoken bridge "So,"
       (MD(5.43) - .25, "where", "look"),           # "look for a line"
       (MD(12.05) - .25, "look", "what"),           # "It's shown"
       (MD(17.58) - .25, "what", "cant"),           # "If it can't be found"
       (Cl(.03) - .25, "cant", "close"),           # closing, first word
       (END_T - .45, "close", "end")]
TRS = [((a, a + .5) if n != "end" else (a, END_T), o, n) for a, o, n in TRS]
SCENES = ["hook", "where", "look", "what", "cant", "close", "end"]
WIN = (290, 1296); SLIDE = WIN[1] - WIN[0] - 6

TX = dict(bar0=HK(.15), bar1=HK(.45), br=HK(1.83), zh=HK(2.35), yrs=HK(5.48), pill=HK(8.40),
          ca=MD(1.95), za=MD(2.74), cb=MD(4.11), zb=MD(4.45),
          r1=MD(7.17), r2=MD(8.56), r3=MD(10.0),
          pc=MD(12.30), zp=MD(12.70), chip=MD(14.14), eq=MD(15.77), calc=MD(16.54),
          pv=MD(18.96), say=MD(19.86),
          zl=Cl(1.0), qt=Cl(4.60), zq=Cl(5.23), tg=Cl(7.11), end=END_T)

def eo(t, t0, d=.5): return eout(clamp((t - t0) / d))
def TCg(d, ymid, s, size, t, t0, f="o", fill=INK, on=CARD, maxw=600, dur=.45, zk=None, zt=0.0, zd=1.6):
    """Text that grows in as spoken (scale .6 -> 1, fading up) and optionally zooms once."""
    g = eo(t, t0, dur)
    if g <= .03: return
    sz = fz(s, size, f, maxw / (1.25 if zk else 1.0)) * (.6 + .4 * g) * (zoom(t, zt, zd, zk) if zk else 1.0)
    TCm(d, ymid, s, sz, f, fill, min(1, g * 2), on)

ORG_D = (214, 100, 10); PALE = (255, 226, 190)
def dslot(d, box, name="slot", col=None):
    """Dashed empty slot that the spoken element grows into (recorded as a placeholder, not a card)."""
    PB.dashed(d, box, col or LIGHT, 16, 10, 5); rec("s", box, name)
def cpill(base, d, cx, cy, s, size, fill, t, t0, w_pad=22, name="pill"):
    g = eo(t, t0, .45)
    if g <= .03: return None
    sz = size * (.6 + .4 * g); box = PB.pill(base, d, cx, cy, s, sz, fill, w_pad * (.6 + .4 * g), a=min(1, g * 2)); rec("s", box, name); return box
def hdr2(d, l1, l2, hlcol=True):
    TC(d, 300, l1, 96, "a", INK, 1, maxw=700)
    l_, t_, r_, b_ = BM._ink(l2, fz(l2, 96, "a", 700), "a")
    if hlcol: hl(d, CA - (r_ - l_) / 2 - 12, 410 - 8, CA + (r_ - l_) / 2 + 12, 410 + (b_ - t_) + 10, mix(PAPER, HLC["o"], .95), 1.0)
    TC(d, 410, l2, 96, "a", INK, 1, maxw=700)
def lab(d): TC(d, 1304, LABEL, 38, "c", MUTED, 1, maxw=700)

# ---------------- pictures drawn in code ----------------
def doc_pic(d, cx, cy, sc=1.0):
    w, h = 120 * sc, 150 * sc; x0, y0 = cx - w / 2, cy - h / 2
    d.rounded_rectangle([X(x0), X(y0), X(x0 + w), X(y0 + h)], int(8 * S), fill=(255, 255, 255), outline=INK, width=int(4 * S))
    for k in range(6):
        yy = y0 + 22 * sc + k * 20 * sc; col = ORANGE if k == 3 else GRID2
        d.line([X(x0 + 16 * sc), X(yy), X(x0 + w - 16 * sc), X(yy)], fill=col, width=int((8 if k == 3 else 5) * S))
    rec("i", (x0 - 2, y0 - 2, x0 + w + 2, y0 + h + 2), "doc")
def phone_pic(d, cx, cy, sc=1.0):
    w, h = 92 * sc, 160 * sc; x0, y0 = cx - w / 2, cy - h / 2
    d.rounded_rectangle([X(x0), X(y0), X(x0 + w), X(y0 + h)], int(14 * S), fill=INK)
    d.rounded_rectangle([X(x0 + 7 * sc), X(y0 + 14 * sc), X(x0 + w - 7 * sc), X(y0 + h - 14 * sc)], int(6 * S), fill=(255, 255, 255))
    for k in range(5):
        yy = y0 + 32 * sc + k * 22 * sc; col = ORANGE if k == 2 else GRID2
        d.line([X(x0 + 17 * sc), X(yy), X(x0 + w - 17 * sc), X(yy)], fill=col, width=int((8 if k == 2 else 5) * S))
    rec("i", (x0 - 2, y0 - 2, x0 + w + 2, y0 + h + 2), "phone")

# =====================================================================================================
# Scenes (t = absolute Short second)
# =====================================================================================================
TOPT, BASEY, BW = 610, 1075, 160
BARS = {"L": (210, 370), "R": (710, 870)}
SHORT_H = 465 * (1 - .2337)                                   # the 1% pot is 23.37% shorter (same ratio as the accepted figure)
def bar(base, d, key, hfill, name):
    x0, x1 = BARS[key]
    d.rounded_rectangle([X(x0), X(TOPT), X(x1), X(BASEY)], int(22 * S), fill=CARD)
    if hfill > 3:
        d.rounded_rectangle([X(x0 + 7), X(BASEY - 7 - hfill), X(x1 - 7), X(BASEY - 7)], int(16 * S), fill=BLUE)
    d.rounded_rectangle([X(x0), X(TOPT), X(x1), X(BASEY)], int(22 * S), outline=INK, width=int(7 * S))
    rec("s", (x0, TOPT, x1, BASEY), "bar " + name)

def hook_scene(base, d, lt, cam, t=0.0):
    TC(d, 300, "PENSION FEE", 96, "a", INK, 1, maxw=700)
    TC(d, 408, "£100 a month, 6% a year, 40 years.", 34, "o", MUTED, 1, maxw=660)
    TC(d, 470, "A steady example, not a promise.", 34, "o", MUTED, 1, maxw=660)
    hl_ = 465 - 14
    g0 = eo(t, TX["bar0"], 1.0); g1 = eo(t, TX["bar1"], 1.0)
    bar(base, d, "L", hl_ * g0, "nofee"); bar(base, d, "R", hl_ * SHORT_H / 465 * g1 * (1.0), "fee")
    # unfilled part of the 1% pot: dashed pale-orange gap, with bracket and figure between the bars
    bp = eo(t, TX["br"], .6)
    ytop_s = BASEY - 7 - hl_ * SHORT_H / 465
    if bp > .03:
        gb = (718, TOPT + 8, 862, ytop_s)
        d.rectangle([X(gb[0]), X(gb[1]), X(gb[2]), X(gb[3])], fill=mix(CARD, PALE, bp))
        PB.dashed(d, gb, mix(CARD, ORG_D, bp), 12, 8, 4)
        yc = (TOPT + ytop_s) / 2; hh = (ytop_s - TOPT) / 2 * bp + 4
        for xb, sgn in ((396, 1), (684, -1)):
            d.line([X(xb + sgn * 22), X(yc - hh), X(xb), X(yc - hh), X(xb), X(yc + hh), X(xb + sgn * 22), X(yc + hh)], fill=ORG_D, width=int(9 * S), joint="curve")
        rec("s", (396 - 4, TOPT, 684 + 4, ytop_s), "bracket")
        TCg(d, (TOPT + ytop_s) / 2 + 2, FIG["GAP"], 64, t, TX["br"] + .35, "a", INK, PAPER, maxw=250, zk=.25, zt=TX["zh"], zd=2.0)
    TCg(d, ytop_s + 52, "OVER 40 YEARS", 34, t, TX["yrs"], "o", MUTED, PAPER, maxw=300)
    TC(d, BASEY + 28, "NO FEE", 44, "o", MUTED, 1, maxw=300, cx=290); TC(d, BASEY + 28, "1% FEE", 44, "o", MUTED, 1, maxw=300, cx=790)
    pb = (CA - 250, 1160, CA + 250, 1226)
    if t < TX["pill"] + .1: dslot(d, pb, "pill slot")
    cpill(base, d, CA, 1193, "YOUR FEE: ____ %", 50, ORANGE, t, TX["pill"], 30, "pill YOUR FEE")
    lab(d)

def where_scene(base, d, lt, cam, t=0.0):
    hdr2(d, "WHERE'S THE", "NUMBER?")
    for k, (box, ttl, t0, tz) in enumerate((((LA, 540, RA, 880), "YEARLY PENSION STATEMENT", TX["ca"], TX["za"]), ((LA, 920, RA, 1260), "PROVIDER'S APP", TX["cb"], TX["zb"]))):
        a = eo(t, t0, .4)
        if a < .5: dslot(d, box, f"slot {k}")
        if a > .02:
            cardf(base, box, CARD, 81 + k, a)
            if a > .5:
                cardf(base, (box[0], box[1], box[2], box[1] + 84), FILL["o"] if k == 0 else FILL["b"], 91 + k, 1.0)
                z = zoom(t, tz, .85, .2); zp = zoom(t, tz, .85, .1); fg = FG["o"] if k == 0 else FG["b"]
                TCm(d, box[1] + 42, ttl, fz(ttl, 44, "o", 600 / 1.2) * z, "o", fg, 1, FILL["o"] if k == 0 else FILL["b"])
                gp = eo(t, t0 + .05, .45); sc = (.6 + .4 * gp) * zp * (1.0 if k == 0 else .94)
                (doc_pic if k == 0 else phone_pic)(d, CA, (box[1] + 84 + box[3]) / 2, sc)
    lab(d)

NAMES = ("Total charges", "Ongoing charges", "Annual management charge")
def look_scene(base, d, lt, cam, t=0.0):
    hdr2(d, "LOOK FOR", "THIS LINE")
    box = (LA, 560, RA, 1100); cardf(base, box, CARD, 85); cardf(base, (LA, 560, RA, 644), FILL["b"], 86)
    TC(d, 582, "YOUR STATEMENT", 46, "o", FG["b"], 1, FILL["b"], maxw=600)
    for i, (nm, t0) in enumerate(zip(NAMES, (TX["r1"], TX["r2"], TX["r3"]))):
        yc = 704 + i * 130
        if i < 2: d.line([X(LA + 24), X(yc + 65), X(RA - 24), X(yc + 65)], fill=GRID2, width=int(3 * S))
        g = eo(t, t0, .45)
        if g < .5:
            d.line([X(CA - 150), X(yc), X(CA + 150), X(yc)], fill=LIGHT, width=int(6 * S)); rec("s", (CA - 150, yc - 4, CA + 150, yc + 4), "blank row")
        if g > .03:
            p = eo(t, t0 + .1, .5); wd = min(tw(nm, 52, "o"), 600)
            if p > .02: hl(d, CA - wd / 2 - 12, yc - 28, CA + wd / 2 + 12, yc + 30, mix(CARD, HLC["y"], .95), p)
            TCg(d, yc, nm, 52, t, t0, "o", INK, CARD, maxw=600)
    TC(d, 1146, "any one of these names", 42, "o", MUTED, 1, maxw=660)
    lab(d)

def what_scene(base, d, lt, cam, t=0.0):
    TC(d, 300, "WHAT IT LOOKS LIKE", 84, "a", INK, 1, maxw=700)
    box = (LA, 410, RA, 750); cardf(base, box, CARD, 87); cardf(base, (LA, 410, RA, 494), FILL["o"], 88)
    TC(d, 432, "Total charges", 50, "o", FG["o"], 1, FILL["o"], maxw=600)
    g = eo(t, TX["pc"], .45)
    if g < .5: TCm(d, 580, "__.__%", 110, "a", LIGHT, 1, CARD)
    TCg(d, 580, FIG["FEE"], 120, t, TX["pc"], "a", INK, CARD, maxw=560, zk=.2, zt=TX["zp"], zd=1.6)
    cb = (CA - 120, 658, CA + 120, 722)
    if eo(t, TX["chip"], .45) < .5: dslot(d, cb, "chip slot")
    cpill(base, d, CA, 690, "£ AMOUNT", 40, PALE, t, TX["chip"], 22, "chip")
    TC(d, 772, "Example figure, not your rate", 38, "o", MUTED, 1, maxw=660)
    eb = (LA, 850, RA, 980)
    a = eo(t, TX["eq"], .4)
    if a < .5: dslot(d, eb, "equation slot")
    else:
        cardf(base, eb, CARD, 89)
        TCg(d, 915, "CHARGE + CHARGE = YOUR FEE", 46, t, TX["eq"] + .1, "o", INK, CARD, maxw=600)
    cb2 = 1122
    if eo(t, TX["calc"], .5) < .05:
        d.ellipse([X(CA - 66), X(cb2 - 66), X(CA + 66), X(cb2 + 66)], outline=LIGHT, width=int(5 * S)); rec("s", (CA - 66, cb2 - 66, CA + 66, cb2 + 66), "calc slot")
    else: cutc(base, t, "calculator", cb2, 104, TX["calc"], rot=4, disc=("b", 72))
    TC(d, 1224, "Names and layout vary by provider.", 36, "o", MUTED, 1, maxw=660)
    lab(d)

def cant_scene(base, d, lt, cam, t=0.0):
    TC(d, 300, "CAN'T FIND IT?", 96, "a", INK, 1, maxw=700)
    box, tb = (LA, 430, RA, 960), (LA, 1020, RA, 1200)
    a = eo(t, TX["pv"], .4)
    if a < .5: dslot(d, box, "provider slot")
    if a > .02:
        cardf(base, box, CARD, 90, a)
        if a > .5:
            cardf(base, (LA, 430, RA, 514), FILL["n"], 92, 1.0)
            TCg(d, 472, "ASK THE PROVIDER", 48, t, TX["pv"] + .1, "o", FG["n"], FILL["n"], maxw=600)
            cutc(base, t, "bank", 745, 220, TX["pv"], rot=-3, disc=("o", 150))
    b = eo(t, TX["say"], .4)
    if b < .5: dslot(d, tb, "tag slot")
    if b > .02:
        cardf(base, tb, ORANGE, 93, b)
        if b > .5:
            TCg(d, 1075, "THEY HAVE TO", 54, t, TX["say"] + .05, "o", INK, ORANGE, maxw=600)
            TCg(d, 1150, "SAY WHEN ASKED", 54, t, TX["say"] + .15, "o", INK, ORANGE, maxw=600)
    lab(d)

def close_scene(base, d, lt, cam, t=0.0):
    hdr2(d, "THE LINE", "THAT MATTERS")
    box = (LA, 540, RA, 840); cardf(base, box, CARD, 94); cardf(base, (LA, 540, RA, 624), FILL["o"], 95)
    TC(d, 562, "Total charges", 50, "o", FG["o"], 1, FILL["o"], maxw=600)
    TCm(d, 705, FIG["FEE"], fz(FIG["FEE"], 110, "a", 560 / 1.2) * zoom(t, TX["zl"], 1.5, .2), "a", INK, 1, CARD)
    TC(d, 790, "YOUR PENSION FEE", 38, "o", MUTED, 1, CARD, maxw=600)
    TC(d, 864, "Example figure, not your rate", 38, "o", MUTED, 1, maxw=660)
    sb = (LA, 915, RA, 1176); g = eo(t, TX["qt"], .5)
    if g < .5: dslot(d, sb, "ring slot")
    else:
        zf = zoom(t, TX["zq"], 1.6, .2); sz = fz("23.37%", 120, "a", 380) * (.6 + .4 * g) * zf
        TCm(d, 1015, "23.37%", sz, "a", INK, min(1, g * 2), PAPER)
        l_, t_, r_, b_ = BM._ink("23.37%", sz, "a"); w_, h_ = r_ - l_, b_ - t_
        rb = (CA - w_ / 2 - 34, 1015 - h_ / 2 - 24, CA + w_ / 2 + 34, 1015 + h_ / 2 + 24); ring(d, rb, eo(t, TX["qt"] + .2, .6), ORANGE, 9, 5); rec("s", rb, "ring")
        TCg(d, 1150, "OF THE POT", 44, t, TX["qt"] + .3, "o", INK, PAPER, maxw=400)
    tg = (CA - 250, 1192, CA + 250, 1260)
    if t < TX["tg"] + .1: dslot(d, tg, "tag slot")
    cpill(base, d, CA, 1226, "CHECK YOUR FEES", 56, ORANGE, t, TX["tg"], 34, "pill CHECK")
    lab(d)

# =====================================================================================================
# Frames, transitions (same method as Short B: eout slide-up, moving content clipped to y 290-1296)
# =====================================================================================================
def _kind(t):
    for i, (tr, old, new) in enumerate(TRS):
        if t < tr[0]: return (old,)
        if t < tr[1]: return ("tr", old, new, tr)
    return ("end",)
def _fn(name, t):
    return {"hook": lambda b, d, lt, c: hook_scene(b, d, lt, c, t), "where": lambda b, d, lt, c: where_scene(b, d, lt, c, t),
            "look": lambda b, d, lt, c: look_scene(b, d, lt, c, t), "what": lambda b, d, lt, c: what_scene(b, d, lt, c, t),
            "cant": lambda b, d, lt, c: cant_scene(b, d, lt, c, t), "close": lambda b, d, lt, c: close_scene(b, d, lt, c, t),
            "end": lambda b, d, lt, c: BM.a_end(b, d, lt)}[name]
def _stage(name, t, fit=False): return stage(_fn(name, t), t, CAMA, {}, fit, seed=1)
_BG = {}
def bg(t):
    if "b" not in _BG: _BG["b"] = np.asarray(stage(lambda b, d, lt, c: None, 1.0, CAMA, {}, False, seed=1)).copy()
    return _BG["b"]
_mask, _shift, trans_dy = PB._mask, PB._shift, PB.trans_dy
def composite(t, old, new, tr):
    B = bg(t); A_ = np.asarray(_stage(old, t)); N_ = np.asarray(_stage(new, t)); dy_o, dy_n, p = trans_dy(t, tr)
    out = B.copy(); w0, w1 = WIN
    for L, dy in ((A_, dy_o), (N_, dy_n)):
        mk = _mask(L, B).astype(np.uint8); mk[w1:] = 0          # the label row (y 1304+) stays static: only content above it moves
        Ls, Ms = _shift(L, dy), _shift(mk, dy) > 0
        Ms[:w0] = False; Ms[w1:] = False; out[Ms] = Ls[Ms]
    static = A_ if new != "end" else (A_.astype(np.float32) * (1 - p) + B.astype(np.float32) * p).astype(np.uint8)
    out[w1:] = static[w1:]; return out, p
def frame_C(t, fit=False):
    k = _kind(t); hud_a = 1.0; items = None
    if k[0] == "tr" and not fit:
        out, p = composite(t, k[1], k[2], k[3])
        if k[2] == "end": hud_a = 1 - p
    else:
        if k[0] == "tr": k = (k[2],) if trans_dy(t, k[3])[2] > .5 else (k[1],)
        r = _stage(k[0], t, fit); out, items = r if fit else (r, None)
        if k[0] == "end": hud_a = 0.0
    out = finish(np.ascontiguousarray(out), hud_a, items)
    for (c0, c1, s_) in captions_C():
        if c0 <= t < c1 and t < END_T: out = draw_caption(out, s_, items, cx=CA, band=(LA, 1352, RA, 1436)); break
    return (out, items) if fit else out
def quiet(t):
    return not any(tr[0] - .05 <= t <= tr[1] + .05 for tr, _, _ in TRS)

def check_transitions(step=1 / 30):
    worst = dict(rows_out=0, min_gap=9999, frames=0); w0, w1 = WIN
    for tr, old, new in TRS:
        t = tr[0] + step
        while t < tr[1] - 1e-6:
            out, p = composite(t, old, new, tr); B = bg(t); A_ = np.asarray(_stage(old, t))
            st_ = A_ if new != "end" else (A_.astype(np.float32) * (1 - p) + B.astype(np.float32) * p).astype(np.uint8)
            d_ = max(int(np.abs(out[:w0].astype(int) - B[:w0]).max()), int(np.abs(out[w1:].astype(int) - st_[w1:]).max())); worst["rows_out"] = max(worst["rows_out"], d_)
            dy_o, dy_n, _ = trans_dy(t, tr)
            def ext(name, dy):
                _, it = _stage(name, t, True); bs = [b for k, b, nm in it if k in "tcis" and b[1] < 1296 and nm not in (hud()[5], "logo", "disclaimer", LABEL) and b[3] > 0]
                return (min(b[1] for b in bs) + dy, max(b[3] for b in bs) + dy)
            eo_, en = ext(old, dy_o), ext(new, dy_n); worst["min_gap"] = min(worst["min_gap"], en[0] - eo_[1]); worst["frames"] += 1
            t += step
    print("transition check:", worst); return worst["rows_out"] == 0 and worst["min_gap"] >= 20

PAIR = ("bar nofee", "bar fee", "NO FEE", "1% FEE")
def fit_check_C(step=.1):
    bad = {}; n = 0; t = 0.0; W_ = dict(gap=0, cx=0.0, logo=(999, 0), pair=0.0, minclr=999.0, cardgap=0)
    while t < TOTAL:
        if not quiet(t): t += step; continue
        out, items = frame_C(t, True); n += 1; probs = list(kit.fit_items(items)); hudn = (hud()[5], "logo", "disclaimer")
        content = [(k, b, nm) for k, b, nm in items if k in "tcis" and nm not in hudn and nm != "caption" and b != LOGO_BOX() and b != DISCLAIMER_BOX() and b[1] < 1352]
        cap = [b for k, b, nm in items if nm == "caption"]
        if t < END_T:
            ys = sorted((b[1], b[3]) for k, b, nm in content); y = 290; gap = 0
            for a_, b_ in ys: gap = max(gap, a_ - y); y = max(y, b_)
            gap = max(gap, 1340 - y); W_["gap"] = max(W_["gap"], gap)
            if gap > 150: probs.append(("layout", f"empty band {gap:.0f} px"))
            Lp, Rp = [], []
            for k, b, nm in content:
                c = (b[0] + b[2]) / 2
                if str(nm) in PAIR or str(nm).startswith("bar"): (Lp if c < 540 else Rp).append((540 - c if c < 540 else c - 540, b)); continue
                W_["cx"] = max(W_["cx"], abs(c - 540))
                if abs(c - 540) > 2: probs.append((nm or k, f"centre x {c:.1f}"))
            if Lp or Rp:
                for a_, b_ in zip(sorted(x[0] for x in Lp), sorted(x[0] for x in Rp)): W_["pair"] = max(W_["pair"], abs(a_ - b_))
                if len(Lp) != len(Rp) or W_["pair"] > 2: probs.append(("pairs", "bar pair not mirrored about 540"))
            for cb in [b for k, b, nm in content if k == "c" and (b[3] - b[1]) > 200]:
                inner = sorted((b[1], b[3]) for k, b, nm in content if k in "tcis" and b != cb and b[0] >= cb[0] - 1 and b[2] <= cb[2] + 1 and b[1] >= cb[1] - 1 and b[3] <= cb[3] + 1)
                yy = cb[1]; g = 0
                for a_, b_ in inner: g = max(g, a_ - yy); yy = max(yy, b_)
                g = max(g, cb[3] - yy); W_["cardgap"] = max(W_["cardgap"], g)
                if g > 150: probs.append(("card body", f"blank band {g:.0f} px"))
        tx = [(b, nm) for k, b, nm in content if k == "t"]
        for j, (b1, n1) in enumerate(tx):
            for b2, n2 in tx[j + 1:]:
                if kit._hit(b1, b2, 20): probs.append((n1, f"under 20 px from text {n2!r}"))
        cards = [(b, nm) for k, b, nm in content if k == "c" and not str(nm).startswith("block")]
        for b1, n1 in tx:
            for cb, cn in cards:
                if not kit._hit(b1, cb) and kit._hit(b1, cb, 20): probs.append((n1, "under 20 px from a card"))
            for k2, b2, n2 in content:                          # text against bars / slots / pills / bracket that are not its container
                if k2 == "s" and not kit._hit(b1, b2) and kit._hit(b1, b2, 20) and not str(n2).startswith(("slot", "pill slot", "tag slot", "calc slot", "chip slot", "ring slot", "blank")):
                    probs.append((n1, f"under 20 px from {n2}"))
        for k, b, nm in content:
            if cap and b[3] > cap[0][1] - 20: probs.append((nm or k, "within 20 px of the caption band"))
            if k == "t" and b[1] < LOGO_BOX()[3] + 20: probs.append((nm, "within 20 px of logo"))
        for k, b, nm in content:                                # measured clearance of the calculator picture to everything else (incl. caption band)
            if nm == "calculator":
                for k2, b2, n2 in content + ([("c", cap[0], "caption")] if cap else []):
                    if b2 == b or n2 == "calc slot": continue
                    dx = max(b2[0] - b[2], b[0] - b2[2], 0); dy = max(b2[1] - b[3], b[1] - b2[3], 0); dd_ = math.hypot(dx, dy) if (dx and dy) else max(dx, dy)
                    W_["calc"] = min(W_.get("calc", 999), round(dd_, 1))
        if cap and abs((cap[0][0] + cap[0][2]) / 2 - 540) > 2: probs.append(("caption", "not centred"))
        if t < END_T:
            lg = BM.a_measure_logo(out); W_["logo"] = (min(W_["logo"][0], lg[0]), max(W_["logo"][1], lg[1]))
            if not (160 <= lg[0] <= 176 and lg[1] <= 270): probs.append(("logo", f"visible label y {lg[0]}-{lg[1]}"))
        for sx, why in probs: bad.setdefault((sx, why), round(t, 2))
        t += step
    for (sx, why), tt in sorted(bad.items(), key=lambda kv: kv[1]): print(f"  FIT FAIL @{tt}s: {sx!r} {why}")
    print(f"fit Short C: {n} samples (step {step}) ->", "PASS" if not bad else f"{len(bad)} problems", W_); return not bad

# =====================================================================================================
# Audio: hook + reused clip + closing (+ end-card music), -16 LUFS, true peak under -1 dBTP
# =====================================================================================================
def build_audio_C():
    hw = os.path.join(AUD, "e08_shortC_hook.wav"); cw = os.path.join(AUD, "e08_shortC_closing.wav")
    for raw, w in ((HOOK_RAW, hw), (CLOS_RAW, cw)): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", w], check=True)
    mw = os.path.join(AUD, "e08_shortC_c1_reuse.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{C1_A}", "-to", f"{C1_B}", "-i", C1, "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", mw], check=True)
    mdur = C1_B - C1_A; JFB = .04
    offs = [HOOK_OFF, MID_PLACE, CLOS_OFF]; durs = [HOOK_D, mdur, CLOS_D]; fin = [.02, .12, JFB]; fout = [JFB, .22, JFB]
    GAIN_DB = [0.0, -1.5, 4.0]          # clip level match (measured: hook -16.5, reused clip -14.8, closing -20.7 LUFS before)
    inp = []; fc = ""
    for i, (w, o) in enumerate(zip((hw, mw, cw), offs)):
        inp += ["-i", w]; ms = int(round(o * 1000))
        fc += f"[{i}:a]volume={GAIN_DB[i]}dB,afade=t=in:d={fin[i]},afade=t=out:st={durs[i] - fout[i]:.3f}:d={fout[i]},adelay={ms}|{ms}[c{i}];"
    fc += "[c0][c1][c2]amix=inputs=3:duration=longest:normalize=0[cat];"
    music = os.path.join(HS, "sfx", "music.mp3"); inp += ["-i", music]
    fc += f"[cat]afade=t=out:st={NARR_END - .25:.2f}:d=0.25,apad=whole_dur={TOTAL}[v];"
    ms = int((NARR_END - .3) * 1000)
    fc += f"[3:a]aresample=48000,atrim=0:{END_GAP_C + END_DUR_C + .6},asetpts=PTS-STARTPTS,volume=0.22,afade=t=in:d=0.5,afade=t=out:st={END_GAP_C + END_DUR_C - .9:.2f}:d=0.9,adelay={ms}|{ms}[m];"
    fc += f"[v][m]amix=inputs=2:duration=first:normalize=0,atrim=0:{TOTAL}[o]"
    raw = os.path.join(WORKC, "shortC_raw.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inp, "-filter_complex", fc, "-map", "[o]", "-ar", "48000", "-ac", "2", raw], check=True)
    r = subprocess.run(["ffmpeg", "-i", raw, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"):r.rindex("}") + 1]); out = os.path.join(WORKC, "shortC_mix.wav")
    lf = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.83:level=false")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", lf, "-ar", "48000", out], check=True); return out

def render_C():
    import multiprocessing as mp
    nf = int(round(TOTAL * FPS)); nproc = 4; cuts = [nf * i // nproc for i in range(nproc + 1)]
    def seg(j, f0, f1):
        p = os.path.join(WORKC, f"C_v{j}.mp4")
        pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", p], stdin=subprocess.PIPE)
        for f in range(f0, f1): pr.stdin.write(np.ascontiguousarray(frame_C(f / FPS)).tobytes())
        pr.stdin.close(); pr.wait()
    ps = [mp.Process(target=seg, args=(j, cuts[j], cuts[j + 1])) for j in range(nproc)]
    [p.start() for p in ps]; [p.join() for p in ps]
    lst = os.path.join(WORKC, "C_list.txt"); open(lst, "w").write("".join(f"file '{os.path.join(WORKC, f'C_v{j}.mp4')}'\n" for j in range(nproc)))
    aud = build_audio_C(); out = os.path.join(OUTH, "e08_shortC.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", aud, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    open(os.path.join(OUTH, "e08_shortC.srt"), "w").write(srt_C()); return out

def sheet(times, path, scale=.25):
    from PIL import ImageFont
    ims = [Image.fromarray(frame_C(t)).resize((int(W * scale), int(H * scale)), Image.LANCZOS) for t in times]
    w, h = ims[0].size; cols = 7; rows = (len(ims) + cols - 1) // cols; sh = Image.new("RGB", (cols * w, rows * (h + 26)), (28, 30, 34)); dd = ImageDraw.Draw(sh)
    for i, (t, im) in enumerate(zip(times, ims)):
        x, y = (i % cols) * w, (i // cols) * (h + 26); sh.paste(im, (x, y + 26)); dd.text((x + 8, y + 6), f"{t:.2f}s", fill=(230, 230, 230))
    sh.save(path, quality=90); return path

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "vtimes": print(json.dumps(dict(TOTAL=TOTAL, END=END_T, NARR_END=NARR_END, CLOS_OFF=CLOS_OFF, TRS=[(round(a[0], 2), o, n) for a, o, n in TRS], TX={k: round(v, 2) for k, v in TX.items()}), indent=1))
    elif mode == "vcheck": ok1 = fit_check_C(.1); ok2 = check_transitions(); sys.exit(0 if ok1 and ok2 else 1)
    elif mode == "vaudio": print(build_audio_C())
    elif mode == "vrender": print(render_C())
    elif mode == "vstills":
        for t in [float(x) for x in sys.argv[2:]]:
            p = os.path.join(WORKC, f"C_{t:05.2f}.png"); Image.fromarray(frame_C(t)).save(p); print(p)
    elif mode == "vsheet":
        ts = [float(x) for x in sys.argv[3:]]; print(sheet(ts, sys.argv[2]))
