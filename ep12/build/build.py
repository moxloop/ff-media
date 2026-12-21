"""Figures Forward E12 "APR, interest rate and the number lenders don't headline" -- OPENING build (scenes 1 to 6, 0:00 to the end of scene 6).
Built from the hub tab 'Script: E12 APR' (approved by Darran in chat, Mon 21 Dec 2026, as written) on the house-style kit (branch house-style,
commit 8f07f90, carried on this branch as ../house-style; FF_KIT overrides). The kit is imported unchanged; everything episode-specific lives here.
Same route as the E05 opening (branch ep5): stills first, QA, then the render.

python3 build.py cues                 timeline.json and the cue report
python3 build.py check                fit check (STEP=0.1 for the self-check), camera applied
python3 build.py texts                on-screen text check against the script's scene plan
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
import kit, hooks, reveals, transitions as TR, evidence
import figures as FG
from timing import VOICED, TEXT, AUD, LEAD, Wt, We
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFilter
import numpy as np

OUT = os.path.join(EP, "out"); os.makedirs(OUT, exist_ok=True)
HOLD, STING, TRD = 1.2, 2.6, .8
GREYTAG = (214, 216, 220)

def C(k): return lambda ph, n=1: Wt(k, ph, n)
g = FG.gbp

# ---------------------------------------------------------------- label (30 Nov rule), bottom left
LBL_RATES = "Example figures, not today's rates"
_LB = {}
def label_sprite(txt, row=0):
    if (txt, row) not in _LB:
        fo = font("sb", 22); tl = int(fo.getlength(txt)); w2, h2 = tl + 32, 44
        b = panel_sprite(w2, h2, CARD, 79).copy(); ImageDraw.Draw(b).text((PAD + w2 / 2, PAD + h2 / 2), txt, font=fo, fill=MUTED, anchor="mm")
        y1 = H - 26 - row * (h2 + 10); box = (44, y1 - h2, 44 + w2, y1); tb = ImageDraw.Draw(b).textbbox((PAD + w2 / 2, PAD + h2 / 2), txt, font=fo, anchor="mm")
        tbox = (box[0] + tb[0] - PAD, box[1] + tb[1] - PAD, box[0] + tb[2] - PAD, box[1] + tb[3] - PAD)
        arr = np.asarray(b, np.float32); _LB[(txt, row)] = ((box[0] - PAD, box[1] - PAD, arr[:, :, :3], arr[:, :, 3:] / 255), box, tbox)
    return _LB[(txt, row)]

# ---------------------------------------------------------------- small helpers (as in the E05 and E10 builds)
def cap(f, size): bb = F(f, size).getbbox("H0"); return (bb[3] - bb[1]) / S
def fit_size(s, size, f, maxw): return size if tw(s, size, f) <= maxw else size * maxw / tw(s, size, f)
def lines(d, lt, x, y, s, size, t0, maxw, fill=INK, on=PAPER, anchor="la", gap=.95):
    ls = wrap(s, size, "c", maxw)
    for i, ln in enumerate(ls): note(d, lt, x, y + i * size * gap, ln, size, t0 + i * .12, fill, on, anchor)
    return len(ls)
def bump(lt, t0, d=.7):
    u = (lt - t0) / d; return math.sin(math.pi * u) if 0 < u < 1 else 0.0
def pulse(lt, ts, amp=.07, d=.7):
    dev(*ts); return 1 + amp * sum(bump(lt, t, d) for t in ts)
def hop(lt, ts, h=18, d=.6):
    dev(*ts); return -h * sum(bump(lt, t, d) for t in ts)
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
    """Record visual developments that have no entrance sound (pulses, hops) for the pacing scan."""
    if V.COLLECT is not None: V.COLLECT.extend((t, "dev", 0) for t in ts)
def pic(base, lt, name, cx, cy, size, t0, rot=0.0, disc=None, t1=None, scale=1.0, sfx="pop", duo=True):
    """A cut-out that can be scaled while on screen: pops in at t0, fades at t1."""
    appear(lt, t0, .5, sfx)
    if lt < t0 or (t1 is not None and lt > t1 + .25): return
    sp, bb = cut_sprite(name, size, rot, duo, disc, False); e = back(clamp((lt - t0) / .5)) * scale
    if t1 is not None and lt > t1: e *= 1 - ease((lt - t1) / .25)
    if e <= .05: return
    rot_paste(base, sp, cx, cy, 0, e); rec("i", (cx + bb[0] * e, cy + bb[1] * e, cx + bb[2] * e, cy + bb[3] * e), name)
def loan_tag(base, lt, cx, cy, text, t0, size=36, rot=-2.0, sfx="pop", dy=0.0):
    """Loans keep their kraft tags all episode (scene plan)."""
    return tag(base, lt, cx, cy + dy, text, size, t0, KRAFT, INK, rot, "o", sfx)

# ---------------------------------------------------------------- CIRCLE-1 ring (as E05): thick translucent marker, open ends, clear of the glyphs
RING_W = 22
def ring_path(box, top=455, bottom=760, lpad=92, rpad=40):
    x0, y0, x1, y1 = box; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; rx = (x1 - x0) / 2 + lpad; rxr = (x1 - x0) / 2 + rpad; rt, rb = cy - top, bottom - cy
    pts = []
    for i in range(2001):
        u = i / 2000; a = math.radians(-55 - 340 * u); k = 1 + .045 * u + .012 * math.sin(3 * a + .7)
        c, s_ = math.cos(a), math.sin(a); ex = .5
        pts.append((cx + (rx if c < 0 else rxr) * k * math.copysign(abs(c) ** ex, c),
                    cy + (rb if s_ > 0 else rt) * (k if s_ < 0 else 1 + .012 * math.sin(3 * a)) * math.copysign(abs(s_) ** ex, s_) - 4 * u))
    out = [pts[0]]; acc = 0.0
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
        u = i / max(1, len(full) - 1); taper = min(1, u / .04, (1 - u) / .08 + .25)
        r = RING_W / 2 * S * (1 + .12 * math.sin(i * .37)) * max(.35, taper)
        dm.ellipse([X(x) - bx0 - r, X(y) - by0 - r, X(x) - bx0 + r, X(y) - by0 + r], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(1.0)); a = np.asarray(m, np.float32)[:, :, None] / 255 * strength
    reg = np.asarray(base.crop((bx0, by0, bx1, by1)), np.float32); tint = np.array(col, np.float32)[None, None, :] / 255
    base.paste(Image.fromarray((reg * (1 - a + a * tint)).astype(np.uint8)), (bx0, by0))

# ======================================================================== 1 hook: hooks.number_transform (episode drawing: start figure from frame one, two loan tags)
HK_CX, HK_RY = 960, 600
def _pct(v): return f"{v:.1f}%"
def hook_times():
    c = C("s01"); t_sh = c("it really costs"); t_res = c("six point six") - .15; return t_sh, t_res, .6
def s_hook(base, d, lt, cam):
    c = C("s01"); t_sh, t_res, cnt = hook_times(); t_sw = t_res + cnt + .05
    deco(base, cam, "blobO", 960, 600, .3); deco(base, cam, "dots", 1720, 930, .15); deco(base, cam, "dots", 170, 880, .15)
    # the advertised rate, on screen from frame one with its label; it shrinks into a token as the real cost arrives
    gg = clamp((lt - t_sh) / .17)
    if gg < 1:
        T(d, HK_CX, 520, FG.HOOK["start"], 270 * (1 - .62 * ease(gg)) * pulse(lt, [c("four point nine")], .05, .7), "a", INK, "mm", 1 - gg)
        T(d, HK_CX, 705, "THE RATE ON THE ADVERT", 64, "o", INK, "mm", 1 - gg)
    tk, tp = (HK_CX, 520), (385, 405)
    token(base, lt, tk, tp, t_sh + .12, t_sh + .2, ((FG.HOOK["start"], 96, "a"), ("THE RATE ON THE ADVERT", 36, "o")), GREYTAG, INK, -4)
    # the real yearly cost re-forms out of it, then the highlighter
    ref = FG.HOOK["result"]; w = tw(ref, 250, "a"); hh = cap("a", 250)
    hl(d, HK_CX - w / 2, HK_RY - hh / 2 - 2, HK_CX + w / 2, HK_RY + hh / 2 + 16, mix(PAPER, HLC["o"], .95), appear(lt, t_sw, .45, "marker"))
    vmorph(d, lt, HK_CX, HK_RY, [(t_res, 4.9, INK), (t_res + .04, 6.6, INK)], 250, PAPER, cnt, "a", "mm", _pct)
    arrow(d, (tp[0] + 225, tp[1] + 20), (HK_CX - w / 2 - 22, HK_RY - hh / 2 + 10), appear(lt, t_res + cnt + .05, .4, "marker"), ORANGE, 6, -.28)
    t_lab = t_res + cnt + .25
    T(d, HK_CX, 800, "WHAT IT REALLY COSTS (APR)", 50, "o", INK, "mm", fa(lt, t_lab), dy=14 * (1 - eout((lt - t_lab) / .3)))
    note(d, lt, HK_CX, 850, "£400 fee added · £10,000 over 5 years", 46, c("the gap"), MUTED, anchor="ma")
    cut(base, lt, "calculator", 1620, 470, 205, c("headline rate"), rot=5, disc=("k", 125))
    # the two loans side by side; loan B costs £188 more
    loan_tag(base, lt, 350, 760, "LOAN A · 5.9% · no fee", c("no fee loan"), dy=hop(lt, [c("at a higher rate")], 12, .6))
    loan_tag(base, lt, 1570, 760, "LOAN B · 4.9% + £400 fee", c("the cheaper looking"), rot=2)
    t_m = c("a hundred and eighty"); wm = tw(FG.HOOK["more"], 84, "a"); hm = cap("a", 84)
    if lt >= t_m - .05:
        hl(d, 1570 - wm / 2, 880 - hm / 2 - 4, 1570 + wm / 2, 880 + hm / 2 + 10, mix(PAPER, HLC["o"], .95), appear(lt, t_m + .35, .45, "marker"))
    u = clamp((lt - t_m) / .3); appear(lt, t_m, .3, "pop")
    if u > 0: T(d, 1570, 880, FG.HOOK["more"], 84 * (.7 + .3 * back(u)), "a", INK, "mm", min(1, u * 2))
    tag(base, lt, 1335, 430, "APR", 48, c("one number on loan"), INK, CREAM, 6, "o", "pop")
    dev(c("the gap"), t_lab)
def cam_hook(L):
    c = C("s01"); t_sh, t_res, cnt = hook_times()
    return camseq((0, 960, 560, 1.06), [(t_sh - .1, 960, 570, 1.03, .5), (t_res, 960, 590, 1.07, .7), (c("the gap") - .1, 960, 545, 1.0, 1.0),
                   (c("the cheaper looking") - .2, 980, 590, 1.02, .9), (c("a hundred and eighty") - .1, 1000, 610, 1.05, .9), (c("one number on loan") - .2, 990, 560, 1.0, 1.0),
                   (c("here's how"), 960, 545, 1.02, 1.0)], L, .0)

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

# ======================================================================== 3a what's ahead: reveals.circled_figure (7.7%), CIRCLE-1 ring
FIG3 = f"{FG.APRB[36]:.1f}%"; assert FIG3 == "7.7%"
NOTE3 = "same 4.9% rate, same £400 fee"
def FIG3_BOX():
    fo = F("a", 230); w = fo.getlength(FIG3) / S; bb = fo.getbbox("H0"); return (750 - w / 2, 446 + bb[1] / S, 750 + w / 2, 446 + bb[3] / S)
def s_seven(base, d, lt, cam):
    c = C("s03"); t7 = c("seven point seven")
    reveals.circled_figure(base, d, lt, cam, title=None, label="SAME LOAN OVER 3 YEARS", figure=FIG3, note_text=NOTE3,
                           footer="", role="o", t_card=c("and take the same") - .1, t_figure=t7 - .1, t_ring=99, t_note=99)
    hring(base, FIG3_BOX(), appear(lt, t7 + .35, .6, "marker"))
    # the note is written as the rate is spoken; its arrow joins the ring once 7.7% lands (kit geometry)
    n = lines(d, lt, 1330, 372, NOTE3, 68, c("that four point nine"), 470, INK, PAPER, "la", .955)
    bx = FIG3_BOX(); rb = (max(250 + 44, bx[0] - 56), bx[1] - 44, min(1250 - 44, bx[2] + 56), bx[3] + 50)
    arrow(d, (1400, 372 + n * 65 + 34), (rb[2] + 34, (rb[1] + rb[3]) / 2 + 30), appear(lt, t7 + .9, .45, "marker"), INK, 6, -.25)
    dev(c("that four point nine"))
def cam_seven(L):
    c = C("s03")
    return camseq((0, 860, 470, 1.1), [(c("and take the same") + .1, 900, 540, 1.0, 1.1), (c("four point nine") - .2, 960, 560, 1.04, 1.0),
                   (c("seven point seven") + .8, 960, 540, 1.0, .8)], L, .02)
def ring_clearance():
    box = FIG3_BOX(); pts = ring_path(box); P_ = np.array(pts)
    fo = F("a", 230); w = fo.getlength(FIG3) / S; gb = fo.getbbox(FIG3, anchor="la"); x0g = 750 - w / 2
    im = Image.new("L", (int((w + 8) * S), int((gb[3] / S + 8) * S)), 0); ImageDraw.Draw(im).text((0, 0), FIG3, font=fo, fill=255, anchor="la")
    ys, xs = np.nonzero(np.asarray(im) > 128); ink = np.stack([x0g + xs / S, 446 + ys / S], 1)[::5]
    dmin = float(np.sqrt(((P_[:, None, :] - ink[None, :, :]) ** 2).sum(-1)).min()) - RING_W / 2
    lab = (310, 322, 310 + tw("SAME LOAN OVER 3 YEARS", 42, "o"), 322 + cap("o", 42) + 8)
    dl = min(max(lab[0] - x, 0, x - lab[2]) ** 2 + max(lab[1] - y, 0, y - lab[3]) ** 2 for x, y in pts) ** .5 - RING_W / 2
    ends = math.hypot(pts[0][0] - pts[-1][0], pts[0][1] - pts[-1][1]) - RING_W
    bx = box; rb = (max(250 + 44, bx[0] - 56), bx[1] - 44, min(1250 - 44, bx[2] + 56), bx[3] + 50)
    nl = len(wrap(NOTE3, 68, "c", 470)); p1 = (rb[2] + 34, (rb[1] + rb[3]) / 2 + 30)
    ring_right = float(P_[:, 0].max() + RING_W / 2)
    inside = all(250 + 12 < x < 1250 - 12 and 290 + 12 < y < 850 - 12 for x, y in pts)
    return dict(figure_ink=round(dmin, 1), card_label=round(dl, 1), open_gap=round(ends, 1), ring_right_edge=round(ring_right, 1), arrow_tip_x=round(p1[0], 1),
                arrow_tip_to_ring=round(p1[0] - ring_right, 1), inside_card=inside, note_lines=nl)

# ======================================================================== 3b roadmap: four picture cards (E05 roadmap layout)
RMAP = [("calculator", "Rate vs APR", "what APR adds", "first what", "k"), ("coins", "Where £188 goes", "two loans", "then where", "o"),
        ("calendar", "Two blind spots", "time and changing deals", "then two things", "o"), ("scale", "Three numbers", "to line up", "and finally", "k")]
SUB_SIZE = min(fit_size(s[2], 44, "c", 340) for s in RMAP)
def s_roadmap(base, d, lt, cam):
    c = C("s03"); t0 = c("first what") - .1
    deco(base, cam, "dots", 1720, 250, .15); deco(base, cam, "blobO", 960, 640, .3)
    head(d, lt, [("APR,", t0 + .1, INK, None), ("DRAWN OUT", t0 + .35, ORANGE, None)], 88)
    for i, (pn, l1, l2, cue, role) in enumerate(RMAP):
        tm = c(cue) - .15; x0 = 110 + i * 440; box = (x0, 320, x0 + 380, 800); cx = x0 + 190
        a = panel(base, lt, box, tm, CARD, seed=60 + i, frm=(0, 50))
        if a <= .02: continue
        cut(base, lt, pn, cx, 478, 165, tm + .2, rot=(-4, 4)[i % 2], disc=(role, 102), sfx=None)
        T(d, cx, 652, l1, 44, "o", INK, "mm", fa(lt, tm + .3), CARD)
        note(d, lt, cx, 700, l2, SUB_SIZE, tm + .45, MUTED, CARD, "ma")
    dev(c("a simple example")); lines(d, lt, 960, 850, "A simple example, not advice.", 54, c("a simple example"), 1400, INK, PAPER, "ma")
def cam_roadmap(L):
    c = C("s03"); t0 = c("first what") - .1
    return camseq((t0, 560, 480, 1.12), [(t0 + .1, 960, 540, 1.0, 1.4), (c("and finally"), 1000, 540, 1.03, 1.2), (c("a simple example") - .2, 960, 560, 1.02, 1.0)], L, .015)

# ======================================================================== 4 rate against APR: evidence.payslip restyled as an example bill; FOCUS 1 on the net line
BILL_LINES = (("Menu price (the interest rate)", FG.HOOK["start"], "pay"), ("Service charge (the fees)", "+ " + g(FG.FEE), "ded"))
BILL_NET = ("THE BILL (APR)", FG.HOOK["result"])
# payslip geometry for two lines (evidence.payslip): x0 1060, x1 1700, y0 258, y1 842; net line at y 658, text from x 1106 to 1654
BX0, BX1, BY0, BY1 = 1060, 1700, 258, 842; NET_Y, BXL, BXR = 658, 1106, 1654
NOTE4 = "same method for every lender"; TAG4 = "Not in APR: late-payment fees"
def focus_times():
    c = C("s04"); return c("into one yearly") - .1, c("so every lender") - .6
def _netcard(base, d, lt, cx, cy, sc, a_all=1.0):
    w, h = (BXR - BXL + 56) * sc, 104 * sc; box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
    paste(base, panel_sprite(int(w * S), int(h * S), CARD, 93), X(box[0]) - PAD, X(box[1]) - PAD, a_all); rec("c", box, "net line")
    T(d, box[0] + 28 * sc, cy, BILL_NET[0], 40 * sc, "o", INK, "lm", a_all, CARD); T(d, box[2] - 26 * sc, cy, BILL_NET[1], 62 * sc, "a", INK, "rm", a_all, CARD)
def s_bill(base, d, lt, cam):
    c = C("s04"); f0, f1 = focus_times(); t_l1, t_l2, t_net = c("an interest rate") + .2, c("adds the fees"), c("turns the lot")
    kline(d, lt, 110, 160, [("MENU PRICE", .15, INK, None)], 84 * pulse(lt, [c("price on the menu")], .05, .8), "a")
    kline(d, lt, 110, 258, [("OR THE BILL?", c("apr stands for"), ORANGE, None)], 84 * pulse(lt, [c("the bill with")], .05, .8), "a")
    evidence.payslip(base, d, lt, cam, headline="MENU PRICE", key_word="OR THE BILL?", hk=None, title="EXAMPLE BILL", sub="Illustration", lines=BILL_LINES, net=BILL_NET,
                     stamp="EXAMPLE", footer="Illustration only · not a real document", ring_line=None, ring_note=None, side_pic=None,
                     t_head=99, t_slip=.6, t_lines=[t_l1, t_l2], t_net=t_net)
    # same method for every lender: handwritten note with an arrow to the bill line
    t_n = c("every lender"); ls = ["same method", "for every lender"]; assert " ".join(ls) == NOTE4; ny = 440
    for j, ln in enumerate(ls): note(d, lt, 150, ny + 60 * j, ln, 58, t_n + .1 * j, INK)
    wn = max(tw(ln, 58, "c") for ln in ls)
    arrow(d, (150 + wn + 26, ny + 60 * (len(ls) - 1) + 44), (BX0 - 24, NET_Y - 6), appear(lt, t_n + .35, .5, "marker"), INK, 5, -.14)
    pic(base, lt, "coins", 430, 770, 170, .9, rot=-5, disc=("k", 100), sfx=None, scale=pulse(lt, [c("compare a loan")], .06, .7))
    tag(base, lt, 1380, 922 + hop(lt, [c("like a late payment")], 12, .6), TAG4, 34, c("what it leaves out"), GREYTAG, INK, -2, "o", "pop")
    dev(t_l2, t_n, c("apr stands for"))
    # FOCUS 1 (script: the scene's one moment): the net line grows to the centre while the rest dims, then eases back
    u = ease((lt - f0 - .25) / .55) * (1 - ease((lt - f1) / .6)); appear(lt, f0 + .25, .55, "slide")
    if u > .001:
        dim = Image.new("L", base.size, int(255 * .42 * u)); base.paste(INK, (0, 0, base.size[0], base.size[1]), dim)
        if u > .02 and V.FIT is not None: V.FIT[:] = [it for it in V.FIT if it[0] == "z"]        # dimmed layer is background while focused
        nc = ((BXL + BXR) / 2, NET_Y)
        _netcard(base, d, lt, nc[0] + (960 - nc[0]) * u, nc[1] + (560 - nc[1]) * u, (1 + .7 * u) * pulse(lt, [c("the regulator's rules")], .04, .8), min(1, u * 3))
def cam_bill(L):
    c = C("s04"); f0, f1 = focus_times()
    return camseq((0, 900, 500, 1.08), [(1.0, 960, 540, 1.0, 1.4), (c("adds the fees") - .2, 990, 560, 1.04, 1.0), (f0, 960, 540, 1.0, .7),
                   (c("every lender") - .3, 900, 560, 1.02, 1.0), (c("what it leaves out") - .2, 960, 545, 1.03, 1.0), (c("think of"), 960, 540, 1.0, 1.0)], L, .015)

# ======================================================================== 5 the two loans: evidence.calc_sheet (the episode's key figure), episode drawing
ROWS5 = [("Loan A, 5.9%, no fee: monthly", g(FG.A60, 2)), ("Loan A: interest", g(FG.IA60)), ("Loan B, 4.9% + £400 fee: monthly", g(FG.B[60], 2)),
         ("Loan B: total cost", g(FG.COSTB)), ("Difference", g(FG.DIFF))]
TOTAL5 = ("Loan B's true APR", FG.HOOK["result"]); FOOT5 = "Fee added to the loan, so £10,400 is borrowed"; SIDE5 = "higher than loan A all along"
NEXT5 = "NEXT WEEK: what to sort first, second and third"; NEXT5_LINES = ["NEXT WEEK:", "what to sort first, second and third"]
assert " ".join(NEXT5_LINES) == NEXT5
def tag2(base, d, lt, cx, cy, lns, size, t0, fill=CARD, fg=INK, padx=28, pady=18, dy=0.0):
    """Two-line paper tag (the kit tag() is one line): pops in at t0. Records the card and each line for the fit check."""
    u = clamp((lt - t0) / .42); appear(lt, t0, .42, "pop")
    if u <= 0: return
    e = .6 + .4 * back(u); ch = cap("o", size); gap = .45 * ch; tw_ = max(tw(l, size, "o") for l in lns)
    w, h = (tw_ + 2 * padx) * e, (len(lns) * ch + (len(lns) - 1) * gap + 2 * pady) * e; cy = cy + dy; box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
    paste(base, panel_sprite(int(w * S), int(h * S), fill, 57), X(box[0]) - PAD, X(box[1]) - PAD, min(1, u * 2)); rec("c", box, "tag2")
    y = box[1] + pady * e
    for l in lns: T(d, cx, y + ch * e / 2, l, size * e, "o", fg, "mm", min(1, u * 2), fill); y += (ch + gap) * e
SX0, SX1 = 300, 1260; SPITCH = 40; SH5 = 150 + SPITCH * 2 * 5 + 78 + 122; SY0 = 545 - SH5 / 2; SY1 = SY0 + SH5
def _L5(k): return SY0 + 150 + SPITCH * k
SXL, SXR = SX0 + 62, SX1 - 56
def calc_times():
    c = C("s05")
    rows = [c("no fee") + .1, c("and one thousand five hundred"), c("added to the loan"), c("and a total cost"), c("that's a hundred and eighty")]
    return rows, c("it's six point six") - .2, c("six point six") + .35
def _write(s, lt, t0, cps=42):
    n = int(clamp((lt - t0) * cps / max(1, len(s))) * len(s)); return s[:n]
def s_calc(base, d, lt, cam):
    c = C("s05"); t_rows, t_total, t_hl = calc_times(); t_sheet = .15
    deco(base, cam, "blobK", 1560, 520, .25); deco(base, cam, "dots", 1700, 900, .15)
    a = panel(base, lt, (SX0, SY0, SX1, SY1), t_sheet, CARD, seed=21, frm=(-70, 0))
    if a > .02:
        for k in range(0, 2 * 5 + 4):
            if _L5(k) < SY1 - 24: d.line([X(SX0 + 20), X(_L5(k)), X(SX1 - 20), X(_L5(k))], fill=mix(CARD, (200, 220, 240), a * .7), width=2)
        d.line([X(SX0 + 40), X(SY0 + 12), X(SX0 + 40), X(SY1 - 12)], fill=mix(CARD, (255, 190, 170), a), width=2)
        T(d, SXL, SY0 + 34, "FIGURES FORWARD CALCULATION", 28, "o", MUTED, a=fa(lt, t_sheet + .25), on=CARD)
        T(d, SXR, SY0 + 26, "worked example", 38, "c", ORANGE, "ra", fa(lt, t_sheet + .4), CARD)
        T(d, SXL, SY0 + 84, "£10,000 over 5 years", 26, "sb", INK, a=fa(lt, c("ten thousand pounds each")), on=CARD)
        # monthly rows hop together on "about three pounds apart"
        hops = {0: [c("only about three")], 2: [c("only about three"), c("and it isn't")]}
        for i, (lab, val) in enumerate(ROWS5):
            ym = _L5(2 * i + 1) - 20 + hop(lt, hops.get(i, []), 10, .6); t0 = t_rows[i]; appear(lt, t0, .3, "marker" if i == 0 else "pop")
            col = ORANGE if i == 4 else INK
            T(d, SXL, ym, _write(lab, lt, t0), 32, "sb", INK, "lm", 1, CARD)
            T(d, SXR, ym, val, 54, "a", col if i == 4 else INK, "rm", fa(lt, t0 + .3, .25), CARD, dy=8 * (1 - eout((lt - t0 - .3) / .3)))
        stroke(d, [(SXL, _L5(10) + 2), ((SXL + SXR) / 2, _L5(10) - 2), (SXR, _L5(10) + 1)], appear(lt, t_total - .4, .35, "marker"), INK, 4, 9, .8)
        ym = _L5(10) + 80; w = tw(TOTAL5[1], 92, "a"); h = cap("a", 92); ph = appear(lt, t_hl, .45, "marker")
        if ph > .01: hl(d, SXR - w, ym - h / 2 - 5, SXR, ym + h / 2 + 9, mix(CARD, HLC["o"], .95), ph)
        T(d, SXL, ym, _write(TOTAL5[0], lt, t_total, 30), 54, "c", ORANGE, "lm", 1, CARD)
        appear(lt, t_total + .2, .3, "pop")
        if lt > t_total + .2: T(d, SXR, ym, TOTAL5[1], 92 * (.75 + .25 * back((lt - t_total - .2) / .35)), "a", INK, "rm", min(1, (lt - t_total - .2) / .15), CARD)
        T(d, SXL, SY1 - 44, FOOT5, 22, "r", MUTED, "lm", fa(lt, c("so you're really")), CARD)
    pic(base, lt, "coins", 1560, 470, 190, .6, rot=5, disc=("k", 118), scale=pulse(lt, [c("loan b four point nine"), c("work out loan")], .06, .7))
    lines(d, lt, 1560, 630, SIDE5, 50, c("higher than loan a"), 520, MUTED, PAPER, "ma")
    tag2(base, d, lt, 1585, 805, NEXT5_LINES, 40, c("next week's video") + .9, dy=hop(lt, [c("what to sort first")], 10, .6))       # QA r1 FIX 1: capitals 24 px -> about 33 px (type 40)
    dev(c("ten thousand pounds each"), c("so you're really"), c("higher than loan a"))
def cam_calc(L):
    c = C("s05"); t_rows, t_total, t_hl = calc_times()
    return camseq((0, 840, 520, 1.1), [(1.0, 960, 540, 1.0, 1.3), (c("loan b four point nine") - .3, 900, 560, 1.03, 1.2), (c("the monthly payments") - .2, 960, 540, 1.0, 1.0),
                   (t_hl - .25, 1010, 560, 1.12, 1.2), (c("next week's video") - .3, 960, 540, 1.0, 1.2)], L, .015)

# ======================================================================== 6 the fee and the term: three whole bars on graph paper (episode drawing)
GB6 = (230, 300, 1390, 900); BASE6, TOP6, VMAX6 = 830, 420, 8.0
BARX6 = [440, 685, 930]; BARW6 = 170
def yb(v): return BASE6 - (BASE6 - TOP6) * v / VMAX6
TAG6 = "a flat fee is a bigger slice of a shorter loan"; HEAD6 = "the headline rate"
def bar_times():
    c = C("s06")
    return [(c("seven years"), c("six point one five")), (c("over five years"), c("six point six one")), (c("over three years"), c("seven point six nine"))]
def s_bars(base, d, lt, cam):
    c = C("s06"); bt = bar_times(); t_card = c("on that four point nine") - .2
    deco(base, cam, "blobO", 1640, 760, .3); deco(base, cam, "dots", 160, 930, .15)
    ps = [c("three different")]; dev(*(t for t, _ in bt))
    head(d, lt, [("SAME FEE,", c("same four hundred") - .2, INK, None), ("SHORTER LOAN", c("shorter loan"), ORANGE, None)], 84)
    pic(base, lt, "calendar", 1640, 400, 190, c("shorter loan") + .3, rot=4, disc=("o", 118), scale=pulse(lt, [c("less time")], .07, .7), t1=c("a flat fee") - .4)
    a = panel(base, lt, GB6, t_card, CARD, seed=33, frm=(0, 46))
    if a > .02:
        graph(d, GB6, 40, a); rec("z", GB6, "bars")
        # dashed line at the headline rate (4.9%), labelled
        yh = yb(4.9); ph = appear(lt, c("four point nine per cent loan"), .6, "marker")
        if ph > .01:
            x0, x1 = GB6[0] + 40, GB6[0] + 40 + (GB6[2] - GB6[0] - 80) * ph; xx = x0
            while xx < x1: d.line([X(xx), X(yh), X(min(xx + 16, x1)), X(yh)], fill=MUTED, width=int(3 * S)); xx += 27
        note(d, lt, GB6[2] - 24, yh - 52, HEAD6, 40, c("four point nine per cent loan") + .4, MUTED, CARD, "ra")
        d.line([X(GB6[0] + 40), X(BASE6), X(GB6[2] - 40), X(BASE6)], fill=mix(CARD, INK, a), width=int(3 * S))
        for i, ((lab, v), (t_lab, t_bar)) in enumerate(zip(FG.BARS, bt)):
            cx = BARX6[i]; col = ORANGE if i == 2 else (176, 180, 188)
            u = appear(lt, t_bar, .35, "chime" if i == 2 else "pop")
            if u > .01:                                                       # bars appear whole (locked rule); a short settle, never a grow from a stub
                sc = pulse(lt, ps, .03, .8); top = yb(v); e = .9 + .1 * back(clamp((lt - t_bar) / .35))
                bx = (cx - BARW6 / 2 * e, BASE6 - (BASE6 - top) * e * sc, cx + BARW6 / 2 * e, BASE6)
                paste(base, panel_sprite(int((bx[2] - bx[0]) * S), int((bx[3] - bx[1]) * S), col, 51 + i, False, .2), X(bx[0]) - PAD, X(bx[1]) - PAD, min(1, u * 1.6))
                T(d, cx, bx[1] - 16, f"{v:.2f}%", 54, "a", INK, "ms", min(1, u * 1.6), CARD)
            T(d, cx, BASE6 + 36, lab, 34, "o", INK, "mm", fa(lt, t_lab), CARD)
    # tag: the reason, in plain words
    t_tag = c("a flat fee"); at = fa(lt, t_tag)
    if at > .02:
        ls = wrap(TAG6, 38, "o", 360); bw = max(tw(l, 38, "o") for l in ls) + 56; bh = 58 * len(ls) + 40; cx, cy = 1645, 520 + hop(lt, [c("so aprs compare")], 10, .6)
        box = (cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2)
        e = back(clamp((lt - t_tag) / .42)); appear(lt, t_tag, .42, "pop")
        paste(base, panel_sprite(int(bw * S), int(bh * S), KRAFT, 71), X(box[0]) - PAD, X(box[1]) - PAD + 30 * S * (1 - e), min(1, at * 1.5)); rec("c", box, "tag6")
        for j, ln in enumerate(ls): T(d, cx, box[1] + 20 + 29 + 58 * j, ln, 38, "o", INK, "mm", at, KRAFT)
def cam_bars(L):
    c = C("s06"); bt = bar_times()
    return camseq((0, 700, 420, 1.1), [(.6, 960, 540, 1.0, 1.3), (c("on that four point nine") - .3, 920, 545, 1.03, 1.0), (bt[2][1] - .3, 930, 540, 1.04, .9),
                   (c("same rate"), 960, 540, 1.0, 1.0), (c("a flat fee") - .3, 1000, 545, 1.02, 1.0)], L, .01)

# ======================================================================== STAGE 2 (Mon 21 Dec 2026, evening): scenes 7 to 14 (FF_PART=full)
import charts, comparisons, endcards
FULL = os.environ.get("FF_PART", "open") == "full"
def gen_ring(box, lgap=40, rgap=40, top=None, bot=None):
    """CIRCLE-1 ring round any figure box (as scene 3 and E05): 22 px translucent marker, open ends."""
    x0, y0, x1, y1 = box; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; rxl, rxr = (x1 - x0) / 2 + lgap, (x1 - x0) / 2 + rgap
    rt = cy - (top if top is not None else y0 - 40); rb = (bot if bot is not None else y1 + 30) - cy; pts = []
    for i in range(2001):
        u = i / 2000; a = math.radians(-55 - 340 * u); k = 1 + .045 * u + .012 * math.sin(3 * a + .7); c, s_ = math.cos(a), math.sin(a)
        pts.append((cx + (rxl if c < 0 else rxr) * k * math.copysign(abs(c) ** .5, c), cy + (rb if s_ > 0 else rt) * (k if s_ < 0 else 1) * math.copysign(abs(s_) ** .5, s_) - 4 * u))
    out = [pts[0]]; acc = 0.0
    for p0, p1 in zip(pts, pts[1:]):
        L = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); t = 4 - acc
        while t <= L: out.append((p0[0] + (p1[0] - p0[0]) * t / L, p0[1] + (p1[1] - p0[1]) * t / L)); t += 4
        acc = (acc + L) % 4 if L < 4 - acc else L - (t - 4)
    return out

# ---- 7 blind spot one: three paper cards in a row (comparisons.split_screen layout); ring on £2,169
CX7 = [400, 960, 1520]; Y70, Y71, CW7 = 340, 800, 480
def fig7_box(i=2):
    v = FG.TERMS7[i][2]; w = tw(v, 92, "a"); h = cap("a", 92); return (CX7[i] - w / 2, 625 - h / 2, CX7[i] + w / 2, 625 + h / 2)
def ring7(): b = fig7_box(); return gen_ring(b, 46, 40, b[1] - 34, b[3] + 44)[:-7]
def ring7_clear():
    """Smallest gap, stroke edge to ink: the figure (comma included), the monthly line above, 'interest' below."""
    P_ = np.array(ring7()); out = {}
    for nm, x, y, t, z, f in (("figure", CX7[2], 625, FG.TERMS7[2][2], 92, "a"), ("monthly", CX7[2], 500, FG.TERMS7[2][1], 46, "o"), ("interest", CX7[2], 757, "interest", 38, "o")):
        im = Image.new("L", (1200, 500), 0); ImageDraw.Draw(im).text((600, 250), t, font=F(f, z), fill=255, anchor="mm")
        ys, xs = np.nonzero(np.asarray(im) > 128); ink = np.stack([x + (xs - 600) / S, y + (ys - 250) / S], 1)[::4]
        out[nm] = round(float(np.sqrt(((P_[::2, None] - ink[None]) ** 2).sum(-1)).min()) - RING_W / 2 * 1.12, 1)
    out["open_gap"] = round(math.hypot(*(P_[0] - P_[-1])) - RING_W, 1); return out
def s_terms(base, d, lt, cam):
    c = C("s07"); cues = [("three years", "three hundred and three", "nine hundred and eleven"), ("five years", "one hundred and ninety two", "one thousand five hundred"),
                          ("seven years", "one hundred and forty five", "two thousand one hundred")]
    deco(base, cam, "blobO", 1500, 640, .3); deco(base, cam, "dots", 180, 920, .15)
    head(d, lt, [("SAME APR,", .15, INK, None), ("THREE PRICES", .45, ORANGE, None)], 84 * pulse(lt, [c("identical apr")], .05, .8))
    pic(base, lt, "calendar", 1660, 190, 140, c("blind spot"), rot=4, disc=("k", 90), scale=pulse(lt, [c("time"), c("three different terms")], .07, .7))
    for i, ((term, month, interest), (q0, q1, q2)) in enumerate(zip(FG.TERMS7, cues)):
        x0 = CX7[i] - CW7 / 2; t0 = c(q0) - .2; a = panel(base, lt, (x0, Y70, x0 + CW7, Y71), t0, CARD, seed=71 + i, frm=(0, 50))
        if a <= .02: continue
        hb = (x0 + 16, Y70 + 16, x0 + CW7 - 16, Y70 + 92); ah = fa(lt, t0 + .2, .25)
        if ah > .02:
            paste(base, panel_sprite(int((hb[2] - hb[0]) * S), int((hb[3] - hb[1]) * S), KRAFT, 31 + i, False, 0), X(hb[0]) - PAD, X(hb[1]) - PAD, ah); rec("c", hb, "header")
            T(d, CX7[i], (hb[1] + hb[3]) / 2, term, 46, "o", INK, "mm", ah, KRAFT)
        T(d, CX7[i], 500, month, 46 * pulse(lt, [c("less than half")], .1, .8), "o", INK, "mm", fa(lt, c(q1)), CARD, dy=10 * (1 - eout((lt - c(q1)) / .3))); appear(lt, c(q1), .3, "pop")
        tq = c(q2); u = clamp((lt - tq) / .3); appear(lt, tq, .3, "pop")
        if u > 0:
            T(d, CX7[i], 625, interest, 92 * (.7 + .3 * back(u)) * (pulse(lt, [c("stretching a loan"), c("the whole loan dearer")], .05, .8) if i < 2 else 1), "a", (232, 112, 12) if i == 2 else INK, "mm", min(1, u * 2), CARD)
            T(d, CX7[i], 757, "interest", 38, "o", MUTED, "mm", fa(lt, tq + .2), CARD)
    hring(base, None, appear(lt, c("more than twice") + .1, .6, "marker"), path=ring7())
    lines(d, lt, 960, 850, "low payment ≠ low cost", 62, c("a low monthly payment"), 1200, INK, PAPER, "ma")
    dev(c("a low monthly payment"))
def cam_terms(L):
    c = C("s07")
    return camseq((0, 900, 480, 1.08), [(1.0, 960, 540, 1.0, 1.3), (c("seven years") - .2, 1000, 545, 1.03, 1.0), (c("identical apr"), 960, 540, 1.0, 1.0),
                   (c("more than twice") - .2, 1000, 545, 1.04, .9), (c("a low monthly payment") - .3, 960, 545, 1.0, 1.0)], L, .01)

# ---- 8 blind spot two: charts.timeline_markers, then reveals.rolling_counter (the scene's moment)
TITLE8 = [("0%,", INK), ("UNTIL IT ISN'T", ORANGE)]; LAB8 = "Example deal, paying £192.15 a month"
def head8(d, lt, t0=.15, ps=()): head(d, lt, [(TITLE8[0][0], t0, INK, None), (TITLE8[1][0], t0 + .3, ORANGE, None)], 88 * pulse(lt, ps, .04, .8))
def s_deal(base, d, lt, cam):
    c = C("s08"); t_p = c("loan c is") - .3
    head8(d, lt, ps=[c("change part way"), c("then twenty four"), c("now it's charged")])
    tag(base, lt, 1440, 205 + hop(lt, [c("store cards")], 10, .6), "Christmas and January sales offers", 34, c("around christmas"), CARD, INK, 2, "o", "pop")
    charts.timeline_markers(base, d, lt, cam, title="0%,", title_key="UNTIL IT ISN'T", key_role=None, ticks=tuple(str(k) for k in range(8)), unit="YEARS",
                            markers=((0.0, "LOAN C", "k", "0% for 12 months"), (1 / 7, f"{g(FG.B12)} STILL OWED", "o", "now at 24%"), (1.0, "CLEARED", "m", "month 84")),
                            span=None, label=LAB8, t_title=99, t_panel=t_p, t_track=t_p + .4, track_dur=1.0,
                            t_markers=(c("loan c is") + .6, c("seven thousand six hundred"), c("from there it takes") - .3))
    # span year 1 to year 7, drawn as the kit does but without its highlighter (the scene's one moment is the counter)
    tx0, tx1, ty0, ty1 = 220, 1650, 690, 728; px = lambda q: tx0 + (tx1 - tx0) * q; t_s = c("from there it takes") + .2
    t_g = c("and for a year")                                                       # the 0% year turns green as every payment clears debt
    strip(base, lt, (px(0), ty0 - 5, px(1 / 7), ty1 + 5), t_g, charts.FILL["g"], .9, 20, "slide", rec=False)
    if lt >= t_s:
        xa, xb = px(1 / 7), px(1.0); strip(base, lt, (xa, ty0 - 5, xb, ty1 + 5), t_s, charts.FILL["o"], .5, 19, "slide", rec=False); by = ty1 + 88
        stroke(d, [(xa, by - 16), (xa, by), (xb, by), (xb, by - 16)], appear(lt, t_s + .25, .4, "marker"), INK, 5, 21, .6)
        T(d, (xa + xb) / 2, by + 44, "6 YEARS AT 24%", 66, "a", (232, 112, 12), "mm", fa(lt, t_s + .45), CARD)
def cam_deal(L):
    c = C("s08")
    return camseq((0, 760, 420, 1.1), [(1.0, 960, 540, 1.0, 1.3), (c("seven thousand six hundred") - .3, 900, 560, 1.03, 1.0), (c("from there it takes") - .3, 980, 560, 1.02, 1.0)], L, .01)
def s_cost(base, d, lt, cam):
    c = C("s08"); t_r = c("six thousand one hundred and sixteen") + .3
    head8(d, lt, -1, [c("nought per cent is only")])
    reveals.rolling_counter(base, d, lt, cam, title=None, label="INTEREST ON LOAN C", figure=g(FG.intrC), sub=None, aside=None, role="o", panel_role="ink",
                            size=190, t_panel=c("and costs") - .2, t_label=c("and costs"), t_roll=t_r, roll=.7, stagger=.25)
    t4 = c("four times loan a"); T(d, 960, 795, "4× LOAN A", 60, "o", INK, "mm", fa(lt, t4), dy=14 * (1 - eout((lt - t4) / .3))); appear(lt, t4, .3, "pop")
    note(d, lt, 960, 850, "or clear it in time: £833 a month", 50, c("here that would mean"), MUTED, anchor="ma")
    T(d, 112, 950, LAB8, 24, "r", MUTED, a=1)
    dev(c("here that would mean"))
def cam_cost(L):
    c = C("s08"); return camseq((c("and costs") - .5, 960, 545, 1.03), [(c("and costs") + .3, 960, 560, 1.0, 1.0), (c("four times") - .2, 960, 545, 1.02, 1.0), (c("here that would"), 960, 545, 1.0, 1.0)], L, .01)

# ---- 9 question: paper card with a handwritten note
Q9 = "If a loan advert could show only one number in big print, which should it be?"; Q9b = "And why? Tell us in the comments."
TAGS9 = [("APR", "the apr"), ("MONTHLY PAYMENT", "the monthly payment"), ("TOTAL REPAYABLE", "or the total")]
def s_question(base, d, lt, cam):
    c = C("s09"); box = (300, 300, 1400, 840)
    deco(base, cam, "blobO", 860, 560, .3)
    a = panel(base, lt, box, .2, CARD, seed=33)
    if a > .02:
        n = lines(d, lt, 360, 350, Q9, 62, c("if a loan"), 980, INK, CARD)
        ws = [tw(t, 36, "o") + 44 for t, _ in TAGS9]; gap = 30; x = 360; ty = 350 + n * 62 * .95 + 80
        for (t, q), w in zip(TAGS9, ws):
            tag(base, lt, x + w / 2, ty, t, 36, c(q), KRAFT if t != "APR" else CARD, INK, (-2, 1.5, -1)[TAGS9.index((t, q))], "o", "pop"); x += w + gap
        lines(d, lt, 360, ty + 70, Q9b, 62, c("and why"), 980, (232, 112, 12), CARD)
    pic(base, lt, "scale", 1640, 560, 220, .6, rot=4, disc=("k", 135), scale=pulse(lt, [c("which should it be")], .06, .7)); dev(c("if a loan"), c("and why"))
def cam_question(L): return camseq((0, 930, 520, 1.05), [(1.0, 960, 540, 1.0, 1.2)], L, .02)

# ---- 10 representative: example advert (FOCUS 2 on the small print), reveals.circled_figure (51%), comparisons.versus_card layout
SMALL10 = "6.6% APR Representative"; AD10 = (1010, 300, 1690, 880)
def head10(d, lt, t0=.15, ps=()): head(d, lt, [("ONE WORD:", t0, INK, None), ("REPRESENTATIVE", t0 + .3, ORANGE, None)], 84 * pulse(lt, ps, .04, .8))
def focus2_times():
    c = C("s10"); return c("you'll often see"), c("it means the lender") - 1.0
def s_advert(base, d, lt, cam):
    c = C("s10"); f0, f1 = focus2_times()
    deco(base, cam, "blobO", 1350, 600, .3); deco(base, cam, "dots", 180, 920, .15)
    head10(d, lt)
    pic(base, lt, "bank", 560, 600, 280, .7, rot=-4, disc=("k", 175))
    a = panel(base, lt, AD10, .45, CARD, seed=81, frm=(70, 0))
    if a > .02:
        T(d, AD10[0] + 50, AD10[1] + 70, "Personal loans", 86, "a", INK, "la", fa(lt, .75), CARD)
        T(d, AD10[0] + 54, AD10[1] + 200, "Example lender", 30, "sb", MUTED, "la", fa(lt, .9), CARD)
        for k in range(4): d.line([X(AD10[0] + 54), X(AD10[1] + 300 + 56 * k), X(AD10[2] - 60 - 90 * (k % 2)), X(AD10[1] + 300 + 56 * k)], fill=mix(CARD, LIGHT, a * .9), width=int(10 * S))
        T(d, AD10[0] + 54, AD10[3] - 64, SMALL10, 24, "sb", INK, "lm", fa(lt, 1.0), CARD)
    tag(base, lt, AD10[2] - 120, AD10[1] + 218, "EXAMPLE", 30, 1.1, INK, CREAM, -8, "o", "pop", (16, 10))
    u = ease((lt - f0 - .2) / .5) * (1 - ease((lt - f1) / .6)); appear(lt, f0 + .2, .5, "slide")
    if u > .001:
        dim = Image.new("L", base.size, int(255 * .42 * u)); base.paste(INK, (0, 0, base.size[0], base.size[1]), dim)
        if u > .02 and V.FIT is not None: V.FIT[:] = [it for it in V.FIT if it[0] == "z"]
        sc = 1 + 1.6 * u; w = (tw(SMALL10, 24, "sb") + 60) * sc; h = 70 * sc; x0 = AD10[0] + 24; cy0 = AD10[3] - 64
        cx = (x0 + w / (2 * sc) * 1) + (960 - (x0 + w / (2 * sc))) * u; cy = cy0 + (560 - cy0) * u; box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
        paste(base, panel_sprite(int(w * S), int(h * S), CARD, 95), X(box[0]) - PAD, X(box[1]) - PAD, 1); rec("c", box, "focus line")
        T(d, cx, cy, SMALL10, 24 * sc, "sb", INK, "mm", 1, CARD)
def cam_advert(L):
    c = C("s10"); f0, f1 = focus2_times()
    return camseq((0, 760, 460, 1.08), [(1.0, 960, 540, 1.0, 1.3), (f0, 960, 540, 1.0, .5)], L, .01)
FIG10 = "51%"
def FIG10_BOX():
    fo = F("a", 230); w = fo.getlength(FIG10) / S; bb = fo.getbbox("H0"); return (750 - w / 2, 446 + bb[1] / S, 750 + w / 2, 446 + bb[3] / S)
def s_51(base, d, lt, cam):
    c = C("s10"); t5 = c("fifty one per cent")
    head10(d, lt, -1, [c("lenders set each"), c("which is why two"), c("different offers")])
    reveals.circled_figure(base, d, lt, cam, title=None, label="OF LOANS FROM THE ADVERT AT THIS APR OR LOWER", figure=FIG10, note_text="the rest can cost more",
                           footer="UK advertising rule (FCA)", role="o", t_card=c("it means the lender") - .1, t_figure=t5 - .1, t_ring=99, t_note=c("the rest can cost"))
    hring(base, FIG10_BOX(), appear(lt, t5 + .35, .6, "marker"))
def cam_51(L):
    c = C("s10"); return camseq((c("it means the lender") - .4, 860, 470, 1.08), [(c("it means the lender") + .1, 900, 540, 1.0, 1.1), (c("fifty one") - .2, 960, 560, 1.04, 1.0), (c("the rest can"), 960, 540, 1.0, 1.0)], L, .015)
V10 = [("6.6% APR", f"about £{round(FG.R66, -2):,.0f} interest", GREYTAG, "about one thousand seven", "say an advert"), ("9.9% APR", f"about £{round(FG.R99, -2):,.0f} interest", ORANGE, "about two thousand six", "get offered nine")]
assert [v[1] for v in V10] == ["about £1,700 interest", "about £2,600 interest"]
TAG10 = f"nearly £{round(FG.R99 - FG.R66, -2):,.0f} more, same advert"; assert TAG10 == "nearly £900 more, same advert"
def s_vs(base, d, lt, cam):
    c = C("s10")
    deco(base, cam, "blobO", 1460, 640, .3); deco(base, cam, "dots", 1740, 210, .15)
    head10(d, lt, -1, [c("so the advertised")])
    tag(base, lt, 960, 300, "£10,000 over 5 years", 36, c("ten thousand pounds over"), KRAFT, INK, -1.5, "o", "pop")
    for i, (lab, val, fill, qv, q0) in enumerate(V10):
        x0 = (150, 1090)[i]; box = (x0, 370, x0 + 680, 860); t0 = c(q0) - .2
        a = panel(base, lt, box, t0, CARD, seed=91 + i, frm=((-70, 70)[i], 0))
        if a <= .02: continue
        hb = (x0 + 16, 386, x0 + 664, 462); ah = fa(lt, t0 + .2, .25)
        if ah > .02: paste(base, panel_sprite(int((hb[2] - hb[0]) * S), int((hb[3] - hb[1]) * S), fill, 31, False, 0), X(hb[0]) - PAD, X(hb[1]) - PAD, ah); rec("c", hb, "header"); T(d, x0 + 340, 424, lab, 46, "o", INK, "mm", ah, fill)
        tv = c(qv); u = clamp((lt - tv) / .3); appear(lt, tv, .3, "pop")
        if u > 0: T(d, x0 + 340, 640, val, 58 * (.8 + .2 * back(u)) * pulse(lt, [c("personal quote")], .05, .8), "o", (232, 112, 12) if i else INK, "mm", min(1, u * 2), CARD)
    t_vs = c("get offered nine") + .2; av = appear(lt, t_vs, .4, "pop")
    if lt >= t_vs:
        e = back((lt - t_vs) / .4); r = 70
        if e > .05: rot_paste(base, panel_sprite(int(2 * r * S), int(2 * r * S), INK, 12, True), 960, 615, 0, e, min(1, av * 2)); rec("c", (960 - r, 615 - r, 960 + r, 615 + r), "vs"); T(d, 960, 615, "VS", 60 * e, "a", CREAM, "mm", min(1, av * 2), INK)
    tag(base, lt, 1430, 925 + hop(lt, [c("a guide not a promise")], 10, .6), TAG10, 36, c("nearly nine hundred"), ORANGE, INK, 2, "o", "chime")
def cam_vs(L):
    c = C("s10"); return camseq((c("say an advert") - .4, 960, 540, 1.04), [(c("say an advert"), 960, 540, 1.0, 1.0), (c("nearly nine hundred") - .2, 1000, 560, 1.03, 1.0), (c("so the advertised"), 960, 545, 1.0, 1.0)], L, .01)

# ---- 11 some honest limits: endcards.recap_cards (no blue)
_ec_deco = endcards.deco
def _deco_noblue(base, cam, kind, x, y, par=.25): return _ec_deco(base, cam, "blobK" if kind == "blobB" else kind, x, y, par)
endcards.deco = _deco_noblue
def s_limits(base, d, lt, cam):
    c = C("s11")
    head(d, lt, [("HONEST", .15, INK, None), ("LIMITS", .45, ORANGE, None)], 84 * pulse(lt, [c("real rates depend"), c("the sums slightly"), c("apr also assumes"), c("the sums change")], .04, .8))
    endcards.recap_cards(base, d, lt, cam, headline="HONEST", key_word="LIMITS", hk=None,
                         cards=(("Made-up loans", "RATES VARY", "o"), ("Fees up front, or paid off early", "SUMS SHIFT, LESSON STAYS", "k"), ("Cards, overdrafts, mortgages", "QUOTED DIFFERENTLY", "n")),
                         limit_note=None, t_head=99, t_cards=(c("these loans are made up"), c("fees aren't always"), c("and cards overdrafts")))
def cam_limits(L): return camseq((0, 700, 450, 1.1), [(1.3, 960, 540, 1.0, 1.2)], L, .01)

# ---- 12 three numbers: endcards.recap_checklist
NOTE12 = "Same 5 years: loan A wins on both"
def s_three(base, d, lt, cam):
    c = C("s12")
    head(d, lt, [("THREE", .15, INK, None), ("NUMBERS", .45, ORANGE, None)], 84)
    _o = endcards.ROLE["o"]; endcards.ROLE["o"] = INK                                 # dark word on the orange tint (QA fix)
    endcards.recap_checklist(base, d, lt, cam, headline="THREE", key_word="NUMBERS", hk=None,
                             lines=(("The", "APR", "fees included", "k"), ("The", "total repayable", "the truest price tag", "o"), ("The", "term", "decides the other two", "k")),
                             key_line=1, side_pic=None, t_head=99, t_sheet=.5, t_lines=(c("the apr to compare"), c("the total amount"), c("and the term")))
    endcards.ROLE["o"] = _o
    note(d, lt, 770, 918, NOTE12, 54, c("line up our two"), INK, anchor="ma")
    pic(base, lt, "calculator", 1590, 610, 200, .8, rot=4, disc=("k", 124), scale=pulse(lt, [c("fees included"), c("in the paperwork"), c("quietly decides"), c("over the same five"), c("if two offers"), c("simply the shorter")], .07, .8))
    dev(c("line up our two"))
def cam_three(L):
    c = C("s12"); return camseq((0, 930, 520, 1.04), [(1.3, 960, 540, 1.0, 1.2), (c("the total amount") - .2, 950, 555, 1.02, 1.2), (c("line up our two"), 960, 545, 1.0, 1.2)], L, .005)

# ---- 13 in short: reveals.stamp
def s_stamp(base, d, lt, cam):
    c = C("s13"); t6 = c("six point six")
    reveals.stamp(base, d, lt, cam, title=("READ THE RATE,", "THEN THE TOTAL"), label="4.9% + £400 FEE", figure=FG.HOOK["result"], word="TRUE APR", role="o",
                  aside=None, t_title=99, t_card=c("the interest rate is") - .2, t_figure=c("a four point nine") + .4, t_stamp=t6 + .2)
    head(d, lt, [("READ THE RATE,", .15, INK, None), ("THEN THE TOTAL", .45, ORANGE, None)], 84 * pulse(lt, [c("apr is the bill"), c("but even apr"), c("nought per cent only"), c("read the rate"), c("then read the total")], .04, .8))
    note(d, lt, 356, 716, "£10,000 over 5 years, example", 46 * pulse(lt, [c("over seven years"), c("if the balance")], .06, .8), t6 + .9, MUTED, CARD); dev(t6 + .9, c("a four point nine") + .4)
def cam_stamp(L):
    c = C("s13"); return camseq((0, 860, 470, 1.08), [(1.2, 960, 540, 1.0, 1.2), (c("six point six") - .2, 985, 550, 1.03, .9), (c("but even apr"), 960, 545, 1.0, 1.2),
                                                       (c("nought per cent"), 990, 560, 1.03, 1.2), (c("read the rate"), 960, 540, 1.0, 1.0)], L, .005)

# ---- 14 end screen: endcards.end_card, disclosure word for word from the first frame of the card
DISCLOSURE = "The narration is an AI-generated voice. General information only, not financial advice."
def s_end(base, d, lt, cam):
    l1, l2 = DISCLOSURE.split(". ", 1)
    endcards.end_card(base, d, lt, cam, cta="Click the logo to subscribe", line1=l1 + ".", line2=l2, t_logo=-1, t_cta=-1, t_arrow=-1, t_lines=-1)
def cam_end(L): return [(0, 960, 540, 1.0), (L, 960, 540, 1.0)]
ENDC = 12.0

# ---------------------------------------------------------------- timeline: scenes and shots
def sdur(k): return LEAD + AUD[k] + HOLD
SCENES = []; _t = 0.0
_SC = [("s01", sdur("s01")), ("sting", STING)] + [(k, sdur(k)) for k in VOICED[1:]]
if FULL: _SC[-1] = ("s14", LEAD + AUD["s14"] + ENDC)
for k, dur in _SC:
    SCENES.append(dict(k=k, start=_t, dur=dur)); _t += dur
TOTAL = _t; SBY = {s["k"]: s for s in SCENES}
R_ = LBL_RATES
SHOTDEF = [("s01", s_hook, cam_hook, 0, (R_,), True), ("sting", s_sting, None, 0, (), False),
           ("s03", s_seven, cam_seven, 0, (R_,), True), ("s03", s_roadmap, cam_roadmap, ("first what", .45), (R_,), True),
           ("s04", s_bill, cam_bill, 0, (R_,), True), ("s05", s_calc, cam_calc, 0, (R_,), True), ("s06", s_bars, cam_bars, 0, (R_,), True)]
if FULL:
    SHOTDEF += [("s07", s_terms, cam_terms, 0, (R_,), True), ("s08", s_deal, cam_deal, 0, (R_,), True), ("s08", s_cost, cam_cost, ("six thousand one hundred and sixteen", .2), (R_,), True),
                ("s09", s_question, cam_question, 0, (), True), ("s10", s_advert, cam_advert, 0, (R_,), True), ("s10", s_51, cam_51, ("it means the lender", -.3), (R_,), True),
                ("s10", s_vs, cam_vs, ("say an advert", -.5), (R_,), True), ("s11", s_limits, cam_limits, 0, (), True), ("s12", s_three, cam_three, 0, (), True),
                ("s13", s_stamp, cam_stamp, 0, (R_,), True), ("s14", s_end, cam_end, 0, (), False)]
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

# ---------------------------------------------------------------- frames (as E05)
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
        out = TR.page_turn(a, b, p) if nx["k"] == "s07" and nx["start"] == nx["scene_start"] else TR.paper_slide(a, b, p, sh["dir"])
        la = (1 - p) * (1.0 if sh["logo"] else 0) + p * (1.0 if nx["logo"] else 0)
        out = kit.finish(np.ascontiguousarray(out), la, None)
        e = ease(p); dx, dy = int(sh["dir"][0] * W * (1 - e)), int(sh["dir"][1] * H * (1 - e))
        _labels(out, sh["labels"], None, 0, 0, dx if dx else W, dy if dy else H)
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
    ts = [round(i * step, 3) for i in range(int(math.ceil((TOTAL if t1 is None else t1) / step))) if i * step >= t0]; n = len(ts)
    from multiprocessing import Pool
    tile2()
    with Pool(4) as p: parts = p.map(_fit_part, [ts[j::4] for j in range(4)])
    bad = {}
    for pr in parts:
        for kk, tt in pr.items():
            if kk not in bad or tt < bad[kk]: bad[kk] = tt
    for (s, why), tt in sorted(bad.items(), key=lambda kv: kv[1]):
        sh = SHOTS[shot_at(tt)]; print(f"FIT FAIL {sh['name']} @{tt:.2f}s (scene {tt - sh['scene_start']:.2f}): {s!r} {why}")
    print(f"fit check ({n} sampled times, camera applied):", "PASS" if not bad else f"{len(bad)} problems"); return not bad, n
# exact on-screen strings the scene plan gives for scenes 1-6 (each must be drawn word for word)
SCRIPT_SCREEN = ["4.9%", "THE RATE ON THE ADVERT", "6.6%", "WHAT IT REALLY COSTS (APR)", "£400 fee added · £10,000 over 5 years", "LOAN A · 5.9% · no fee",
                 "LOAN B · 4.9% + £400 fee", "£188 MORE", "APR", "Example figures, not today's rates",
                 "SAME LOAN OVER 3 YEARS", "7.7%", "same 4.9% rate, same £400 fee", "APR, DRAWN OUT", "Rate vs APR", "what APR adds", "Where £188 goes", "two loans",
                 "Two blind spots", "time and changing deals", "Three numbers", "to line up", "A simple example, not advice.",
                 "MENU PRICE", "OR THE BILL?", "EXAMPLE BILL", "Illustration", "Menu price (the interest rate)", "Service charge (the fees)", "+ £400", "THE BILL (APR)",
                 "Not in APR: late-payment fees", "EXAMPLE", "Illustration only · not a real document", "same method for every lender",
                 "FIGURES FORWARD CALCULATION", "worked example", "£10,000 over 5 years", "Loan A, 5.9%, no fee: monthly", "£192.15", "Loan A: interest", "£1,529",
                 "Loan B, 4.9% + £400 fee: monthly", "£195.28", "Loan B: total cost", "£1,717", "Difference", "£188", "Loan B's true APR",
                 "Fee added to the loan, so £10,400 is borrowed", "higher than loan A all along", "NEXT WEEK: what to sort first, second and third",
                 "SAME FEE,", "SHORTER LOAN", "7 YEARS", "6.15%", "5 YEARS", "6.61%", "3 YEARS", "7.69%", "the headline rate", "a flat fee is a bigger slice of a shorter loan"]
SCRIPT_SCREEN2 = ["SAME APR,", "THREE PRICES", "3 YEARS", "£303 a month", "£911 interest", "5 YEARS", "£192 a month", "£1,529 interest", "7 YEARS", "£145 a month", "£2,169 interest",
                  "low payment ≠ low cost", "0%,", "UNTIL IT ISN'T", "Christmas and January sales offers", "0", "7", "YEARS", "LOAN C", "0% for 12 months", "£7,694 STILL OWED",
                  "now at 24%", "CLEARED", "month 84", "6 YEARS AT 24%", "INTEREST ON LOAN C", "£6,116", "4× LOAN A", "or clear it in time: £833 a month",
                  "Example deal, paying £192.15 a month", Q9, "APR", "MONTHLY PAYMENT", "TOTAL REPAYABLE", Q9b, "Personal loans", SMALL10, "EXAMPLE",
                  "ONE WORD:", "REPRESENTATIVE", "OF LOANS FROM THE ADVERT AT THIS APR OR LOWER", "51%", "the rest can cost more", "UK advertising rule (FCA)",
                  "6.6% APR", "about £1,700 interest", "9.9% APR", "about £2,600 interest", "nearly £900 more, same advert", "£10,000 over 5 years",
                  "HONEST", "LIMITS", "Made-up loans", "RATES VARY", "Fees up front, or paid off early", "SUMS SHIFT, LESSON STAYS", "Cards, overdrafts, mortgages", "QUOTED DIFFERENTLY",
                  "THREE", "NUMBERS", "The", "fees included", "total repayable", "the truest price tag", "term", "decides the other two", "Same 5 years: loan A wins on both",
                  "READ THE RATE,", "THEN THE TOTAL", "4.9% + £400 FEE", "6.6%", "TRUE APR", "£10,000 over 5 years, example",
                  "Click the logo to subscribe", "The narration is an AI-generated voice.", "General information only, not financial advice."]
if FULL: SCRIPT_SCREEN = SCRIPT_SCREEN + SCRIPT_SCREEN2
ADDED_TXT = {"Example lender", "VS", "Click", "the", "logo", "to", "subscribe", "The narration is an AI-generated voice.", "General information only, not financial advice.", "1", "2", "3", "4", "5", "6"}             # not in the scene plan: invented lender name (scene 10), kit's VS disc, card numbers, timeline ticks
STING_TXT = {"Where your money is heading, drawn out."}
def drawn_texts():
    out = {}
    for sh in SHOTS:
        V.FIT = []; base = Image.new("RGB", (CW, CH), PAPER); sh["fn"](base, ImageDraw.Draw(base), 9999.0, (960, 540, 1))
        out[sh["name"]] = [n for k_, b_, n in V.FIT if k_ == "t" and n and n.strip()]; V.FIT = None
    extra_t = [("hook_start", s_hook, 1.0), ("bill_focus", s_bill, sum(focus_times()) / 2)] + ([("advert_focus", s_advert, sum(focus2_times()) / 2)] if FULL else [])
    for nm, fn, tt in extra_t:
        V.FIT = []; base = Image.new("RGB", (CW, CH), PAPER); fn(base, ImageDraw.Draw(base), tt, (960, 540, 1))
        out[nm] = [n for k_, b_, n in V.FIT if k_ == "t" and n]; V.FIT = None
    return out
def _nz(s): return re.sub(r"\s+", " ", s.replace("’", "'").replace("“", '"').replace("”", '"')).strip()
def texts_report():
    plan = _nz(open(os.path.join(BD, "script_scene_plan.txt")).read()); dt = drawn_texts()
    allj = [_nz(x) for v in dt.values() for x in v]; joined = [_nz(" ".join(v)) for v in dt.values()]
    missing = [s for s in SCRIPT_SCREEN if _nz(s) not in allj and not any(_nz(s) in j for j in joined) and _nz(s) != LBL_RATES]
    extra = []
    for k, v in dt.items():
        for s in v:
            s2 = _nz(s)
            if s2 in STING_TXT or s2 in ADDED_TXT: continue
            if s2 not in plan: extra.append((k, s2))
    extra = [(k, s2) for k, s2 in extra if not any(s2 in _nz(x) and _nz(x) in plan for x in SCRIPT_SCREEN)]
    return missing, extra, sum(len(v) for v in dt.values())
def cues():
    s1 = SBY["s01"]["start"]; f0, f1 = focus_times(); t_sh, t_res, cnt = hook_times(); tr, tt5, th5 = calc_times()
    rep = dict(TOTAL=round(TOTAL, 2), cut_ends_after="scene 6 (the fee and the term)", scenes={s["k"]: [round(s["start"], 2), round(s["start"] + s["dur"], 2)] for s in SCENES},
               shots={sh["name"]: [round(sh["start"], 2), round(sh["end"], 2)] for sh in SHOTS},
               T1_first_evidence_on_screen=0.0, T1_spoken_four_point_nine=round(s1 + Wt("s01", "four point nine"), 2),
               hook_6_6_lands=round(t_res + cnt, 2), hook_6_6_spoken=round(Wt("s01", "six point six"), 2),
               T2_hook_end=round(s1 + LEAD + AUD["s01"], 2), T3_roadmap_end=round(SBY["s03"]["start"] + LEAD + AUD["s03"], 2),
               T4_first_body_payoff_6_6_calc_sheet=round(SBY["s05"]["start"] + tt5 + .2, 2), T4_highlighter=round(SBY["s05"]["start"] + th5, 2),
               FOCUS1=[round(SBY["s04"]["start"] + f0 + .25, 2), round(SBY["s04"]["start"] + f1 + .6, 2)],
               moment_s06_orange_bar=round(SBY["s06"]["start"] + bar_times()[2][1], 2),
               voice_seconds=round(sum(AUD.values()), 2), words=sum(len(TEXT[k].split()) for k in VOICED))
    json.dump(rep, open(os.path.join(BD, "timeline.json"), "w"), indent=1); return rep
def sheet(ts, path, cols=2, w=640):
    h = w * 9 // 16; ims = [Image.fromarray(frame(t)).resize((w, h), Image.LANCZOS) for t in ts]
    sh = Image.new("RGB", (cols * w, h * ((len(ims) + cols - 1) // cols)), INK)
    for j, im in enumerate(ims): sh.paste(im, ((j % cols) * w, (j // cols) * h))
    sh.save(path, quality=88); return path
def still_list():
    """(name, absolute time): one still per scene at its key frame, the hook's sound-off frames, the focus moment, the scene ends."""
    a = lambda k, ph, d=0.0: round(SBY[k]["start"] + Wt(k, ph) + d, 2); f0, f1 = focus_times(); s4 = SBY["s04"]["start"]
    tr, tt5, th5 = calc_times(); s5 = SBY["s05"]["start"]; bt = bar_times(); s6 = SBY["s06"]["start"]
    return [("s01_hook_t0", 0.0), ("s01_hook_t1", 1.0), ("s01_hook_t3", 3.0), ("s01_hook_6_6_swipe", a("s01", "the gap", .4)),
            ("s01_hook_loans_188", a("s01", "one number on loan", -.2)), ("s01_hook_end_APR", a("s01", "here's how", .2)),
            ("s02_sting", round(SBY["sting"]["start"] + 1.6, 2)), ("s03_ring_7_7", a("s03", "first what", -.4)), ("s03_roadmap", a("s03", "not advice", .6)),
            ("s04_bill_lines", a("s04", "turns the lot", -.6)), ("s04_FOCUS1", round(s4 + (f0 + f1) / 2, 2)), ("s04_note_tag", a("s04", "think of", -.3)),
            ("s04_end", round(SBY["s04"]["start"] + SBY["s04"]["dur"] - 1.0, 2)),
            ("s05_rows_A", a("s05", "loan b four point nine", .3)), ("s05_rows_188", a("s05", "work out loan", -.3)), ("s05_6_6_push", round(s5 + th5 + 1.0, 2)),
            ("s05_next_week", a("s05", "subscribe and", .5)),
            ("s06_dashed_7y", a("s06", "over five years", -.2)), ("s06_orange_bar_7_69", round(s6 + bt[2][1] + .8, 2)), ("s06_tag_end", round(OPENING_END - .9, 2))]
