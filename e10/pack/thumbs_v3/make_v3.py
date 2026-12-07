"""E10 thumbnail C2 remade in the current Vox paper-collage house style (Producer, Mon 7 Dec 2026), after Darran's 15:45 note:
he loves C2 but wants it in the new graphics. Kept: C2's layout, words and figure, the rising arrow yanking a house up on a
chain with coins falling. Changed: materials only. Torn-paper arrow (cream torn rim, grained orange paper, drop shadow);
halftone duotone cut-outs with white paper borders (house, coins; photos generated in Runway nano-banana-2.1 and cut out
with sam3, pack/thumbs_v3/assets/); grained paper ground; rubber stamp; taped paper label for the assumption line (two
lines, 42 px, ink on cream, readable on a phone).
  V1 "dark":  deep navy paper with an orange glow behind the arrow.
  V2 "blue":  bold blue paper.
Checks reuse pack/thumbs_v2/make_v2.py (Thumb.check): bottom-right x 1440-1920, y 830-1080 empty; text 20 px clear of
pictures; no touching text; on frame; number at least 25 px tall at 250 px wide; PNG < 2 MB.
Run from e10/: FF_KIT=<house-style folder> python3 -I pack/thumbs_v3/make_v3.py"""
import os, sys, math, random
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(HERE), "thumbs_v2"))
import make_v2 as M
HS = M.HS; sys.path.insert(0, os.path.join(HS, "components")); os.environ["FF_ORIENT"] = "h"
import kit
V = kit.V if hasattr(kit, "V") else sys.modules["vlib"]
W, H, INK, CREAM, ORANGE, BLUE = M.W, M.H, M.INK, M.CREAM, M.ORANGE, M.BLUE; CARD = (251, 248, 240)
M.HERE = HERE                                                                   # outputs land in thumbs_v3/
def A(n): return Image.open(os.path.join(HERE, "assets", n + ".png")).convert("RGBA")

def ground(col, seed, glow=None):
    g = V.grain(W, H, seed).astype(np.float32) * .7
    a = np.array(col, np.float32)[None, None, :] + g[:, :, None]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    a *= (1 - .22 * np.clip(np.hypot((xx - 960) / 1100, (yy - 540) / 700) - .35, 0, 1))[..., None]   # soft vignette
    if glow:
        c, (gx, gy, r) = glow[0], glow[1]; t = np.exp(-((xx - gx) ** 2 + (yy - gy) ** 2) / (2 * r * r))[..., None]
        a = a * (1 - .55 * t) + np.array(c, np.float32) * .55 * t
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")

def rough(mask, amp, seed, scale=9):
    """Torn edge: displace the mask boundary with smooth noise."""
    rng = np.random.default_rng(seed); n = cv2.GaussianBlur(rng.standard_normal(mask.shape).astype(np.float32), (0, 0), scale); n /= n.std()
    d = cv2.GaussianBlur(mask.astype(np.float32) / 255, (0, 0), amp) + .12 * n
    return (d > .5).astype(np.uint8) * 255

ARROW = [(720, 1140), (985, 660), (1085, 790), (1390, 360)]; TIP = (1488, 222)
def arrow_layers(seed=5):
    m = np.zeros((H, W), np.uint8); pts = np.array(ARROW, np.int32)
    cv2.polylines(m, [pts], False, 255, 118, cv2.LINE_AA)
    for p in ARROW[1:-1]: cv2.circle(m, p, 59, 255, -1, cv2.LINE_AA)
    (x0, y0), (x1, y1) = ARROW[-1], TIP; ux, uy = (x1 - x0), (y1 - y0); L = math.hypot(ux, uy); ux, uy = ux / L, uy / L; px, py = -uy, ux
    base = (x1 - ux * 250, y1 - uy * 250); hw = 150
    cv2.fillPoly(m, [np.array([(x1 + ux * 20, y1 + uy * 20), (base[0] + px * hw, base[1] + py * hw), (base[0] - px * hw, base[1] - py * hw)], np.int32)], 255, cv2.LINE_AA)
    top = rough(m, 3, seed); rim = rough(cv2.dilate(m, np.ones((19, 19), np.uint8)), 5, seed + 1, 5)
    rim_sp = V._paper_from_mask(Image.fromarray(rim), CARD, 2, .5, (8, 12), 10)
    top_sp = V._paper_from_mask(Image.fromarray(top), ORANGE, 6, 0)
    # paper fold shading: a darker band along the lower edge of the shaft
    sh = cv2.GaussianBlur(cv2.erode(top, np.ones((40, 40), np.uint8)).astype(np.float32), (0, 0), 14) / 255
    t = np.asarray(top_sp).astype(np.float32); t[..., :3] *= (0.86 + .14 * sh)[..., None]; top_sp = Image.fromarray(t.astype(np.uint8))
    return rim_sp, top_sp, rim > 0

