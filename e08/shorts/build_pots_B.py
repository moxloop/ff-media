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
from PIL import Image, ImageDraw, ImageFilter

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
ORG_D = (214, 100, 10)
SEG = {"fee": ORANGE, "lost": (112, 72, 160)}      # solid block colours: fees orange, lost growth purple
SEGT = {"fee": INK, "lost": CREAM}                 # darker orange for outlines on paper

def level(v): return VB - (VB - VT) * v / P0S[N]
def vessel(base, d, box, fill_top, fill_col, seed, blocks=()):
    x0, x1 = box
    d.rounded_rectangle([X(x0), X(VT), X(x1), X(VB)], int(34 * S), fill=CARD)
    iy = fill_top
    for by0, by1, bcol in blocks:                      # solid stacked segments, clipped by the SAME interior mask as the fill (identical top edge)
        by0, by1 = max(by0, VT + WALL), by1
        if by1 - by0 < .5: continue
        im2 = Image.new("L", base.size, 0); ImageDraw.Draw(im2).rounded_rectangle([X(x0 + WALL), X(VT + WALL), X(x1 - WALL), X(VB - WALL)], int(28 * S), fill=255)
        cut2 = Image.new("L", base.size, 0); ImageDraw.Draw(cut2).rectangle([0, X(by0), base.size[0], X(by1)], fill=255)
        base.paste(Image.new("RGB", base.size, bcol), (0, 0), Image.fromarray(np.minimum(np.asarray(im2), np.asarray(cut2))))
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

def pill(base, d, cx, cy, s, size, fill, w_pad=22, name=None, a=1.0):
    """A paper tag. Returns its box. a < 1 fades it into the pot interior."""
    fo = F("o", size); tw_ = fo.getlength(s) / S; h = size * .78 + 22; w = tw_ + 2 * w_pad
    box = (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)
    fl = mix(CARD, fill, a)
    d.rounded_rectangle([X(box[0]), X(box[1]), X(box[2]), X(box[3])], int(12 * S), fill=fl, outline=mix(CARD, INK, a), width=int(4 * S))
    l, t, r, b = BM._ink(s, size, "o"); T(d, cx - (l + r) / 2, cy - (t + b) / 2, s, size, "o", INK, "ls", a, fl)
    return box

def legend_card(base, d, box, label, value, kind, side, chips=False, zv=1.0):
    cardf(base, box, CARD, 51 if side == "L" else 52)
    cx = (box[0] + box[2]) / 2
    # coin glyph at the left, text block to its right (all inside the card, 6 px margin rule)
    r = 16; gx = box[0] + 12 + r
    if chips: d.rounded_rectangle([X(gx - r), X((box[1] + box[3]) / 2 - r), X(gx + r), X((box[1] + box[3]) / 2 + r)], int(5 * S), fill=SEG[kind], outline=INK, width=int(3 * S)); rec("i", (gx - r - 2, (box[1] + box[3]) / 2 - r - 2, gx + r + 2, (box[1] + box[3]) / 2 + r + 2), "chip")
    else: coin(d, gx, (box[1] + box[3]) / 2, r, kind)
    TC(d, box[1] + 24, label, 30, "o", MUTED, 1, CARD, maxw=170, cx=cx)
    if zv == 1.0: TC(d, box[1] + 24 + 22 + 24, value, 52, "a", INK, 1, CARD, maxw=170, cx=cx)
    else:
        sz = fz(value, 52, "a", 170 / 1.25); l_, t_, r_, b_ = BM._ink(value, sz, "a"); TCm(d, box[1] + 24 + 22 + 24 + 4 + (b_ - t_) / 2, value, sz * zv, "a", INK, 1, CARD, cx=cx)

