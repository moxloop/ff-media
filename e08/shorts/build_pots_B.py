"""E08 Short B, option A "two pots": THREE STILL FRAMES ONLY (start, middle, end). No video, no audio.

Both pots fill month by month: GBP 100 a month, 6% a year (0.5% a month), 40 years (480 months). Left pot no fee, right pot a 1% fee
(charged monthly on the opening balance, as in build_e08_shorts.py). Reuses the Short A/B harness (kit, HUD, captions, fit check).
Usage: python3 build_pots_B.py stills | check
"""
import os, sys, math
OUTH = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, OUTH)
os.environ["FF_HS"] = os.environ.get("FF_HS", "/home/claude/hs/house-style")
import build_e08_shorts as BM
from build_e08_shorts import *            # kit, vlib helpers, TC, TCm, draw_caption, finish, stage, CA, FIG, LABEL ...
import numpy as np
from PIL import Image, ImageDraw

# ---------------- figures (asserted) ----------------
N = 480
def series(fee):
    p = f = 0.0; ps, fs = [0.0], [0.0]
    for _ in range(N):
        g = p * .005; c = p * fee / 12; p = p + g - c + 100; f += c; ps.append(p); fs.append(f)
    return ps, fs
P0S, _ = series(0); P1S, F1S = series(.01)
assert round(P0S[N]) == 199_149 and round(P1S[N]) == 152_602 and round(F1S[N]) == 20_920
assert round(P0S[N]) - round(P1S[N]) == 46_547
assert round(P0S[N] - P1S[N]) - round(F1S[N]) == 25_627
assert round(100 * 46_547 / 199_149, 2) == 23.37
def lost(m): return (P0S[m] - P1S[m]) - F1S[m]
def gbp(v): return f"£{int(round(v)):,}"

# ---------------- geometry (frame px == stage px) ----------------
VL, VR = (210, 520), (560, 870)        # vessels, mirrored about x = 540
VT, VB = 460, 940                      # vessel top / bottom  (480 px = GBP 199,149)
WALL = 7
ORG_D = (214, 100, 10)                 # darker orange for outlines on paper

def level(v): return VB - (VB - VT) * v / P0S[N]
def vessel(base, d, box, fill_top, fill_col, seed):
    x0, x1 = box
    d.rounded_rectangle([X(x0), X(VT), X(x1), X(VB)], int(34 * S), fill=CARD)
    iy = fill_top
    if iy < VB - 4:
        # fill is the lower part of the interior, clipped by the rounded bottom
        im = Image.new("L", base.size, 0); dm = ImageDraw.Draw(im)
        dm.rounded_rectangle([X(x0 + WALL), X(VT + WALL), X(x1 - WALL), X(VB - WALL)], int(28 * S), fill=255)
        cut = Image.new("L", base.size, 0); ImageDraw.Draw(cut).rectangle([0, X(iy), base.size[0], base.size[1]], fill=255)
        mk = Image.fromarray(np.minimum(np.asarray(im), np.asarray(cut)))
        base.paste(Image.new("RGB", base.size, fill_col), (0, 0), mk)
        d.line([X(x0 + WALL + 6), X(iy), X(x1 - WALL - 6), X(iy)], fill=mix(fill_col, (255, 255, 255), .45), width=int(4 * S))
    d.rounded_rectangle([X(x0), X(VT), X(x1), X(VB)], int(34 * S), outline=INK, width=int(WALL * S))

def dashed(d, box, col, dash=18, gap=12, w=6):
    x0, y0, x1, y1 = box
    def seg(a, b, fixed, horiz):
        t = a
        while t < b:
            e = min(b, t + dash)
            d.line([X(t), X(fixed), X(e), X(fixed)] if horiz else [X(fixed), X(t), X(fixed), X(e)], fill=col, width=int(w * S)); t += dash + gap
    seg(x0, x1, y0, True); seg(x0, x1, y1, True); seg(y0, y1, x0, False); seg(y0, y1, x1, False)

def coin(d, cx, cy, r, kind, a=1.0):
    if a <= .03: return
    rec("i", (cx - r - 2, cy - r - 2, cx + r + 2, cy + r + 2), "coin")
    if kind == "fee":
        d.ellipse([X(cx - r), X(cy - r), X(cx + r), X(cy + r)], fill=mix(CARD, ORANGE, a), outline=mix(CARD, INK, a), width=int(4 * S))
        d.ellipse([X(cx - r * .55), X(cy - r * .55), X(cx + r * .55), X(cy + r * .55)], outline=mix(ORANGE, (255, 214, 150), a), width=int(3 * S))
    else:                                                    # lost growth: a hollow coin, dashed edge
        d.ellipse([X(cx - r), X(cy - r), X(cx + r), X(cy + r)], fill=mix(CARD, (255, 226, 190), a))
        for k in range(10):
            a0 = 36 * k; d.arc([X(cx - r), X(cy - r), X(cx + r), X(cy + r)], a0, a0 + 22, fill=mix(CARD, ORG_D, a), width=int(5 * S))

