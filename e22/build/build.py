"""Figures Forward E22 "energy price cap" special -- full episode build.
Built from the hub tab 'Script: E22 energy price cap' (approved by Darran as written, Tue 1 Dec 2026 ~19:45 UK) on the
house-style kit (branch house-style, commit 8f07f90; set FF_KIT to its house-style/ folder). The kit is imported unchanged;
everything episode-specific lives here. Two pictures (flame, plug) are drawn in code by make_pictures.py.

python3 build.py preview t1 t2 ...   contact sheet of frames (out/preview.jpg)
python3 build.py check                figures report + fit check every 0.25 s, camera applied (must PASS before render)
python3 build.py render               frames -> seg/cNN.mp4 (2 processes)
python3 build.py mix                  effects track, voice, ducked music, loudness -> out/e22_full.mp4
python3 build.py sheet                contact sheet, one late frame per shot
python3 build.py cues                 timeline.json and the cue report
"""
import os, sys, json, math, re, subprocess, time
sys.dont_write_bytecode = True
BD = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(BD)
KIT = os.environ.get("FF_KIT", "/home/claude/kit/house-style")
sys.path.insert(0, os.path.join(KIT, "components")); sys.path.insert(0, BD)
from kit import *                                         # noqa: F401,F403  (vlib helpers, camera, stage, HUD, fit rules)
import kit, comparisons, reveals, endcards, charts, transitions as TR
from PIL import Image, ImageDraw
import numpy as np, cv2

AUD_DIR = os.path.join(EP, "audio"); OUT = os.path.join(EP, "out"); SEG = os.path.join(BD, "seg")
os.makedirs(OUT, exist_ok=True); os.makedirs(SEG, exist_ok=True)
LEAD, HOLD, STING, ENDC, TRD = .3, 1.2, 2.6, 12.0, .8

# ---------------------------------------------------------------- narration, audio and word timing
NARR = json.load(open(os.path.join(BD, "narration.json")))
VOICED = ["s01", "s03", "s04", "s05", "s06", "s07", "s08", "s09", "s10", "s11", "s12"]
TEXT = {k: NARR[str(int(k[1:]))]["text"] for k in VOICED}
WC = {1: 48, 3: 62, 4: 105, 5: 70, 6: 35, 7: 70, 8: 65, 9: 36, 10: 68, 11: 58, 12: 13}
for k in VOICED: assert len(TEXT[k].split()) == WC[int(k[1:])], k                 # same words as the script's narration check
assert sum(WC.values()) == 630 and not any(re.search(r"[0-9£%]", t) for t in TEXT.values())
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

# ---------------------------------------------------------------- figures (every on-screen figure is computed here and asserted)
import importlib.util as _ilu, io as _io, contextlib as _cl
_sp = _ilu.spec_from_file_location("figures_check", os.path.join(BD, "figures_check.py")); FC = _ilu.module_from_spec(_sp)
with _cl.redirect_stdout(_io.StringIO()): _sp.loader.exec_module(FC)          # runs the Script writer's asserts
FF = FC.F
def gbp(x, d=0): return f"£{x:,.{d}f}"
M_OLD, M_NEW = gbp(FF["month_old"], 2), gbp(FF["month_new"], 2); assert (M_OLD, M_NEW) == ("£143.63", "£180.55")
RISE = gbp(round(FC.rise)); assert RISE == "£443"
DAY = gbp(FF["day_rise"], 2); assert DAY == "£1.21"
PCT = round(100 * (FC.tn / FC.to - 1)); assert PCT == 26
OLD_Y = "£1,723"; assert round(FC.to) == 1724 and abs(FC.to - 1723) < 1          # Ofgem's stated figure; ours rounds to £1,724
NEW_Y = gbp(round(FC.tn)); assert NEW_Y == "£2,167"
EL_R, GA_R = gbp(round(FC.el_n - FC.el_o)), gbp(round(FC.ga_n - FC.ga_o)); assert (EL_R, GA_R) == ("£159", "£284")
SHARE = round(FF["gas_share"]); assert SHARE == 64
UE, UG = round(FF["ue_pct"]), FF["ug_pct"]; assert (UE, UG) == (24, 37.5)
SC_O, SC_N = gbp(FF["sc_old_year"], 2), gbp(FF["sc_new_year"], 2); assert (SC_O, SC_N) == ("£308.46", "£308.13")
SC_CH = round(FF["sc_change"] * 100); assert SC_CH == -33
B90, B110, SAVE = gbp(round(FF["b90"])), gbp(round(FF["b110"])), gbp(round(FF["save10"])); assert (B90, B110, SAVE) == ("£1,981", "£2,352", "£186")
PM = FF["pay100_months"]; assert PM == 2.7
R_OLD, R_NEW = FC.old, FC.new
p2 = lambda v: f"{v:.2f}p"; assert (p2(R_NEW["ue"]), p2(R_NEW["se"]), p2(R_NEW["ug"]), p2(R_NEW["sg"])) == ("32.69p", "54.77p", "10.96p", "29.65p")
assert (p2(R_OLD["ue"]), p2(R_OLD["ug"])) == ("26.32p", "7.97p")
assert (FC.E, FC.G) == (2500, 9500)

# ---------------------------------------------------------------- pictures: the kit's assets, plus two drawn in code for E22 (flame, plug)
_ASSETS = os.path.join(BD, "assets"); _orig_asset = V._asset
@lru_cache(maxsize=None)
def _asset_e22(name):
    p = os.path.join(_ASSETS, name + ".png")
    return Image.open(p).convert("RGBA") if os.path.exists(p) else _orig_asset(name)
V._asset = _asset_e22                                                     # the shared library file itself is unchanged

# ---------------------------------------------------------------- labels
LBL_TH = "Typical household, example"; SRC_LINE = "Source: Ofgem"
_LB = {}
def label_sprite(txt):
    if txt not in _LB:
        fo = font("sb", 22); tl = int(fo.getlength(txt)); w2, h2 = tl + 32, 44     # txt = LBL_TH + the source line
        b = panel_sprite(w2, h2, CARD, 79).copy(); ImageDraw.Draw(b).text((PAD + w2 / 2, PAD + h2 / 2), txt, font=fo, fill=MUTED, anchor="mm")
        box = (44, H - 26 - h2, 44 + w2, H - 26); tb = ImageDraw.Draw(b).textbbox((PAD + w2 / 2, PAD + h2 / 2), txt, font=fo, anchor="mm")
        tbox = (box[0] + tb[0] - PAD, box[1] + tb[1] - PAD, box[0] + tb[2] - PAD, box[1] + tb[3] - PAD)
        arr = np.asarray(b, np.float32); _LB[txt] = ((box[0] - PAD, box[1] - PAD, arr[:, :, :3], arr[:, :, 3:] / 255), box, tbox)
    return _LB[txt]

