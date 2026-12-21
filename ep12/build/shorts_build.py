"""E12 STANDALONE Short A (9:16, 1080x1920, 30 fps). Source: hub tab 'Script: E12 APR', section 5 (approved by Darran 21 Dec 2026), word for word.
Built on the E05 standalone Shorts code that passed QA. SHORTS-ONEFIRST-1: A only; B and C wait for QA and Darran's review of A.
One voice clip (3 credits), placed sentence by sentence. python3 shorts_build.py A plan|check|stills|mix|render  (render needs FF_GO=1)"""
import os, sys, json, math, re, subprocess
if os.environ.get("PYTHONHASHSEED") != "0" or os.environ.get("FF_ORIENT") != "v":
    os.environ["PYTHONHASHSEED"] = "0"; os.environ["FF_ORIENT"] = "v"; os.execv(sys.executable, [sys.executable] + sys.argv)
sys.dont_write_bytecode = True
BD = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(BD); sys.path.insert(0, BD)
import shorts_frames as SF                      # kit, Shorts HUD at the approved position (logo label y 168-230), label, end cards
from kit import *                               # noqa: F401,F403
import kit, shorts
import transitions as TRN
import figures as FG
import timing as TM                             # word-alignment method of the long video (applied to the new clips)
from PIL import Image, ImageDraw
import numpy as np

WHICH = (sys.argv[1:] or ["A"])[0].upper(); assert WHICH == "A", "B and C wait (SHORTS-ONEFIRST-1)"
SHD = os.path.join(EP, "shorts"); AUDS = os.path.join(SHD, "audio"); STD = os.path.join(SHD, "stills")
WORK = os.path.join(BD, "seg", "sa_short" + WHICH); os.makedirs(WORK, exist_ok=True)
OUTV = os.path.join(SHD, f"e12_short{WHICH}.mp4"); OUTS = os.path.join(SHD, f"e12_short{WHICH}.srt")
g = FG.gbp; CX = SF.CX; DISCLOSURE = SF.DISCLOSURE; LBL = SF.LBL
def run(a): return subprocess.run(a, capture_output=True, text=True)
def dur(f): return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).stdout)

# ---------------- figures, asserted ----------------
assert (FG.HOOK["start"], FG.HOOK["result"], g(FG.FEE), g(FG.P)) == ("4.9%", "6.6%", "£400", "£10,000")
NARR = {"A": "A loan advertised at four point nine per cent can really cost six point six. Here's why. Borrow ten thousand pounds over five years, and the lender adds a four hundred pound fee to the loan. The interest rate leaves that fee out. The APR, the annual percentage rate, counts it. So the interest rate is the price on the menu. The APR is the bill. To compare loans, compare the APRs. The full video shows what even APR misses."}
SENT = re.split(r"(?<=[.])\s+", NARR[WHICH]); assert not re.search(r"[0-9£%]", NARR[WHICH]) and len(NARR[WHICH].split()) == 80
KEYS = [f"{WHICH}{i + 1:02d}" for i in range(len(SENT))]
SCENE = [0, 0, 1, 1, 2, 3, 3, 3, 3]; assert len(SCENE) == len(SENT)
GAP = {1: .40, 3: .50, 6: .40, 7: .55, 8: .55}
def _norm(w): return re.sub(r"[^a-z0-9']", "", w.lower().replace("\u2019", "'"))
def _toks(s): return [_norm(w) for w in s.replace("-", " ").split() if _norm(w)]
def _sil(f, db, dmin):
    e = run(["ffmpeg", "-hide_banner", "-i", f, "-af", f"silencedetect=noise={db}dB:d={dmin}", "-f", "null", "-"]).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", e)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", e)]
    d = dur(f); return d, list(zip(st, en + [d] * (len(st) - len(en))))
FULLF = os.path.join(AUDS, "A_full.mp3"); D_, SIL = _sil(FULLF, -45, .05); D38, S38 = _sil(FULLF, -38, .18)
TM.TEXT["A"] = NARR["A"]; TM.PROBE["A"] = dict(dur=D38, sil=S38); TM.AUD["A"] = D38; WS, TSS = TM._align("A"); assert WS == _toks(NARR["A"])
IDX = [0]
for t_ in SENT: IDX.append(IDX[-1] + len(_toks(t_)))
CUTS = [(0.0, SIL[0][1] if SIL[0][0] < .02 else 0.0)]                      # (end of the sound before, start of the sound after) at each sentence join
for i in range(1, len(SENT)): CUTS.append(min((s for s in SIL if s[1] - s[0] >= .15), key=lambda s: abs(s[1] - TSS[IDX[i]])))
assert all(abs(c[1] - TSS[IDX[i]]) < .25 for i, c in enumerate(CUTS) if i), [(round(c[1], 2), round(TSS[IDX[i]], 2)) for i, c in enumerate(CUTS)]
END_ = SIL[-1][0] if SIL[-1][1] >= D_ - .06 else D_
SEGS = []
for i, (k, txt) in enumerate(zip(KEYS, SENT)):
    ss = CUTS[i][1]; se = CUTS[i + 1][0] if i + 1 < len(SENT) else END_
    SEGS.append(dict(key=k, file=FULLF, text=txt, a=max(0.0, ss - .05), b=min(D_, se + .10), ss=ss, se=se, words=list(zip(WS[IDX[i]:IDX[i + 1]], TSS[IDX[i]:IDX[i + 1]]))))

# ---------------- timeline (SHORTS-4: every slide starts DWELL after the last spoken sound) ----------------
T0, TR_, DWELL, LEADIN, ECD = .10, .40, 1.00, .10, 4.0
OFF, BEATS_T, TRANS = [], [0.0], []; prev_end = None
for i, s in enumerate(SEGS):
    if i == 0: first = T0
    elif SCENE[i] != SCENE[i - 1]:
        st_ = round(prev_end + DWELL, 3); TRANS.append(dict(last_word_end=prev_end, slide_start=st_, slide_end=st_ + TR_)); BEATS_T.append(round(st_ + TR_, 3)); first = st_ + TR_ + LEADIN
    else: first = prev_end + GAP.get(i, .35)
    OFF.append(round(first - (s["ss"] - s["a"]), 3)); prev_end = first + (s["se"] - s["ss"])
st_ = round(prev_end + DWELL, 3); TRANS.append(dict(last_word_end=prev_end, slide_start=st_, slide_end=st_ + TR_)); T_END = round(st_ + TR_, 3)
BEATS_T.append(T_END); TOTAL = round(T_END + ECD, 2)
for i, tr in enumerate(TRANS):
    j = [n for n in range(1, len(SEGS)) if SCENE[n] != SCENE[n - 1]]
    tr["next_first_word"] = (OFF[j[i]] + SEGS[j[i]]["ss"] - SEGS[j[i]]["a"]) if i < len(j) else None; tr["dwell"] = round(tr["slide_start"] - tr["last_word_end"], 3)
    assert tr["dwell"] >= .99
def cue(phrase, nth=1, end=False):
    """Short time at which `phrase` starts (end=True: ends) being spoken."""
    ph = _toks(phrase); c = 0
    for i, s in enumerate(SEGS):
        ws = [w for w, _ in s["words"]]
        for j in range(len(ws) - len(ph) + 1):
            if ws[j:j + len(ph)] == ph:
                c += 1
                if c == nth:
                    if not end: return OFF[i] + max(s["words"][j][1], s["ss"]) - s["a"]
                    jj = j + len(ph); return OFF[i] + ((s["words"][jj][1] if jj < len(ws) else s["se"]) - s["a"])
    raise KeyError(phrase)