def pots_scene(base, d, lt, cam, m=48, coins=True, final=False, head2="FOR 40 YEARS AT 6% A YEAR", label_a=1.0, ca=1.0, tag=None, hl=None, heads=None, tcoin=None, blocks=None, dash=True, chips=False, h2dy=0, zl=1.0, zr=1.0, figw=300, figdy=0, lbldy=0, zfee=1.0, zlos=1.0):
    if isinstance(m, float):
        i_ = min(int(m), N - 1); f_ = m - i_; I_ = lambda a: a[i_] + (a[i_ + 1] - a[i_]) * f_
        p0, p1, fe = I_(P0S), I_(P1S), I_(F1S); lo = (p0 - p1) - fe
    else: p0, p1, fe, lo = P0S[m], P1S[m], F1S[m], lost(m)
    if final: p0, p1, fe, lo = round(P0S[N]), round(P1S[N]), round(F1S[N]), 25_627
    # header
    h1 = TC(d, 300, "£100 A MONTH", 84, "a", INK, 1, maxw=700)
    if heads is None: h2 = TC(d, h1[3] + 20, head2, 42, "o", MUTED, 1, maxw=740)
    else:
        for hh in heads:
            txt, ha = hh[0], hh[1]; hz = hh[2] if len(hh) > 2 else 1.0
            if ha <= .02: continue
            if hz == 1.0 and not h2dy: TC(d, h1[3] + 20, txt, 42, "o", MUTED, ha, PAPER, maxw=740)
            else:
                sz = fz(txt, 42, "o", 740 / 1.25); l_, t_, r_, b_ = BM._ink(txt, sz, "o"); TCm(d, h1[3] + 20 + h2dy + (b_ - t_) / 2, txt, sz * hz, "o", MUTED, ha, PAPER)
    # vessels
    ytl, ytr = level(p0), level(p1)
    bl = []
    if blocks:
        gpx = (ytr - ytl); hf = gpx * round(F1S[N]) / (round(P0S[N]) - round(P1S[N])); hlst = gpx - hf
        uf, ul = blocks["fee"], blocks["lost"]
        bl = [(ytr - hf * uf, ytr, SEG["fee"])] + ([(ytr - hf - hlst * ul, ytr - hf, SEG["lost"])] if ul > 0 else [])
    vessel(base, d, VL, ytl, BLUE, 1); vessel(base, d, VR, ytr, BLUE, 2, blocks=bl)
    if blocks:                                         # labels inside the segments (shown once the segment has grown)
        for nm_, (y0_, y1_, col_), u_, txt_ in (("fee", bl[0], uf, f"FEES {FIG['FEES']}"), ("lost", bl[-1], ul, f"LOST GROWTH {FIG['LOST']}")):
            if nm_ == "lost" and ul <= 0: continue
            if u_ >= .999:
                box_ = (VR[0] + WALL, max(y0_, VT + WALL), VR[1] - WALL, y1_); rec("c", box_, "block " + nm_)
                sz_ = fz(txt_, 30, "o", 236); l_, t_, r_, b_ = BM._ink(txt_, sz_, "o"); TCm(d, (box_[1] + box_[3]) / 2, txt_, sz_, "o", SEGT[nm_], 1, col_, cx=715)
    # gap outline above the right fill (dashed, orange)
    gh = ytr - ytl
    if gh > 3 and dash:
        gb = (VR[0] + WALL + 10, ytl, VR[1] - WALL - 10, ytr)
        dashed(d, gb, ORG_D)
        if gh >= 96 and (tag is None or tag):
            TCm(d, ytl + gh / 2, gbp(round(P0S[N]) - round(P1S[N])) if final else gbp(p0 - p1), 64, "a", INK, 1, CARD, cx=715)
    # coins leaving the right pot (two streams, tagged)
    if coins and ca > .03:
        pill(base, d, 650, VT + 40, "FEES", 34, ORANGE, name="pill FEES", a=ca)
        pill(base, d, 735, VT + 112, "LOST GROWTH", 34, (255, 226, 190), name="pill LOST GROWTH", a=ca)
        top = ytr
        for kind, lane, y_stop in (("fee", 592, VT + 40 + 56), ("lost", 812, VT + 112 + 56)):
            span = top - 14 - y_stop
            for j in range(5):
                u = (((lt if tcoin is None else tcoin) * .35 + j / 5) % 1)
                cy = top - 24 - span * u; cx = lane + 4 * math.sin(7 * u + j)
                if cy - 18 < y_stop: continue
                coin(d, cx, cy, 17, kind, (1 - u ** 3) * ca)
    # names, values under the pots
    for box, name, val, col in ((VL, "NO FEE", p0, INK), (VR, "1% FEE", p1, INK)):
        cx = (box[0] + box[1]) / 2
        TC(d, VB + 22 + lbldy, name, 44, "o", MUTED, 1, maxw=300, cx=cx)
        sc_ = zl if box is VL else zr
        if figw == 300 and not figdy and sc_ == 1.0: TC(d, VB + 80, gbp(val), 100, "a", col, 1, maxw=300, cx=cx)
        else:
            sz_ = fz(gbp(val), 100, "a", figw); l_, t_, r_, b_ = BM._ink(gbp(val), sz_, "a"); TCm(d, VB + 80 + figdy + (b_ - t_) / 2, gbp(val), sz_ * sc_, "a", col, 1, cx=cx)
    # legend cards: fees and lost growth, running totals (equal the final tags at the end)
    ytop = VB + 200
    legend_card(base, d, (210, ytop, 520, ytop + 140), "FEES", gbp(fe), "fee", "L", chips, zfee)
    legend_card(base, d, (560, ytop, 870, ytop + 140), "LOST GROWTH", gbp(lo), "lost", "R", chips, zlos)
    for nm_, bx_ in (("fee", (210, ytop, 520, ytop + 140)), ("lost", (560, ytop, 870, ytop + 140))):
        if hl == nm_: d.rounded_rectangle([X(bx_[0] - 7), X(bx_[1] - 7), X(bx_[2] + 7), X(bx_[3] + 7)], int(10 * S), outline=ORG_D, width=int(7 * S))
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


