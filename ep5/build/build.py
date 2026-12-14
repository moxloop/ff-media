"""Figures Forward E05 "Why your savings are quietly shrinking" -- OPENING build (scenes 1 to 6, 0:00 to the end of scene 6).
Built from the hub tab 'Script: E05 inflation' (approved by Darran 14 Dec 2026 15:28) on the house-style kit (branch house-style,
commit 8f07f90; set FF_KIT to its house-style/ folder). The kit is imported unchanged; everything episode-specific lives here.
Stage 1 (Darran, 14 Dec): stills only. There is deliberately no render or mix command in this file yet.

python3 build.py cues                 timeline.json and the cue report
python3 build.py check                fit check every 0.25 s, camera applied (must PASS before stills go to QA)
python3 build.py texts                on-screen text and figure check against the script's scene plan
python3 build.py stills               key-frame stills (out/stills/) and the contact sheet
python3 build.py preview t1 t2 ...    quick contact sheet of frames (out/preview.jpg)
"""
import os, sys, json, math, re
if os.environ.get("PYTHONHASHSEED") != "0" and __name__ == "__main__":     # tag paper shapes are seeded by hash(): fix it so every run draws the same
    os.environ["PYTHONHASHSEED"] = "0"; os.execv(sys.executable, [sys.executable] + sys.argv)
sys.dont_write_bytecode = True
BD = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(BD)
KIT = os.environ.get("FF_KIT", os.path.join(os.path.dirname(EP), "house-style"))
sys.path.insert(0, os.path.join(KIT, "components")); sys.path.insert(0, BD)
from kit import *                                         # noqa: F401,F403
import kit, hooks, reveals, transitions as TR, evidence, charts, endcards
import figures as FG
from timing import VOICED, TEXT, AUD, LEAD, Wt, We
from PIL import Image, ImageDraw
import numpy as np, cv2

OUT = os.path.join(EP, "out"); os.makedirs(OUT, exist_ok=True)
HOLD, STING, TRD = 1.2, 2.6, .8

# ---------------------------------------------------------------- new pictures (drawn in code: make_pictures.py), read beside the kit's assets
_ASSETS = os.path.join(EP, "assets"); _kit_asset = V._asset
def _asset(name):
    p = os.path.join(_ASSETS, name + ".png")
    return Image.open(p).convert("RGBA") if os.path.exists(p) else _kit_asset(name)
V._asset = _asset
V.DISC["m"] = (200, 203, 208)                              # grey disc for the "grey" role in scene 6 (context colour)
GREYCARD = (226, 226, 222)

def C(k): return lambda ph, n=1: Wt(k, ph, n)
g = FG.gbp
P0, BAL10, BP10, ZERO10 = g(FG.P), g(FG.BAL10), g(FG.BP10), g(FG.ZERO10)
SHOP, NOTE = g(FG.SHOP, 2), g(FG.NOTE, 2)
RATE, INF, CPI, MF = f"{FG.R*100:.2f}%", f"{FG.I*100:.1f}%", f"{FG.CPI_OCT26*100:.1f}%", f"{FG.MF_DEC26*100:.2f}%"
BANKTAG = f"Bank Rate {FG.BANK_PREV*100:.2f}% → {FG.BANK_RATE*100:.2f}% (5 Nov 2026)"
assert BANKTAG == "Bank Rate 3.75% → 4.00% (5 Nov 2026)"

# ---------------------------------------------------------------- labels (30 Nov rule), bottom left, stacked when a scene needs both
LBL_RATES, LBL_ILL = "Example figures, not today's rates", "Illustration, not real returns"
_LB = {}
def label_sprite(txt, row=0):
    if (txt, row) not in _LB:
        fo = font("sb", 22); tl = int(fo.getlength(txt)); w2, h2 = tl + 32, 44
        b = panel_sprite(w2, h2, CARD, 79).copy(); ImageDraw.Draw(b).text((PAD + w2 / 2, PAD + h2 / 2), txt, font=fo, fill=MUTED, anchor="mm")
        y1 = H - 26 - row * (h2 + 10); box = (44, y1 - h2, 44 + w2, y1); tb = ImageDraw.Draw(b).textbbox((PAD + w2 / 2, PAD + h2 / 2), txt, font=fo, anchor="mm")
        tbox = (box[0] + tb[0] - PAD, box[1] + tb[1] - PAD, box[0] + tb[2] - PAD, box[1] + tb[3] - PAD)
        arr = np.asarray(b, np.float32); _LB[(txt, row)] = ((box[0] - PAD, box[1] - PAD, arr[:, :, :3], arr[:, :, 3:] / 255), box, tbox)
    return _LB[(txt, row)]

# ---------------------------------------------------------------- small helpers (as in the E10 build)
ROLE = {"o": ORANGE, "b": BLUE, "g": GREEN, "n": INK, "k": KRAFT, "m": MUTED}
def cap(f, size): bb = F(f, size).getbbox("H0"); return (bb[3] - bb[1]) / S
def fit_size(s, size, f, maxw): return size if tw(s, size, f) <= maxw else size * maxw / tw(s, size, f)
def lines(d, lt, x, y, s, size, t0, maxw, fill=INK, on=PAPER, anchor="la", gap=.95):
    ls = wrap(s, size, "c", maxw)
    for i, ln in enumerate(ls): note(d, lt, x, y + i * size * gap, ln, size, t0 + i * .12, fill, on, anchor)
    return len(ls)
def bump(lt, t0, d=.7):
    u = (lt - t0) / d; return math.sin(math.pi * u) if 0 < u < 1 else 0.0
def pulse(lt, ts, amp=.07, d=.7): return 1 + amp * sum(bump(lt, t, d) for t in ts)
def hop(lt, ts, h=18, d=.6): return -h * sum(bump(lt, t, d) for t in ts)
def camseq(start, moves, L, drift=.012):
    ks = [start]
    for mv in moves:
        t, x, y, z = mv[:4]; sec = mv[4] if len(mv) > 4 else 1.0
        if t > ks[-1][0]: ks.append((t,) + tuple(ks[-1][1:]))
        else: t = ks[-1][0]
        ks.append((t + sec, x, y, z))
    if L > ks[-1][0] + .1: ks.append((L, ks[-1][1], ks[-1][2], ks[-1][3] + drift))
    return ks
def head(d, lt, parts, size=84, y=150):
    """Anton headline, word by word. parts: (text, t0, fill, highlight key or None)."""
    kline(d, lt, 110, y, [(t, t0, fill, hk) for t, t0, fill, hk in parts], size, "a")
def dev(*ts):
    """Record visual developments that have no entrance sound (fades, pulses, hops, camera-free changes) for the pacing scan."""
    if V.COLLECT is not None: V.COLLECT.extend((t, "dev", 0) for t in ts)
def pic(base, lt, name, cx, cy, size, t0, rot=0.0, disc=None, t1=None, scale=1.0, sfx="pop", duo=True):
    """A cut-out that can be scaled while on screen (cut() cannot): pops in at t0, fades at t1."""
    appear(lt, t0, .5, sfx)
    if lt < t0 or (t1 is not None and lt > t1 + .25): return
    sp, bb = cut_sprite(name, size, rot, duo, disc, False); e = back(clamp((lt - t0) / .5)) * scale
    if t1 is not None and lt > t1: e *= 1 - ease((lt - t1) / .25)
    if e <= .05: return
    rot_paste(base, sp, cx, cy, 0, e); rec("i", (cx + bb[0] * e, cy + bb[1] * e, cx + bb[2] * e, cy + bb[3] * e), name)


# ---------------------------------------------------------------- Darran decision 2 (14 Dec, QA round 1): per-figure tags where example and real figures share a screen
TAG_EX, TAG_REAL = "Example", "Real, dated"
TAG_TARGET = "Real, standing target"                                  # Darran, 14 Dec 2026 ~16:16 (QA round 2)
PILL = {TAG_EX: ((255, 214, 170), INK), TAG_REAL: ((214, 216, 220), INK), TAG_TARGET: ((214, 216, 220), INK)}
def pill(base, d, lt, x, y, txt, t0, sc=1.0, anchor="l", a_all=1.0):
    """Small paper tag naming what a figure is. (x, y) = left (or right) end, vertical centre."""
    a = fa(lt, t0, .3) * a_all
    if a <= .03: return
    size = 22 * sc; w = tw(txt, size, "sb") + 28 * sc; h = 42 * sc; x0 = x - w if anchor == "r" else x
    fill, fg = PILL[txt]; paste(base, panel_sprite(int(w * S), int(h * S), fill, 7, False, .2), X(x0) - PAD, X(y - h / 2) - PAD, a)
    rec("c", (x0, y - h / 2, x0 + w, y + h / 2), "pill"); T(d, x0 + w / 2, y, txt, size, "sb", fg, "mm", a, fill)

# ======================================================================== 1a hook: hooks.myth_vs_reality
def s_myth(base, d, lt, cam):
    c = C("s01")
    hooks.myth_vs_reality(base, d, lt, cam, myth_label="PEOPLE SAY", myth="MONEY IN THE BANK IS SAFE", myth_tag="MYTH",
                          reality_label="WHAT THE SUMS SAY", reality=P0 + " AFTER 10 YEARS BUYS", figure=BP10, link=None,
                          aside="in today's money", picture="piggybank", role="o",
                          t_myth=-.6, t_cross=c("but"), t_tag=c("but") + .35, t_reality=.35, t_figure=.6,
                          t_swipe=c("nine thousand") + .1, t_link=99, t_pic=c("average easy access"), t_aside=.9)   # QA r1 fix 2: aside with the figure