# ---------------- captions: one line, Oswald 40, at most 620 px; text word for word ----------------
CAP_BAND = (210, 1352, 870, 1436); CAPW = 620; _CF = font("o", 40)
NOBREAK = {"a", "an", "the", "of", "to", "in", "on", "and", "about", "point", "per", "two", "three", "five", "one", "hundred", "thousand",
           "ten", "twenty", "fifty", "ninety", "seven", "fourteen", "half", "then", "weekly", "still", "how", "what", "that's", "is", "than", "grow", "so", "any"}
def _cap_chunks(words):
    """Caption lines: as few as fit 620 px, broken at a comma where possible, never after a word that leads into a figure or phrase
    (so 'two point five three per cent' or 'fourteen pounds eighteen' are never split), and no one-word line."""
    best = {len(words): (0.0, None)}
    for i in range(len(words) - 1, -1, -1):
        cands = []
        for j in range(i + 1, len(words) + 1):
            ln = " ".join(words[i:j])
            if _CF.getlength(ln) > CAPW: break
            last = words[j - 1].lower().strip(",.:"); nb = last in NOBREAK or any(p_ in NOBREAK for p_ in last.split("-"))
            nb = nb or (j < len(words) and words[j].lower().strip(",.:") in ("eighteen", "point", "fifty-three", "fifty", "forty-one", "twenty-eight"))
            pen = 0.0 if j == len(words) or words[j - 1][-1] in ",.:" else (6.0 if nb else 1.0)
            if j - i == 1 and len(words) > 1: pen += 8
            elif j - i == 2 and len(words) > 4: pen += 2.5
            cands.append((best[j][0] + 1 + pen + .002 * (CAPW - _CF.getlength(ln)), j))
        best[i] = min(cands)
    out, i = [], 0
    while i < len(words): j = best[i][1]; out.append(words[i:j]); i = j
    return out
CAPROWS = []
for i, s in enumerate(SEGS):
    raw = s["text"].split(); tok_start = []; j = 0
    for w in raw: tok_start.append(j); j += len([p for p in w.replace("-", " ").split() if _norm(p)])
    k = 0
    for c in _cap_chunks(raw):
        t0 = OFF[i] + max(s["words"][tok_start[k]][1], s["ss"]) - s["a"]; k += len(c)
        t1 = OFF[i] + (s["words"][tok_start[k]][1] - s["a"] if k < len(raw) else s["b"] - s["a"]) - .02
        CAPROWS.append([round(max(0, t0 - .05), 3), round(t1, 3), " ".join(c)])
for i in range(len(CAPROWS) - 1):
    a_, b_ = CAPROWS[i], CAPROWS[i + 1]
    a_[1] = (b_[0] if b_[0] - a_[1] < .5 else min(a_[1], b_[0] - .02)) if WHICH != "A" else min(max(a_[1], b_[0] - .02) if b_[0] - a_[1] < .5 else a_[1], b_[0] - .02)
    # B/C (21 Dec, from A's QA): a cue ends exactly where the next begins at a join, so the caption pill never blinks; A keeps its approved timing
assert " ".join(r[2] for r in CAPROWS) == NARR[WHICH], "captions differ from the narration"
for r in CAPROWS: assert _CF.getlength(r[2]) <= CAPW and not re.search(r"%", r[2]), r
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

# ---------------- drawing helpers ----------------
def bump(t, t0, dd=.6): u = clamp((t - t0) / dd); return math.sin(math.pi * u) ** 2 if 0 < u < 1 else 0.0
def hop(lt, hops): [appear(lt, x, .3, "pop") for x in hops]; return -16 * sum(bump(lt, x) for x in hops)
PILL = {"Example": ((255, 214, 170), INK)}
def pill(base, d, lt, x, y, txt, t0, size=28):
    """Small paper tag naming what a figure is (approved 'Example' tag). (x, y) = left end, vertical centre."""
    a = fa(lt, t0, .3)
    if a <= .03: return
    w = tw(txt, size, "sb") + 34; h = 52; fill, fg = PILL[txt]; appear(lt, t0, .3, "pop")
    paste(base, panel_sprite(int(w * S), int(h * S), fill, 7, False, .2), X(x) - PAD, X(y - h / 2) - PAD, a)
    rec("c", (x, y - h / 2, x + w, y + h / 2), "pill"); T(d, x + w / 2, y, txt, size, "sb", fg, "mm", a, fill)
def pic(base, lt, name, x, y, size, t0, hops=(), disc=("k", 110), rot=4, scale=1.0, duo=True):
    """Library or drawn picture as a cut-out sticker (kit cut_sprite), centred on (x, y). Returns its box."""
    appear(lt, t0, .4, "pop" if t0 > 0 else None)
    if lt < t0: return None
    e = back(clamp((lt - t0) / .4)) if t0 > -1 else 1.0; h = hop(lt, hops)
    sp, bb = cut_sprite(name, int(size), rot, duo, (disc[0], int(disc[1])) if disc else None, False); k = max(.05, e * scale)
    box = (x + bb[0] * k, y + h + bb[1] * k, x + bb[2] * k, y + h + bb[3] * k); rot_paste(base, sp, x, y + h, 0, k); rec("i", box, name); return box
def arrow_v(d, x, y0, y1, p, col, w=9):
    """Hand-drawn vertical arrow (marker) from y0 to y1 (head at y1). Graphic, recorded as 'g'."""
    if p <= .01: return
    stroke(d, [(x, y0), (x + 3, (y0 + y1) / 2), (x, y1)], clamp(p / .7), col, w, 21, .8)
    if p > .7:
        L = 30 * clamp((p - .7) / .3); s_ = 1 if y1 > y0 else -1
        for sg in (-1, 1): stroke(d, [(x, y1), (x + sg * L * .8, y1 - s_ * L)], 1, col, w, 22, .3)
    rec("g", (x - 30, min(y0, y1), x + 30, max(y0, y1)), "arrow")
def item_w(it):
    k = it["k"]
    if k == "pill": return tw(it["s"], 28, "sb") + 34
    if k == "tag": return tw(it["s"], it["size"], it.get("f", "o")) + 2 * 22 + 8
    w = tw(it["s"], it["size"], it["f"])
    return w + (70 if it.get("arrow") else 0)
def item_h(it):
    if it["k"] == "pill": return 52
    if it["k"] == "tag": return shorts.cap(it.get("f", "o"), it["size"])[1] + 2 * 15 + 6
    return shorts.cap(it["f"], it["size"])[1] if it["f"] != "c" else it["size"] * .98        # Caveat: room for its descenders
def draw_items(base, d, lt, tx, yc, items, gapy=16, al="l", show=None):
    """Text block, vertically centred on yc; al 'l': left-aligned at tx, 'm': every item centred on x tx. Items appear at their cue t."""
    hs = [item_h(it) for it in items]; y = yc - (sum(hs) + gapy * (len(hs) - 1)) / 2
    for n_, (it, h) in enumerate(zip(items, hs)):
        if show is not None and not show[n_]: y += h + gapy; continue
        t0 = it["t"]; a = fa(lt, t0, .3); w_ = item_w(it); xl = tx if al == "l" else tx - w_ / 2
        if it["k"] == "pill": pill(base, d, lt, xl, y + h / 2, it["s"], t0)
        elif it["k"] == "tag": tag(base, lt, xl + w_ / 2 - (4 if al == "l" else 0), y + h / 2, it["s"], it["size"], t0, it["fill"], it.get("fg", INK), 0, it.get("f", "o"), "pop", (22, 15))
        elif a > .03:
            appear(lt, t0, .3, it.get("snd", "pop")); wt_ = tw(it["s"], it["size"], it["f"])
            if it.get("hk"): hl(d, xl - 6, y + h * .02, xl + wt_ + 6, y + h * 1.1, mix(CARD, HLC[it["hk"]], .95), appear(lt, t0 + .35, .45, "marker"))
            shorts.TB(d, xl, y, it["s"], it["size"], it["f"], it.get("col", INK), "l", a, CARD, dy=10 * (1 - a))
            if it.get("ul"): underline(d, xl, xl + wt_, y + h + 6, appear(lt, it["ul"], .45, "marker"), ORANGE, 5)
            if it.get("arrow"):
                ax = xl + wt_ + 40; up = it["arrow"] == "up"
                arrow_v(d, ax, y + h if up else y, y if up else y + h, appear(lt, t0 + .25, .45, "marker"), DGREEN if up else ORANGE)
        y += h + gapy