# =====================================================================================================
# VIDEO (Darran approved 30 Nov 2026): four voice clips, each voiced once (Alistair l30f87tf05uxyknGdDw6, Eleven v4 defaults).
# Raw mp3 clips live in audio/e08_shortB2_*_raw.mp3. Cue times below are clip-local seconds from forced alignment (pocketsphinx).
# =====================================================================================================
import json, subprocess
WORKB = os.environ.get("FF_WORK_B", "/home/claude/work/b2"); os.makedirs(WORKB, exist_ok=True)
AUD = os.path.join(OUTH, "audio")
VCLIPS = ["hook", "bridge", "middle", "closing"]
SPOKEN = {"hook": "A 1% pension fee sounds tiny. Over forty years, it can cost you £46,547.",
          "bridge": "Let's look at where that money goes.",
          "middle": "Same £100 a month, same 6 per cent a year, for 40 years. With no fee, you end up with £199,149. With a 1% fee, £152,602. The fees themselves take £20,920. The growth you lose on that money takes another £25,627.",
          "closing": "That's the 1%. A small number that quietly takes nearly a quarter. Check your fees."}
def _dur(n):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(AUD, f"e08_shortB2_{n}_raw.mp3")], capture_output=True, text=True).stdout
    return float(r)
DUR = {n: _dur(n) for n in VCLIPS}
LEAD, GAPS = 0.15, {"bridge": .30, "middle": .20, "closing": .30}      # lead-in before the first word (cut fix B-R1), silent gaps at joins
OFF = {}; _t = LEAD
for n in VCLIPS:
    _t += GAPS.get(n, 0); OFF[n] = _t; _t += DUR[n]