def cam_myth(L):
    c = C("s01")
    return camseq((0, 900, 520, 1.04), [(.3, 960, 540, 1.0, .5), (c("but") - .1, 960, 540, 1.0, .8), (c("left for ten years"), 980, 560, 1.02, 1.0),
                   (c("nine thousand"), 990, 575, 1.04, .8)], L, .01)

# ======================================================================== 1b hook: hooks.calc_sheet_zoom (own drawing: three rows, two footers, row cameras)
SX0, SY0, SX1, SY1 = 520, 150, 1400, 925; LX, RX = 574, 1352
SROWS = [("Interest rate", RATE), ("Prices rising", INF + " a year"), ("Balance after 10 years", BAL10)]; SY = [335, 435, 535]; RULE, TY = 606, 720
def s_sheet(base, d, lt, cam):
    c = C("s01"); t_bal, t_pr, t_int, t_stmt, t_sum = c("never once"), c("prices just rise"), c("than the interest"), c("no statement"), c("the one sum")
    deco(base, cam, "blobO", 330, 820, .3); deco(base, cam, "dots", 1700, 880, .15)
    panel(base, lt, (SX0, SY0, SX1, SY1), -1, CARD, sfx=None, seed=21)
    for yy in sorted(set([y + 40 for y in SY] + [375 + 100 * j for j in range(3)] + [878])): d.line([X(SX0 + 20), X(yy), X(SX1 - 20), X(yy)], fill=mix(CARD, (200, 220, 240), .7), width=2)
    d.line([X(SX0 + 30), X(SY0 + 12), X(SX0 + 30), X(SY1 - 12)], fill=mix(CARD, (255, 190, 170), 1), width=2)
    T(d, LX, 180, "FIGURES FORWARD CALCULATION", 34, "o", MUTED, on=CARD); T(d, RX, 174, "worked example", 40, "c", ORANGE, "ra", 1, CARD)
    T(d, LX, 244, P0 + " in an average easy-access account", 27, "sb", INK, on=CARD)
    swipes = {0: (t_int + .1, "g", .7), 1: (t_pr + .1, "o", .95), 2: (t_bal + .1, "g", .95)}
    for i, ((lab, val), y) in enumerate(zip(SROWS, SY)):
        ts, hk, k = swipes[i]; w = tw(val, 52, "o")
        hl(d, RX - w, y - 26, RX, y + 30, mix(CARD, HLC[hk], k), appear(lt, ts, .45, "marker"))
        dy = hop(lt, [ts], 10, .55)
        T(d, LX, y + dy, lab, 34, "sb", INK, "lm", 1, CARD); T(d, RX, y + dy, val, 52, "o", INK, "rm", 1, CARD)
    stroke(d, [(LX, RULE + 2), ((LX + RX) / 2, RULE - 2), (RX, RULE + 1)], 1, INK, 4, 9, .8)
    T(d, LX, 662, "What it buys, in today's money", 52, "c", INK, "lm", 1, CARD)
    fo = F("a", 112); w = fo.getlength(BP10) / S; bb = fo.getbbox("H0"); top, bot = bb[1] / S, bb[3] / S
    hl(d, RX - w, TY - 2, RX, TY + (bot - top) + 8, mix(CARD, HLC["o"], .95), 1)     # swiped in 1a, still marked
    sc = pulse(lt, [t_stmt + .2, t_sum + .3], .05, .8); dev(t_stmt + .2, t_sum + .3)
    T(d, RX, TY + (bot - top) / 2, BP10, 112 * sc, "a", INK, "rm", 1, CARD)
    T(d, LX, 892, LBL_RATES, 24, "r", MUTED, "lm", 1, CARD); T(d, RX, 892, LBL_ILL, 24, "r", MUTED, "rm", 1, CARD)
    chime(lt, t_sum + .3)
def cam_sheet(L):
    """Opens on the whole sheet; its own camera on the balance row (£12,838), then the rate rows, then a push in on the total."""
    c = C("s01")
    return camseq((0, 960, 540, 1.0), [(c("never once") - .25, 1010, 545, 1.15, .9), (c("prices just rise") - .2, 980, 525, 1.12, 1.0),
                   (c("no statement"), 960, 540, 1.02, 1.1), (c("here's how"), 1100, 600, 1.12, 2.0)], L, .01)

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


# ---------------------------------------------------------------- CIRCLE-1 ring: thick translucent marker, open ends, clear of the glyphs
def ZERO_BOX():
    """Cap box of £7,089 as reveals.circled_figure draws it (FX 750, FY 446, Anton 230, centred)."""
    fo = F("a", 230); w = fo.getlength(ZERO10) / S; bb = fo.getbbox("H0"); return (750 - w / 2, 446 + bb[1] / S, 750 + w / 2, 446 + bb[3] / S)
RING_W = 22
def ring_path(box):
    """Hand-drawn loop round the box (rounded-rectangle oval, slight wobble): starts top right, goes round once and
    finishes above and outside its start, so the ends never meet. Kept clear of the card label above and the footer below."""
    x0, y0, x1, y1 = box; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; rx = (x1 - x0) / 2 + 92; rxr = (x1 - x0) / 2 + 40; rt, rb = cy - 455, 760 - cy
    pts = []
    for i in range(2001):
        u = i / 2000; a = math.radians(-55 - 340 * u); k = 1 + .045 * u + .012 * math.sin(3 * a + .7)
        c, s_ = math.cos(a), math.sin(a); ex = .5
        pts.append((cx + (rx if c < 0 else rxr) * k * math.copysign(abs(c) ** ex, c),   # QA r2 item 3: narrower on the right, clear of the note arrow
                    cy + (rb if s_ > 0 else rt) * (k if s_ < 0 else 1 + .012 * math.sin(3 * a)) * math.copysign(abs(s_) ** ex, s_) - 4 * u))
    lift = lambda x: 16 * ease((x - 560) / 130)                      # the bottom run drops past the footer's end, to clear the comma's tail
    pts = [(x, y + (lift(x) * clamp((y - cy) / 40) if y > cy else 0)) for x, y in pts]
    out = [pts[0]]; acc = 0.0                                          # even 4 px spacing along the stroke, so the marker never breaks up
    for p0, p1 in zip(pts, pts[1:]):
        L = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); t = 4 - acc
        while t <= L: out.append((p0[0] + (p1[0] - p0[0]) * t / L, p0[1] + (p1[1] - p0[1]) * t / L)); t += 4
        acc = (acc + L) % 4 if L < 4 - acc else L - (t - 4)
    return out
def hring(base, box, p, col=ORANGE, strength=.72, path=None):
    if p <= .01: return
    full = path or ring_path(box); n = max(2, int(len(full) * clamp(p))); pts = full[:n]
    xs = [q[0] for q in pts]; ys = [q[1] for q in pts]; pad = RING_W + 6
    bx0, by0, bx1, by1 = int(X(min(xs) - pad)), int(X(min(ys) - pad)), int(X(max(xs) + pad)), int(X(max(ys) + pad))
    m = Image.new("L", (bx1 - bx0, by1 - by0), 0); dm = ImageDraw.Draw(m)
    for i, (x, y) in enumerate(pts):
        u = i / max(1, len(full) - 1); taper = min(1, u / .04, (1 - u) / .08 + .25)      # pressure: tapered start and flick-off end
        r = RING_W / 2 * S * (1 + .12 * math.sin(i * .37)) * max(.35, taper)
        dm.ellipse([X(x) - bx0 - r, X(y) - by0 - r, X(x) - bx0 + r, X(y) - by0 + r], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(1.0)); a = np.asarray(m, np.float32)[:, :, None] / 255 * strength
    reg = np.asarray(base.crop((bx0, by0, bx1, by1)), np.float32); tint = np.array(col, np.float32)[None, None, :] / 255
    base.paste(Image.fromarray((reg * (1 - a + a * tint)).astype(np.uint8)), (bx0, by0))       # multiply: the ink under the stroke stays dark
def ring_clearance():
    """(smallest distance from the stroke edge to the figure's glyph box, to the card label and to the footer; gap between the ends)."""
    box = ZERO_BOX(); pts = ring_path(box)
    def dist(b): return min(max(b[0] - x, 0, x - b[2]) ** 2 + max(b[1] - y, 0, y - b[3]) ** 2 for x, y in pts) ** .5 - RING_W / 2
    fo = F("a", 230); w = fo.getlength(ZERO10) / S; gb = fo.getbbox(ZERO10, anchor="la"); x0g = 750 - w / 2
    glyphs = (x0g + gb[0] / S, 446 + gb[1] / S, x0g + gb[2] / S, 446 + gb[3] / S)              # real ink box, comma tail included
    lab = (310, 322, 310 + tw("SAME " + P0 + ", ACCOUNT PAYING 0%", 42, "o"), 322 + cap("o", 42) + 8); foot = (310, 790, 310 + tw(LBL_ILL, 24, "r"), 806)
    ends = math.hypot(pts[0][0] - pts[-1][0], pts[0][1] - pts[-1][1]) - RING_W
    inside = all(260 < x < 1240 and 300 < y < 840 for x, y in pts)
    im = Image.new("L", (int((glyphs[2] - x0g + 4) * S), int((glyphs[3] - 446 + 4) * S)), 0); ImageDraw.Draw(im).text((0, 0), ZERO10, font=fo, fill=255, anchor="la")
    ys, xs = np.nonzero(np.asarray(im) > 128); ink = np.stack([x0g + xs / S, 446 + ys / S], 1)[::7]
    P_ = np.array(pts); dmin = float(np.sqrt(((P_[:, None, :] - ink[None, :, :]) ** 2).sum(-1)).min()) - RING_W / 2
    # the note's arrow (reveals.circled_figure): same geometry as the kit draws it
    bx = ZERO_BOX(); rb = (max(250 + 44, bx[0] - 56), bx[1] - 44, min(1250 - 44, bx[2] + 56), bx[3] + 50)
    nl = len(wrap("what it buys after 10 years", 68, "c", 470)); p0 = (1400, 372 + nl * 65 + 34); p1 = (rb[2] + 34, (rb[1] + rb[3]) / 2 + 30)
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2; dx, dy = p1[0] - p0[0], p1[1] - p0[1]; c_ = (mx - dy * -.25, my + dx * -.25)
    ap = [((1 - u) ** 2 * p0[0] + 2 * u * (1 - u) * c_[0] + u * u * p1[0], (1 - u) ** 2 * p0[1] + 2 * u * (1 - u) * c_[1] + u * u * p1[1]) for u in [i / 60 for i in range(61)]]
    ang = math.atan2(p1[1] - ap[-6][1], p1[0] - ap[-6][0]); ap += [(p1[0] - t * 22 * math.cos(ang + sg * .5), p1[1] - t * 22 * math.sin(ang + sg * .5)) for sg in (-1, 1) for t in (.25, .5, .75, 1)]
    A_ = np.array(ap); arrow_gap = float(np.sqrt(((P_[:, None, :] - A_[None, :, :]) ** 2).sum(-1)).min()) - RING_W / 2 - 3
    ring_right = float(P_[:, 0].max() + RING_W / 2)
    return dict(arrow_tip_x=round(p1[0], 1), ring_right_edge=round(ring_right, 1), arrow_to_ring=round(arrow_gap, 1), figure_ink=round(dmin, 1), figure_box=round(dist(glyphs), 1), label=round(dist(lab), 1), footer=round(dist(foot), 1), open_gap=round(ends, 1), inside_card=inside)