def items_h(items, gapy=16): return sum(item_h(it) for it in items) + gapy * (len(items) - 1)
def stackrow(base, d, lt, y, name, s0, s1, disc, rot, t_go, items, hops=(), shrink=None, gp=None, y0=None, cap=True):
    """A picture fills the row, centred, from the scene's first frame; at t_go it shrinks and rises while the text block lands under
    it, every line centred on x 540. y = the row's centre."""
    gp = gp or (46 if items[0]["k"] in ("pill", "tag") else 26)
    s00 = s0; dsc = lambda sz: (disc[0], int(disc[1] * sz / s00)) if disc else None
    _, bb1 = cut_sprite(name, int(s1), rot, True, dsc(s1), False); _, bb0 = cut_sprite(name, int(s0), rot, True, dsc(s0), False)
    th = items_h(items); h1 = bb1[3] - bb1[1]; top = y - (h1 + gp + th) / 2
    lim = min(h1 + gp + th, 1226 - top)                                                # the row height, and >= 44 px above the label
    if cap: s0 = max(s0, 520); _, bb0 = cut_sprite(name, int(s0), rot, True, dsc(s0), False)
    if cap and bb0[3] - bb0[1] > lim:
        s0 = s0 * lim / (bb0[3] - bb0[1]); _, bb0 = cut_sprite(name, int(s0), rot, True, dsc(s0), False)
    t_cue = t_go; ts_ = max([b for b in BEATS_T[:-1] if b <= t_go] or [0.0])
    if t_go - .45 < ts_ + .05: t_go = ts_ - .01                 # cue within 0.5 s of the scene's first frame: the row is landed from that frame
    u = ease((lt - (t_go - .45)) / .4); appear(lt, t_go - .45, .4, "slide" if t_go > ts_ else None); sz = s0 + (s1 - s0) * u
    yc0, yc1 = (top - bb0[1] if y0 is None else y0 - (bb0[1] + bb0[3]) / 2), top - bb1[1]; yc0 = min(yc0, 1226 - bb0[3])   # big picture from the row top
    sc = 1.0 if not shrink else 1 - (1 - shrink[1]) * ease((lt - shrink[0]) / .5)
    pb = pic(base, lt, name, CX, yc0 + (yc1 - yc0) * u, sz, -2, hops, dsc(sz) if disc else None, rot, sc)
    # Round 2 FIX 1: the text lands DURING the move, line by line from the bottom, as soon as the rising picture is clear of it
    # (20 px for text, 40 px for a tag or pill), so no frame of the move leaves an empty band.
    hs_, ty = [item_h(it) for it in items], top + h1 + gp; show, its = [], []
    for it, h_ in zip(items, hs_):
        early = it["t"] <= t_cue + .15; clr = 40.5 if it["k"] in ("pill", "tag") else 21
        ok = u > .01 and pb is not None and pb[3] + clr <= ty
        if early: show.append(ok or u >= .999); its.append(dict(it, t=(t_go - .2) if lt > 9000 else min(t_go - .2, lt - 1)))
        else: show.append(u >= .999); its.append(dict(it, t=it["t"] - .06))
        ty += h_ + 16
    draw_items(base, d, lt, CX, top + h1 + gp + th / 2, its, al="m", show=show)
    return top, top + h1 + gp + th
MOVES = []
Y0R, Y1R, GAPR = 326, 1240, 42
def fitrows(rows, fixed=(), y0=Y0R, y1=Y1R, gap=GAPR):
    """Round 2 FIX 1: size every row's landed picture with one common factor so the rows (plus any fixed blocks) fill y0..y1 with
    40 px between them; returns the rows with s1 set and the row centres (in the order rows + fixed)."""
    hs = lambda k: [row_h(r[0], r[2] * k, r[1], r[3], r[4], r[6]) for r in rows] + list(fixed)
    lo, hi = .3, 3.0
    for _ in range(30):
        k = (lo + hi) / 2
        if sum(hs(k)) + gap * (len(rows) + len(fixed) - 1) > y1 - y0: hi = k
        else: lo = k
    k = lo; out = [tuple(r[:1]) + (max(r[1], r[2] * k), r[2] * k) + tuple(r[3:]) for r in rows]
    return out, spread(hs(k), y0, y1)
def row_h(name, s1, s0, disc, rot, items, gp=None):
    gp = gp or (46 if items[0]["k"] in ("pill", "tag") else 26)
    _, bb1 = cut_sprite(name, int(s1), rot, True, (disc[0], int(disc[1] * s1 / s0)) if disc else None, False); return bb1[3] - bb1[1] + gp + items_h(items)
def spread(hs, y0=318, y1=1242):
    """Row centres for rows of heights hs: the first row starts at y0, the last ends at y1, equal gaps between rows (round 2: no
    empty margin above the first row or below the last, so a row's text can land during its picture's move without a band)."""
    gap = (y1 - y0 - sum(hs)) / max(1, len(hs) - 1); out = []; y = y0
    for h in hs: out.append(y + h / 2); y += h + gap
    return out if len(hs) > 1 else [(y0 + y1) / 2]
def slotrow(base, d, lt, y, name, s0, s1, disc, rot, t_go, items, hops=(), gap=None, shrink=None, sprite_y=0):
    """A picture fills the row, centred, from the scene's first frame; at t_go it slides left and shrinks while the text block
    lands beside it. Picture + text are one block centred on x 540 (asserted). shrink=(t, k): the picture shrinks to k at t."""
    gap = gap or (52 if any(it["k"] in ("pill", "tag") for it in items) else 40)
    _, bb1 = cut_sprite(name, int(s1), rot, True, (disc[0], int(disc[1] * s1 / s0)) if disc else None, False); wp = bb1[2] - bb1[0]
    wt = max(item_w(it) for it in items); total = wp + gap + wt; left = CX - total / 2; x1 = left - bb1[0]; tx = left + wp + gap
    u = ease((lt - (t_go - .45)) / .45); appear(lt, t_go - .45, .45, "slide"); x = CX + (x1 - CX) * u; sz = s0 + (s1 - s0) * u
    sc = 1.0 if not shrink else 1 - (1 - shrink[1]) * ease((lt - shrink[0]) / .5)
    pic(base, lt, name, x, y + sprite_y, sz, -2, hops, (disc[0], disc[1] * sz / s0) if disc else None, rot, sc)
    if u > .5: draw_items(base, d, lt, tx, y, items)
    if u >= .999: rec("b", (left, y - 60, left + total, y + 60), "row " + name)
    elif u <= .001: rec("b", (CX - 1, y - 1, CX + 1, y + 1), "row picture " + name)
    return tx
def card(base, lt, box, t0=-2, seed=31, tape=True):
    panel(base, lt, box, t0, CARD, seed=seed)
    if tape: shorts.tape(base, CX, box[1], 1.0)
    rec("b", box, "card")

