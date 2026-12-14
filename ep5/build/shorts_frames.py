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

# ---- Short A: shorts.stamp; frame one "£9,101" with its label; at 1.0 s the stamp "BALANCE: £12,838"
def short_a(base, d, lt, cam):
    shorts.stamp(base, d, lt, cam, label="", value=g(FG.BUYS[10]), sub="", stamp_text="BALANCE: " + g(FG.BAL[10]), stamp_role="k",
                 note_text="example figures", t_card=-2, t_fig=-2, t_stamp=1.0, t_note=2.2)
    shorts.TB(d, shorts.CXS, 404, "WHAT " + g(FG.P) + " IN SAVINGS", 44, "o", MUTED, "m", 1, CARD, maxw=620)
    shorts.TB(d, shorts.CXS, 462, "BUYS AFTER 10 YEARS", 44, "o", MUTED, "m", 1, CARD, maxw=620)
# ---- Short B: shorts.circled_figure; frame one "£97 SHORT" + "AFTER A YEAR OF INTEREST"; at 1.0 s the row "Interest earned / £253"
B_FIG = {}
def short_b(base, d, lt, cam):
    shorts.circled_figure(base, d, lt, cam, headline=(("EARNED " + g(FG.INT1) + ", STILL", None),), value=g(FG.SHORT1) + " SHORT",
                          sub="AFTER A YEAR OF INTEREST", note_lines=("short of where", "you started"), picture="calculator", role="o",
                          t_head=1.6, t_fig=-2, t_ring=99, t_sub=-2, t_note=2.3, t_pic=2.7)
    size = shorts.fz(g(FG.SHORT1) + " SHORT", 230, "a", 560); w = tw(g(FG.SHORT1) + " SHORT", size, "a"); ct, ch = shorts.cap("a", size)
    box = (shorts.CXS - w / 2, 610, shorts.CXS + w / 2, 610 + ch); B_FIG["box"] = box
    thick_ring(base, box, appear(lt, 1.9, .6, "marker"))
    tag(base, lt, shorts.CXS, 1010, (("Interest earned", 36, "o"), (g(FG.INT1), 56, "a")), 0, 1.0, CARD, INK, -2, "o", "pop", (24, 12))
# ---- Short C: shorts.myth_vs_reality; frame one the myth; at 1.0 s the myth is crossed out and "£14.18" drops in
def short_c(base, d, lt, cam):
    shorts.myth_vs_reality(base, d, lt, cam, myth_kicker="PEOPLE SAY", myth="A £20 NOTE IS ALWAYS WORTH £20", myth_tag="MYTH", reality_tag="10 YEARS LATER",
                           reality_lead="WHAT IT BUYS, IN TODAY'S MONEY", figure=g(FG.NOTE, 2), figure_sub="", note_text="at 3.5% a year", picture="coins", role="o",
                           t_card=-2, t_myth=-2, t_cross=1.0, t_tag=-2, t_reality=1.0, t_lead=1.0, t_fig=1.0, t_pic=2.0, t_note=2.4)
NEXT = {"A": "Next: the one sum that checks any account", "B": "Next: what ten years of this does", "C": "Next: can a savings rate keep up?"}
def end_card(key):
    def fn(base, d, lt, cam):
        shorts.blob(base, cam, "blobO", 490, 900)
        a = panel(base, lt, (130, 560, 850, 1340), -2, CARD, seed=55)
        ls = wrap(NEXT[key], 64, "o", 620); y = 640
        for s in ls: shorts.TB(d, shorts.CXS, y, s, 64, "o", INK, "m", 1, CARD); y += 84
        d.line([X(190), X(y + 30), X(790), X(y + 30)], fill=mix(CARD, LIGHT, .9), width=int(3 * S)); y += 80
        for s in wrap(DISCLOSURE, 36, "sb", 600): shorts.TB(d, shorts.CXS, y, s, 36, "sb", MUTED, "m", 1, CARD); y += 52
    return fn
CAM = [(0, MX, MY, 1.0), (10, MX, MY, 1.0)]
def render(fn, t, fit=True):
    out, items = kit.stage(fn, t, kit.cam_at(CAM, t, 10), None, True); out = kit.finish(out, 1.0, items); return out, items
if __name__ == "__main__":
    rows = []
    for key, fn in (("A", short_a), ("B", short_b), ("C", short_c)):
        for t in (0.0, 1.0, 1.5, 3.0):
            out, items = render(fn, t); bad = kit.fit_items(items)
            p = os.path.join(OUT, f"e05_short{key}_t{t:.1f}s.jpg"); Image.fromarray(out).save(p, quality=93)
            rows.append((os.path.basename(p), len(bad), [b for b in bad][:3], sorted({s for k_, b_, s in items if k_ == "t" and s})))
        out, items = render(end_card(key), 5.0); bad = kit.fit_items(items); p = os.path.join(OUT, f"e05_short{key}_endcard.jpg"); Image.fromarray(out).save(p, quality=93)
        rows.append((os.path.basename(p), len(bad), bad[:3], sorted({s for k_, b_, s in items if k_ == "t" and s})))
    for r in rows: print(r[0], "fit problems:", r[1], r[2]); print("   text:", r[3])
    ims = [Image.open(os.path.join(OUT, r[0])).resize((270, 480), Image.LANCZOS) for r in rows]
    sh = Image.new("RGB", (270 * 5, 480 * 3), INK)
    for j, im in enumerate(ims): sh.paste(im, ((j % 5) * 270, (j // 5) * 480))
    sh.save(os.path.join(EP, "shorts", "e05_shorts_first_frames_sheet.jpg"), quality=88)