# ======================================================================== 3a what's ahead: reveals.circled_figure
def s_zero(base, d, lt, cam):
    c = C("s03"); t7 = c("seven thousand")
    reveals.circled_figure(base, d, lt, cam, title=None, label="SAME " + P0 + ", ACCOUNT PAYING 0%", figure=ZERO10, note_text="what it buys after 10 years",
                           footer=LBL_ILL, role="o", t_card=c("in one paying") - .3, t_figure=t7, t_ring=99, t_note=t7 + .7)
    hring(base, ZERO_BOX(), appear(lt, t7 + .35, .6, "marker"))      # QA r1 fix 1 (CIRCLE-1): thick translucent open-ended ring
def cam_zero(L):
    c = C("s03")
    return camseq((0, 860, 470, 1.1), [(c("in one paying") - .35, 900, 540, 1.0, 1.1), (c("seven thousand") - .2, 960, 560, 1.04, 1.0), (c("pounds' worth") + .2, 960, 540, 1.0, .8)], L, .02)

# ======================================================================== 3b roadmap: four picture cards (Ep04 roadmap layout)
RMAP = [("coins", "What it is", "and who measures it", "first what", "k"), ("piggybank", "Why savings lose", "without ever falling", "then why savings", "o"),
        ("calendar", "Our example", "1 year and 10", "over one year", "k"), ("calculator", "The one number", "to check", "and finally", "o")]
def s_roadmap(base, d, lt, cam):
    c = C("s03"); t0 = c("first what") - .1
    deco(base, cam, "dots", 1720, 250, .15); deco(base, cam, "blobO", 960, 640, .3)
    head(d, lt, [("INFLATION,", t0 + .1, INK, None), ("DRAWN OUT", t0 + .35, ORANGE, None)], 88)
    for i, (pn, l1, l2, cue, role) in enumerate(RMAP):
        tm = c(cue) - .15; x0 = 110 + i * 440; box = (x0, 320, x0 + 380, 800); cx = x0 + 190
        a = panel(base, lt, box, tm, CARD, seed=60 + i, frm=(0, 50))
        if a <= .02: continue
        cut(base, lt, pn, cx, 478, 165, tm + .2, rot=(-4, 4)[i % 2], disc=(role, 102), sfx=None)
        T(d, cx, 652, l1, 44, "o", INK, "mm", fa(lt, tm + .3), CARD)
        note(d, lt, cx, 700, l2, 44, tm + .45, MUTED, CARD, "ma")
    dev(c("a simple example")); lines(d, lt, 960, 850, "A simple example, not advice.", 54, c("a simple example"), 1400, INK, PAPER, "ma")
def cam_roadmap(L):
    c = C("s03"); t0 = c("first what") - .1
    return camseq((t0, 560, 480, 1.12), [(t0 + .1, 960, 540, 1.0, 1.4), (c("and finally"), 1000, 540, 1.03, 1.2), (c("a simple example") - .2, 960, 560, 1.02, 1.0)], L, .015)

# ======================================================================== 4a basket: cut-out collage
BOX4 = (1130, 330, 1810, 640)
CARD4 = ["Our example: " + INF, "Real CPI, 12 months to Oct 2026: " + CPI, "Bank of England target: 2%"]
CS4 = min(fit_size(s, 32, "sb", BOX4[2] - BOX4[0] - 64) for s in CARD4); assert CS4 >= 26, CS4
def s_basket(base, d, lt, cam):
    c = C("s04"); t_h1, t_h2 = c("prices rising"), c("rising")
    deco(base, cam, "blobO", 470, 600, .3); deco(base, cam, "dots", 1740, 880, .15)
    head(d, lt, [("PRICES", t_h1, INK, None), ("RISING", t_h2, ORANGE, None)], 88)
    tag(base, lt, 560, 900, "Measured by the Office for National Statistics", 36, c("office for national"), KRAFT, INK, -1.5, "o", "pop")
    pic(base, lt, "trolley", 470, 590 + hop(lt, [c("prices the whole"), c("same basket a year")], 16, .7), 290, c("shopping basket"), rot=-3, disc=("o", 180))
    for txt, y, cue, rot in (("bread", 440, "bread", -3), ("bus fare", 590, "bus fares", 2), ("broadband", 740, "broadband", -2)):
        tag(base, lt, 880, y, txt, 40, c(cue), CARD, INK, rot, "o", "pop")
    t_card = c("three and a half per cent more"); dev(c("prices the whole"), c("same basket a year"), c("the real one") + .1, c("the bank of england's") + .1, t_h1, t_h2)
    a = panel(base, lt, BOX4, t_card - .1, CARD, seed=44, frm=(60, 0))
    if a > .02:
        # QA r2 items 1-2: one tag per line, each with >= 16 px clear above it so it reads with the line below it
        pill(base, d, lt, BOX4[0] + 30, 360, TAG_EX, c("three and a half per cent more") + .1)
        pill(base, d, lt, BOX4[0] + 30, 462, TAG_REAL, c("the real one") + .1)
        pill(base, d, lt, BOX4[0] + 30, 564, TAG_TARGET, c("the bank of england's") + .1)
        for i, (s, cue) in enumerate(zip(CARD4, ["three and a half per cent more", "the real one", "the bank of england's"])):
            T(d, BOX4[0] + 32, (400, 502, 604)[i], s, CS4 * (1 if i else pulse(lt, [c("that's the figure")], .06, .8)), "sb", INK if i else (232, 112, 12), "lm", fa(lt, c(cue) + .1), CARD)
        dev(c("that's the figure"))
        T(d, BOX4[0], BOX4[3] + 34, "ONS, consumer price inflation, released 18 Nov 2026", 22, "r", MUTED, "lm", fa(lt, c("the real one") + .3))
def cam_basket(L):
    c = C("s04")
    return camseq((0, 620, 380, 1.12), [(c("in the uk"), 900, 520, 1.0, 1.2), (c("shopping basket") - .2, 880, 550, 1.03, 1.0), (c("each month"), 900, 560, 1.0, 1.2),
                   (c("if the basket costs"), 1010, 520, 1.03, 1.0), (c("the bank of england's"), 960, 540, 1.0, 1.0)], L, .02)

# ======================================================================== 4b basket: reveals.rolling_counter
def s_counter(base, d, lt, cam):
    c = C("s04"); t_roll = c("one hundred and three")
    deco(base, cam, "dots", 180, 900, .15)
    head(d, lt, [("PRICES", -1, INK, None), ("RISING", -1, ORANGE, None)], 88)
    reveals.rolling_counter(base, d, lt, cam, title=None, label="SAME WEEKLY SHOP", figure=SHOP, aside=None, role="o",
                            panel_role="ink", size=190, t_panel=c("now costs") - .1, t_label=c("weekly shop"), t_roll=t_roll, roll=.7, stagger=.25, sub=None)
    ts_ = c("cost one hundred"); dev(ts_, c("bigger bill"))                                     # sub line drawn here without the component's marker underline (one moment per scene: the roll)
    T(d, 960, 786, "WAS £100 A YEAR AGO", 54, "o", INK, "mm", fa(lt, ts_), dy=14 * (1 - eout((lt - ts_) / .3)))
    tag(base, lt, 1290, 380, "at " + INF, 40, c("put simply at") + .3, CARD, INK, 3, "o", "pop")
    pic(base, lt, "trolley", 1640, 610 + hop(lt, [c("bigger bill")], 14, .6), 220, c("same trolley"), rot=4, disc=("o", 136))
def cam_counter(L):
    c = C("s04")
    return camseq((c("put simply") - .1, 960, 540, 1.04), [(c("weekly shop"), 960, 560, 1.0, 1.2), (c("one hundred and three") - .2, 960, 560, 1.04, 1.2),
                   (c("same trolley") - .2, 975, 560, 1.02, 1.0)], L, .01)