# ---------------- scenes ----------------
from PIL import ImageDraw as _ID
def _icon(kind):
    """Menu and bill pictures, drawn in code, as house cut-outs."""
    im = Image.new("RGBA", (600, 700)); q = _ID.Draw(im); k = (20, 26, 40, 255); c = (246, 242, 232, 255); m = (120, 126, 140, 255)
    if kind == "menu":
        q.rounded_rectangle([70, 40, 530, 660], 26, fill=(58, 66, 86, 255)); q.rounded_rectangle([110, 80, 490, 620], 12, fill=c)
        q.ellipse([240, 120, 360, 240], outline=k, width=16); q.ellipse([274, 154, 326, 206], fill=m)
        for y in (300, 370, 440, 510): q.rounded_rectangle([160, y, 350, y + 18], 9, fill=k); q.rounded_rectangle([400, y, 445, y + 18], 9, fill=m)
    else:
        z = [(110, 40), (490, 40), (490, 640)] + [(490 - 38 * i, 640 - (34 if i % 2 else 0)) for i in range(1, 11)]; q.polygon(z, fill=c)
        q.rounded_rectangle([170, 95, 430, 135], 12, fill=k)
        for y in (200, 265, 330): q.rounded_rectangle([160, y, 330, y + 18], 9, fill=m); q.rounded_rectangle([385, y, 440, y + 18], 9, fill=m)
        q.rectangle([160, 400, 440, 408], fill=k); q.rounded_rectangle([160, 440, 290, 490], 12, fill=k); q.rounded_rectangle([330, 440, 440, 490], 12, fill=k)
    return im
_oa = V._asset
V._asset = lambda n: _icon(n) if n in ("menu", "bill") else _oa(n)
def zoom(lt, t, k=.16): return 1 + k * ease((lt - t) / .35) * (1 - ease((lt - t - 1.3) / .45))
LOW, HIGH = float(FG.HOOK["start"][:-1]), float(FG.HOOK["result"][:-1])
def rows_bg(d, box):
    for yy in range(int(box[1]) + 60, int(box[3]) - 20, 56): d.line([X(box[0] + 18), X(yy), X(box[2] - 18), X(yy)], fill=mix(CARD, (200, 220, 240), .5), width=2)
def a1(base, d, lt, cam):
    """Frame one: the headline figure with its label, and a bar at 4.9%. At 1.0 s the £400 fee block slides on top: 6.6% (to scale)."""
    shorts.blob(base, cam, "blobO", 300, 1150, .12); card(base, lt, (140, 300, 940, 1245), seed=33)
    shorts.TB(d, CX, 346, FG.HOOK["start"] + " LOAN,", 84, "a", MUTED, "m", 1, CARD); z = 1 + .05 * bump(lt, T_A66, .9)
    ch = shorts.cap("a", 122)[1]; w = tw("REALLY " + FG.HOOK["result"], 122, "a"); hl(d, CX + w / 2 - tw(FG.HOOK["result"], 122, "a") - 8, 484 - 6, CX + w / 2 + 8, 484 + ch + 12, mix(CARD, HLC["o"], .95), appear(lt, T_A66 + .1, .45, "marker"))
    T(d, CX, 484 + ch / 2, "REALLY " + FG.HOOK["result"], 122 * z, "a", INK, "mm", 1, CARD)
    shorts.TB(d, CX, 661, "TRUE YEARLY COST (APR)", 50, "o", INK, "m", 1, CARD)
    y1, h, bw = 1212, 480, 400; hl_ = h * LOW / HIGH; hf = h - hl_; x0, x1 = CX - bw / 2, CX + bw / 2
    u = ease((lt - 1.0) / .35); appear(lt, 1.0, .35, "slide"); ty = y1 - hl_                                         # flush join, one outline
    d.rectangle([X(x0), X(ty), X(x1), X(y1)], fill=(190, 194, 200)); T(d, CX, (ty + y1) / 2, FG.HOOK["start"], 130, "a", INK, "mm", 1, (190, 194, 200))
    if u > 0:
        fx = 200 * (1 - u); d.rectangle([X(x0 + fx), X(ty - hf), X(x1 + fx), X(ty)], fill=ORANGE); T(d, CX + fx, ty - hf / 2, "£400 FEE", 84, "a", INK, "mm", u, ORANGE)
        d.rectangle([X(x0 + fx), X(ty - hf), X(x1 + fx), X(ty)], outline=INK, width=int(4 * S))
    d.rectangle([X(x0), X(ty), X(x1), X(y1)], outline=INK, width=int(4 * S)); rec("g", (x0, ty - hf if u >= 1 else ty, x1, y1), "bar"); rec("b", (x0, ty, x1, y1), "bar"); SF.label(base, d, lt)
def a2(base, d, lt, cam):
    """The example loan, then the myth crossed out."""
    shorts.blob(base, cam, "blobK", 760, 1150, .12); card(base, lt, (140, 300, 940, 800), seed=35)
    z = zoom(lt, T_AP, .06); T(d, CX, 384, g(FG.P) + " · 5 YEARS", 88 * z, "a", INK, "mm", 1, CARD); rec("b", (200, 360, 880, 444), "loan")
    m_ = ease((lt - T_AFEE + .42) / .32); k = 1 - .34 * m_; appear(lt, T_AFEE - .42, .32, "slide")                   # the coins shrink out of the way and the fee lands above them
    cy_ = 640 + 38 * m_; pb = pic(base, lt, "coins", CX, cy_, 270, -2, (), ("k", 152), 4, scale=k)
    if lt > 9000 or (m_ > .01 and pb[1] >= 483 + 41 * .75 + 41):
        u = clamp((lt - T_AFEE + .30) / .3) if lt < 9000 else 1; appear(lt, T_AFEE - .14, .3, "pop"); kk = (.72 + .28 * ease(u)); w = tw("+ £400 FEE", 62, "a") + 60; bx = (CX - w * kk / 2, 483 - 41 * kk, CX + w * kk / 2, 483 + 41 * kk)
        paste(base, panel_sprite(int(w * kk * S), int(82 * kk * S), ORANGE, 7, False, .2), X(bx[0]) - PAD, X(bx[1]) - PAD, min(1, u * 3)); rec("c", bx, "fee"); T(d, CX, 483, "+ £400 FEE", 62 * kk, "a", INK, "mm", max(.05, min(1, u * 3)), ORANGE)
    card(base, lt, (140, 850, 940, 1250), seed=36, tape=False); tag(base, lt, CX, 922, "MYTH", 54, -2, ORANGE, INK, 0, "a", None, (22, 12))
    dim = ease((lt - T_AOUT) / .5)
    for i, s_ in enumerate(("THE RATE", "IS THE PRICE")):
        y = 1000 + i * 122; shorts.TB(d, CX, y, s_, 108, "a", mix(INK, LIGHT, dim * .55), "m", 1, CARD); hh = shorts.cap("a", 108)[1]; w = tw(s_, 108, "a")
        stroke(d, [(CX - w / 2 - 14, y + hh * .56), (CX, y + hh * .44), (CX + w / 2 + 14, y + hh * .52)], appear(lt, T_AOUT + i * .18, .3, "marker" if i == 0 else None), ORANGE, 11, 30 + i, 1.6)
    SF.label(base, d, lt)
