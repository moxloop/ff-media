"""E05 Shorts A, B, C: first-frame stills (0.0, 1.0, 3.0 s) and end-card stills, 1080x1920, from the kit's Shorts components.
Stage 2 stills only (no voice or render yet). python3 shorts_frames.py  -> ../shorts/stills/ + checks printed."""
import os, sys, math
if os.environ.get("PYTHONHASHSEED") != "0" or os.environ.get("FF_ORIENT") != "v":
    os.environ["PYTHONHASHSEED"] = "0"; os.environ["FF_ORIENT"] = "v"; os.execv(sys.executable, [sys.executable] + sys.argv)
sys.dont_write_bytecode = True
BD = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(BD)
KIT = os.environ.get("FF_KIT", os.path.join(os.path.dirname(EP), "house-style")); sys.path.insert(0, os.path.join(KIT, "components")); sys.path.insert(0, BD)
from kit import *
import kit, shorts
import figures as FG
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
OUT = os.path.join(EP, "shorts", "stills"); os.makedirs(OUT, exist_ok=True)
g = FG.gbp
DISCLOSURE = "The narration is an AI-generated voice. General information only, not financial advice."
_kit_asset = V._asset
def _asset(name):
    p = os.path.join(EP, "assets", name + ".png"); return Image.open(p).convert("RGBA") if os.path.exists(p) else _kit_asset(name)
V._asset = _asset

def thick_ring(base, box, p, col=ORANGE, w=22, strength=.72, gap=(40, 40, 46, 46)):
    """CIRCLE-1 marker ring (same as the long video): 22 px, translucent multiply, open ends."""
    if p <= .01: return
    x0, y0, x1, y1 = box; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; rx, ry = (x1 - x0) / 2 + gap[0], (y1 - y0) / 2 + gap[2]; raw = []
    for i in range(2001):
        u = i / 2000; a = math.radians(-55 - 340 * u); k = 1 + .045 * u; c, s_ = math.cos(a), math.sin(a)
        raw.append((cx + rx * k * math.copysign(abs(c) ** .5, c), cy + ry * (k if s_ < 0 else 1) * math.copysign(abs(s_) ** .5, s_) - 4 * u))
    pts = [raw[0]]; acc = 0.0
    for p0, p1 in zip(raw, raw[1:]):
        L = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); t = 4 - acc
        while t <= L: pts.append((p0[0] + (p1[0] - p0[0]) * t / L, p0[1] + (p1[1] - p0[1]) * t / L)); t += 4
        acc = (acc + L) % 4 if L < 4 - acc else L - (t - 4)
    full = pts; pts = pts[:max(2, int(len(pts) * clamp(p)))]; pad = w + 6
    xs = [q[0] for q in pts]; ys = [q[1] for q in pts]; bx0, by0, bx1, by1 = int(X(min(xs) - pad)), int(X(min(ys) - pad)), int(X(max(xs) + pad)), int(X(max(ys) + pad))
    m = Image.new("L", (bx1 - bx0, by1 - by0), 0); dm = ImageDraw.Draw(m)
    for i, (x, y) in enumerate(pts):
        u = i / max(1, len(full) - 1); r = w / 2 * S * (1 + .12 * math.sin(i * .37)) * max(.35, min(1, u / .04, (1 - u) / .08 + .25))
        dm.ellipse([X(x) - bx0 - r, X(y) - by0 - r, X(x) - bx0 + r, X(y) - by0 + r], fill=255)
    a = np.asarray(m.filter(ImageFilter.GaussianBlur(1.0)), np.float32)[:, :, None] / 255 * strength
    reg = np.asarray(base.crop((bx0, by0, bx1, by1)), np.float32); tint = np.array(col, np.float32)[None, None, :] / 255
    base.paste(Image.fromarray((reg * (1 - a + a * tint)).astype(np.uint8)), (bx0, by0))