# ======================================================================== 5a shrinking pound: hooks.number_transform in body gear (calm timing)
def _note_fmt(v): return "£20" if v > 19.995 else f"£{v:.2f}"
def s_note(base, d, lt, cam):
    c = C("s05"); t20 = c("a twenty pound note"); t14 = c("fourteen pounds eighteen"); CNT = .9
    dev(c("each pound buys"), c("quietly shrinking"), c("for ten years"), c("buys now"))
    sc = 1 - .1 * ease((lt - c("each pound buys")) / .8) - .12 * ease((lt - c("quietly shrinking")) / 1.0)
    pic(base, lt, "coins", 960, 560, 250, .5, rot=-4, disc=("k", 155), t1=t20 - .35, scale=sc)
    hooks.number_transform(base, d, lt, cam, start="£20", start_label="IN A DRAWER", start_value=20, result_value=FG.NOTE,
                           title=("10 YEARS", "LATER"), result_label="WHAT IT BUYS, IN TODAY'S MONEY", picture=None, pic_tag=None,
                           aside="at " + INF + " a year", role="o", fmt=_note_fmt,
                           t_start=t20, t_shrink=c("left in a drawer") + .5, t_result=t14 - CNT + .3, count=CNT, t_swipe=c("eighteen") + .3,
                           t_title=c("for ten years"), t_pic=99, t_label=c("will buy only"), t_aside=c("will buy only") + .5)
def cam_note(L):
    c = C("s05")
    return camseq((0, 960, 560, 1.07), [(c("each pound buys"), 960, 560, 1.1, 1.2), (c("quietly shrinking"), 960, 560, 1.13, 1.2),
                   (c("a twenty pound note") - .3, 960, 540, 1.0, .8), (c("fourteen pounds") - .3, 960, 560, 1.03, 1.0), (c("think of") - 1.2, 960, 560, 1.0, 1.0)], L, .0)

# ======================================================================== 5b shrinking pound: the loaf (new picture, drawn in code)
LOAF_DUO = False                                             # loaf in colour, approved by Darran 14 Dec 2026 ~16:17
def s_loaf(base, d, lt, cam):
    c = C("s05"); t_loaf, t_shr, t_after = c("twenty slice loaf"), c("shrinks a little"), c("just over fourteen")
    deco(base, cam, "blobO", 820, 560, .3); deco(base, cam, "dots", 1740, 900, .15)
    k = int(min(10, max(0, math.floor(10 * (lt - t_shr) / (t_after - t_shr))))) if lt > t_shr else 0       # one step a year, landing on "just over fourteen"
    appear(lt, t_shr, t_after - t_shr, "ticks"); dev(t_after + .2, t_after + .75, c("less in the bag"), c("just a smaller"))
    pic(base, lt, f"loaf_y{k:02d}", 780, 520, 1000, t_loaf - .2, rot=-1.5, disc=None, sfx="pop", duo=False)
    # handwritten note; Caveat has no arrow glyph, so the arrow is a marker stroke between the two halves
    a = fa(lt, t_after + .2)
    if a > .03:
        x0, y0 = 1380, 380; T(d, x0, y0, "20 slices", 58, "c", INK, "la", a)
        p = appear(lt, t_after + .45, .4, "marker"); arrow(d, (x0 + 40, y0 + 92), (x0 + 40, y0 + 172), p, INK, 5, .0, 11)
        T(d, x0, y0 + 186, "just over 14", 58, "c", ORANGE, "la", fa(lt, t_after + .75))
    tag(base, lt, 780, 880, "SAME PRICE, SMALLER LOAF", 42, c("same price on"), CARD, INK, -2, "o", "pop")
    t_tw = c("still a twenty")
    if lt >= t_tw:
        sp, (w_, h_), _ = tag_sprite((("£20", 72, "a"),), ORANGE, INK, -5.0, 26, 14); e = back(clamp((lt - t_tw) / .4)) * (1 - .2 * ease((lt - c("just a smaller")) / .7))
        appear(lt, t_tw, .4, "pop"); bx = rot_paste(base, sp, 1560, 820, 0, e); rec("c", bx, "£20"); rec("t", (bx[0] + 26, bx[1] + 18, bx[2] - 26, bx[3] - 18), "£20")
def cam_loaf(L):
    c = C("s05"); t0 = c("think of") - .1
    return camseq((t0, 760, 500, 1.08), [(t0 + .1, 900, 540, 1.0, 1.2), (c("after ten years"), 840, 520, 1.05, 1.2), (c("same price on") - .2, 940, 560, 1.0, 1.0),
                   (c("less in the bag"), 1000, 540, 1.04, 1.0), (c("still a twenty"), 980, 560, 1.0, .9)], L, .01)

# ======================================================================== 6 bank rate: comparisons.versus_card (own layout) + FOCUS 1 on the real-figures tag
CA, CB6 = (150, 290, 690, 810), (770, 290, 1310, 810); RCB = (1380, 300, 1810, 620)
REAL = [("Real figures", 34, "o", MUTED), ("Average easy access " + MF, 27, "sb", INK), ("(Moneyfacts, Dec 2026)", 27, "sb", INK),
        ("CPI " + CPI + " (ONS, 12 months", 27, "sb", INK), ("to Oct 2026)", 27, "sb", INK)]
def _vcard(base, d, lt, box, label, sub, val, role, picn, t0, t_val, seed, frm, pulse_ts=()):
    a = panel(base, lt, box, t0, CARD, seed=seed, frm=frm)
    if a <= .02: return
    cx = (box[0] + box[2]) / 2; ah = fa(lt, t0 + .22, .25); fill = ROLE[role] if role != "m" else (150, 154, 162)
    if ah > .02:
        hb = (box[0] + 16, box[1] + 16, box[2] - 16, box[1] + 90)
        paste(base, panel_sprite(int((hb[2] - hb[0]) * S), int((hb[3] - hb[1]) * S), fill, 31, False, 0), X(hb[0]) - PAD, X(hb[1]) - PAD, ah)
        rec("c", hb, "header"); T(d, cx, (hb[1] + hb[3]) / 2, label, 40, "o", CARD if role == "m" else INK, "mm", ah, fill)
    cut(base, lt, picn, cx, 505, 128, t0 + .35, rot=-4 if box[0] < 700 else 4, disc=(role, 76), sfx=None)
    T(d, cx, 618, sub, 28, "o", MUTED, "mm", fa(lt, t0 + .4), CARD)
    pill(base, d, lt, box[0] + 20, 420, TAG_EX, t0 + .45)                # QA r2 item 5: the "Example" tag on both example cards
    u = clamp((lt - t_val) / .3); appear(lt, t_val, .3, "pop")
    if u > 0: T(d, cx, 708, val, 110 * (.7 + .3 * back(u)) * pulse(lt, pulse_ts, .06), "a", (232, 112, 12) if role == "o" else (120, 124, 132), "mm", min(1, u * 2), CARD)
def _real(base, d, lt, t0, cue_lines, cx, cy, sc, a_all=1.0):
    """The grey real-figures card drawn at centre (cx, cy) and scale sc (the focus grows it)."""
    w, h = (RCB[2] - RCB[0]) * sc, (RCB[3] - RCB[1]) * sc; box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
    a = appear(lt, t0, .4, "pop") * a_all
    if a <= .02: return
    paste(base, panel_sprite(int(w * S), int(h * S), GREYCARD, 90), X(box[0]) - PAD, X(box[1]) - PAD, min(1, a * 1.6)); rec("c", box, "real")
    y = box[1] + 46 * sc; pill(base, d, lt, box[2] - 24 * sc, y, TAG_REAL, t0 + .2, sc, "r", a_all)
    for (s, size, f, col), tq in zip(REAL, cue_lines):
        T(d, box[0] + 30 * sc, y, s, size * sc, f, col, "lm", fa(lt, tq) * a_all, GREYCARD); y += (54 if f == "o" else 50) * sc + (10 * sc if s.startswith("(") else 0)
def focus_times():
    c = C("s06"); return c("by the start of december"), We("s06", "three point six") + .6