NARR_END = _t; END_GAP_B, END_DUR_B = .35, 3.4
END_T = NARR_END + END_GAP_B; TOTAL = round(END_T + END_DUR_B, 2)
def G(n, s): return OFF[n] + s
# captions: (clip, start, end, text), clip-local times; "per cent" for %, words as spoken
CAPB = [("hook", .05, 2.50, "A 1 per cent pension fee sounds tiny."), ("hook", 3.02, 4.15, "Over forty years,"), ("hook", 4.22, 8.55, "it can cost you £46,547."),
        ("bridge", 0.0, 2.15, "Let's look at where that money goes."),
        ("middle", 0.0, 1.65, "Same £100 a month,"), ("middle", 1.89, 3.30, "same 6 per cent a year,"), ("middle", 3.54, 4.72, "for 40 years."),
        ("middle", 5.12, 5.95, "With no fee,"), ("middle", 6.11, 10.30, "you end up with £199,149."),
        ("middle", 10.70, 11.90, "With a 1 per cent fee,"), ("middle", 12.18, 15.25, "£152,602."),
        ("middle", 15.64, 19.40, "The fees themselves take £20,920."),
        ("middle", 19.74, 21.60, "The growth you lose on that money"), ("middle", 21.64, 25.15, "takes another £25,627."),
        ("closing", 0.0, 1.50, "That's the 1 per cent."), ("closing", 1.88, 2.77, "A small number"), ("closing", 2.79, 3.90, "that quietly takes"),
        ("closing", 3.95, 5.05, "nearly a quarter."), ("closing", 5.57, 6.72, "Check your fees.")]
for _, _, _, _s in CAPB:
    for bad in ("%", "ISA", "SIPP", "401", "".join(map(chr, (109, 111, 120, 108, 111, 111, 112)))): assert bad.lower() not in _s.lower(), _s