# ---------------------------------------------------------------- small helpers
ROLE = {"o": ORANGE, "b": BLUE, "g": GREEN, "n": INK, "k": KRAFT}
DORANGE = (214, 104, 8)
def cap(f, size): bb = F(f, size).getbbox("H0"); return (bb[3] - bb[1]) / S
def fit_size(s, size, f, maxw): return size if tw(s, size, f) <= maxw else size * maxw / tw(s, size, f)
def lines(d, lt, x, y, s, size, t0, maxw, fill=INK, on=PAPER, anchor="la", gap=1.0, f="c"):
    ls = wrap(s, size, f, maxw)
    for i, ln in enumerate(ls): note(d, lt, x, y + i * size * gap, ln, size, t0 + i * .12, fill, on, anchor, f)
    return len(ls)
def tickmark(d, x, y, p, col=INK, w=7, k=1.0, seed=31): stroke(d, [(x - 15 * k, y - 13 * k), (x, y), (x + 30 * k, y - 36 * k)], p, col, w, seed, .6)
def pull(L, x0=760, y0=500, z0=1.1, t1=1.3, z1=1.03):
    return [(0, x0, y0, z0), (t1, 960, 540, 1.0), (L, 960, 545, z1)]

# ======================================================================== 1 hook: hooks.calc_sheet_zoom (Revision 1: Ofgem's own 26%, no £ figure)
HEAD1 = "Ofgem: typical bills up 26% from 1 January"
HROWS = [("Electricity unit rate", p2(R_OLD["ue"]) + " → " + p2(R_NEW["ue"])), ("Gas unit rate", p2(R_OLD["ug"]) + " → " + p2(R_NEW["ug"]))]
assert abs(sum(FC.po[i] for i in (1, 3)) - sum(FC.pn[i] for i in (1, 3))) < 1 and FC.pn[1] + FC.pn[3] <= FC.po[1] + FC.po[3]   # standing charges: no rise
HX0, HY0, HX1, HY1 = 380, 270, 1400, 950; HL, HR = 440, 1350
def s_hook(base, d, lt, cam):
    c = C("s01"); t_26, t_none, t_unit, t_calc = c("a twenty six per cent"), c("and none of that rise"), c("it's in the price"), c("here's the calculation")
    deco(base, cam, "blobO", 1500, 640, .3); deco(base, cam, "dots", 170, 880, .15)
    hs = fit_size(HEAD1.upper(), 80, "a", 1700)
    kline(d, lt, 110, 150, [("OFGEM: TYPICAL BILLS", -1, INK, None), ("UP 26%", -1, ORANGE, None), ("FROM 1 JANUARY", -1, INK, None)], hs, "a")
    panel(base, lt, (HX0, HY0, HX1, HY1), -1, CARD, sfx=None, seed=21)
    for yy in range(380, 940, 100): d.line([X(HX0 + 20), X(yy), X(HX1 - 20), X(yy)], fill=mix(CARD, (200, 220, 240), .7), width=2)
    d.line([X(HX0 + 30), X(HY0 + 12), X(HX0 + 30), X(HY1 - 12)], fill=mix(CARD, (255, 190, 170), 1), width=2)
    T(d, HL, 312, "FIGURES FORWARD CALCULATION", 28, "o", MUTED, on=CARD)
    for i, (lab, val) in enumerate(HROWS):                                    # Ofgem's own rates, no £
        y = 430 + 100 * i; t0 = .25 + .3 * i; appear(lt, t0, .3, "pop")
        T(d, HL, y, lab, 38, "o", INK, "lm", fa(lt, t0, .2), CARD); T(d, HR, y, val, 52, "a", INK, "rm", fa(lt, t0 + .1, .2), CARD)
    y3 = 630; t3 = .85; appear(lt, t3, .3, "pop"); w3 = tw("Standing charges: no rise", 44, "o"); h3 = cap("o", 44)
    hl(d, HL, y3 - h3 / 2 - 6, HL + w3, y3 + h3 / 2 + 10, mix(CARD, HLC["o"], .95), appear(lt, t_none + .2, .45, "marker"))   # the one hook swipe
    T(d, HL, y3, "Standing charges: no rise", 44, "o", INK, "lm", fa(lt, t3, .2), CARD)
    stroke(d, [(HL, 712), ((HL + HR) / 2, 708), (HR, 713)], appear(lt, -1, .35, None), INK, 4, 9, .8)
    T(d, HL, 800, "Ofgem, typical household, Direct Debit", 40, "c", MUTED, "lm", 1.0, CARD)
    T(d, HR, 800, "+26%", 130, "a", ORANGE, "rm", 1.0, CARD)
    underline(d, HR - tw("+26%", 130, "a"), HR, 860, appear(lt, t_26 + .3, .4, "marker"), INK, 6); chime(lt, t_26 + .5)
    t_up, t_say = c("goes up"), c("ofgem says")
    hb_ = (110 + tw("OFGEM: TYPICAL BILLS ", hs, "a"), 150, 110 + tw("OFGEM: TYPICAL BILLS UP 26%", hs, "a"), 150 + cap("a", hs) + 30)
    underline(d, hb_[0], hb_[2], 150 + cap("a", hs) + 34, appear(lt, t_up + .1, .45, "marker"), ORANGE, 7)   # "goes up": underline UP 26%
    underline(d, HL, HL + tw("Ofgem, typical household, Direct Debit", 40, "c"), 836, appear(lt, t_say + .3, .45, "marker"), MUTED, 4)
    stroke(d, [(HR + 22, 404), (HR + 34, 404), (HR + 34, 556), (HR + 22, 556)], appear(lt, t_unit + .2, .45, "marker"), ORANGE, 5, 13, .6)   # "every unit": bracket the unit rates
    cut(base, lt, "calendar", 1650, 560, 190, .5, rot=5, disc=("k", 118))
    appear(lt, t_calc, .3, "pop")
def cam_hook(L):
    c = C("s01"); t_none, t_calc = c("and none of that rise"), c("here's the calculation")
    return [(0, 960, 560, 1.04), (1.2, 960, 545, 1.0), (t_none - .2, 960, 545, 1.0), (t_none + .8, 930, 562, 1.05), (t_calc, 930, 562, 1.05), (L, 960, 550, 1.02)]