def s_bank(base, d, lt, cam):
    c = C("s06"); t_hd = c("bank rate is not"); t_cards = c("banks choose"); t_b = c("two point five three"); f0, f1 = focus_times()
    deco(base, cam, "blobO", 420, 640, .3); deco(base, cam, "dots", 1740, 900, .15)
    ps = [c("bank rate is one"), c("your rate is another")]; dev(*ps, t_hd, c("your rate"), c("whatever the bank"), c("rise too fast"), c("inflation was") + .1, c("that gap"))
    head(d, lt, [("BANK RATE IS NOT", t_hd, INK, None), ("YOUR RATE", c("your rate"), ORANGE, None)], 84 * pulse(lt, ps, .04, .8))
    # part one: the Bank and its rate (leaves when the two cards arrive)
    pic(base, lt, "bank", 640, 560, 300, .55, rot=-3, disc=("k", 185), t1=t_cards - .3, scale=pulse(lt, [c("whatever the bank")], .06, .8))
    pic(base, lt, "trolley", 1300, 380 + hop(lt, [c("rise too fast")], 16, .6), 170, c("when prices rise"), rot=4, disc=("o", 105), t1=t_cards - .3)
    tag(base, lt, 1300, 640, BANKTAG, 34, c("in november"), CARD, INK, -2, "b", "pop", t1=t_cards - .3)
    pill(base, d, lt, 1300 - tw(BANKTAG, 34, "b") / 2, 575, TAG_REAL, c("in november") + .3, a_all=1 - ease((lt - t_cards + .3) / .25))
    # part two: the example rates head to head
    _vcard(base, d, lt, CA, "INFLATION", "EXAMPLE", INF, "o", "trolley", t_cards, t_cards + .6, 41, (-70, 0), [c("below inflation")])
    _vcard(base, d, lt, CB6, "EASY-ACCESS RATE", "EXAMPLE", RATE, "m", "piggybank", t_cards + .25, t_b, 43, (70, 0))
    if lt >= t_cards + .5:
        e = back((lt - t_cards - .5) / .4); r = 62
        if e > .05: rot_paste(base, panel_sprite(int(2 * r * S), int(2 * r * S), INK, 12, True), 730, 540, 0, e); rec("c", (730 - r, 540 - r, 730 + r, 540 + r), "vs"); T(d, 730, 540, "VS", 54 * e, "a", CREAM, "mm", 1, INK)
    appear(lt, t_cards + .5, .4, "pop")
    t_win = c("sits below inflation")
    if tag(base, lt, 420, 872, "       AHEAD", 40, t_win, ORANGE, INK, -2, "o", "chime"):
        w = tw("       AHEAD", 40, "o"); stroke(d, [(420 - w / 2 + 1, 870), (420 - w / 2 + 16, 883), (420 - w / 2 + 46, 847)], appear(lt, t_win + .35, .3, "marker"), INK, 6, 31, .6)
    lines(d, lt, 1595, 680, "the gap is where the money goes", 52, c("that gap"), 400, INK, PAPER, "ma")
    # FOCUS 1 (script: the scene's one moment): the real-figures tag grows to the centre while the rest dims
    cue_lines = [f0 + .3, f0 + .5, f0 + .5, c("inflation was") + .1, c("inflation was") + .1]
    u = ease((lt - f0 - .25) / .55) * (1 - ease((lt - f1) / .6)); appear(lt, f0 + .25, .55, "slide")
    if u > .001:
        dim = Image.new("L", base.size, int(255 * .42 * u)); base.paste(INK, (0, 0, base.size[0], base.size[1]), dim)
        if u > .02 and V.FIT is not None: V.FIT[:] = [it for it in V.FIT if it[0] == "z"]        # dimmed layer is background while focused
    rc = ((RCB[0] + RCB[2]) / 2, (RCB[1] + RCB[3]) / 2)
    _real(base, d, lt, f0, cue_lines, rc[0] + (960 - rc[0]) * u, rc[1] + (560 - rc[1]) * u, 1 + .85 * u)
def cam_bank(L):
    c = C("s06"); f0, f1 = focus_times()
    return camseq((0, 760, 520, 1.08), [(c("when prices rise"), 960, 520, 1.0, 1.2), (c("in november"), 1020, 560, 1.04, 1.0), (c("here's the catch"), 960, 540, 1.0, 1.0),
                   (c("our example uses") - .2, 900, 560, 1.03, 1.2), (f0, 960, 540, 1.0, .7), (c("either way"), 900, 560, 1.02, 1.0),
                   (c("that gap"), 980, 555, 1.02, 1.0), (c("bank rate is one"), 960, 540, 1.0, 1.2)], L, .01)

# ======================================================================== STAGE 2 (14 Dec 2026, evening): scenes 7 to 15
EX_CORNER = LBL_RATES
def gen_ring(box, lgap=70, rgap=40, top=None, bot=None):
    """CIRCLE-1 ring round any figure box: same marker as scene 3 (22 px, translucent, open ends), with set gaps."""
    x0, y0, x1, y1 = box; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; rxl, rxr = (x1 - x0) / 2 + lgap, (x1 - x0) / 2 + rgap
    rt = cy - (top if top is not None else y0 - 60); rb = (bot if bot is not None else y1 + 40) - cy; pts = []
    for i in range(2001):
        u = i / 2000; a = math.radians(-55 - 340 * u); k = 1 + .045 * u + .012 * math.sin(3 * a + .7); c, s_ = math.cos(a), math.sin(a)
        pts.append((cx + (rxl if c < 0 else rxr) * k * math.copysign(abs(c) ** .5, c), cy + (rb if s_ > 0 else rt) * (k if s_ < 0 else 1) * math.copysign(abs(s_) ** .5, s_) - 4 * u))
    out = [pts[0]]; acc = 0.0
    for p0, p1 in zip(pts, pts[1:]):
        L = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); t = 4 - acc
        while t <= L: out.append((p0[0] + (p1[0] - p0[0]) * t / L, p0[1] + (p1[1] - p0[1]) * t / L)); t += 4
        acc = (acc + L) % 4 if L < 4 - acc else L - (t - 4)
    return out

# ---- 7 one year: evidence.calc_sheet (the episode's key figure)
def s_year(base, d, lt, cam):
    c = C("s07"); t_next, t_still = c("the next video"), c("just to stand still")
    evidence.calc_sheet(base, d, lt, cam, title="FIGURES FORWARD CALCULATION", tagline="worked example", subtitle=P0 + " for one year at " + RATE,
                        rows=(("Interest earned", g(FG.INT1)), ("Balance after a year", g(FG.BAL1)), ("Same goods now cost", g(FG.GOODS1))),
                        total=("Short by", g(FG.SHORT1)), key_row="total", hk="o", footnote="Example: prices up " + INF, side_pic=None, side_note=None,
                        t_sheet=.15, t_rows=[c("you have earned"), c("the balance reads"), c("the things ten thousand")], t_total=c("you are ninety seven") - .2,
                        t_hl=c("ninety seven pounds short") + .2)
    pic(base, lt, "calculator", 1560, 500, 190, .8, rot=5, disc=("k", 118), t1=t_next - .3)
    pic(base, lt, "coins", 1560, 470, 180, t_next, rot=-4, disc=("k", 112), t1=t_still - .35)
    tag(base, lt, 1560, 680, ("NEXT:", 30, "o"), 0, t_next + .3, CARD, INK, -2, "o", "pop", t1=t_still - .35) if False else None
    tag(base, lt, 1560, 690, (("NEXT: WHAT TO", 34, "o"), ("SORT FIRST", 34, "o")), 0, t_next + .3, KRAFT, INK, -2, "o", "pop", (22, 14), t_still - .35)
    pic(base, lt, "calculator", 1560, 500, 190, t_still, rot=5, disc=("k", 118), sfx=None)
    if lt >= t_still + .4: lines(d, lt, 1560, 660, "£350 needed just to stand still", 50, t_still + .4, 320, MUTED, PAPER, "ma")
    dev(c("it feels like"), c("subscribe and"), c("you earned interest"), c("you have earned"), c("the balance reads"), c("but over that"), c("the things ten thousand"), c("you are ninety seven"), c("it'll be waiting"), c("in an account paying"), t_still, t_still + .4)
def cam_year(L):
    c = C("s07")
    return camseq((0, 960, 540, 1.0), [(c("in an account paying"), 930, 530, 1.02, 1.2), (c("you have earned"), 900, 520, 1.04, 1.2), (c("the things ten thousand"), 900, 560, 1.06, 1.0),
                   (c("you are ninety seven") - .3, 900, 600, 1.12, 1.4), (c("the next video") - .3, 1000, 540, 1.02, 1.2), (c("it'll be waiting"), 1040, 530, 1.03, 1.2), (c("just to stand still"), 980, 560, 1.04, 1.2)], L, .01)

# ---- 8 real rate: reveals.circled_figure with the CIRCLE-1 ring
FIG8 = "−1%"
def FIG8_BOX():
    fo = F("a", 230); w = fo.getlength(FIG8) / S; bb = fo.getbbox("H0"); return (750 - w / 2, 446 + bb[1] / S, 750 + w / 2, 446 + bb[3] / S)
def s_realrate(base, d, lt, cam):
    c = C("s08"); tf = c("about minus one")
    reveals.circled_figure(base, d, lt, cam, title=("THE NUMBER", "THAT MATTERS"), label="INTEREST RATE MINUS INFLATION", figure=FIG8,
                           note_text="about: 2.53% − 3.5% = −0.97%", footer="The real rate, example figures", role="o",
                           t_title=c("the number that"), t_card=c("the interest rate minus") - .2, t_figure=tf, t_ring=99, t_note=c("in our example"))
    hring(base, FIG8_BOX(), appear(lt, tf + .35, .6, "marker"), path=gen_ring(FIG8_BOX(), 80, 44, 455, 760))
    dev(c("the balance moves"), c("the buying power"))
def cam_realrate(L):
    c = C("s08")
    return camseq((0, 860, 470, 1.08), [(c("the interest rate minus") - .3, 960, 540, 1.0, 1.0), (c("about minus one") - .2, 900, 560, 1.04, 1.0),
                   (c("the balance moves"), 960, 540, 1.0, 1.2)], L, .02)

# ---- 9 ten years: charts.line_race, per-figure tags (example series, real side tag)
def s_ten(base, d, lt, cam):
    c = C("s09"); t_run = c("so let it run"); t_bal = c("twelve thousand"); t_real = c("run it with the real")
    charts.line_race(base, d, lt, cam, title="THE BALANCE", title_key="NEVER FALLS", key_role=None,
                     series=(("BALANCE ON THE STATEMENT", "m", tuple(FG.BAL)), ("WHAT IT BUYS", "o", tuple(FG.BUYS))), winner=1,
                     callout="", x_label="10 YEARS", label=LBL_ILL,
                     t_title=.15, t_panel=t_run - .2, t_race=c("ten years the same"), race_dur=t_bal - c("ten years the same") - .2, t_end=t_bal,
                     t_callout=999)                                       # the kit's callout and arrow are replaced by the note below
    pill(base, d, lt, 110 + tw("THE BALANCE NEVER FALLS", 88, "a") + 34, 195, TAG_EX, t_run + .2)
    t_co = c("almost nine hundred")                                   # the callout, under the orange end value (the kit would put it on the grey tag)
    lines(d, lt, 1660, 668, g(FG.P - FG.BUYS[10]) + " of buying power gone", 44, t_co, 300, (232, 112, 12), PAPER, "ma")
    tag(base, lt, 1680, 880, (("Real figures, 2.68% vs 3.6%:", 26, "o"), (g(FG.REAL10), 46, "a")), 0, t_real, (214, 216, 220), INK, 2, "o", "pop", (20, 12))
    pill(base, d, lt, 1592, 806, TAG_REAL, t_real + .2)
    dev(c("it has never"), c("but prices have"), c("nine thousand one hundred and forty"), c("and notice"), c("there is no line"), c("just a quiet"),
        c("ten years the same"), c("an example not"), t_bal, c("in today's money"), c("from an account"), c("no alarm"), c("almost nine hundred"), c("buys now"), c("on screen instead"), c("barely moves"))