def still_list2():
    """Stage 2 key frames (scenes 7 to 14): one per moment, the second focus, the end card at its start and end."""
    a = lambda k, ph, d=0.0: round(SBY[k]["start"] + Wt(k, ph) + d, 2); f0, f1 = focus2_times()
    return [("s07_cards", a("s07", "identical apr", .4)), ("s07_ring_2169", a("s07", "stretching a loan", .3)), ("s07_end", a("s07", "not the same thing", .8)),
            ("s08_sales_tag", a("s08", "plenty of them", .3)), ("s08_7694", a("s08", "from there it takes", -.3)), ("s08_span_24", a("s08", "six thousand one hundred and sixteen", -.7)),
            ("s08_counter_6116", a("s08", "nought per cent is only", -.2)), ("s08_833", round(SBY["s08"]["start"] + SBY["s08"]["dur"] - 1.0, 2)),
            ("s09_question", round(SBY["s09"]["start"] + SBY["s09"]["dur"] - 1.0, 2)), ("s10_advert", a("s10", "you'll often see", -.1)), ("s10_FOCUS2", round(SBY["s10"]["start"] + (f0 + f1) / 2, 2)),
            ("s10_ring_51", a("s10", "lenders set each", .6)), ("s10_versus", a("s10", "so the advertised", -.2)), ("s11_limits", round(SBY["s11"]["start"] + SBY["s11"]["dur"] - 1.0, 2)),
            ("s12_three_numbers", round(SBY["s12"]["start"] + SBY["s12"]["dur"] - 1.0, 2)), ("s13_stamp", a("s13", "but even apr", .4)),
            ("s14_end_card_start", round(SBY["s14"]["start"] + .5, 2)), ("s14_end_card_last", round(TOTAL - .2, 2))]