# ======================================================================== 2 sting (unchanged) is further down
# ======================================================================== 3a the yearly rise: reveals.stamp, "our calculation"
ASIDE3 = "about " + DAY + " a day · " + M_OLD + " → " + M_NEW + " a month, spread evenly · our calculation"
def s_stamp443(base, d, lt, cam):
    c = C("s03"); t_443, t_day, t_spread = c("for a typical household"), c("about one pound twenty one"), c("spread evenly")
    reveals.stamp(base, d, lt, cam, title=None, label="our calculation", figure=RISE, word="EXTRA A YEAR", role="o", aside=None,
                  t_card=.15, t_figure=t_443, t_stamp=t_443 + .55, t_aside=t_day)
    chime(lt, c("about four hundred") + .3)
    a1, a2 = ASIDE3.split(" · ", 1)                                       # two lines: the daily figure, then the monthly one
    T(d, 356, 700, a1, 34, "sb", MUTED, "la", fa(lt, t_day), CARD); T(d, 356, 748, a2, 34, "sb", MUTED, "la", fa(lt, t_spread), CARD)
    t_pm, t_becomes = c("pounds more a year"), c("becomes one hundred")
    underline(d, 352, 352 + tw(RISE, 236, "a"), 684, appear(lt, t_pm, .45, "marker"), ORANGE, 6)
    underline(d, 356 + tw(M_OLD + " → ", 34, "sb"), 356 + tw(M_OLD + " → " + M_NEW, 34, "sb"), 790, appear(lt, t_becomes + .4, .4, "marker"), ORANGE, 4)
def cam_stamp(L): return [(0, 820, 520, 1.1), (1.2, 960, 540, 1.0), (L, 980, 550, 1.04)]

# ======================================================================== 3b roadmap: four picture cards
RM_LEAD = .25
RMC = [("calculator", "What it limits", "what the cap really", "k"), ("scale", "Old vs new", "old bill against", "b"),
       ("flame", "Where the rise sits", "where the rise sits", "o"), ("calendar", "What's next", "and what's next", "k")]
def s_roadmap(base, d, lt, cam):
    c = C("s03"); t0 = c("so what the cap") - RM_LEAD
    kline(d, lt, 110, 150, [("THE PRICE CAP,", t0 - .7, INK, None), ("DRAWN OUT", t0 - .5, INK, "o")], 88, "a")
    for k, (pic, txt, ph, disc) in enumerate(RMC):                          # all four cards on the page at once; each fills on its cue
        tm = c(ph) - .35; cx = 330 + 420 * k; box = (cx - 175, 300, cx + 175, 740)
        if panel(base, lt, box, t0 - .55 + .12 * k, CARD, seed=60 + k) < .02: continue
        cut(base, lt, pic, cx, 455, 160, tm, rot=(-4, 3, -3, 4)[k], disc=(disc, 105), sfx="pop")
        T(d, cx, 660, txt, fit_size(txt, 40, "o", 300), "o", INK, "mm", fa(lt, tm + .1), CARD)
    lines(d, lt, 960, 800, "A simple example, not advice.", 56, c("a simple example"), 1400, INK, PAPER, "ma")
def cam_roadmap(L):
    c = C("s03"); t0 = c("so what the cap") - RM_LEAD
    return [(t0 - .8, 960, 500, 1.05), (t0 + .6, 960, 540, 1.0), (L, 960, 545, 1.03)]

# ======================================================================== 4 what the cap is: three paper strips (Revision 1) + rates panel
FROWS = ["Units used × unit rate", "+ standing charge × days", "= your bill"]
def s_cap(base, d, lt, cam):
    c = C("s04")
    t_two, t_units, t_plus, t_day, t_el, t_gas, t_why = c("it's a limit on two prices"), c("so your bill is units used"), c("plus the standing charge"), c("for every day"), c("electricity is thirty two"), c("and gas ten point"), c("ofgem points")
    t_ur = c("the unit rate", 2)
    deco(base, cam, "blobK", 600, 520, .25); deco(base, cam, "dots", 1700, 920, .15)
    for i, (sx, t0) in enumerate(zip(FROWS, (t_units, t_plus, t_day + .2))):
        y = 340 + 160 * i
        if strip(base, lt, (130, y - 62, 1040, y + 62), t0 - .3, CARD, .5, 70 + i) > .97:
            if i == 0:                                                           # the one highlighted moment: "unit rate"
                x0 = 180 + tw("Units used × ", 72, "a"); w = tw("unit rate", 72, "a"); h = cap("a", 72)
                hl(d, x0, y - h / 2 - 4, x0 + w, y + h / 2 + 12, mix(CARD, HLC["o"], .95), appear(lt, t_ur + .15, .45, "marker"))
            T(d, 180, y, sx, 72, "a", ORANGE if i == 2 else INK, "lm", fa(lt, t0, .25), CARD, dy=-14 * (1 - eout((lt - t0) / .3)))
    tag(base, lt, 585, 820, "Ofgem: higher wholesale gas prices", 40, t_why + .2, ORANGE, INK, -1.5, "o", "pop")
    t_ur1, t_sc1, t_lit = c("the unit rate"), c("and the daily standing"), c("the most you pay")
    PB = (1100, 230, 1810, 880); pa = panel(base, lt, PB, .3, KRAFT, seed=24, frm=(70, 0))
    if pa > .02:
        T(d, 1140, 268, "JAN TO MAR 2027 CAP", 44, "o", INK, a=fa(lt, .55), on=KRAFT)
        for k_, (pic, nm, ue, se, t0, y) in enumerate((("plug", "Electricity", p2(R_NEW["ue"]), p2(R_NEW["se"]), t_el, 440), ("flame", "Gas", p2(R_NEW["ug"]), p2(R_NEW["sg"]), t_gas, 640))):
            r1, r2 = ue + " per kWh", " · " + se + " a day"; sz = fit_size(r1 + r2, 30, "sb", 470); w1 = tw(r1, sz, "sb")
            cut(base, lt, pic, 1200, y + 10, 110, t_ur1 + .15 * k_, rot=-4, disc=("w", 72), sfx="pop")
            T(d, 1310, y - 34, nm, 46, "o", INK, "la", fa(lt, t_ur1 + .15 * k_), KRAFT)
            T(d, 1310, y + 34, r1, sz, "sb", INK, "la", fa(lt, t_ur1 + .3 + .15 * k_), KRAFT)               # price per unit, on "the unit rate"
            T(d, 1310 + w1, y + 34, r2, sz, "sb", INK, "la", fa(lt, t_sc1 + .3 + .15 * k_), KRAFT)          # daily charge, on "daily standing charge"
            yb = y + 34 + cap("sb", sz) + 16
            underline(d, 1310, 1310 + w1, yb, appear(lt, t0 + .1, .4, "marker"), ORANGE, 5)                   # the capped unit price as it is spoken
        for k_, y_ in enumerate((440, 640)):                                       # "the most you pay per litre": tick both prices per unit
            tickmark(d, 1290 - 4, y_ + 52, appear(lt, t_lit + .2 + .2 * k_, .3, "marker"), ORANGE, 5, .7)
        T(d, 1140, 830, "Ofgem, GB average, Direct Debit", 24, "r", INK, "lm", fa(lt, t_sc1 + .8), KRAFT)
        underline(d, 1140, 1140 + tw("JAN TO MAR 2027 CAP", 44, "o"), 330, appear(lt, c("under the cap") + .1, .45, "marker"), ORANGE, 5)   # "from January, under the cap"