def pill(base, d, cx, cy, s, size, fill, w_pad=22, name=None):
    """A paper tag. Returns its box."""
    fo = F("o", size); tw_ = fo.getlength(s) / S; h = size * .78 + 22; w = tw_ + 2 * w_pad
    box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
    d.rounded_rectangle([X(box[0]), X(box[1]), X(box[2]), X(box[3])], int(12 * S), fill=fill, outline=INK, width=int(4 * S))
    l, t, r, b = BM._ink(s, size, "o"); T(d, cx - (l + r) / 2, cy - (t + b) / 2, s, size, "o", INK, "ls", 1.0, fill)
    return box

def legend_card(base, d, box, label, value, kind, side):
    cardf(base, box, CARD, 51 if side == "L" else 52)
    cx = (box[0] + box[2]) / 2
    # coin glyph at the left, text block to its right (all inside the card, 6 px margin rule)
    r = 16; gx = box[0] + 12 + r; coin(d, gx, (box[1] + box[3]) / 2, r, kind)
    TC(d, box[1] + 24, label, 30, "o", MUTED, 1, CARD, maxw=170, cx=cx)
    TC(d, box[1] + 24 + 22 + 24, value, 52, "a", INK, 1, CARD, maxw=170, cx=cx)

def pots_scene(base, d, lt, cam, m=48, coins=True, final=False, head2="FOR 40 YEARS AT 6% A YEAR", label_a=1.0):
    p0, p1, fe, lo = P0S[m], P1S[m], F1S[m], lost(m)
    if final: p0, p1, fe, lo = round(P0S[N]), round(P1S[N]), round(F1S[N]), 25_627
    # header
    h1 = TC(d, 300, "£100 A MONTH", 84, "a", INK, 1, maxw=700)
    h2 = TC(d, h1[3] + 20, head2, 42, "o", MUTED, 1, maxw=740)
    # vessels
    ytl, ytr = level(p0), level(p1)
    vessel(base, d, VL, ytl, BLUE, 1); vessel(base, d, VR, ytr, BLUE, 2)
    # gap outline above the right fill (dashed, orange)
    gh = ytr - ytl
    if gh > 3:
        gb = (VR[0] + WALL + 10, ytl, VR[1] - WALL - 10, ytr)
        dashed(d, gb, ORG_D)
        if gh >= 96:
            TCm(d, ytl + gh / 2, gbp(round(P0S[N]) - round(P1S[N])) if final else gbp(p0 - p1), 64, "a", INK, 1, CARD, cx=715)
    # coins leaving the right pot (two streams, tagged)
    if coins:
        pill(base, d, 650, VT + 40, "FEES", 34, ORANGE, name="pill FEES")
        pill(base, d, 735, VT + 112, "LOST GROWTH", 34, (255, 226, 190), name="pill LOST GROWTH")
        top = ytr
        for kind, lane, y_stop in (("fee", 592, VT + 40 + 56), ("lost", 812, VT + 112 + 56)):
            span = top - 14 - y_stop
            for j in range(5 if kind == "fee" else 5):
                u = ((lt * .35 + j / 5) % 1)
                cy = top - 24 - span * u; cx = lane + 4 * math.sin(7 * u + j)
                if cy - 18 < y_stop: continue
                coin(d, cx, cy, 17, kind, 1 - u ** 3)
    # names, values under the pots
    for box, name, val, col in ((VL, "NO FEE", p0, INK), (VR, "1% FEE", p1, INK)):
        cx = (box[0] + box[1]) / 2
        TC(d, VB + 22, name, 44, "o", MUTED, 1, maxw=300, cx=cx)
        TC(d, VB + 80, gbp(val), 100, "a", col, 1, maxw=300, cx=cx)
    # legend cards: fees and lost growth, running totals (equal the final tags at the end)
    ytop = VB + 200
    legend_card(base, d, (210, ytop, 520, ytop + 140), "FEES", gbp(fe), "fee", "L")
    legend_card(base, d, (560, ytop, 870, ytop + 140), "LOST GROWTH", gbp(lo), "lost", "R")
    TC(d, 1304, LABEL, 38, "c", MUTED, label_a, maxw=700)

def frame_for(name, fit=False):
    if name == "start":  kw = dict(m=48, head2="FOR 40 YEARS AT 6% A YEAR"); cap_ = "£100 a month, for 40 years."
    elif name == "mid":  kw = dict(m=360, head2="FOR 40 YEARS AT 6% A YEAR"); cap_ = "Every pound taken can't grow."
    else:                kw = dict(m=480, coins=False, final=True, head2="A 1% FEE LEAVES YOU 23.37% LESS"); cap_ = "That's 23 per cent less."
    r = stage(lambda base, d, lt, cam: pots_scene(base, d, lt, cam, **kw), 1.0 if name != "end" else 9.0, CAMA, {}, fit, seed=1)
    out, items = r if fit else (r, None)
    out = finish(np.ascontiguousarray(out), 1.0, items)
    out = draw_caption(out, cap_, items, cx=CA, band=(LA, 1352, RA, 1436))
    return (out, items) if fit else out