def cam_ten(L):
    c = C("s09")
    return camseq((0, 900, 520, 1.04), [(c("so let it run") - .2, 960, 540, 1.0, 1.4), (c("it has never"), 940, 545, 1.015, 1.2), (c("but prices have"), 960, 555, 1.02, 1.2),
                   (c("almost nine hundred"), 975, 550, 1.02, 1.2), (c("run it with the real"), 970, 560, 1.015, 1.2), (c("barely moves"), 985, 565, 1.02, 1.2), (c("and notice"), 960, 540, 1.0, 1.4),
                   (c("no alarm"), 950, 545, 1.015, 1.4)], L, .005)

# ---- 10 three homes: whole bars on graph paper, then reveals.stamp
BOX10 = (110, 290, 1460, 900); BASE10, TOP10 = 820, 400
def ybar(v): return BASE10 - (BASE10 - TOP10) * v / FG.GOOD10
BARS = [("PAYS 0%", FG.ZERO10, ORANGE, "first an account"), ("AVERAGE " + RATE, FG.BUYS[10], mix(CARD, ORANGE, .5), "second the average"),
        ("EXAMPLE 4.5%", FG.GOOD10, GREEN, "third an example")]
def s_homes(base, d, lt, cam):
    c = C("s10"); t_line = c("take three homes")
    deco(base, cam, "dots", 1740, 900, .15)
    head(d, lt, [("SAME " + P0 + ",", .15, INK, None), ("THREE HOMES", .45, ORANGE, None)], 84)
    pa = panel(base, lt, BOX10, .5, CARD, seed=18)
    if pa >= 1:
        graph(d, BOX10, a=fa(lt, .8, .25)); d.line([X(BOX10[0] + 60), X(BASE10), X(BOX10[2] - 40), X(BASE10)], fill=INK, width=int(4 * S))
        y10 = ybar(FG.P); charts._dash(d, BOX10[0] + 60, BOX10[2] - 40, y10, appear(lt, t_line, .6, "marker"), INK, 3)
        if lt >= t_line + .3: charts._halo(d, BOX10[2] - 46, y10 - 26, "where you started", 34, "c", INK, "rm", fa(lt, t_line + .3), CARD)
        for i, (lab, v, col, cue) in enumerate(BARS):
            cx = 330 + i * 380; t0 = c(cue); vt = c(("seven thousand and eighty", "nine thousand one hundred", "eleven thousand")[i])
            charts._bar(base, lt, (cx - 110, ybar(v), cx + 110, BASE10), vt, col, 60 + i)
            T(d, cx, BASE10 + 38, lab, 30, "o", INK, "mm", fa(lt, t0), CARD)
            if lt >= vt: charts._halo(d, cx, ybar(v) - 36, g(v), 52, "a", INK, "mm", fa(lt, vt + .1), CARD)
    pic(base, lt, "house", 1680, 600, 210, c("take three homes") + .3, rot=4, disc=("k", 130))
    dev(c("nearly three thousand"), c("that one beats"), c("take three homes") + .3, c("first an account"), c("second the average"), c("third an example"), c("same ten thousand pounds same"))
def cam_homes(L):
    c = C("s10")
    return camseq((0, 940, 520, 1.03), [(1.0, 960, 540, 1.0, 1.2), (c("first an account"), 930, 550, 1.015, 1.0), (c("second the average"), 950, 550, 1.015, 1.0),
                   (c("third an example"), 975, 545, 1.015, 1.0), (c("same ten thousand pounds same"), 960, 540, 1.0, 1.0)], L, .005)
def s_gap(base, d, lt, cam):
    c = C("s10")
    reveals.stamp(base, d, lt, cam, title=("SAME " + P0 + ",", "THREE HOMES"), label="GAP IN BUYING POWER", figure=g(FG.GAP), word="ONE NUMBER", role="o",
                  aside="0% against 4.5%, 10 years", t_title=-1, t_card=c("a gap of nearly") - .5, t_figure=c("nearly four thousand"), t_stamp=c("decided by one"),
                  t_aside=c("decided by one") + .8)
def cam_gap(L):
    c = C("s10"); return camseq((c("a gap of nearly") - .6, 960, 540, 1.04), [(c("nearly four thousand"), 960, 540, 1.0, 1.0)], L, .03)

# ---- 11 question: paper card with a handwritten note
def s_question(base, d, lt, cam):
    c = C("s11"); box = (360, 300, 1360, 800)
    deco(base, cam, "blobO", 860, 560, .3)
    a = panel(base, lt, box, .2, CARD, seed=33)
    if a > .02:
        n = lines(d, lt, 420, 360, "A savings statement can show one extra line next to the balance.", 64, .5, 880, INK, CARD)
        lines(d, lt, 420, 360 + n * 64 * .95 + 50, "What should it say, and why? Tell us in the comments.", 64, c("what should it"), 880, (232, 112, 12), CARD)
    pic(base, lt, "calendar", 1620, 560, 220, .6, rot=4, disc=("k", 135)); dev(c("what should it"), c("next to the"))
def cam_question(L): return camseq((0, 860, 520, 1.06), [(1.0, 960, 540, 1.0, 1.2)], L, .02)

# ---- 12 some honest limits: endcards.recap_cards, per-figure tags; then the fixed-debt tag
_ec_deco = endcards.deco
def _deco_noblue(base, cam, kind, x, y, par=.25): return _ec_deco(base, cam, "blobK" if kind == "blobB" else kind, x, y, par)
endcards.deco = _deco_noblue                                            # QA r1 A4: the kit's blue blob behind card 3 becomes kraft
def s_limits(base, d, lt, cam):
    c = C("s12")
    endcards.recap_cards(base, d, lt, cam, headline="SOME HONEST", key_word="LIMITS", hk=None,
                         cards=(("Inflation moves", "2% TARGET", "o"), ("Rates move too", "CAN BE CUT", "k"), ("Tax can take a slice", "OF INTEREST", "n")),
                         limit_note=None, t_head=.15,
                         t_cards=(c("one inflation"), c("two rates"), c("three tax")), t_note=c("at two per cent"))
    pill(base, d, lt, 175, 300, TAG_TARGET, c("the bank's target") + .2)
    LN = "at 2% inflation the average account is slightly ahead"; wn = tw(LN, 54, "c")     # the limit note, set below the cards' entrance path
    note(d, lt, 1000, 880, LN, 54, c("at two per cent"), INK, anchor="ma")                       # QA r1 A3: raised 32 px
    underline(d, 1000 - wn / 2, 1000 + wn / 2, 950, appear(lt, c("at two per cent") + .4, .45, "marker"), ORANGE, 6)
    pill(base, d, lt, 1000 - wn / 2 - 18, 910, TAG_EX, c("at two per cent") + .2, anchor="r")
    dev(c("a rate that wins"), c("unless the money"), c("at two per cent"), c("the bank's target") + .2, c("three and a half per cent is"))
def cam_limits(L):
    c = C("s12")
    return camseq((0, 700, 450, 1.1), [(1.3, 960, 540, 1.0, 1.2)], L, 0)                       # QA r1 A5: headline holds one position
def s_debt(base, d, lt, cam):
    c = C("s12"); t0 = c("and inflation isn't")
    head(d, lt, [("SOME HONEST", -1, INK, None), ("LIMITS", -1, INK, None)], 84)
    pic(base, lt, "house", 640, 580, 300, t0 + .1, rot=-4, disc=("k", 185))
    tag(base, lt, 1280, 560, "A fixed debt shrinks in real terms too", 44, c("if you owe"), CARD, INK, -2, "o", "pop", (26, 16))
    dev(c("the same force"))
def cam_debt(L):
    c = C("s12"); return camseq((c("and inflation isn't") - .2, 960, 540, 1.0), [], L, 0)

# ---- 13 where you stand: evidence.payslip as an example statement; FOCUS 2 on the interest-rate line
ST_LINES = (("Balance", g(FG.BAL1, 2), "pay"), ("Interest rate", RATE, "pay"), ("Inflation (example)", INF, "ded"))
def focus2_times():
    c = C("s13"); return c("the interest rate on"), We("s13", "banking app") + .5