def cam_cap(L):
    c = C("s04"); t_units, t_el, t_pump = c("so your bill is units used"), c("electricity is thirty two"), c("think of a petrol pump")
    return [(0, 600, 480, 1.12), (1.4, 960, 540, 1.0), (t_pump - .3, 960, 540, 1.0), (t_pump + .9, 1180, 560, 1.06), (t_units - .5, 1180, 560, 1.06),
            (t_units + .6, 900, 520, 1.04), (t_el - .6, 900, 520, 1.04), (t_el + .4, 960, 540, 1.0), (L, 965, 545, 1.03)]

# ======================================================================== 5 old against new: comparisons.versus_card (E22 layout: no headline, text figures)
def vs_card(base, d, lt, x0, head, about, fig, sub, role, t0, tf, seed, use=None):
    Y0, Y1, CWd = 150, 640, 680; cx = x0 + CWd / 2
    a = panel(base, lt, (x0, Y0, x0 + CWd, Y1), t0, CARD, seed=seed, frm=(-70 if x0 < 960 else 70, 0))
    if a <= .02: return
    ah = fa(lt, t0 + .22, .25)
    if ah > .02:
        hb = (x0 + 16, Y0 + 16, x0 + CWd - 16, Y0 + 90)
        paste(base, panel_sprite(int((hb[2] - hb[0]) * S), int((hb[3] - hb[1]) * S), ROLE[role], 31, False, 0), X(hb[0]) - PAD, X(hb[1]) - PAD, ah)
        rec("c", hb, "header"); T(d, cx, (hb[1] + hb[3]) / 2, head, 44, "o", CARD if role == "b" else INK, "mm", ah, ROLE[role])
    if use:                                                                   # Darran 2 Dec: the cards fill as the typical use is spoken
        for j, (s_, tu) in enumerate(use):
            a_ = fa(lt, tu, .3) * (1 - fa(lt, tf - .45, .3))
            if a_ > .03: T(d, cx, 330 + 90 * j, s_, 48, "o", INK, "mm", a_, CARD, dy=12 * (1 - eout((lt - tu) / .3)))
            if a_ > .03: underline(d, cx - tw(s_.split(" kWh")[0], 48, "o") / 2 - tw(s_, 48, "o") / 2 + tw(s_.split(" kWh")[0], 48, "o") / 2, cx - tw(s_, 48, "o") / 2 + tw(s_.split(" kWh")[0], 48, "o"), 360 + 90 * j, appear(lt, tu + .25, .35, "marker") * a_, ROLE[role] if role == "b" else ORANGE, 5)
    if about: T(d, cx, 300, about, 44, "o", MUTED, "mm", fa(lt, tf), CARD)
    u = clamp((lt - tf) / .3)
    if u > 0: T(d, cx, 400, fig, 150 * (.75 + .25 * back(u)), "a", ROLE[role] if role == "b" else DORANGE, "mm", min(1, u * 2.2), CARD)
    T(d, cx, 500, "a year", 44, "o", INK, "mm", fa(lt, tf + .2), CARD)
    T(d, cx, 584, sub, fit_size(sub, 30, "sb", CWd - 60), "sb", MUTED, "mm", fa(lt, tf + .4), CARD)
def s_oldnew(base, d, lt, cam):
    c = C("s05"); t_typ, t_a, t_afig, t_b, t_bfig, t_note = c("ofgem's typical household"), c("from october to december"), c("one thousand seven hundred"), c("on january's rates"), c("about two thousand one"), c("one note")
    deco(base, cam, "blobB", 380, 600, .3); deco(base, cam, "blobO", 1560, 600, .3)
    t_e, t_g = c("two thousand five hundred units"), c("nine thousand five hundred")
    use = ((f"{FC.E:,} kWh electricity", t_e), (f"{FC.G:,} kWh gas", t_g))
    vs_card(base, d, lt, 150, "OCT TO DEC 2026", None, OLD_Y, "Ofgem", "b", .2, t_afig, 41, use)
    vs_card(base, d, lt, 1090, "JAN TO MAR 2027", "about", NEW_Y, "our calculation from Ofgem rates", "o", .5, t_bfig, 43, use)
    av = appear(lt, .8, .4, "pop")
    if lt >= .8:
        e = back((lt - .8) / .4); r = 76
        if e > .05:
            rot_paste(base, panel_sprite(int(2 * r * S), int(2 * r * S), INK, 12, True), 960, 395, 0, e, min(1, av * 2))
            rec("c", (960 - r, 395 - r, 960 + r, 395 + r), "vs"); T(d, 960, 395, "VS", 64 * e, "a", CREAM, "mm", min(1, av * 2), INK)
    cut(base, lt, "house", 960, 690, 120, 1.1, rot=-3, disc=("k", 78))
    tag(base, lt, 1430, 700, "+" + RISE, 64, t_bfig + 1.6, ORANGE, INK, 2, "a", "chime")
    T(d, 960, 832, f"Typical use: {FC.E:,} kWh electricity, {FC.G:,} kWh gas", 32, "sb", INK, "mm", fa(lt, t_typ + .3))
    if strip(base, lt, (330, 884, 1590, 946), t_note, KRAFT, .7, 18) > .97:
        T(d, 960, 915, "No VAT on electricity in either period · gas includes 5% VAT", 28, "sb", INK, "mm", fa(lt, t_note + .6, .25), KRAFT)
def cam_oldnew(L): return [(0, 760, 420, 1.1), (1.4, 960, 540, 1.0), (L, 960, 545, 1.03)]