def a3(base, d, lt, cam):
    """The bill card: rate, fee as a solid orange block, APR total."""
    shorts.blob(base, cam, "blobO", 300, 1150, .12); box = (140, 300, 940, 1250); card(base, lt, box, seed=37)
    for i, s_ in enumerate(("THE APR", "IS THE BILL")): shorts.TB(d, CX, 340 + 112 * i, s_, 98, "a", INK, "m", 1, CARD)
    for i, (l, v, t) in enumerate((("Interest rate", FG.HOOK["start"], -2), ("+ Fee", g(FG.FEE), -2))):
        y = 660 + 150 * i; u = 1.0 if t < 0 else fa(lt, t, .3); appear(lt, t, .3, "slide" if t > 0 else None)
        if u <= .03: continue
        fill = (222, 224, 228); bx = (190, y - 62, 890, y + 62); d.rectangle([X(bx[0]), X(bx[1]), X(bx[2]), X(bx[3])], fill=fill); rec("g", bx, "row")
        if i:                                                       # the fee is grey (left out) until the APR counts it: orange sweeps across
            q = ease((lt - T_AFILL) / .8); appear(lt, T_AFILL, .8, "slide"); fill = mix(fill, ORANGE, q)
            if q > .01: d.rectangle([X(bx[0]), X(bx[1]), X(bx[0] + 700 * q), X(bx[3])], fill=ORANGE)
        T(d, 222, y, l, 56, "o", INK, "lm", u, fill); T(d, 858, y, v, 92, "a", INK, "rm", u, fill)
    d.line([X(190), X(906), X(890), X(906)], fill=INK, width=int(5 * S)); rec("b", (190, 600, 890, 910), "bill rows")
    z = 1 + .14 * ease((lt - T_ACNT) / .35); appear(lt, T_ACNT, .35, "chime"); w = tw("APR " + FG.HOOK["result"], 146, "a")
    hl(d, CX - w * 1.14 / 2 - 8, 1072 - 84, CX + w * 1.14 / 2 + 8, 1072 + 90, mix(CARD, HLC["o"], .95), appear(lt, T_ACNT + .25, .45, "marker"))
    T(d, CX, 1072, "APR " + FG.HOOK["result"], 146 * z, "a", INK, "mm", 1, CARD); rec("b", (CX - 200, 1000, CX + 200, 1140), "apr"); SF.label(base, d, lt)
def a4(base, d, lt, cam):
    """Closing card: RATE = MENU, APR = BILL, each landing as it is spoken."""
    shorts.blob(base, cam, "blobK", 760, 1150, .12)
    for i, (nm, s_, t, dk) in enumerate((("menu", "RATE = MENU", T_AMENU, "k"), ("bill", "APR = BILL", T_ABILL, "o"))):
        y0 = 300 + 472 * i; card(base, lt, (140, y0, 940, y0 + 460), seed=41 + i, tape=i == 0); ty = y0 + 61
        m_ = ease((lt - t + .42) / .32); appear(lt, t - .42, .32, "slide"); pb = pic(base, lt, nm, CX, y0 + 232 + 53 * m_, 356, -2, (T_ACMP + .1, T_AEP) if i else (), (dk, 190), 4 if i else -4, scale=1 - .24 * m_)
        ok = lt > 9000 or (m_ > .01 and pb[1] >= ty + 32 + 22.3); a = 1.0 if lt > 9000 else (max(.05, fa(lt, t - .32, .3)) if ok else 0.0); appear(lt, t - .12, .3, "pop")
        z = (.85 + .15 * ease(a)) * (1 + .05 * bump(lt, t + .3, 1.2)) * (1 + .05 * bump(lt, T_ACMP, 1.2) if i else 1); w = tw(s_, 92, "a")
        if i: hl(d, CX - w / 2 - 14, ty - 45, CX + w / 2 + 14, ty + 47, mix(CARD, HLC["o"], .95), appear(lt, T_ACMP + .1, .45, "marker"))
        if a > .03: T(d, CX, ty, s_, 92 * z, "a", INK, "mm", a, CARD)
    SF.label(base, d, lt)
T_A66, T_AP, T_AFEE, T_AOUT, T_ACNT, T_AFILL = cue("six point six"), cue("ten thousand pounds"), cue("four hundred pound fee"), cue("leaves that fee out"), cue("counts it"), cue("annual percentage rate")
T_AMENU, T_ABILL, T_ACMP, T_AEP = cue("the price on the menu"), cue("the apr is the bill"), cue("compare the aprs"), cue("the full video")
BEATS = [a1, a2, a3, a4]
CUES = [("frame one", 0.0, None), ("fee block lands (first change)", 1.0, None), ("6.6% highlighted", T_A66, "six point six"), ("loan", T_AP, "ten thousand pounds"), ("+ £400 FEE", T_AFEE, "four hundred pound fee"),
        ("myth crossed out", T_AOUT, "leaves that fee out"), ("fee row fills orange", T_AFILL, "annual percentage rate"), ("APR 6.6%", T_ACNT, "counts it"), ("RATE = MENU", T_AMENU, "the price on the menu"), ("APR = BILL", T_ABILL, "the apr is the bill"), ("compare APRs", T_ACMP, "compare the aprs")]
CENTRED = {"TRUE YEARLY COST (APR)", "THE RATE", "IS THE PRICE", "THE APR", "IS THE BILL", "RATE = MENU", "APR = BILL", LBL}
assert len(BEATS) == len(BEATS_T) - 1
TITLE, FULLV = "APR vs Interest Rate: Why the 4.9% Loan Costs More Than the 5.9% One", "Full video on the channel"
def EC(base, d, lt, cam):
    panel(base, lt, (130, 300, 950, 1330), -2, CARD, seed=55); y = 372
    for s_ in wrap(TITLE, 68, "o", 660): shorts.TB(d, CX, y, s_, 68, "o", INK, "m", 1, CARD); y += 90
    tag(base, lt, CX, y + 62, FULLV, 50, -2, ORANGE, INK, 0, "o", None, (30, 20)); y += 168
    d.line([X(200), X(y), X(880), X(y)], fill=mix(CARD, LIGHT, .9), width=int(3 * S)); y += 44
    for s_ in wrap(DISCLOSURE, 40, "sb", 640): shorts.TB(d, CX, y, s_, 40, "sb", INK, "m", 1, CARD); y += 58
    SF.label(base, d, lt, 1262)
CAM = SF.CAM
def stage_at(i, t, fit=False):
    fn = EC if i == len(BEATS) else BEATS[i]; lt = 5.0 if i == len(BEATS) else t
    cam = kit.cam_at(CAM, (5.0 if i == len(BEATS) else t), 10) if i in (0, len(BEATS)) else (MX, MY, 1.0)   # sway: scene 1 only (accepted)
    return stage(fn, lt, cam, None, fit)
def frame(t, fit=False, captions=True):
    starts = BEATS_T[:-1] + [T_END]; i = max(j for j, s in enumerate(starts) if t >= s or j == 0)
    nxt = starts[i + 1] if i + 1 < len(starts) else None
    if nxt is not None and t >= nxt - TR_:
        p = (t - (nxt - TR_)) / TR_; A_ = stage_at(i, t); B_ = stage_at(i + 1, nxt)
        out = np.ascontiguousarray(TRN.paper_slide(A_, B_, p, (0, 1) if i % 2 == 0 else (1, 0))); items = [] if fit else None
    else:
        r = stage_at(i, t, fit); out, items = (r if fit else (r, None))
    out = kit.finish(out, 1.0, items); s = caption_at(t) if captions else None
    if s: out = draw_caption(out, s, items)
    return (out, items) if fit else out
def in_transition(t): return any(s0 - TR_ <= t < s0 for s0 in BEATS_T[1:])

# ---------------- checks ----------------
def band2(items):
    """Largest vertical gap (y 290-1340) with no text, picture or drawn graphic (bars, envelope, arrows). Cards are not content."""
    hud = kit.hud(); bs = [b for k, b, n in items if k in "tig" and n not in ("logo", "disclaimer", hud[5]) and b[3] > 290 and b[1] < 1340]
    ys = sorted((max(290, b[1]), min(1340, b[3])) for b in bs); gap = 0; cur = 290; at = 290
    for y0, y1 in ys:
        if y0 - cur > gap: gap, at = y0 - cur, cur
        cur = max(cur, y1)
    if 1340 - cur > gap: gap, at = 1340 - cur, cur
    return round(gap), round(at)