# ---- QA round 1 (stage 2): HUD at the approved Shorts position (Learnings row 188, 30 Nov: logo y 168-232), layouts centred on x 540,
# the safe area filled from frame one, the standard label on every Short by 3.0 s and on the end card.
def _move_hud():
    lg, ds, lbox, dbox, tbox, txt = kit.hud(); dy = 168 - lbox[1]; ddy = (168 + (lbox[3] - lbox[1]) / 2) - (dbox[1] + dbox[3]) / 2
    kit._HUD = ((lg[0], int(lg[1] + dy), lg[2], lg[3]), (ds[0], int(ds[1] + ddy), ds[2], ds[3]), (lbox[0], lbox[1] + dy, lbox[2], lbox[3] + dy),
                (dbox[0], dbox[1] + ddy, dbox[2], dbox[3] + ddy), (tbox[0], tbox[1] + ddy, tbox[2], tbox[3] + ddy), txt)
_move_hud()
def _label_top():
    """Top y (frame px) of the visible dark ink label of the logo (the tape and shadow above it excluded)."""
    lg = kit.hud()[0]; rgb, al = lg[2], lg[3][:, :, 0]; ink = (al > .6) & (rgb.sum(axis=2) < 150)
    return lg[1] + int(np.argmax(ink.sum(axis=1) > 40))
def _fix_label_y(target=168):
    """Producer 15 Dec 2026 (Shorts self-check): Learnings row 188 puts the visible logo label at y 168-232 (as the approved E08, E22 and
    E10 Shorts). _move_hud put the HUD box top (tape included) at 168, which left the visible label at y 194-256; move the HUD up so the
    label itself starts at y 168. The disclaimer moves with it and stays centred on the logo's line."""
    dy = target - _label_top(); lg, ds, lbox, dbox, tbox, txt = kit.hud()
    kit._HUD = ((lg[0], lg[1] + dy, lg[2], lg[3]), (ds[0], ds[1] + dy, ds[2], ds[3]), (lbox[0], lbox[1] + dy, lbox[2], lbox[3] + dy),
                (dbox[0], dbox[1] + dy, dbox[2], dbox[3] + dy), (tbox[0], tbox[1] + dy, tbox[2], tbox[3] + dy), txt)
_fix_label_y()
CX = 540; LBL = "Example figures, not today's rates"
def label(base, d, lt, y=1294, t0=-2):
    a = fa(lt, t0, .3)
    if a <= .03: return
    w = tw(LBL, 28, "sb") + 36; box = (CX - w / 2, y - 24, CX + w / 2, y + 24)
    paste(base, panel_sprite(int(w * S), int(48 * S), CARD, 79), X(box[0]) - PAD, X(box[1]) - PAD, a); rec("c", box, "label")
    T(d, CX, y, LBL, 28, "sb", MUTED, "mm", a, CARD)
def mover(base, lt, name, p0, p1, t0, dur=.5, disc=("k", 110), rot=4):
    """A picture on screen from frame one that slides and shrinks out of the way when the first change lands. p = (x, y, size)."""
    u = ease((lt - t0) / dur); x, y, sz = (p0[i] + (p1[i] - p0[i]) * u for i in range(3)); appear(lt, t0, dur, "slide")
    sp, bb = cut_sprite(name, int(p0[2]), rot, True, (disc[0], int(disc[1])), False); k = sz / p0[2]
    rot_paste(base, sp, x, y, 0, k); rec("i", (x + bb[0] * k, y + bb[1] * k, x + bb[2] * k, y + bb[3] * k), name)
def stamp_v(base, lt, text, cx, cy, t0, size=78, col=BROWN, rot=-6):
    appear(lt, t0, .2, "pop")
    if lt < t0: return
    while size > 50 and tw(text, size, "a") + 88 > 470: size -= 4
    u = clamp((lt - t0) / .16); sc = 1 + .28 * (1 - eout(u)); b = rot_paste(base, shorts._stamp_sprite(text, size, col, rot), cx, cy, 0, sc, min(1, .35 + u)); rec("t", b, text)