# ======================================================================== 6 where the rise sits: charts.waterfall (rises, orange end bar)
WB = (110, 160, 1810, 900); WY0, WTOP = 760, 240; WCX = [465, 795, 1125, 1455]; WBW = 200
def wy(v): return WY0 - (WY0 - WTOP) * v / FC.tn
def s_waterfall(base, d, lt, cam):
    c = C("s06"); t0, t_el, t_gas, t_64 = c("so where does"), c("electricity adds"), c("gas adds"), c("that's sixty four")
    t_end = t_gas + 1.4
    pa = panel(base, lt, WB, .1, seed=14)
    if pa < 1: return
    graph(d, WB, a=fa(lt, .4, .25))
    lv = [FC.to, FC.to + (FC.el_n - FC.el_o), FC.tn]; assert abs(lv[2] - lv[1] - (FC.ga_n - FC.ga_o)) < 1e-6
    def lab(i, s, col, tt): T(d, WCX[i], 800, s, fit_size(s, 40, "a", 310), "a", col, "ma", fa(lt, tt + .1, .25), CARD)
    charts._bar(base, lt, (WCX[0] - WBW / 2, wy(lv[0]), WCX[0] + WBW / 2, WY0), t0 + .3, FILL_B, 31); lab(0, OLD_Y, BLUE, t0 + .3)
    for i, (a_, b_, tt, s) in enumerate(((lv[0], lv[1], t_el, "+" + EL_R + " electricity"), (lv[1], lv[2], t_gas, "+" + GA_R + " gas"))):
        x = WCX[i + 1]; ca = fa(lt, tt - .05, .2)
        if ca > .03: d.line([X(WCX[i] + WBW / 2 + 3), X(wy(a_)), X(x - WBW / 2 - 3), X(wy(a_))], fill=mix(CARD, INK, ca * .8), width=int(3 * S))
        charts._bar(base, lt, (x - WBW / 2, wy(b_), x + WBW / 2, wy(a_)), tt, FILL_O, 33 + i); lab(i + 1, s, DORANGE, tt)
        cut(base, lt, ("plug", "flame")[i], x, 590, 130, tt + .3, rot=(-4, 4)[i], disc=("o", 86), sfx=None)
    ca = fa(lt, t_end - .05, .2)
    if ca > .03: d.line([X(WCX[2] + WBW / 2 + 3), X(wy(lv[2])), X(WCX[3] - WBW / 2 - 3), X(wy(lv[2]))], fill=mix(CARD, INK, ca * .8), width=int(3 * S))
    charts._bar(base, lt, (WCX[3] - WBW / 2, wy(lv[2]), WCX[3] + WBW / 2, WY0), t_end, FILL_O, 39, "pop"); lab(3, "about " + NEW_Y, DORANGE, t_end)
    for i_, tt_ in ((1, t_el), (2, t_gas), (3, t_end)): note(d, lt, WCX[i_], 846, "our calculation", 40, tt_ + .3, MUTED, CARD, "ma")   # R4
    if lt >= t0 + .3: d.line([X(250), X(WY0 + 1), X(1670), X(WY0 + 1)], fill=mix(CARD, INK, fa(lt, t0 + .3, .2)), width=int(4 * S))
    # the one moment: the callout on "sixty-four per cent"
    note(d, lt, 250, 196, f"{SHARE}% of the rise is gas", 60, t_64 + .1, DORANGE, CARD)
    arrow(d, (250 + tw(f"{SHARE}% of the rise is gas", 60, "c") + 20, 231), (WCX[2] - WBW / 2 - 12, wy(lv[2]) + 30), appear(lt, t_64 + .45, .45, "marker"), INK, 6, -.25)
    chime(lt, t_64 + .3)
FILL_B, FILL_O = DISC["b"], DISC["o"]
def cam_waterfall(L): return [(0, 960, 560, 1.05), (1.3, 960, 540, 1.0), (L, 960, 545, 1.03)]

# ======================================================================== 7 unit rates: evidence.calc_sheet (the episode's key figure)
def s_rates(base, d, lt, cam):
    c = C("s07"); t_el, t_24, t_gas, t_375, t_sc, t_33, t_whole = c("the electricity unit rate"), c("about twenty four"), c("gas goes from"), c("up thirty seven"), c("the standing charges barely"), c("they actually fall"), c("so the whole rise")
    deco(base, cam, "blobK", 1650, 300, .2)
    SB = (150, 150, 1770, 920); a = panel(base, lt, SB, .1, CARD, seed=27, frm=(-70, 0))
    if a <= .02: return
    for k in range(7): d.line([X(170), X(300 + 100 * k), X(1750), X(300 + 100 * k)], fill=mix(CARD, (200, 220, 240), a * .7), width=2)
    d.line([X(190), X(162), X(190), X(908)], fill=mix(CARD, (255, 190, 170), a), width=2)
    T(d, 230, 186, "WHICH LINE MOVES?", 70, "a", INK, a=fa(lt, .3), on=CARD)
    rows = (("Electricity unit rate", p2(R_OLD["ue"]) + " → " + p2(R_NEW["ue"]), f"+{UE}%", t_el, t_24),
            ("Gas unit rate", p2(R_OLD["ug"]) + " → " + p2(R_NEW["ug"]), f"+{UG}%", t_gas, t_375),
            ("Standing charges, both fuels", SC_O + " → " + SC_N + " a year", f"−{abs(SC_CH)}p", t_sc, t_33))
    for i, (lab_, mid, ch, t0, t1) in enumerate(rows):
        y = 350 + 100 * i; appear(lt, t0, .3, "pop")
        T(d, 230, y, lab_, 38, "o", INK, "lm", fa(lt, t0), CARD)
        T(d, 1120, y, mid, fit_size(mid, 52, "a", 600), "a", INK, "mm", fa(lt, t0 + .25), CARD, dy=8 * (1 - eout((lt - t0 - .25) / .3)))
        T(d, 1700, y, ch, 52, "a", DORANGE if i < 2 else MUTED, "rm", fa(lt, t1), CARD); appear(lt, t1, .3, "pop")
    T(d, 1120, 610, "our calculation", 24, "r", MUTED, "mm", fa(lt, t_sc + .5), CARD)                           # R4: standing-charge £ figures
    stroke(d, [(230, 652), (960, 648), (1700, 653)], appear(lt, t_whole - .3, .35, "marker"), INK, 4, 9, .8)
    tot = "Rise in the unit rates: all of it"; w = tw(tot, 72, "c"); h = cap("c", 72)
    hl(d, 230, 742 - h / 2 - 6, 230 + w, 742 + h / 2 + 14, mix(CARD, HLC["o"], .95), appear(lt, t_whole + .35, .45, "marker"))
    T(d, 230, 742, tot, 72, "c", DORANGE, "lm", fa(lt, t_whole), CARD); appear(lt, t_whole, .3, "pop"); chime(lt, t_whole + .8)
    T(d, 230, 872, LBL_TH, 26, "r", MUTED, "lm", fa(lt, .6), CARD)