def blocks(items):
    out = {}
    for k, b, n in items:
        if k == "b" or (k in "ti" and n in CENTRED): out[n if k == "b" else ("text " if k == "t" else "picture ") + n] = round((b[0] + b[2]) / 2, 1)
    return out
def _dist(a, b): dx = max(b[0] - a[2], a[0] - b[2], 0); dy = max(b[1] - a[3], a[1] - b[3], 0); return math.hypot(dx, dy)
def margins(items, mg):
    hudt = kit.hud()[5]; cards = [b for k, b, n in items if k == "c" and n not in ("logo", "disclaimer", "caption")]
    texts = [b for k, b, n in items if k == "t" and n != hudt and b[1] < 1340]; pics = [b for k, b, n in items if k == "i"]
    for tb in texts:
        for c in cards:
            if kit._inside(tb, c, 0): mg["text_in_card"] = min(mg.get("text_in_card", 1e9), tb[0] - c[0], tb[1] - c[1], c[2] - tb[2], c[3] - tb[3])
        for pb in pics: mg["picture_to_text"] = min(mg.get("picture_to_text", 1e9), _dist(tb, pb))
        mg["text_x_range"] = [min(mg.get("text_x_range", [1e9, 0])[0], tb[0]), max(mg.get("text_x_range", [1e9, 0])[1], tb[2])]
    for pb in pics:
        for c in cards:
            if not kit._inside(pb, c, 0): mg["picture_to_card_outside"] = min(mg.get("picture_to_card_outside", 1e9), _dist(pb, c))
def checks(step=float(os.environ.get("FF_STEP", ".1"))):
    bad = {}; n = 0; gaps, txts, cen, s1, mv, mg = [], set(), {}, {}, [], {}
    for t in [round(i * step, 3) for i in range(int(TOTAL / step) + 1) if i * step < TOTAL]:
        out, items = frame(t, True); n += 1
        for s_, why in kit.fit_items(items): bad.setdefault((s_, why), round(t, 2))
        if not in_transition(t): margins(items, mg)
        txts |= {s_ for k_, b_, s_ in items if k_ == "t" and s_}
        if in_transition(t) or t >= T_END: continue
        gaps.append(band2(items) + (round(t, 2),))
        tgt = s1 if t < BEATS_T[1] - TR_ else cen
        for k_, v in blocks(items).items(): lo, hi = tgt.get(k_, (v, v)); tgt[k_] = (min(lo, v), max(hi, v))
    off = {k_: v for k_, v in cen.items() if abs(v[0] - CX) > 2 or abs(v[1] - CX) > 2}
    lo = min(v[0] for v in s1.values()); hi = max(v[1] for v in s1.values())
    return dict(samples=n, problems=[f"{s_!r} {why} @{tt}s" for (s_, why), tt in sorted(bad.items(), key=lambda kv: kv[1])],
                largest_empty_band_px=max(gaps), band_inside_picture_moves_px=max(mv) if mv else None, block_centres_after_scene1=cen, blocks_off_540_by_more_than_2px=off,
                min_margins_px={k_: (round(v, 1) if not isinstance(v, list) else [round(x, 1) for x in v]) for k_, v in mg.items()}, scene1_sway_block_centres=s1, scene1_sway_range_px=[lo, hi], texts=sorted(txts))
ALLOWED = {"General information, not financial advice", LBL, "4.9% LOAN,", "REALLY 6.6%", "TRUE YEARLY COST (APR)", "4.9%", "£400 FEE", "£10,000 · 5 YEARS", "+ £400 FEE", "MYTH", "THE RATE", "IS THE PRICE",
           "THE APR", "IS THE BILL", "Interest rate", "+ Fee", "£400", "APR 6.6%", "RATE = MENU", "APR = BILL", FULLV}
def unlisted(texts):
    caps = {r[2] for r in CAPROWS}; nx = " ".join(wrap(TITLE, 68, "o", 660)); ds = " ".join(SF.wrap(DISCLOSURE, 40, "sb", 640))
    return [s_ for s_ in texts if s_ not in ALLOWED and s_ not in caps and s_ not in nx and s_ not in ds]
def pacing():
    """Times at which something new lands (cues, slides) and the longest spell with nothing new (end card excluded)."""
    V.COLLECT = []
    for fn in BEATS: base = Image.new("RGB", (CW, CH), PAPER); fn(base, ImageDraw.Draw(base), 9999.0, (MX, MY, 1))
    ev = sorted({round(e[0], 2) for e in V.COLLECT if 0 <= e[0] < T_END} | {round(x, 2) for x in BEATS_T[1:-1]}); V.COLLECT = None
    pts = [0.0] + ev + [T_END]; gaps = [(round(b - a, 2), a) for a, b in zip(pts, pts[1:])]; return ev, max(gaps)
def pacing_table():
    return [dict(transition=f"scene {i + 1} -> {'end card' if i == len(TRANS) - 1 else 'scene ' + str(i + 2)}", last_word_end=round(tr["last_word_end"], 3),
                 slide_start=round(tr["slide_start"], 3), slide_end=round(tr["slide_end"], 3), planned_dwell_s=tr["dwell"],
                 next_first_word=round(tr["next_first_word"], 3) if tr["next_first_word"] else None) for i, tr in enumerate(TRANS)]
# ---------------- audio ----------------
KIT_DIR = os.environ.get("FF_KIT", os.path.join(os.path.dirname(EP), "house-style"))
VOL = dict(whoosh=.5, pop=.40, ticks=.4, chime=.55, marker=.5, slide=.45)
def sfx_events():
    ev = []
    for i, fn in enumerate(BEATS):
        V.COLLECT = []; base = Image.new("RGB", (CW, CH), PAPER); fn(base, ImageDraw.Draw(base), 9999.0, (MX, MY, 1))
        a_, b_ = BEATS_T[i], BEATS_T[i + 1]; ev += [(t0, nm, dd) for t0, nm, dd in V.COLLECT if nm in VOL and a_ - .05 <= t0 < b_ - .3]
    V.COLLECT = None; ev += [(s0 - TR_ * .55, "whoosh", 0) for s0 in BEATS_T[1:]]; ev.sort(); out = []
    for e in ev:
        if not any(e[1] == o[1] and abs(e[0] - o[0]) < dict(marker=.5, slide=.4).get(e[1], .25) for o in out): out.append(e)
    return out