def sticker(im, size, rot, lo=(24, 30, 46), hi=None):
    """House-style cut-out: halftone duotone, white paper border, drop shadow (as kit cut_sprite, from an image)."""
    im = im.crop(im.getbbox()); k = size / max(im.size); im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    a = np.asarray(im, np.float32); g = (a[..., 0] * .299 + a[..., 1] * .587 + a[..., 2] * .114) / 255
    g = np.clip((g - .5) * 1.6 + .43, 0, 1); h, w = g.shape; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); cell = 5.0
    pat = .5 + .5 * np.cos(2 * math.pi * (xx + yy) / (cell * 1.414)) * np.cos(2 * math.pi * (xx - yy) / (cell * 1.414))
    hv = np.clip((g * 1.5 - pat * .9) * 2.2 + .35, 0, 1); og = .62 * g + .38 * hv
    lo_, hi_ = np.array(lo, np.float32), np.array(hi or (244, 238, 226), np.float32)
    rgb = lo_[None, None] + (hi_ - lo_)[None, None] * og[..., None]; im = Image.fromarray(np.dstack([rgb, a[..., 3]]).astype(np.uint8), "RGBA")
    bw = 8; m = 30 + bw; w2, h2 = im.width + 2 * m, im.height + 2 * m
    al = Image.new("L", (w2, h2), 0); al.paste(im.getchannel("A"), (m, m))
    edge = al.filter(ImageFilter.MaxFilter(2 * bw + 1)).filter(ImageFilter.GaussianBlur(1.6)).point(lambda v: 255 if v > 150 else int(v * 1.7))
    sp = V._paper_from_mask(edge, CARD, 3, .45, (7, 10), 9); pic = Image.new("RGBA", (w2, h2), (0, 0, 0, 0)); pic.paste(im, (m, m)); sp.alpha_composite(pic)
    return sp.rotate(rot, Image.BICUBIC, expand=True)

def put(T, sp, cx, cy, occ):
    x, y = round(cx - sp.width / 2), round(cy - sp.height / 2); T.im.alpha_composite(sp, (x, y))
    al = np.zeros((H, W), bool); s = np.asarray(sp.getchannel("A")) > 60
    ys, xs = slice(max(0, y), min(H, y + sp.height)), slice(max(0, x), min(W, x + sp.width))
    al[ys, xs] = s[ys.start - y:ys.stop - y, xs.start - x:xs.stop - x]; occ |= al; return (x, y, x + sp.width, y + sp.height)

def chain(T, p0, p1, occ, n=7):
    d = ImageDraw.Draw(T.im); L = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for i in range(n):
        u = (i + .5) / n; cx, cy = p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u
        lw, lh = L / n * .72, 20 if i % 2 == 0 else 7
        link = Image.new("RGBA", (int(lw * 2 + 40), 60), (0, 0, 0, 0)); ld = ImageDraw.Draw(link)
        bx = (link.width / 2 - lw, 30 - lh - 6, link.width / 2 + lw, 30 + lh + 6)
        ld.rounded_rectangle(bx, 16, outline=CARD, width=18); ld.rounded_rectangle(bx, 16, outline=(150, 156, 170), width=10); ld.rounded_rectangle(bx, 16, outline=INK, width=3)
        link = link.rotate(-math.degrees(ang), Image.BICUBIC, expand=True); put(T, link, cx, cy, occ)

def coins(T, occ, spots):
    for (i, cx, cy, s, r) in spots: put(T, sticker(A(f"coin{i}"), s, r, lo=(70, 40, 8), hi=(255, 214, 120)), cx, cy, occ)

def label(T, x, y, lines):
    fo = M.font(M.OSW, 42); d0 = ImageDraw.Draw(T.im); ws = [d0.textlength(s, font=fo) for s in lines]
    w, h = int(max(ws) + 56), 58 * len(lines) + 34; sp = V.panel_sprite(w, h, CARD, 21); T.im.alpha_composite(sp, (x - V.PAD, y - V.PAD))
    tp = V.panel_sprite(120, 34, (236, 226, 190), 5); T.im.alpha_composite(tp, (x + w // 2 - 60 - V.PAD, y - 18 - V.PAD))
    for i, s in enumerate(lines): T.text((x + 28, y + 18 + 58 * i), s, 42, INK, f=M.OSW, name=f"assumption{i}")
    card = (x, y - 18, x + w, y + h); sub = T.pic[max(0, card[1] - 40):card[3] + 40, max(0, card[0] - 40):card[2] + 40]
    assert not sub.any() and card[3] <= H - 20 and (card[2] <= 1440 or card[3] <= 830), ("label near picture or off frame", card)
    for b, n in T.boxes:
        if not n.startswith("assumption"): assert b[2] + 8 <= card[0] or card[2] + 8 <= b[0] or b[3] + 8 <= card[1] or card[3] + 8 <= b[1], ("label touches", n)
    return card

def make(name, ground_img, number_glow, stamp_col, mark_tile):
    occ = np.zeros((H, W), bool); T = M.Thumb(ground_img, occ)
    rim, top, rim_m = arrow_layers(); T.im.alpha_composite(rim); T.im.alpha_composite(top); occ |= rim_m
    chain(T, (1428, 318), (1505, 500), occ, n=6)
    put(T, sticker(A("house"), 330, -16), 1530, 640, occ)
    coins(T, occ, [(0, 1350, 845, 96, 18), (2, 1255, 955, 84, -25), (4, 1335, 1010, 70, 40)])
    T.pic = occ.copy()
    T.text((90, 70), "THE TRACKER STARTS", 92, CREAM, shadow=INK, name="line1")
    T.text((80, 190), M.GAP, 270, ORANGE, shadow=INK, glow=number_glow, name="number")
    T.text((90, 520), "A MONTH CHEAPER", 104, CREAM, shadow=INK, name="line3")
    T.stamp(330, 760, "UNTIL RATES JUMP?", stamp_col, 540, 116, 6)
    label(T, 90, 880, ["Example: £200,000 loan,", "early-Nov 2026 average rates"])
    if mark_tile:
        x0 = W - 70 - 172; sp = V.panel_sprite(212, 172, INK, 9); T.im.alpha_composite(sp, (x0 - 20 - V.PAD, 50 - V.PAD))
    T.mark(); return T.check(name, "number")

if __name__ == "__main__":
    make("C2v3_dark", ground((22, 27, 40), 5, ((255, 138, 31), (1180, 520, 330))), ORANGE, BLUE, False)
    make("C2v3_blue", ground((23, 118, 240), 7), None, CREAM, True)