def check(nm):
    out, items = frame_for(nm, True); hudn = (hud()[5], "logo", "disclaimer"); res = []
    probs = list(kit.fit_items(items))
    content = [(k, b, n) for k, b, n in items if k in "tci" and n not in hudn and n != "caption" and b != LOGO_BOX() and b != DISCLAIMER_BOX() and b[1] < 1352]
    # centre x: single elements on the axis; paired elements mirrored about 540
    ax = [(n, (b[0] + b[2]) / 2) for k, b, n in content if abs((b[0] + b[2]) / 2 - 540) <= 2]
    off = [(n, (b[0] + b[2]) / 2, b) for k, b, n in content if abs((b[0] + b[2]) / 2 - 540) > 2]
    L = sorted([c for _, c, _ in off if c < 540]); R = sorted([c for _, c, _ in off if c > 540])
    cap = [b for k, b, n in items if n == "caption"][0]
    res.append(("caption centre x", (cap[0] + cap[2]) / 2))
    hdr = [(n, (b[0] + b[2]) / 2) for k, b, n in content if k == "t" and b[1] < 450]
    res.append(("header centres", [round(c, 1) for _, c in hdr]))
    lab = [(b[0] + b[2]) / 2 for k, b, n in content if n == LABEL]; res.append(("label centre", lab))
    vb = [(VL[0] + VL[1]) / 2, (VR[0] + VR[1]) / 2]; res.append(("vessel centres, group centre", vb, (VL[0] + VR[1]) / 2))
    pairs = {}
    for k, b, n in content:
        c = (b[0] + b[2]) / 2
        if abs(c - 540) > 2: pairs.setdefault("L" if c < 540 else "R", []).append((n, round(c, 1), b))
    Lc = sorted(round(1080 - c, 1) for n, c, b in pairs.get("L", []) if b[1] > VB and n != "coin"); Rc = sorted(round(c, 1) for n, c, b in pairs.get("R", []) if b[1] > VB and n != "coin")
    res.append(("below-pot elements mirrored about 540 (max dev px)", max(abs(x - y) for x, y in zip(Lc, Rc)), len(Lc), len(Rc)))
    # extent
    xs0 = min(b[0] for k, b, n in content if n != "coin"); xs1 = max(b[2] for k, b, n in content if n != "coin")
    res.append(("content x extent (excl. vessels)", round(xs0, 1), round(xs1, 1)))
    res.append(("safe margins left/right (vessels 110-870)", 110 - 110, 870 - 870))
    ys = sorted([(b[1], b[3]) for k, b, n in content if n != "coin"] + [(VT, VB)])
    y = 290; gap = 0
    for a_, b_ in ys: gap = max(gap, a_ - y); y = max(y, b_)
    gap = max(gap, 1340 - y); res.append(("max empty band y290-1340", round(gap, 1)))
    top = min(b[1] for k, b, n in content); bot = max(b[3] for k, b, n in content)
    res.append(("content top/bottom", round(top, 1), round(bot, 1), "caption top", cap[1]))
    # clearances: text-to-text >= 20, text-to-card-edge outside cards >= 20, caption >= 20
    tx = [(b, n) for k, b, n in content if k == "t"]
    for j, (b1, n1) in enumerate(tx):
        for b2, n2 in tx[j + 1:]:
            if kit._hit(b1, b2, 20): probs.append((n1, f"under 20 px from text {n2!r}"))
    cards = [(b, n) for k, b, n in content if k == "c"]
    for b1, n1 in tx:
        for cb, cn in cards:
            if not kit._hit(b1, cb) and kit._hit(b1, cb, 20): probs.append((n1, "under 20 px from a card"))
    for k, b, n in content:
        if b[3] > cap[1] - 20: probs.append((n, "within 20 px of the caption band"))
        if k == "t" and (b[1] < LOGO_BOX()[3] + 20): probs.append((n, "within 20 px of logo"))
    # minimum measured gaps
    gaps = []
    for j, (b1, n1) in enumerate(tx):
        for b2, n2 in tx[j + 1:]:
            dx = max(b2[0] - b1[2], b1[0] - b2[2], 0); dy = max(b2[1] - b1[3], b1[1] - b2[3], 0)
            gaps.append((round(max(dx, dy) if (dx == 0 or dy == 0) else math.hypot(dx, dy), 1), n1, n2))
    gaps.sort(); res.append(("tightest text pairs", gaps[:3]))
    lg = BM.a_measure_logo(out); res.append(("logo visible y", lg[0], lg[1]))
    return probs, res

if __name__ == "__main__":
    mode = sys.argv[1]
    for nm in ("start", "mid", "end"):
        if mode == "check":
            p, r = check(nm); print("==", nm, "PROBLEMS:", p or "none")
            for x in r: print("  ", x)
        if mode == "stills":
            Image.fromarray(frame_for(nm)).save(os.path.join(OUTH, f"pots_B_{nm}.png")); print("wrote", nm)