def seg_loudness(f, a, b):
    e = run(["ffmpeg", "-hide_banner", "-nostats", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", f, "-af", "ebur128", "-f", "null", "-"]).stderr
    return float(re.search(r"I:\s+(-?[0-9.]+) LUFS", e[e.rindex("Summary:"):]).group(1))
def _voice_inputs(layout="stereo"):
    lev = [seg_loudness(s["file"], s["a"], s["b"]) for s in SEGS]; ins, filt, lab = [], [], []
    for i, s in enumerate(SEGS):
        ins += ["-ss", f"{s['a']:.3f}", "-to", f"{s['b']:.3f}", "-i", s["file"]]; ms = int(round(OFF[i] * 1000)); L = s["b"] - s["a"]
        filt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts={layout},volume={-20.0 - lev[i]:.2f}dB,afade=t=in:d=0.03,afade=t=out:st={L - .05:.3f}:d=0.05,adelay={ms}|{ms}[c{i}]".replace(f"|{ms}[", "[" if layout == "mono" else f"|{ms}[")); lab.append(f"[c{i}]")
    return lev, ins, filt, lab
def mix_audio():
    hs = os.path.join(KIT_DIR, "sfx"); sd = WORK
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{hs}/whoosh.mp3", "-af", "atrim=0.08:0.62,asetpts=PTS-STARTPTS,atempo=1.9,highpass=f=2400,lowpass=f=9000,afade=t=in:d=0.03,afade=t=out:st=0.16:d=0.12,volume=1.6", f"{sd}/marker.wav"])
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{hs}/whoosh.mp3", "-af", "atempo=0.7,highpass=f=300,lowpass=f=1500,afade=t=in:d=0.08,afade=t=out:st=0.5:d=0.5,volume=1.2", f"{sd}/slide.wav"])
    src = lambda nm: f"{sd}/{nm}.wav" if nm in ("marker", "slide") else f"{hs}/{nm}.mp3"
    ev = sfx_events(); ins, filt, lab = [], [], []
    for j, (tt, nm, dd) in enumerate(ev):
        ins += ["-i", src(nm)]; ms = int(max(0, tt) * 1000)
        filt.append(f"[{j}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={ms}|{ms},volume={VOL[nm]}[s{j}]"); lab.append(f"[s{j}]")
    filt.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0,apad=whole_dur={TOTAL:.2f}[out]"); open(f"{sd}/sfx_filter.txt", "w").write(";".join(filt))
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex_script", f"{sd}/sfx_filter.txt", "-map", "[out]", "-t", f"{TOTAL:.2f}", f"{sd}/sfx.wav"])
    lev, ins, filt, lab = _voice_inputs(); n = len(SEGS); ins += ["-stream_loop", "-1", "-i", f"{hs}/music.mp3", "-i", f"{sd}/sfx.wav"]
    base_f = list(filt)
    filt.append("".join(lab) + f"amix=inputs={n}:normalize=0,apad=whole_dur={TOTAL:.2f},asplit=2[v1][v2]")
    music = f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{TOTAL:.2f},asetpts=PTS-STARTPTS,volume=0.12,afade=t=in:d=1,afade=t=out:st={TOTAL - 1.2:.2f}:d=1.2[m]"
    filt += [music, "[m][v2]sidechaincompress=threshold=0.02:ratio=10:attack=30:release=600[duck]", f"[v1][duck][{n + 1}:a]amix=inputs=3:normalize=0,atrim=0:{TOTAL:.2f}[o]"]
    raw = f"{sd}/premix.wav"; subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(filt), "-map", "[o]", "-ar", "48000", raw])
    nf = base_f + ["".join(lab) + f"amix=inputs={n}:normalize=0,apad=whole_dur={TOTAL:.2f},anull[v2]", music,
                   "[m][v2]sidechaincompress=threshold=0.02:ratio=10:attack=30:release=600[duck]", f"[duck][{n + 1}:a]amix=inputs=2:normalize=0,atrim=0:{TOTAL:.2f}[o]"]
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(nf), "-map", "[o]", "-ar", "48000", f"{sd}/nonvoice_premix.wav"])
    e = run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"]).stderr
    m = json.loads(e[e.rindex("{"):e.rindex("}") + 1])
    ln = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    fin = f"{sd}/final.wav"; LIM = .79 if WHICH in "AB" else .77     # C (21 Dec): ~0.2 dB more limiter headroom so the AAC true peak stays under -1.8
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", f"{ln},aresample=192000,alimiter=limit={LIM}:attack=1:release=60:level=false,aresample=48000", "-ar", "48000", fin])
    e = run(["ffmpeg", "-hide_banner", "-nostats", "-i", fin, "-filter_complex", "ebur128=peak=true", "-f", "null", "-"]).stderr; tail = e[e.rindex("Summary:"):]
    from collections import Counter
    return fin, dict(effects=len(ev), by_kind=dict(Counter(x[1] for x in ev)), voice_segment_LUFS_before=[round(x, 1) for x in lev], voice_level_LUFS=-20.0,
                     mix_loudness_LUFS=float(re.search(r"I:\s+(-?[0-9.]+) LUFS", tail).group(1)), mix_true_peak_dBTP=float(re.search(r"Peak:\s+(-?[0-9.]+) dBFS", tail).group(1)))
def voice_stem():
    lev, ins, filt, lab = _voice_inputs("mono")
    filt.append("".join(lab) + f"amix=inputs={len(SEGS)}:normalize=0,apad=whole_dur={TOTAL:.2f}[o]"); out = os.path.join(WORK, "voice_stem.wav")
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(filt), "-map", "[o]", "-t", f"{TOTAL:.2f}", out]); return out
def _rd(p):
    import wave
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16 if w.getsampwidth() == 2 else np.int32).astype(np.float64)
    a /= (32768 if w.getsampwidth() == 2 else 2 ** 31); return a.reshape(-1, w.getnchannels()).mean(axis=1)
def _last_sound(env, tt, before, db): v = np.where((tt < before) & (env > db))[0]; return float(tt[v[-1]] + .01)
def dwell_measured():
    """SHORTS-4 measured two ways: (1) on the placed voice stem; (2) on the MIXED track (final.wav): music and effects rebuilt without the
    voice and subtracted (limiter delay found by cross-correlation), last voice sound above -50 dB / -45 dB before each slide."""
    st = _rd(voice_stem()); hop_ = 480
    def env(x): k = len(x) // hop_; return 20 * np.log10(np.sqrt((x[:k * hop_].reshape(k, hop_) ** 2).mean(axis=1)) + 1e-12), np.arange(k) * hop_ / 48000
    es, ts_ = env(st); mix = _rd(os.path.join(WORK, "final.wav")); pre = _rd(os.path.join(WORK, "premix.wav")); nv = _rd(os.path.join(WORK, "nonvoice_premix.wav"))
    N = 2 ** int(math.ceil(math.log2(len(mix) + len(pre)))); c = np.fft.irfft(np.fft.rfft(mix, N) * np.conj(np.fft.rfft(pre, N))); lag = int(np.argmax(np.abs(c))); lag = lag if lag < N // 2 else lag - N
    mx = mix[lag:] if lag > 0 else mix; m = min(len(mx), len(pre), len(nv)); mx, pre, nv = mx[:m], pre[:m], nv[:m]
    gn = float(np.dot(mx, pre) / np.dot(pre, pre)); res = mx - gn * nv; em, tm = env(res); fit_res = float(np.sqrt(((mx - gn * pre) ** 2).mean()) / np.sqrt((mx ** 2).mean()))
    rows = []
    for p in pacing_table():
        ss = p["slide_start"]; r = dict(transition=p["transition"], slide_start=ss)
        for nm, e_, t_ in (("voice_stem", es, ts_), ("mixed_track", em, tm)):
            for db in (-50, -45): ls = _last_sound(e_, t_, ss, db); r[f"{nm}_last_sound_{-db}dB"] = round(ls, 3); r[f"{nm}_dwell_{-db}dB"] = round(ss - ls, 3)
        rows.append(r)
    w = st; steps = []
    for i, x in enumerate(SEGS):
        for tt in (OFF[i], OFF[i] + x["b"] - x["a"]):
            j = int(tt * 48000); seg = w[max(0, j - 960): j + 960]; steps.append(round(float(np.abs(np.diff(seg)).max()) if len(seg) > 2 else 0.0, 4))
    return dict(rows=rows, master_lag_samples=lag, premix_fit_residual=round(fit_res, 4), join_max_sample_step=max(steps))

# ---------------- stills ----------------
def still_times():
    st = {"f1_t0.0": 0.0, "f1_t1.0": 1.0, "f1_t1.5": 1.5, "f1_t3.0": 3.0}
    for i, tr in enumerate(TRANS):
        st[f"slide{i + 1}_before"] = round(tr["slide_start"] - 1 / 30, 3); st[f"slide{i + 1}_after"] = round(tr["slide_end"] + 1 / 30, 3)
    t = 4.0
    while t < T_END - .2:
        if not in_transition(t): st[f"mid_{t:04.1f}"] = round(t, 2)
        t += 2.0
    for n_, tc, _ in CUES:
        if tc > 1.6: st["cue_" + re.sub(r"[^A-Za-z0-9]+", "_", n_)[:30].strip("_")] = round(tc + .75, 2)
    st["endcard"] = round(T_END + 1.0, 2); return dict(sorted(st.items(), key=lambda kv: kv[1]))