def cam_rates(L):
    c = C("s07"); t_whole = c("so the whole rise")
    return [(0, 960, 500, 1.06), (1.3, 960, 540, 1.0), (t_whole - .2, 960, 545, 1.0), (t_whole + .9, 960, 560, 1.05), (L, 960, 562, 1.06)]

# ======================================================================== 8 what you use: reveals.circled_figure (green = what the viewer controls)
DGREEN_ = (40, 150, 100)
def s_use(base, d, lt, cam):
    c = C("s08"); t_less, t_note, t_186, t_more = c("use ten per cent less"), c("about one thousand nine"), c("about one hundred and eighty"), c("use ten per cent more")
    deco(base, cam, "blobG", 1550, 560, .3); deco(base, cam, "dots", 1700, 900, .15)
    kline(d, lt, 110, 150, [("WHAT YOU USE", .15, INK, None), ("NOW MATTERS MORE", .4, DGREEN_, None)], 84, "a")
    CB = (190, 290, 1270, 900); a = panel(base, lt, CB, .5, CARD, seed=17)
    if a > .02:
        T(d, 250, 322, "10% LESS THAN TYPICAL USE", 42, "o", MUTED, a=fa(lt, t_less), on=CARD)
        bx = reveals._fig(d, lt, 270, 390, "−" + SAVE, 180, t_186, None, None, "a", DGREEN_, CARD, "l")
        rb = (bx[0] - 30, bx[1] - 34, bx[2] + 34, bx[3] + 40); ring(d, rb, appear(lt, t_186 + .6, .6, "marker"), DGREEN_, 9, 3)
        rec("r", (rb[0] - 6, rb[1] - 6, rb[2] + 6, rb[3] + 6), "ring")                     # ring stroke incl. wobble, checked in fit_ring()
        T(d, rb[2] + 30, bx[3] - 4, "a year", 60, "o", DGREEN_, "ls", fa(lt, t_186 + .2), CARD)
        note(d, lt, 250, 668, "about " + B90 + " a year", 58, t_note, INK, CARD)
        T(d, 250, 768, "10% more: about " + B110, 36, "sb", MUTED, "la", fa(lt, t_more), CARD)
        T(d, 250, 846, "Jan to Mar rates over a full year · our calculation", 24, "r", MUTED, "lm", fa(lt, t_less + .4), CARD)
    cut(base, lt, "plug", 1580, 580, 220, .9, rot=5, disc=("g", 140)); chime(lt, t_186 + .8)
    t_set, t_moves = c("the rates are set"), c("the units are the part")
    if a > .02: underline(d, 250, 250 + tw("10% more: about " + B110, 36, "sb"), 800, appear(lt, t_more + .5, .4, "marker"), MUTED, 4)
    arrow(d, (1440, 700), (1300, 560), appear(lt, t_moves + .1, .5, "marker"), DGREEN_, 6, .3)                   # "the units are the part that moves"
def cam_use(L): return pull(L, 700, 450, 1.12)

# ======================================================================== 9 question: paper card with handwritten note
def s_question(base, d, lt, cam):
    c = C("s09"); t_next, t_ask = c("the next cap"), c("do you think")
    deco(base, cam, "blobK", 600, 540, .25)
    CB = (260, 220, 1500, 840); a = panel(base, lt, CB, .2, CARD, seed=33)
    if a > .02:
        ruled(d, CB, a)
        n = lines(d, lt, 330, 280, "Next cap (April to June): due by 23 Feb", 76, t_next, 1100, INK, CARD)
        lines(d, lt, 330, 300 + 80 * n + 60, "Higher, lower or about the same? And why?", 76, t_ask, 1100, DORANGE, CARD)
    t_feb, t_hi = c("twenty third of february"), c("higher lower")
    cut(base, lt, "calendar", 1690, 520, 190, t_feb, rot=-5, disc=("k", 118))
    if a > .02:
        wq = tw("due by 23 Feb", 76, "c"); x1q = 330 + tw("Next cap (April to June): due by 23 Feb", 76, "c")
        if n == 1: underline(d, x1q - wq, x1q, 380, appear(lt, t_feb + .2, .45, "marker"), ORANGE, 6)
def cam_question(L): return pull(L, 960, 500, 1.06)

# ======================================================================== 10 what stays: three paper strips
STR = [("lock", "Fixed tariff? This change doesn't affect it", "if you're on a fixed", "b"), ("calendar", "This cap: 1 Jan to 31 Mar 2027", "this cap runs", "k"),
       ("coins", "Ofgem: around 20 million households get £100 from January", "and ofgem says", "o")]
def s_stays(base, d, lt, cam):
    c = C("s10"); t_note = c("for a household that gets it")
    kline(d, lt, 110, 150, [("WHAT", .15, INK, None), ("STAYS", .35, INK, "b")], 88, "a")
    for k, (pic, txt, ph, disc) in enumerate(STR):
        tm = c(ph) - .1; y = 320 + 160 * k
        cut(base, lt, pic, 250, y + 50, 120, tm, rot=(-4, 3, -3)[k], disc=(disc, 82))
        if strip(base, lt, (390, y, 1760, y + 104), tm + .1, CARD, .6, 40 + k) > .97:
            T(d, 430, y + 52, txt, fit_size(txt, 44, "o", 1300), "o", INK, "lm", fa(lt, tm + .65, .25), CARD)
    t_100, t_all = c("one hundred pounds towards"), c("not all of it")
    y3 = 320 + 160 * 2 + 52; f3 = fit_size(STR[2][1], 44, "o", 1300); x3 = 430 + tw("Ofgem: around 20 million households get ", f3, "o")
    underline(d, x3, x3 + tw("£100", f3, "o"), y3 + 30, appear(lt, t_100 + .1, .4, "marker"), ORANGE, 5)
    n10 = "£100 ≈ " + str(PM) + " months of the rise"; note(d, lt, 430, 810, n10, 58, t_note + .2, DORANGE)
    underline(d, 430, 430 + tw(n10, 58, "c"), 886, appear(lt, t_all + .1, .45, "marker"), INK, 5)
    note(d, lt, 430 + tw(n10, 58, "c") + 34, 822, "our calculation", 44, t_note + .5, MUTED)                     # R4
def cam_stays(L): return pull(L, 640, 420, 1.12)

# ======================================================================== 11 know where you stand / in short: endcards.recap_cards (text cards)
RC = [("Find two numbers: unit rate, daily standing charge", "two numbers are worth", "k"), ("About +" + RISE + " a year, typical home", "about four hundred and forty three", "o"),
      ("Nearly ⅔ gas, all in the unit rates", "nearly two thirds", "o")]