# ---- Short A: frame one "£9,101" with its label; at 1.0 s the stamp "BALANCE: £12,838"
def short_a(base, d, lt, cam):
    shorts.blob(base, cam, "blobK", 760, 1100, .12)
    panel(base, lt, (130, 300, 950, 770), -2, CARD, seed=17)
    shorts.TB(d, CX, 340, "WHAT " + g(FG.P) + " IN SAVINGS", 46, "o", MUTED, "m", 1, CARD, maxw=660)
    shorts.TB(d, CX, 402, "BUYS AFTER 10 YEARS", 46, "o", MUTED, "m", 1, CARD, maxw=660)
    shorts.fig(d, lt, CX, 490, g(FG.BUYS[10]), 210, -2, INK, "m", CARD, maxw=660, snd=False)
    mover(base, lt, "coins", (CX, 985, 330), (745, 1140, 150), .55, .4)
    stamp_v(base, lt, "BALANCE: " + g(FG.BAL[10]), CX, 905, 1.0)
    label(base, d, lt)
# ---- Short B: frame one "£97 SHORT" + "AFTER A YEAR OF INTEREST"; at 1.0 s the row "Interest earned / £253"; headline at 1.6, ring 1.9
B_FIG = {}
def short_b(base, d, lt, cam):
    shorts.blob(base, cam, "blobO", 300, 1150, .12)
    shorts.head(d, lt, 300, (("EARNED " + g(FG.INT1) + ", STILL", None),), 80, 1.3, x=CX, maxw=660)
    bx = shorts.fig(d, lt, CX, 436, g(FG.SHORT1) + " SHORT", 200, -2, INK, "m", maxw=600, snd=False); B_FIG["box"] = bx
    thick_ring(base, bx, appear(lt, 1.9, .6, "marker"), gap=(44, 44, 38, 38))
    shorts.TB(d, CX, 690, "AFTER A YEAR OF INTEREST", 52, "o", INK, "m", 1, maxw=660)
    mover(base, lt, "calculator", (CX, 930, 300), (720, 950, 190), 1.0)
    tag(base, lt, 360, 820, (("Interest earned", 36, "o"), (g(FG.INT1), 60, "a")), 0, 1.0, CARD, INK, -2, "o", "pop", (24, 12))
    shorts.notes(d, lt, 360, 950, ("short of where", "you started"), 56, 2.3, INK, al="m", maxw=330)
    label(base, d, lt, 1186)
# ---- Short C: frame one the myth; at 1.0 s the myth is crossed out and £14.18 drops in
def short_c(base, d, lt, cam):
    shorts.blob(base, cam, "blobO", 760, 1150, .12)
    box = (130, 300, 950, 700); panel(base, lt, box, -2, CARD, seed=14)
    shorts.TB(d, 170, 336, "PEOPLE SAY", 42, "o", MUTED, "l", 1, CARD)
    y = 414; dim = ease((lt - 1.3) / .5)
    for i, s_ in enumerate(("A £20 NOTE IS", "ALWAYS WORTH £20")):
        shorts.TB(d, 170, y, s_, 92, "a", mix(INK, LIGHT, dim * .8), "l", 1, CARD); ct, ch = shorts.cap("a", 92)
        stroke(d, [(160, y + ch * .56), (170 + tw(s_, 92, "a") / 2, y + ch * .44), (182 + tw(s_, 92, "a"), y + ch * .52)], appear(lt, 1.0 + i * .16, .3, "marker" if i == 0 else None), ORANGE, 10, 30 + i, 1.6)
        y += ch * 1.34
    tag(base, lt, 770, 340, "MYTH", 56, -2, ORANGE, INK, -7, "a", None, (20, 12))
    # Darran 15 Dec 2026 09:00: the £14.18 block (tag, line, figure, note) centred on x 540, as the other Shorts; coins move to the right of the note.
    mover(base, lt, "coins", (CX, 975, 330), (825, 1165, 110), 1.0, .25)
    tag(base, lt, CX, 772, "10 YEARS LATER", 50, 1.1, ORANGE, INK, 3, "a", "pop", (24, 12))
    kline(d, lt, CX, 820, [("WHAT IT BUYS, IN TODAY'S MONEY", 1.15, INK, None)], shorts.fz("WHAT IT BUYS, IN TODAY'S MONEY", 54, "a", 520), "a", "m")
    shorts.fig(d, lt, CX, 900, g(FG.NOTE, 2), 190, 1.25, INK, "m", maxw=480, hk="o", snd=True)
    shorts.notes(d, lt, CX, 1110, "at 3.5% a year", 54, 2.3, MUTED, al="m", maxw=440)
    label(base, d, lt)