def stills():
    os.makedirs(STD, exist_ok=True); st = still_times(); rows_ = []
    for n_, t in st.items():
        fr, items = frame(t, True); pth = os.path.join(STD, f"e12_short{WHICH}_t{t:05.2f}s_{n_}.jpg"); Image.fromarray(frame(t)).save(pth, quality=92)
        rows_.append(dict(still=os.path.basename(pth), t=t, fit_problems=len(kit.fit_items(items)), empty_band_px=band2(items)[0] if not in_transition(t) and t < T_END else None,
                          block_centres=blocks(items) if not in_transition(t) and t < T_END else None))
    ims = [Image.open(os.path.join(STD, r["still"])).resize((216, 384), Image.LANCZOS) for r in rows_]; cols = 8; rr = (len(ims) + cols - 1) // cols
    sh = Image.new("RGB", (216 * cols, 384 * rr), INK); dd = ImageDraw.Draw(sh)
    for j, im in enumerate(ims): sh.paste(im, (216 * (j % cols), 384 * (j // cols))); dd.text((216 * (j % cols) + 4, 384 * (j // cols) + 3), f"{rows_[j]['t']:.2f}s", fill=(255, 60, 60))
    sh.save(os.path.join(STD, f"e12_short{WHICH}_sheet.jpg"), quality=86); return rows_
def plan():
    return dict(total_s=TOTAL, end_card_s=ECD, scenes_start=BEATS_T, segments=[dict(key=s["key"], src=f"{s['a']:.2f}-{s['b']:.2f}", at=round(OFF[i], 3),
                first_sound=round(OFF[i] + s["ss"] - s["a"], 3), last_sound=round(OFF[i] + s["se"] - s["a"], 3), text=s["text"]) for i, s in enumerate(SEGS)],
                cues=[(n, round(t_, 2), w_ and round(cue(w_), 2)) for n, t_, w_ in CUES], captions=[[a_, b_, s_] for a_, b_, s_ in CAPROWS] + [[T_END, TOTAL, DISCLOSURE]],
                logo_box=[round(x, 1) for x in kit.hud()[2]])
def _chunk(args):
    j, f0, f1 = args; p_ = os.path.join(WORK, f"v{j:02d}.mp4")
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-threads", "1", "-pix_fmt", "yuv420p", p_], stdin=subprocess.PIPE)
    for f in range(f0, f1): pr.stdin.write(np.ascontiguousarray(frame(f / FPS)).tobytes())
    pr.stdin.close(); assert pr.wait() == 0; return p_
def ts(x): ms = int(round(x * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
def srt():
    rows = [(a_, b_, s_) for a_, b_, s_ in CAPROWS] + [(T_END, TOTAL, DISCLOSURE)]
    open(OUTS, "w").write("\n".join(f"{i}\n{ts(a_)} --> {ts(b_)}\n{s_}\n" for i, (a_, b_, s_) in enumerate(rows, 1)))
    txt = re.sub(r"\s+", " ", " ".join(b.split("\n", 2)[2] for b in open(OUTS).read().strip().split("\n\n"))); assert txt == NARR[WHICH] + " " + DISCLOSURE; return len(rows)

if __name__ == "__main__":
    m = (sys.argv[2:] or ["plan"])[0]
    if m == "plan": print(json.dumps(plan(), indent=1, ensure_ascii=False))
    elif m == "peek":
        ts_ = [float(x) for x in sys.argv[3:]]; ims = [Image.fromarray(frame(t)).resize((360, 640), Image.LANCZOS) for t in ts_]
        sh = Image.new("RGB", (360 * len(ims), 640)); [sh.paste(im, (360 * j, 0)) for j, im in enumerate(ims)]; sh.save(f"/tmp/peek{WHICH}.jpg", quality=85); print(f"/tmp/peek{WHICH}.jpg")
    elif m == "boxes":
        for t in [float(x) for x in sys.argv[3:]]:
            _, items = frame(t, True); print(t, [(k, [round(v) for v in b], n) for k, b, n in items if k in "ctig" and n not in ("logo", "disclaimer", "caption")]); print(kit.fit_items(items), band2(items))
    elif m == "check":
        c = checks(); ev, mx = pacing(); c["unlisted_texts"] = unlisted(c.pop("texts")); c["longest_spell_without_development_s"] = mx
        print(json.dumps({k: v for k, v in c.items() if k not in ("block_centres_after_scene1", "scene1_sway_block_centres")}, ensure_ascii=False, indent=1))
    elif m == "stills":
        rows_ = stills(); c = checks(); ev, mx = pacing(); c["unlisted_texts"] = unlisted(c.pop("texts"))
        fin, mrep = mix_audio(); dm = dwell_measured()
        lo, hi = c["scene1_sway_range_px"]; assert 530 <= lo and hi <= 550, (lo, hi)
        assert not c["problems"] and not c["blocks_off_540_by_more_than_2px"] and c["largest_empty_band_px"][0] <= 150 and not c["unlisted_texts"], c
        assert all(r["mixed_track_dwell_50dB"] >= .8 and r["voice_stem_dwell_50dB"] >= .8 for r in dm["rows"]), dm
        rep = dict(short=WHICH, total_s=TOTAL, end_card_s=ECD, scenes_start=BEATS_T, pacing_SHORTS4_planned=pacing_table(), pacing_SHORTS4_measured=dm,
                   mix=mrep, checks_every_0_1s=c, longest_spell_without_development_s=mx, stills=rows_, plan=plan())
        json.dump(rep, open(os.path.join(STD, f"e12_short{WHICH}_stills_checks.json"), "w"), indent=1, ensure_ascii=False)
        print(json.dumps(dict(total=TOTAL, pacing=[{k: v for k, v in r.items() if "dwell" in k or k == "transition"} for r in dm["rows"]], band=c["largest_empty_band_px"],
                              sway=c["scene1_sway_range_px"], margins=c["min_margins_px"], moves=c["band_inside_picture_moves_px"], logo=[round(x, 1) for x in kit.hud()[2]], samples=c["samples"], spell=mx, loud=mrep["mix_loudness_LUFS"], tp=mrep["mix_true_peak_dBTP"],
                              ring=rep.get("ring_clearance")), ensure_ascii=False))
    elif m == "render":
        assert os.environ.get("FF_GO") == "1", "STOP: stills first. Render only after QA passes the stills and the coordinator sends a GO (FF_GO=1)."
        c = checks(); assert not c["problems"] and c["largest_empty_band_px"][0] <= 150, c
        from multiprocessing import Pool
        nf = int(round(TOTAL * FPS)); NC = 6; parts = [(j, nf * j // NC, nf * (j + 1) // NC) for j in range(NC)]
        with Pool(3) as pool: segs = pool.map(_chunk, parts, chunksize=1)
        lst = os.path.join(WORK, "list.txt"); open(lst, "w").write("".join(f"file '{x}'\n" for x in segs))
        silent = os.path.join(WORK, "silent.mp4"); subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent])
        fin, mrep = mix_audio(); n = srt(); tmp = OUTV[:-4] + ".tmp.mp4"
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", fin, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                            "-ar", "48000", "-t", f"{TOTAL:.2f}", "-movflags", "+faststart", tmp])
        assert r.returncode == 0; os.replace(tmp, OUTV); print(json.dumps(dict(out=OUTV, captions=n, mix=mrep)))