def s_stand(base, d, lt, cam):
    c = C("s13"); f0, f1 = focus2_times()
    evidence.payslip(base, d, lt, cam, headline="WHERE DOES IT", key_word="STAND?", hk=None, title=" ",
                     sub="Example provider · example month", lines=ST_LINES, net=("RATE MINUS INFLATION", ""), stamp="EXAMPLE",
                     footer="Illustration only · not a real document", ring_line=None, ring_note=None, side_pic=None,
                     t_head=.15, t_slip=.6, t_lines=[c("two numbers"), f0 - .1, c("and the latest")], t_net=c("take one from"))
    t_net = c("take one from"); T(d, 1654, 695, "−0.97%", 50, "a", INK, "rm", fa(lt, t_net, .3), CARD)          # net value sized to fit beside its label
    T(d, 1106, 257, "EXAMPLE SAVINGS STATEMENT", 32, "o", INK, "la", fa(lt, .9), CARD)                             # title sized to clear the EXAMPLE stamp
    tag(base, lt, 560, 700, "Cash is for safety and near-term plans", 40, c("cash is for safety"), KRAFT, INK, -2, "o", "pop", (24, 14))
    dev(c("published by the ons"), c("if the answer is above"), c("if it's below"), c("it simply helps"), c("two numbers"), c("and the latest"), c("take one from"), c("however healthy"))
    u = ease((lt - f0 - .2) / .5) * (1 - ease((lt - f1) / .6)); appear(lt, f0 + .2, .5, "slide")
    if u > .001:
        dim = Image.new("L", base.size, int(255 * .42 * u)); base.paste(INK, (0, 0, base.size[0], base.size[1]), dim)
        if u > .02 and V.FIT is not None: V.FIT[:] = [it for it in V.FIT if it[0] == "z"]
        sc = 1 + 1.0 * u; w, h = 640 * sc + 160 * u, 74 * sc; cx, cy = 1380 + (960 - 1380) * u, 503 + (520 - 503) * u   # QA r1 A1: wider than the dimmed row
        box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
        paste(base, panel_sprite(int(w * S), int(h * S), CARD, 95), X(box[0]) - PAD, X(box[1]) - PAD, 1); rec("c", box, "focus line")
        T(d, box[0] + 30 * sc, cy, "Interest rate", 30 * sc, "sb", INK, "lm", 1, CARD); T(d, box[2] - 30 * sc, cy, RATE, 32 * sc, "b", INK, "rm", 1, CARD)
        if u > .9: tag(base, lt, 560, box[3] + 90, "this is the line to find", 54, f0 + .8, CARD, INK, -2, "c", "pop", (26, 12))   # QA r1 A2
def cam_stand(L):
    c = C("s13"); f0, f1 = focus2_times()
    return camseq((0, 940, 520, 1.03), [(1.4, 960, 540, 1.0, 1.2), (f0, 960, 540, 1.0, .6), (c("take one from"), 1010, 550, 1.02, 1.2),
                   (c("none of this"), 960, 540, 1.0, 1.2)], L, .01)

# ---- 14 in short: endcards.recap_checklist
def s_short(base, d, lt, cam):
    c = C("s14"); t_end = c("it's the rate minus")
    endcards.recap_checklist(base, d, lt, cam, headline="THE SHORT", key_word="VERSION", hk=None,
                             lines=(("Inflation means", "each £1", "buys less", "o"), ("Average rate", RATE, "against " + INF + " inflation", "k"),
                                    (P0 + " buys", BP10, "after 10 years", "o")), key_line=2, side_pic="piggybank",
                             t_head=.15, t_sheet=.5, t_lines=(c("inflation is prices"), c("an average account"), c("turns ten thousand")))
    note(d, lt, 770, 918, "watch the rate minus inflation", 54, t_end, INK, anchor="ma")
    dev(c("and the number to watch"), c("inflation is prices"), c("an average account"), c("turns ten thousand"), c("it's the rate minus"))
def cam_short(L):
    c = C("s14"); return camseq((0, 930, 520, 1.04), [(1.3, 960, 540, 1.0, 1.2), (c("turns ten thousand"), 950, 555, 1.02, 1.2), (c("and the number"), 960, 545, 1.0, 1.2)], L, .005)

# ---- 15 end screen: endcards.end_card, disclosure word for word from the first frame of the card
DISCLOSURE = "The narration is an AI-generated voice. General information only, not financial advice."
def s_end(base, d, lt, cam):
    l1, l2 = DISCLOSURE.split(". ", 1)
    endcards.end_card(base, d, lt, cam, cta="Click the logo to subscribe", line1=l1 + ".", line2=l2, t_logo=-1, t_cta=-1, t_arrow=-1, t_lines=-1)
def cam_end(L): return [(0, 960, 540, 1.0), (L, 960, 540, 1.0)]
ENDC = 12.0

# ---------------------------------------------------------------- timeline: scenes and shots
def sdur(k): return LEAD + AUD[k] + HOLD
SCENES = []; _t = 0.0
for k, dur in [("s01", sdur("s01")), ("sting", STING)] + [(k, sdur(k)) for k in VOICED[1:-1]] + [("s15", LEAD + AUD["s15"] + ENDC)]:
    SCENES.append(dict(k=k, start=_t, dur=dur)); _t += dur
TOTAL = _t; SBY = {s["k"]: s for s in SCENES}
R_, I_ = LBL_RATES, LBL_ILL
# shot: (scene key, draw fn, camera fn, start offset in the scene (s or cue phrase), labels, logo)
SHOTDEF = [("s01", s_myth, cam_myth, 0, (I_, R_), True), ("s01", s_sheet, cam_sheet, ("the balance", -.15), (), True), ("sting", s_sting, None, 0, (), False),
           ("s03", s_zero, cam_zero, 0, (), True), ("s03", s_roadmap, cam_roadmap, ("first what", .45), (), True),
           ("s04", s_basket, cam_basket, 0, (), True), ("s04", s_counter, cam_counter, ("put simply", -.15), (R_,), True),
           ("s05", s_note, cam_note, 0, (I_, R_), True), ("s05", s_loaf, cam_loaf, ("think of", .9), (I_,), True),
           ("s06", s_bank, cam_bank, 0, (), True),
           # stage 2
           ("s07", s_year, cam_year, 0, (R_,), True), ("s08", s_realrate, cam_realrate, 0, (R_,), True), ("s09", s_ten, cam_ten, 0, (), True),
           ("s10", s_homes, cam_homes, 0, (I_, R_), True), ("s10", s_gap, cam_gap, ("a gap of nearly", -.6), (I_, R_), True),
           ("s11", s_question, cam_question, 0, (), True), ("s12", s_limits, cam_limits, 0, (), True), ("s12", s_debt, cam_debt, ("and inflation isn't", -.2), (), True),
           ("s13", s_stand, cam_stand, 0, (), True), ("s14", s_short, cam_short, 0, (R_,), True), ("s15", s_end, cam_end, 0, (), False)]
OPENING_END = SBY["s06"]["start"] + SBY["s06"]["dur"]
SHOTS = []
for k, fn, cf, off, labs, logo in SHOTDEF:
    sc = SBY[k]; o = off if isinstance(off, (int, float)) else Wt(k, off[0]) + off[1]
    SHOTS.append(dict(k=k, fn=fn, cf=cf, start=sc["start"] + o, scene_start=sc["start"], labels=labs, logo=logo, name=fn.__name__[2:]))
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
def _labels(out, labs, items=None, ox=0, oy=0, xmax=W, ymax=H):
    for row, txt in enumerate(labs):
        spr, box, tbox = label_sprite(txt, row)
        if ox or oy or xmax < W or ymax < H: _put_clip(out, spr, ox, oy, xmax, ymax)
        else: kit._put(out, spr)
        if items is not None: items += [("c", box, "label"), ("t", tbox, txt)]
def overlays(out, i, t, items=None):
    sh = SHOTS[i]; lt0 = t - sh["start"]
    lg = (1.0 if i == 0 else ease(lt0 / .3)) if sh["logo"] else 0.0
    out = kit.finish(out, lg, items); _labels(out, sh["labels"], items); return out
def _put_clip(out, spr, ox, oy, xmax, ymax):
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
        e = ease(p); dx, dy = int(sh["dir"][0] * W * (1 - e)), int(sh["dir"][1] * H * (1 - e))
        _labels(out, sh["labels"], None, 0, 0, dx if dx else W, dy if dy else H)      # each corner label rides on its own sheet
        _labels(out, nx["labels"], None, dx, dy, W, H)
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
    tile2()
    with Pool(2) as p: parts = p.map(_fit_part, [ts[j::2] for j in range(2)])
    bad = {}
    for pr in parts:
        for kk, tt in pr.items():
            if kk not in bad or tt < bad[kk]: bad[kk] = tt
    for (s, why), tt in sorted(bad.items(), key=lambda kv: kv[1]):
        sh = SHOTS[shot_at(tt)]; print(f"FIT FAIL {sh['name']} @{tt:.2f}s (scene {tt - sh['scene_start']:.2f}): {s!r} {why}")
    print(f"fit check ({n} sampled times, camera applied):", "PASS" if not bad else f"{len(bad)} problems"); return not bad, n
def margins():
    """Smallest measured clearances over the sampled frames (fit-check boxes): text inside cards, picture-text, picture-card."""
    pass
# exact on-screen strings the scene plan gives for scenes 1-6 (each must be drawn word for word)
SCRIPT_SCREEN = ["Example", "Real, dated", "Real, standing target", "PEOPLE SAY", "MONEY IN THE BANK IS SAFE", "MYTH", "WHAT THE SUMS SAY", "£10,000 AFTER 10 YEARS BUYS", "£9,101", "in today's money",
                 "£10,000 in an average easy-access account", "Interest rate", "2.53%", "Prices rising", "3.5% a year", "Balance after 10 years", "£12,838",
                 "What it buys, in today's money", "Example figures, not today's rates", "Illustration, not real returns",
                 "SAME £10,000, ACCOUNT PAYING 0%", "£7,089", "what it buys after 10 years", "INFLATION, DRAWN OUT",
                 "What it is", "and who measures it", "Why savings lose", "without ever falling", "Our example", "1 year and 10", "The one number", "to check",
                 "A simple example, not advice.", "PRICES RISING", "bread", "bus fare", "broadband", "Measured by the Office for National Statistics",
                 "Our example: 3.5%", "Real CPI, 12 months to Oct 2026: 3.6%", "Bank of England target: 2%", "SAME WEEKLY SHOP", "£103.50", "WAS £100 A YEAR AGO",
                 "at 3.5%", "ONS, consumer price inflation, released 18 Nov 2026", "£20", "IN A DRAWER", "10 YEARS LATER", "£14.18", "WHAT IT BUYS, IN TODAY'S MONEY",
                 "at 3.5% a year", "SAME PRICE, SMALLER LOAF", "20 slices just over 14", "BANK RATE IS NOT YOUR RATE", "Bank Rate 3.75% → 4.00% (5 Nov 2026)",
                 "INFLATION", "3.5%", "EXAMPLE", "EASY-ACCESS RATE", "AHEAD", "Real figures", "Average easy access 2.68% (Moneyfacts, Dec 2026)",
                 "CPI 3.6% (ONS, 12 months to Oct 2026)", "the gap is where the money goes"]