def stills2():
    sd = os.path.join(OUT, "stills_full"); os.makedirs(sd, exist_ok=True); rows = []
    for j, (nm, t) in enumerate(still_list2()):
        m, s = divmod(t, 60); fn = f"e12_full_{j + 21:02d}_{nm}_{int(m)}m{s:05.2f}s.jpg"
        Image.fromarray(frame(t)).save(os.path.join(sd, fn), quality=93); rows.append((fn, t))
    sheet([t for _, t in rows], os.path.join(OUT, "e12_full_stills_contact_sheet.jpg"), cols=3, w=640); return rows
def stills():
    sd = os.path.join(OUT, "stills"); os.makedirs(sd, exist_ok=True); rows = []
    for j, (nm, t) in enumerate(still_list()):
        m, s = divmod(t, 60); fn = f"e12_open_{j + 1:02d}_{nm}_{int(m)}m{s:05.2f}s.jpg"
        Image.fromarray(frame(t)).save(os.path.join(sd, fn), quality=93); rows.append((fn, t))
    sheet([t for _, t in rows], os.path.join(OUT, "e12_open_stills_contact_sheet.jpg"), cols=3, w=640)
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
    elif mode == "ring": print(ring_clearance())
    elif mode == "stills2":
        for fn, t in stills2(): print(f"{t:8.2f}  {fn}")
    elif mode == "stills":
        for fn, t in stills(): print(f"{t:8.2f}  {fn}")