@lru_cache(maxsize=8)
def rc_sprite(num, text, w, h):
    sp = panel_sprite(int(w * S), int(h * S), CARD, 50 + num).copy(); dd = ImageDraw.Draw(sp); o = PAD; r = 34 * S; bx, by = o + 62 * S, o + 64 * S
    dd.ellipse([bx - r, by - r, bx + r, by + r], fill=INK); dd.text((bx, by), str(num), font=F("a", 42), fill=CREAM, anchor="mm")
    dd.line([o + 112 * S, by, o + (w - 36) * S, by], fill=mix(CARD, LIGHT, .8), width=int(3 * S))
    ls = wrap(text, 46, "a", w - 76); assert len(ls) <= 4, text; y = 132
    for ln in ls: dd.text((o + 38 * S, o + y * S), ln, font=F("a", 46), fill=INK, anchor="la"); y += 60
    boxes = (((28 - w / 2, 30 - h / 2, 96 - w / 2, 98 - h / 2), str(num)), ((38 - w / 2, 132 - h / 2, w / 2 - 38, y - h / 2), text))
    if num == 2:                                                                  # R4: card 2 carries a calculated £ figure
        fo = F("c", 40); dd.text((o + 38 * S, o + (h - 70) * S), "our calculation", font=fo, fill=MUTED, anchor="la")
        bb = fo.getbbox("our calculation"); boxes += (((38 - w / 2, h / 2 - 70 + bb[1] / S, 38 - w / 2 + bb[2] / S, h / 2 - 70 + bb[3] / S), "our calculation"),)
    return sp, boxes
def s_recap(base, d, lt, cam):
    c = C("s11"); t_note = c("nearly two thirds") + 2.2
    deco(base, cam, "blobO", 400, 560, .3); deco(base, cam, "blobB", 1520, 560, .3)
    cut(base, lt, "calculator", 960, 128, 96, .3, rot=-4, disc=("k", 64))
    w, h = 460, 420
    for i, (text, ph, role) in enumerate(RC):
        t0 = c(ph) - .2; appear(lt, t0, .5, "slide")
        if lt < t0: continue
        u = clamp((lt - t0) / .5); e = back(u); k = i - 1; cx = 960 + k * 560; cy = 500 - (22 if k == 0 else 0)
        deg = -4.5 * k + (0 if k else 1.5) + (1 - e) * 10 * (1 if k <= 0 else -1); cy += 90 * (1 - e)
        sp, boxes = rc_sprite(i + 1, text, w, h); rot_paste(base, sp, cx, cy, deg, 1.0, min(1, u * 2.5))
        rec("c", endcards._rbox((-w / 2, -h / 2, w / 2, h / 2), cx, cy, deg), f"card {i + 1}")
        for b, s in boxes: rec("t", endcards._rbox(b, cx, cy, deg), s)
    for j_, ph_ in enumerate(("the unit rate", "the daily standing")):
        if lt > c(ph_): tickmark(d, 250 + 80 * j_, 636, appear(lt, c(ph_) + .1, .3, "marker"), ORANGE, 7, 1.1)
    lim = "Typical use only. Your bill depends on what you use."
    note(d, lt, 960, 800, lim, 60, t_note, INK, anchor="ma"); wn = tw(lim, 60, "c")
    underline(d, 960 - wn / 2, 960 + wn / 2, 880, appear(lt, t_note + .4, .45, "marker"), ORANGE, 6)
def cam_recap(L):
    c = C("s11"); t1, t2 = c("then compare them"), c("in short")
    return [(0, 700, 420, 1.12), (1.3, 960, 540, 1.0), (c("two numbers are worth"), 960, 540, 1.0), (c("two numbers are worth") + 1.2, 640, 520, 1.07), (t1, 640, 520, 1.07), (t2, 960, 540, 1.0), (L, 960, 545, 1.03)]

# ======================================================================== 12 end: endcards.end_card (narration plays over it)
DISCLOSURE = "The narration is an AI-generated voice. General information only, not financial advice."
TAGLINE = "Where your money is heading, drawn out."
def s_end(base, d, lt, cam):
    l1, l2 = DISCLOSURE.split(". ", 1); endcards.end_card(base, d, lt, cam, line1=l1 + ".", line2=l2)
    T(d, 1420, 742, TAGLINE, 30, "r", MUTED, "mm", fa(lt, 1.6))
def cam_end(L): return [(0, 960, 540, 1.0), (L, 960, 540, 1.0)]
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

# ---------------------------------------------------------------- timeline: scenes and shots
ENDC = 12.0
def sdur(k): return LEAD + AUD[k] + HOLD
SCENES = []; _t = 0.0
for k, dur in [("s01", sdur("s01")), ("sting", STING)] + [(k, sdur(k)) for k in VOICED[1:-1]] + [("s12", max(ENDC + 5.0, LEAD + AUD["s12"] + ENDC))]:
    SCENES.append(dict(k=k, start=_t, dur=dur)); _t += dur
TOTAL = _t; SBY = {s["k"]: s for s in SCENES}
TH = LBL_TH + " · " + SRC_LINE
SHOTDEF = [("s01", s_hook, cam_hook, 0, None, True), ("sting", s_sting, None, 0, None, False),
           ("s03", s_stamp443, cam_stamp, 0, TH, True), ("s03", s_roadmap, cam_roadmap, "so what the cap", None, True),
           ("s04", s_cap, cam_cap, 0, TH, True), ("s05", s_oldnew, cam_oldnew, 0, TH, True), ("s06", s_waterfall, cam_waterfall, 0, TH, True),
           ("s07", s_rates, cam_rates, 0, None, True), ("s08", s_use, cam_use, 0, TH, True), ("s09", s_question, cam_question, 0, None, True),
           ("s10", s_stays, cam_stays, 0, None, True), ("s11", s_recap, cam_recap, 0, TH, True), ("s12", s_end, cam_end, 0, None, False)]
PAGE_TURN_INTO = "stays"
SHOTS = []
for k, fn, cf, off, lab, logo in SHOTDEF:
    sc = SBY[k]; o = off if isinstance(off, (int, float)) else Wt(k, off) - RM_LEAD
    SHOTS.append(dict(k=k, fn=fn, cf=cf, start=sc["start"] + o, scene_start=sc["start"], label=lab, logo=logo, name=fn.__name__[2:]))