STING_TXT = {"Where your money is heading, drawn out."}
def drawn_texts():
    out = {}
    for sh in SHOTS:
        V.FIT = []; base = Image.new("RGB", (CW, CH), PAPER); sh["fn"](base, ImageDraw.Draw(base), 9999.0, (960, 540, 1))
        out[sh["name"]] = [n for k_, b_, n in V.FIT if k_ == "t" and n and n.strip()]; V.FIT = None
    # the focus moment hides the background boxes; collect scene 6 at a time just before the focus too
    f0, _ = focus_times(); V.FIT = []; base = Image.new("RGB", (CW, CH), PAPER); s_bank(base, ImageDraw.Draw(base), f0 - .05, (960, 540, 1))
    out["bank_prefocus"] = [n for k_, b_, n in V.FIT if k_ == "t" and n]; V.FIT = None
    base = Image.new("RGB", (CW, CH), PAPER); V.FIT = []; s_bank(base, ImageDraw.Draw(base), C("s06")("banks choose") - .5, (960, 540, 1))
    out["bank_part1"] = [n for k_, b_, n in V.FIT if k_ == "t" and n]; V.FIT = None
    return out
def _nz(s): return re.sub(r"\s+", " ", s.replace("’", "'").replace("→", "->")).strip()
def texts_report():
    plan = _nz(open(os.path.join(BD, "script_scene_plan.txt")).read()); dt = drawn_texts()
    allj = " | ".join(_nz(" ".join(v)) for v in dt.values())
    missing = [s for s in SCRIPT_SCREEN if _nz(s) not in allj]
    extra = []
    for k, v in dt.items():
        for s in v:
            s2 = _nz(s).strip()
            if s2 in STING_TXT or s2 in ("VS", TAG_EX, TAG_REAL, TAG_TARGET): continue
            if s2 not in plan: extra.append((k, s2))
    return missing, extra, sum(len(v) for v in dt.values())
def cues():
    s1 = SBY["s01"]["start"]; f0, f1 = focus_times()
    rep = dict(TOTAL=round(TOTAL, 2), cut_ends_after="scene 6 (bank rate)", scenes={s["k"]: [round(s["start"], 2), round(s["start"] + s["dur"], 2)] for s in SCENES},
               shots={sh["name"]: [round(sh["start"], 2), round(sh["end"], 2)] for sh in SHOTS},
               T1_first_evidence_on_screen=round(.6 + .3, 2), T1_spoken=round(s1 + Wt("s01", "nine thousand"), 2), T2_hook_end=round(s1 + LEAD + AUD["s01"], 2),
               T3_roadmap_end=round(SBY["s03"]["start"] + LEAD + AUD["s03"], 2), T4_first_payoff_103_50=round(SBY["s04"]["start"] + Wt("s04", "one hundred and three"), 2),
               FOC1_focus=[round(SBY["s06"]["start"] + f0, 2), round(SBY["s06"]["start"] + f1 + .6, 2)], voice_seconds=round(sum(AUD.values()), 2),
               words=sum(len(TEXT[k].split()) for k in VOICED))
    json.dump(rep, open(os.path.join(BD, "timeline.json"), "w"), indent=1); return rep
def sheet(ts, path, cols=2, w=640):
    h = w * 9 // 16; ims = [Image.fromarray(frame(t)).resize((w, h), Image.LANCZOS) for t in ts]
    sh = Image.new("RGB", (cols * w, h * ((len(ims) + cols - 1) // cols)), INK)
    for j, im in enumerate(ims): sh.paste(im, ((j % cols) * w, (j // cols) * h))
    sh.save(path, quality=88); return path

def still_list():
    """(name, absolute time) of the key-frame stills: one per shot at its key frame, the hook's sound-off frames, the focus moment."""
    a = lambda k, ph, d=0.0: round(SBY[k]["start"] + Wt(k, ph) + d, 2); f0, f1 = focus_times(); s6 = SBY["s06"]["start"]
    return [("s01_hook_t0", 0.0), ("s01_hook_t1", 1.0), ("s01_hook_t3", 3.0), ("s01_hook_swipe_9101", a("s01", "pounds buys today", .3)),
            ("s01_sheet_12838", a("s01", "goes down", .3)), ("s01_sheet_rates", a("s01", "and no statement", .2)), ("s01_sheet_total_push", a("s01", "spots it", .3)),
            ("s02_sting", round(SBY["sting"]["start"] + 1.6, 2)), ("s03_circled_7089", a("s03", "first what", -.45)), ("s03_roadmap", a("s03", "not advice", .6)),
            ("s04_basket", a("s04", "put simply", -1.15)), ("s04_counter_10350", a("s04", "bigger bill", .3)), ("s05_note_1418", a("s05", "think of", -.15)),
            ("s05_loaf_14_slices", a("s05", "same price on the label", .9)), ("s05_loaf_end", round(SBY["s05"]["start"] + SBY["s05"]["dur"] - 1.0, 2)),
            ("s06_bank_rate", a("s06", "your rate", .9)), ("s06_versus", a("s06", "by the start", -.4)), ("s06_FOCUS1", a("s06", "three point six", .3)),
            ("s06_end", round(OPENING_END - .9, 2))]
def still_list2():
    """Stage 2 key frames (scenes 7-15): one per moment, the focus, the end card at its start and end."""
    a = lambda k, ph, d=0.0: round(SBY[k]["start"] + Wt(k, ph) + d, 2); f0, f1 = focus2_times()
    return [("s07_rows", a("s07", "it feels like", .5)), ("s07_swipe_97", a("s07", "the next video", -.6)), ("s07_next_tag", a("s07", "subscribe and", .8)),
            ("s07_350", a("s07", "and still fell", .6)), ("s08_ring_minus1", a("s08", "the buying power", .5)),
            ("s09_end_values", a("s09", "but prices have", .3)), ("s09_callout_899", a("s09", "run it with the real", -.3)), ("s09_real_tag", a("s09", "just a quiet", .3)),
            ("s10_bars", a("s10", "a gap of nearly", -1.6)), ("s10_stamp_3920", a("s10", "decided by one", 1.6)), ("s11_question", a("s11", "and why", .8)),
            ("s12_limits", a("s12", "and inflation isn't", -1.2)), ("s12_fixed_debt", a("s12", "also eats debts", .5)),
            ("s13_statement", a("s13", "the interest rate on", -.3)), ("s13_FOCUS2", a("s13", "banking app", -.2)), ("s13_cash_tag", a("s13", "what holding it", .6)),
            ("s14_recap", a("s14", "it's the rate minus", 1.6)), ("s15_end_card_start", round(SBY["s15"]["start"] + .5, 2)), ("s15_end_card_last", round(TOTAL - .2, 2))]
def stills2():
    sd = os.path.join(OUT, "stills_full"); os.makedirs(sd, exist_ok=True); rows = []
    for j, (nm, t) in enumerate(still_list2()):
        m, s = divmod(t, 60); fn = f"e05_full_{j + 20:02d}_{nm}_{int(m)}m{s:05.2f}s.jpg"
        Image.fromarray(frame(t)).save(os.path.join(sd, fn), quality=93); rows.append((fn, t))
    sheet([t for _, t in rows], os.path.join(OUT, "e05_full_stills_contact_sheet.jpg"), cols=3, w=640)
    return rows
def stills():
    sd = os.path.join(OUT, "stills"); os.makedirs(sd, exist_ok=True); rows = []
    for j, (nm, t) in enumerate(still_list()):
        m, s = divmod(t, 60); fn = f"e05_open_{j + 1:02d}_{nm}_{int(m)}m{s:05.2f}s.jpg"
        Image.fromarray(frame(t)).save(os.path.join(sd, fn), quality=93); rows.append((fn, t))
    sheet([t for _, t in rows], os.path.join(OUT, "e05_open_stills_contact_sheet.jpg"), cols=3, w=640)
    return rows

if __name__ == "__main__":
    mode = (sys.argv[1:] or ["cues"])[0]
    if mode == "preview":
        ts = [float(x) for x in sys.argv[2:]]; print(sheet(ts, os.path.join(OUT, "preview.jpg"), cols=2, w=960))
    elif mode == "check":
        f = fit_check(float(os.environ.get("STEP", .25))); sys.exit(0 if f[0] else 1)
    elif mode == "texts":
        miss, extra, n = texts_report(); print("drawn strings:", n); print("missing from screen:", miss); print("drawn but not in the scene plan:", extra)
    elif mode == "cues": print(json.dumps(cues(), indent=1))
    elif mode == "stills2":
        for fn, t in stills2(): print(f"{t:8.2f}  {fn}")
    elif mode == "stills":
        for fn, t in stills(): print(f"{t:8.2f}  {fn}")