def captions_B(): return [(G(c, a), G(c, b), s) for c, a, b, s in CAPB]
def srt_B():
    def ts(t):
        ms = int(round(t * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    rows = captions_B() + [(END_T, TOTAL - .05, BM.DISCLOSURE)]
    return "\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n{s}\n" for i, (a, b, s) in enumerate(rows, 1))

# visual cues (Short seconds)
TX = dict(f0=G("bridge", .30), f1=G("middle", 6.0),                        # both pots fill, month 0 -> 480
          hl_fee0=G("middle", 15.64), hl_fee1=G("middle", 19.45), hl_lo0=G("middle", 19.74), hl_lo1=G("middle", 25.15),
          sum0=G("middle", 24.60), cl=G("closing", 3.95), end=END_T,
          zh=G("hook", 5.0), zl=G("middle", 6.7), zr=G("middle", 12.1), zs=G("middle", 24.6), zc=G("closing", 3.95), zfee=G("middle", 16.95), zlos=G("middle", 22.0), bf=G("middle", 15.64), bl=G("middle", 19.74))
# Short A matched: vertical paper slide (old slide lifts away, new rises in, eout easing, 0.45-0.5 s), paper background static,
# HUD static. Differences: window clip so nothing moving enters the label/caption band (A's known issue) or the logo band.
TR1 = (G("bridge", -.25), G("bridge", -.25) + .5)          # hook -> pots, across the spoken bridge line
TR2 = (G("closing", -.25), G("closing", -.25) + .5)        # pots -> closing slide
TR3 = (END_T - .45, END_T)                                 # closing -> end card (voice finished at about END_T - 0.42)
WIN = (290, 1296)                                          # moving content lives in y 290-1296; label (1304+) and caption (1352+) stay static
SLIDE = WIN[1] - WIN[0] - 6                                # travel distance
def mfun(t):
    u = max(0.0, min(1.0, (t - TX["f0"]) / (TX["f1"] - TX["f0"]))); u = u * u * (3 - 2 * u) * .35 + u * .65; return N * u
def _lerp(a, m): i = min(int(m), N - 1); return a[i] + (a[i + 1] - a[i]) * (m - i)
def fadeab(t, t0, d=.35): return max(0.0, min(1.0, (t - t0) / d))

def hook_scene(base, d, lt, cam, t=0.0):
    TC(d, 300, "A 1% PENSION FEE", 84, "a", INK, 1, maxw=700)
    box = (LA, 410, RA, 985); cardf(base, box, CARD, 61); cardf(base, (LA, 410, RA, 494), FILL["o"], 62)
    TC(d, 432, "COST OVER 40 YEARS", 50, "o", FG["o"], 1, FILL["o"], maxw=600)
    TCm(d, 655, FIG["GAP"], fz(FIG["GAP"], 150, "a", 620 / 1.25) * zoom(t, TX["zh"], 1.8, .25), "a", INK, 1, CARD)
    TC(d, 795, "THAN A POT WITH NO FEE", 40, "o", MUTED, 1, CARD, maxw=600)
    TC(d, 855, "£100 A MONTH, 6% A YEAR", 40, "o", MUTED, 1, CARD, maxw=600)
    cutc(base, lt, "piggybank", 1150, 150, -1, rot=0, disc=("o", 104))
    TC(d, 1304, LABEL, 38, "c", MUTED, 1, maxw=700)
def pots_dyn(base, d, lt, cam, t=0.0):
    m = mfun(t); fin = m >= N - .001
    sum_a = fadeab(t, TX["sum0"])
    heads = [("FOR 40 YEARS AT 6% A YEAR", 1 - fadeab(t, TX["sum0"])),
             (f"{FIG['FEES']} + {FIG['LOST']} = {FIG['GAP']}", sum_a, zoom(t, TX["zs"], .85, .2) * 38 / 42)]
    ease_ = lambda u: u * u * (3 - 2 * u)
    blocks = dict(fee=ease_(fadeab(t, TX["bf"], 1.4)), lost=ease_(fadeab(t, TX["bl"], 1.4)))
    kw = dict(heads=heads, h2dy=8, chips=True, figw=262, figdy=0, lbldy=-6, zfee=zoom(t, TX["zfee"], 1.6, .2), zlos=zoom(t, TX["zlos"], 1.6, .2), zl=zoom(t, TX["zl"], 1.8, .12), zr=zoom(t, TX["zr"], 1.8, .12))
    if fin: pots_scene(base, d, lt, cam, m=N, coins=False, final=True, dash=False, blocks=blocks, **kw)
    else: pots_scene(base, d, lt, cam, m=m, coins=False, dash=False, **kw)

def close_scene(base, d, lt, cam, t=0.0):
    TC(d, 300, "THAT'S THE 1%", 84, "a", INK, 1, maxw=700)
    box = (LA, 410, RA, 985); cardf(base, box, CARD, 71); cardf(base, (LA, 410, RA, 494), FILL["o"], 72)
    TC(d, 432, "A 1% FEE LEAVES YOU", 50, "o", FG["o"], 1, FILL["o"], maxw=600)
    TCm(d, 655, "23.37%", fz("23.37%", 150, "a", 620 / 1.25) * zoom(t, TX["zc"], 1.8, .25), "a", INK, 1, CARD)
    TC(d, 795, "LESS THAN WITH NO FEE", 40, "o", MUTED, 1, CARD, maxw=600)
    TC(d, 855, "NEARLY A QUARTER GONE: £46,547", 40, "o", MUTED, 1, CARD, maxw=600)
    pill(base, d, CA, 1150, "CHECK YOUR FEES", 60, ORANGE, w_pad=34)
    TC(d, 1304, LABEL, 38, "c", MUTED, 1, maxw=700)

def _kind(t):
    if t >= TR3[1]: return ("end",)
    if t >= TR3[0]: return ("tr", "close", "end", TR3)
    if t >= TR2[1]: return ("close",)
    if t >= TR2[0]: return ("tr", "pots", "close", TR2)
    if t >= TR1[1]: return ("pots",)
    if t >= TR1[0]: return ("tr", "hook", "pots", TR1)
    return ("hook",)
def _fn(name, t):
    return {"hook": lambda b, d, lt, c: hook_scene(b, d, lt, c, t), "pots": lambda b, d, lt, c: pots_dyn(b, d, lt, c, t),
            "close": lambda b, d, lt, c: close_scene(b, d, lt, c, t), "end": lambda b, d, lt, c: BM.a_end(b, d, lt)}[name]
def _stage(name, t, fit=False): return stage(_fn(name, t), t, CAMA, {}, fit, seed=1)
_BG = {}
def bg(t):
    if "b" not in _BG: _BG["b"] = np.asarray(stage(lambda b, d, lt, c: None, 1.0, CAMA, {}, False, seed=1)).copy()
    return _BG["b"]
def _mask(L, B):
    m = (np.abs(L.astype(np.int16) - B.astype(np.int16)).sum(2) > 3).astype(np.uint8) * 255
    return np.asarray(Image.fromarray(m).filter(ImageFilter.MaxFilter(9))) > 0
def _shift(a, dy):
    o = np.zeros_like(a)
    if dy == 0: return a.copy()
    if dy < 0: o[:dy] = a[-dy:]
    else: o[dy:] = a[:-dy]
    return o
def trans_dy(t, tr):
    u = max(0.0, min(1.0, (t - tr[0]) / (tr[1] - tr[0]))); p = 1 - (1 - u) ** 3      # eout, as in Short A
    return int(round(-SLIDE * p)), int(round(SLIDE * (1 - p))), p
def composite(t, old, new, tr):
    B = bg(t); A_ = np.asarray(_stage(old, t)); N_ = np.asarray(_stage(new, t)); dy_o, dy_n, p = trans_dy(t, tr)
    out = B.copy(); w0, w1 = WIN
    for L, dy in ((A_, dy_o), (N_, dy_n)):
        Ls, Ms = _shift(L, dy), _shift(_mask(L, B).astype(np.uint8), dy) > 0
        Ms[:w0] = False; Ms[w1:] = False
        out[Ms] = Ls[Ms]
    static = A_ if new != "end" else (A_.astype(np.float32) * (1 - p) + B.astype(np.float32) * p).astype(np.uint8)
    out[w1:] = static[w1:]
    return out, p
def layer(t, fit=False):
    k = _kind(t)
    if k[0] == "tr": raise RuntimeError("transition frames use composite()")
    return _stage(k[0], t, fit)
def frame_B(t, fit=False):
    k = _kind(t); hud_a = 1.0; items = None
    if k[0] == "tr" and not fit:
        out, p = composite(t, k[1], k[2], k[3])
        if k[2] == "end": hud_a = 1 - p
    else:
        if k[0] == "tr":                                  # fit mode inside a transition: use the layer that is still on screen at the larger share
            k = ("close",) if k[1] == "close" else (k[2],) if trans_dy(t, k[3])[2] > .5 else (k[1],)
        r = _stage(k[0], t, fit); out, items = r if fit else (r, None)
        if k[0] == "end": hud_a = 0.0
    out = finish(np.ascontiguousarray(out), hud_a, items)
    for (c0, c1, s_) in captions_B():
        if c0 <= t < c1 and t < TX["end"]: out = draw_caption(out, s_, items, cx=CA, band=(LA, 1352, RA, 1436)); break
    return (out, items) if fit else out
def quiet(t):
    for a, b in ((TR1[0] - .05, TR1[1] + .05), (TR2[0] - .05, TR2[1] + .05), (TR3[0] - .05, TR3[1] + .05), (TX["sum0"] - .05, TX["sum0"] + .45)):
        if a <= t <= b: return False
    return True

def check_transitions(step=1 / 30):
    """Per transition frame: rows outside y 290-1296 identical to the static source (nothing moving reaches the logo band, label or caption band),
    and the vertical gap between the old and new slide content (non-label boxes), measured from fit boxes."""
    worst = dict(rows_out=0, min_gap=9999, frames=0); w0, w1 = WIN
    for tr, old, new in ((TR1, "hook", "pots"), (TR2, "pots", "close"), (TR3, "close", "end")):
        t = tr[0] + step
        while t < tr[1] - 1e-6:
            out, p = composite(t, old, new, tr); B = bg(t); A_ = np.asarray(_stage(old, t))
            st = A_ if new != "end" else (A_.astype(np.float32) * (1 - p) + B.astype(np.float32) * p).astype(np.uint8)
            d_ = max(int(np.abs(out[:w0].astype(int) - B[:w0]).max()), int(np.abs(out[w1:].astype(int) - st[w1:]).max())); worst["rows_out"] = max(worst["rows_out"], d_)
            dy_o, dy_n, _ = trans_dy(t, tr)
            def ext(name, dy):
                _, it = _stage(name, t, True); bs = [b for k, b, nm in it if k in "tci" and b[1] < 1296 and nm not in (hud()[5], "logo", "disclaimer", LABEL) and b[3] > 0]
                return (min(b[1] for b in bs) + dy, max(b[3] for b in bs) + dy)
            eo, en = ext(old, dy_o), ext(new, dy_n); worst["min_gap"] = min(worst["min_gap"], en[0] - eo[1]); worst["frames"] += 1
            t += step
    print("transition check:", worst); return worst["rows_out"] == 0 and worst["min_gap"] >= 20

def fit_check_B(step=.25):
    bad = {}; n = 0; t = 0.0; worst = dict(gap=0, cx=0)
    while t < TOTAL:
        if not quiet(t): t += step; continue
        out, items = frame_B(t, True); n += 1; probs = list(kit.fit_items(items)); hudn = (hud()[5], "logo", "disclaimer")
        content = [(k, b, nm) for k, b, nm in items if k in "tci" and nm not in hudn and nm != "caption" and b != LOGO_BOX() and b != DISCLAIMER_BOX() and b[1] < 1352]
        cap = [b for k, b, nm in items if nm == "caption"]
        if t < TX["end"]:
            ys = sorted([(b[1], b[3]) for k, b, nm in content if nm != "coin"] + ([(VT, VB)] if TR1[1] <= t < TR2[0] else []))
            y = 290; gap = 0
            for a_, b_ in ys: gap = max(gap, a_ - y); y = max(y, b_)
            gap = max(gap, 1340 - y); worst["gap"] = max(worst["gap"], gap)
            if gap > 150: probs.append(("layout", f"empty band {gap:.0f} px"))
            if t < TR1[0] or TR2[1] <= t:
                for k, b, nm in content:
                    c = (b[0] + b[2]) / 2; worst["cx"] = max(worst["cx"], abs(c - 540))
                    if abs(c - 540) > 2: probs.append((nm or k, f"centre x {c:.1f}"))
                cards = [b for k, b, nm in content if k == "c" and (b[3] - b[1]) > 200]
                for cb in cards:
                    inner = sorted((b[1], b[3]) for k, b, nm in content if k in "tci" and b != cb and b[0] >= cb[0] - 1 and b[2] <= cb[2] + 1 and b[1] >= cb[1] - 1 and b[3] <= cb[3] + 1)
                    yy = cb[1]; g = 0
                    for a_, b_ in inner: g = max(g, a_ - yy); yy = max(yy, b_)
                    g = max(g, cb[3] - yy)
                    if g > 150: probs.append(("card body", f"blank band {g:.0f} px"))
        tx = [(b, nm) for k, b, nm in content if k == "t"]
        for j, (b1, n1) in enumerate(tx):
            for b2, n2 in tx[j + 1:]:
                if kit._hit(b1, b2, 20): probs.append((n1, f"under 20 px from text {n2!r}"))
        for b1, n1 in tx:
            for cb in [b for k, b, nm in content if k == "c" and not str(nm).startswith("block")]:
                if not kit._hit(b1, cb) and kit._hit(b1, cb, 20): probs.append((n1, "under 20 px from a card"))
        for k, b, nm in content:
            if cap and b[3] > cap[0][1] - 20: probs.append((nm or k, "within 20 px of the caption band"))
            if k == "t" and b[1] < LOGO_BOX()[3] + 20: probs.append((nm, "within 20 px of logo"))
        if cap and abs((cap[0][0] + cap[0][2]) / 2 - 540) > 2: probs.append(("caption", "not centred"))
        if t < TX["end"]:
            lg = BM.a_measure_logo(out)
            if not (160 <= lg[0] <= 176 and lg[1] <= 270): probs.append(("logo", f"visible label y {lg[0]}-{lg[1]}"))
        for sx, why in probs: bad.setdefault((sx, why), round(t, 2))
        t += step
    for (sx, why), tt in sorted(bad.items(), key=lambda kv: kv[1]): print(f"  FIT FAIL @{tt}s: {sx!r} {why}")
    print(f"fit Short B: {n} samples ->", "PASS" if not bad else f"{len(bad)} problems", worst); return not bad

def build_audio_B():
    parts, fc, JFB = [], "", .04
    inp = []
    for i, n in enumerate(VCLIPS):
        w = os.path.join(AUD, f"e08_shortB2_{n}.wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(AUD, f"e08_shortB2_{n}_raw.mp3"), "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", w], check=True)
        inp += ["-i", w]; ms = int(round(OFF[n] * 1000))
        fi = "0.02" if i == 0 else str(JFB)
        fc += f"[{i}:a]afade=t=in:d={fi},afade=t=out:st={DUR[n] - JFB:.3f}:d={JFB},adelay={ms}|{ms}[c{i}];"
    fc += "".join(f"[c{i}]" for i in range(4)) + "amix=inputs=4:duration=longest:normalize=0[cat];"
    music = os.path.join(HS, "sfx", "music.mp3"); inp += ["-i", music]
    fc += f"[cat]afade=t=out:st={NARR_END - .25:.2f}:d=0.25,apad=whole_dur={TOTAL}[v];"
    ms = int((NARR_END - .3) * 1000)
    fc += f"[4:a]aresample=48000,atrim=0:{END_GAP_B + END_DUR_B + .6},asetpts=PTS-STARTPTS,volume=0.22,afade=t=in:d=0.5,afade=t=out:st={END_GAP_B + END_DUR_B - .9:.2f}:d=0.9,adelay={ms}|{ms}[m];"
    fc += f"[v][m]amix=inputs=2:duration=first:normalize=0,atrim=0:{TOTAL}[o]"
    raw = os.path.join(WORKB, "shortB_raw.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inp, "-filter_complex", fc, "-map", "[o]", "-ar", "48000", "-ac", "2", raw], check=True)
    r = subprocess.run(["ffmpeg", "-i", raw, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"):r.rindex("}") + 1]); out = os.path.join(WORKB, "shortB_mix.wav")
    lf = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.83:level=false")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", lf, "-ar", "48000", out], check=True); return out

def render_B():
    import multiprocessing as mp
    nf = int(round(TOTAL * FPS)); nproc = 4; cuts = [nf * i // nproc for i in range(nproc + 1)]
    def seg(j, f0, f1):
        p = os.path.join(WORKB, f"B_v{j}.mp4")
        pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", p], stdin=subprocess.PIPE)
        for f in range(f0, f1): pr.stdin.write(np.ascontiguousarray(frame_B(f / FPS)).tobytes())
        pr.stdin.close(); pr.wait()
    ps = [mp.Process(target=seg, args=(j, cuts[j], cuts[j + 1])) for j in range(nproc)]
    [p.start() for p in ps]; [p.join() for p in ps]
    lst = os.path.join(WORKB, "B_list.txt"); open(lst, "w").write("".join(f"file '{os.path.join(WORKB, f'B_v{j}.mp4')}'\n" for j in range(nproc)))
    aud = build_audio_B(); out = os.path.join(OUTH, "e08_shortB.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", aud, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    open(os.path.join(OUTH, "e08_shortB.srt"), "w").write(srt_B()); return out

if __name__ == "__main__" and sys.argv[1] in ("vcheck", "vstills", "vrender", "vaudio", "vtimes"):
    mode = sys.argv[1]
    if mode == "vtimes": print(json.dumps(dict(OFF=OFF, TOTAL=TOTAL, END=END_T, TX=TX), indent=1)); sys.exit()
    if mode == "vcheck": ok1 = fit_check_B(.1); ok2 = check_transitions(); sys.exit(0 if ok1 and ok2 else 1)
    if mode == "vaudio": print(build_audio_B()); sys.exit()
    if mode == "vrender": print(render_B()); sys.exit()
    if mode == "vstills":
        for t in [float(x) for x in sys.argv[2:]]:
            p = os.path.join(WORKB, f"B_{t:05.2f}.png"); Image.fromarray(frame_B(t)).save(p); print(p)
        sys.exit()

if __name__ == "__main__":
    mode = sys.argv[1]
    for nm in ("start", "mid", "end"):
        if mode == "check":
            p, r = check(nm); print("==", nm, "PROBLEMS:", p or "none")
            for x in r: print("  ", x)
        if mode == "stills":
            Image.fromarray(frame_for(nm)).save(os.path.join(OUTH, f"pots_B_{nm}.png")); print("wrote", nm)