for i, sh in enumerate(SHOTS):
    sh["end"] = SHOTS[i + 1]["start"] if i + 1 < len(SHOTS) else TOTAL; L = sh["end"] - sh["scene_start"]
    sh["cam"] = sh["cf"](L) if sh["cf"] else [(0, 960, 540, 1.0), (L, 960, 540, 1.07)]
    sh["dir"] = (1, 0) if i % 2 == 0 else (0, 1)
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
def frame(t, fit=False):
    i = shot_at(t); sh = SHOTS[i]
    if i + 1 < len(SHOTS) and t >= sh["end"] - TRD:                                     # paper slide: the next sheet slides over this one
        p = (t - (sh["end"] - TRD)) / TRD; nx = SHOTS[i + 1]
        a = render_shot(i, t); b = render_shot(i + 1, nx["start"])
        out = TR.page_turn(a, b, p) if nx["name"] == PAGE_TURN_INTO else TR.paper_slide(a, b, p, sh["dir"])
        la = (1 - p) * (1.0 if sh["logo"] else 0) + p * (1.0 if nx["logo"] else 0)
        out = kit.finish(np.ascontiguousarray(out), la, None)
        for j, al in ((i, 1 - p), (i + 1, p)):
            if SHOTS[j]["label"] and al > .02: kit._put(out, label_sprite(SHOTS[j]["label"])[0], al)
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
        for _, rb, _ in [it for it in items if it[0] == "r"]:                 # marker rings keep 6 px from text outside them
            for k_, tb, s_ in items:
                if k_ == "t" and not kit._inside(tb, rb, 0) and kit._hit(tb, rb): bad.setdefault((s_, "touches a marker ring"), t)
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
SCRIPT_SCREEN = ["+26%", "26.32p → 32.69p", "7.97p → 10.96p", "Standing charges: no rise", "Ofgem, typical household, Direct Debit",
                 "£443", "our calculation", "Electricity", "32.69p per kWh · 54.77p a day", "Gas", "10.96p per kWh · 29.65p a day",
                 "£1,723", "£2,167", "+£443", "Typical use: 2,500 kWh electricity, 9,500 kWh gas", "No VAT on electricity in either period · gas includes 5% VAT",
                 "+£159 electricity", "+£284 gas", "about £2,167", "64% of the rise is gas", "+24%", "+37.5%",
                 "£308.46 → £308.13 a year", "−33p", "10% LESS THAN TYPICAL USE", "−£186", "about £1,981 a year", "10% more: about £2,352",
                 "Jan to Mar rates over a full year · our calculation", "This cap: 1 Jan to 31 Mar 2027", "Ofgem: around 20 million households get £100 from January",
                 "£100 ≈ 2.7 months of the rise", "About +£443 a year, typical home", "JAN TO MAR 2027 CAP", "OCT TO DEC 2026", "JAN TO MAR 2027"]
def drawn_texts():
    """Every text string each shot draws (final state), in draw order."""
    out = {}
    for sh in SHOTS:
        V.FIT = []; base = Image.new("RGB", (CW, CH), PAPER); sh["fn"](base, ImageDraw.Draw(base), sh["end"] - sh["scene_start"] - .01, (960, 540, 1))
        out[sh["name"]] = [n for k_, b_, n in V.FIT if k_ == "t" and n]; V.FIT = None
    return out
def _nz(s): return re.sub(r"\s+", " ", s.replace("\u2019", "'")).strip()
def figures_report():
    """(1) every on-screen figure the script lists is drawn, word for word; (2) every drawn string carrying a digit or a
    pound sign appears word for word in the script's scene plan (ruler tick labels excepted: generated from the asserted scale)."""
    plan = _nz(open(os.path.join(BD, "script_scene_plan.txt")).read()); dt = drawn_texts()
    joined = {k: _nz(" ".join(v)) for k, v in dt.items()}; allj = " | ".join(joined.values())
    for s in SCRIPT_SCREEN: assert _nz(s) in allj, f"script figure not drawn as written: {s!r}"
    ticks = set(); n = 0
    for k, v in dt.items():
        for s in v:
            if re.search(r"[0-9£]", s) and s not in ticks:
                assert _nz(s) in plan, f"{k}: drawn text not in the script: {s!r}"; n += 1
    assert LBL_TH in plan and _nz(DISCLOSURE) in plan
    return len(SCRIPT_SCREEN), n
# ---------------------------------------------------------------- sound
def sfx_events():
    ev = []
    for i, sh in enumerate(SHOTS):
        V.COLLECT = []; base = Image.new("RGB", (CW, CH), PAPER); d = ImageDraw.Draw(base)
        sh["fn"](base, d, sh["end"] - sh["scene_start"] + 1, (960, 540, 1))
        for t0, nm, dd in V.COLLECT:
            ta = sh["scene_start"] + t0
            if sh["start"] - .05 <= ta < sh["end"] - .3: ev.append((ta, nm, dd))
        if i: ev.append((sh["start"] - TRD * .55, "whoosh", 0))
    V.COLLECT = None; ev.sort(); out = []; gap = dict(marker=.5, slide=.4)
    for e in ev:
        if not any(e[1] == o[1] and abs(e[0] - o[0]) < gap.get(e[1], .25) for o in out): out.append(e)
    return out
VOL = dict(whoosh=.5, pop=.45, ticks=.4, chime=.55, sting=.9, marker=.5, slide=.45)
def mix_audio():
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
    silent = f"{sd}/silent.mp4"; open(f"{sd}/list.txt", "w").write("".join(f"file '{sd}/c{j:02d}.mp4'\n" for j in range(NCH)))
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{sd}/list.txt", "-c", "copy", silent])
    outp = os.path.join(OUT, "e22_full.mp4")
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
def cues():
    s1 = SBY["s01"]["start"]
    rep = dict(TOTAL=round(TOTAL, 2), scenes={s["k"]: [round(s["start"], 2), round(s["dur"], 2)] for s in SCENES},
               shots={sh["name"]: [round(sh["start"], 2), round(sh["end"], 2)] for sh in SHOTS},
               T1_first_evidence=round(s1 + Wt("s01", "a twenty six per cent"), 2), T2_hook_end=round(s1 + LEAD + AUD["s01"], 2),
               T3_roadmap_end=round(SBY["s03"]["start"] + LEAD + AUD["s03"], 2), T4_first_payoff=round(SBY["s05"]["start"] + Wt("s05", "about two thousand one"), 2),
               T5_key_figure_total_line=round(SBY["s07"]["start"] + Wt("s07", "so the whole rise"), 2), T6_question=round(SBY["s09"]["start"], 2),
               question_at_pct=round(100 * SBY["s09"]["start"] / (TOTAL - ENDC), 1), voice_seconds=round(sum(AUD.values()), 2))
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
    elif mode == "time":
        t0 = time.time(); [frame(float(a)) for a in sys.argv[2:]]; print("s/frame", (time.time() - t0) / max(1, len(sys.argv) - 2))