NEXT = {"A": "Next: the one sum that checks any account", "B": "Next: what ten years of this does", "C": "Next: can a savings rate keep up?"}
def end_card(key):
    def fn(base, d, lt, cam):
        panel(base, lt, (130, 300, 950, 1330), -2, CARD, seed=55)
        y = 420
        for s_ in wrap(NEXT[key], 70, "o", 640): shorts.TB(d, CX, y, s_, 70, "o", INK, "m", 1, CARD); y += 92
        d.line([X(200), X(y + 40), X(880), X(y + 40)], fill=mix(CARD, LIGHT, .9), width=int(3 * S)); y += 110
        for s_ in wrap(DISCLOSURE, 40, "sb", 640): shorts.TB(d, CX, y, s_, 40, "sb", INK, "m", 1, CARD); y += 60
        label(base, d, lt, 1230)
    return fn
CAM = [(0, MX, MY, 1.0), (10, MX, MY, 1.0)]
def band(items):
    """Largest vertical gap with no card, text or picture inside the safe area (y 290-1340), and the content's x centre (HUD excluded)."""
    hud = kit.hud(); bs = [b for k, b, n in items if k in "cti" and n not in ("logo", "disclaimer", hud[5]) and b[3] > 290 and b[1] < 1340]
    ys = sorted((max(290, b[1]), min(1340, b[3])) for b in bs); gap = 0; cur = 290
    for y0, y1 in ys: gap = max(gap, y0 - cur); cur = max(cur, y1)
    gap = max(gap, 1340 - cur); xs = [b[0] for b in bs] + [b[2] for b in bs]
    return (round(gap), round((min(xs) + max(xs)) / 2) if xs else None)
def render(fn, t, fit=True):
    out, items = kit.stage(fn, t, kit.cam_at(CAM, t, 10), None, True); out = kit.finish(out, 1.0, items); return out, items
if __name__ == "__main__":
    raise SystemExit("Superseded 15 Dec 2026 (standalone Shorts): frame one and the stills are built by shorts_build.py A|B|C stills. "
                     "This module stays as the library for the HUD, label, end cards, ring and Short B's approved frame one.")
    rows = []
    for key, fn in (("A", short_a), ("B", short_b), ("C", short_c)):
        for t in (0.0, 1.0, 1.5, 3.0):
            out, items = render(fn, t); bad = kit.fit_items(items)
            p = os.path.join(OUT, f"e05_short{key}_t{t:.1f}s.jpg"); Image.fromarray(out).save(p, quality=93)
            rows.append((os.path.basename(p), len(bad), [b for b in bad][:3], sorted({s for k_, b_, s in items if k_ == "t" and s})) + band(items))
        out, items = render(end_card(key), 5.0); bad = kit.fit_items(items); p = os.path.join(OUT, f"e05_short{key}_endcard.jpg"); Image.fromarray(out).save(p, quality=93)
        rows.append((os.path.basename(p), len(bad), bad[:3], sorted({s for k_, b_, s in items if k_ == "t" and s})) + band(items))
    for r in rows: print(r[0], "fit problems:", r[1], r[2], "| largest empty band (y 290-1340):", r[4], "| content x-centre:", r[5], "| label:", LBL in r[3])
    ims = [Image.open(os.path.join(OUT, r[0])).resize((270, 480), Image.LANCZOS) for r in rows]
    sh = Image.new("RGB", (270 * 5, 480 * 3), INK)
    for j, im in enumerate(ims): sh.paste(im, ((j % 5) * 270, (j // 5) * 480))
    sh.save(os.path.join(EP, "shorts", "e05_shorts_first_frames_sheet.jpg"), quality=88)
