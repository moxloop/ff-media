"""E10 thumbnails v2 (Producer, Mon 7 Dec 2026): three new concepts after Darran's 15:09 note on A and B ("a bit bland ...
still a bit boring ... present me 3 alternatives"). One dominant picture each, brand colours only (orange, blue, cream on
ink), very few words, text drawn in code (Anton), pictures generated in Runway (nano-banana-2.1, 2K, flat vector; no
faces, no text in the picture) and stored in assets/.
  C1 "Head to head"   orange FIX half (chained, padlocked house, calm) vs blue TRACKER half (house on a rollercoaster).
  C2 "Rates jump"     a rate arrow rockets up and yanks a house into the air; "£152.74 a month cheaper ... until rates jump?"
  C3 "Price of a fix" a padlocked house with a big price tag: £3,666, "over 2 years if rates hold".
Rule broken on purpose (one concept only): C1 has no big number and no tilted stamp, so it departs from the locked
"big number plus a tilted outline stamp" (Stamp house style) thumbnail rule; it is the picture-led option. C2 and C3 keep a
big number and a stamp. On blue ground the F mark sits on an ink tile (it is drawn for dark ground).
Figures from build/figures.py (both are spoken and on screen in the hook: £152.74 at 0:09, £3,666 at 0:15).
Asserted for each: F mark top-right (130 px, 70 px margin); bottom-right x 1440-1920, y 830-1080 holds no picture and no
text (pixel check); no text box touches another; text at least 20 px from any picture pixel (pixel mask); on frame;
key number at least 25 px tall at 250 px wide; upload PNG < 2 MB.
Run from e10/: FF_KIT=<house-style folder> python3 -I pack/thumbs_v2/make_v2.py"""
import os, sys, math, importlib.util
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(os.path.dirname(HERE))
HS = os.environ.get("FF_KIT", "/tmp/prod_e10/kit/house-style")
sp = importlib.util.spec_from_file_location("fg", os.path.join(EP, "build", "figures.py")); FG = importlib.util.module_from_spec(sp); sp.loader.exec_module(FG)
GAP, SAVE = FG.gbp(FG.GAP, 2), FG.gbp(FG.SAVE0); assert (GAP, SAVE) == ("£152.74", "£3,666")
INK, CREAM, ORANGE, BLUE = (15, 18, 24), (251, 248, 240), (255, 138, 31), (23, 138, 253)
W, H = 1920, 1080; CORNER = (1440, 830, 1920, 1080)
def font(name, size): return ImageFont.truetype(os.path.join(HS, "fonts", name), size)
ANTON, OSW = "Anton-Regular.ttf", "Oswald.ttf"
def load_bg(name):
    im = Image.open(os.path.join(HERE, "assets", name)).convert("RGB"); s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS); l, t = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((l, t, l + W, t + H))
class Thumb:
    def __init__(self, bg, picmask):
        self.im = bg.convert("RGBA"); self.pic = picmask; self.boxes = []
    def text(self, xy, s, size, fill, f=ANTON, anchor="la", shadow=None, glow=None, name=None):
        fo = font(f, size); d = ImageDraw.Draw(self.im); bb = d.textbbox(xy, s, font=fo, anchor=anchor)
        if glow:
            g = Image.new("RGBA", self.im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text(xy, s, font=fo, anchor=anchor, fill=glow + (150,))
            self.im.alpha_composite(g.filter(ImageFilter.GaussianBlur(28)))
        if shadow:
            ox = oy = max(6, size // 24); d.text((xy[0] + ox, xy[1] + oy), s, font=fo, anchor=anchor, fill=shadow)
            bb = (bb[0], bb[1], bb[2] + ox, bb[3] + oy)
        d.text(xy, s, font=fo, anchor=anchor, fill=fill); self.boxes.append((bb, name or s)); return bb
    def stamp(self, cx, cy, word, col, w, h, rot):
        sys.path.insert(0, os.path.join(HS, "components")); os.environ["FF_ORIENT"] = "h"
        import reveals, kit
        spr = reveals._stamp_sprite(word, col, w, h); spr = spr.resize((round(spr.width / kit.S), round(spr.height / kit.S)), Image.LANCZOS)
        spr = spr.rotate(rot, Image.BICUBIC, expand=True); x, y = round(cx - spr.width / 2), round(cy - spr.height / 2)
        self.im.alpha_composite(spr, (x, y)); a = spr.getchannel("A").point(lambda v: 255 if v > 60 else 0).getbbox()
        bb = (x + a[0], y + a[1], x + a[2], y + a[3]); self.boxes.append((bb, word)); return bb
    def mark(self, badge=False):
        m = Image.open(os.path.join(HS, "assets", "mark_gradient_on-dark.png")).convert("RGBA"); m = m.crop(m.getbbox())
        m = m.resize((round(m.width * 130 / m.height), 130), Image.LANCZOS); x, y = W - 70 - m.width, 70
        if badge:                                                               # the mark is made for dark ground: an ink tile on blue
            ImageDraw.Draw(self.im).rounded_rectangle([x - 22, y - 22, x + m.width + 22, y + 152], 26, fill=INK)
            self.pic = cover(self.pic, (x - 22, y - 22, x + m.width + 22, y + 152))
        self.im.alpha_composite(m, (x, y)); self.boxes.append(((x, y, x + m.width, y + 130), "F mark"))
    def check(self, name, key):
        if os.environ.get("FF_DEBUG"):
          dbg = self.im.convert("RGB").copy(); dd = ImageDraw.Draw(dbg)
          for b, n in self.boxes: dd.rectangle(b, outline=(0, 255, 0), width=3)
          dd.rectangle(CORNER, outline=(255, 0, 255), width=3); dbg.resize((960, 540)).save(os.path.join(os.environ["FF_DEBUG"], f"debug_{name}.jpg"))
        for i, (b, n) in enumerate(self.boxes):
            assert b[0] >= 0 and b[1] >= 0 and b[2] <= W and b[3] <= H, (name, n, "off frame", b)
            assert b[2] <= CORNER[0] or b[3] <= CORNER[1], (name, n, "in the bottom-right corner", b)
            for b2, n2 in self.boxes[i + 1:]:
                assert b[2] + 8 <= b2[0] or b2[2] + 8 <= b[0] or b[3] + 8 <= b2[1] or b2[3] + 8 <= b[1], (name, n, n2, "touch")
            x0, y0, x1, y1 = [int(v) for v in b]; sub = self.pic[max(0, y0 - 20):y1 + 20, max(0, x0 - 20):x1 + 20]
            assert not sub.any(), (name, n, "within 20 px of the picture", int(sub.sum()))
        assert not self.pic[CORNER[1]:, CORNER[0]:].any(), (name, "picture in the bottom-right corner")
        kb = [b for b, n in self.boxes if n == key][0]; assert (kb[3] - kb[1]) * 250 / W >= 25, (name, "key number too small at 250 px")
        out = os.path.join(HERE, f"e10_thumb_{name}.png"); self.im.convert("RGB").save(out)
        up = os.path.join(HERE, f"e10_thumb_{name}_1280.png"); self.im.convert("RGB").resize((1280, 720), Image.LANCZOS).save(up, optimize=True)
        assert os.path.getsize(up) < 2_000_000; small = os.path.join(HERE, "preview", f"e10_thumb_{name}_250.png"); os.makedirs(os.path.dirname(small), exist_ok=True)
        self.im.convert("RGB").resize((250, 141), Image.LANCZOS).save(small); print(name, "PASS", up); return up
def mask_from(bg, flat_cols, tol=38, extra=None):
    """Picture pixels = pixels far from every flat background colour (after a light blur), dilated 2 px."""
    a = cv2.GaussianBlur(np.asarray(bg, np.float32), (0, 0), 1.5); d = np.min([np.linalg.norm(a - np.array(c, np.float32), axis=2) for c in flat_cols], axis=0)
    m = d > tol
    if extra is not None: m &= extra(a)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    return cv2.dilate(m, np.ones((5, 5), np.uint8)).astype(bool)
def clean_corner(bg, fill):
    """Paint the bottom-right corner zone (plus a 24 px feather) with the flat background colour."""
    a = np.asarray(bg).astype(np.float32); x0, y0 = CORNER[0] - 24, CORNER[1] - 24
    yy, xx = np.mgrid[0:H, 0:W]; t = np.clip(np.minimum((xx - x0) / 24, (yy - y0) / 24), 0, 1)[..., None]
    a = a * (1 - t) + np.array(fill, np.float32) * t; return Image.fromarray(a.astype(np.uint8))
def inpaint_corner(bg, thr=130):
    """Remove bright picture bits (coins) from the bottom-right corner zone by inpainting, keeping the glow underneath."""
    a = np.asarray(bg).copy(); m = np.zeros(a.shape[:2], np.uint8); x0, y0 = CORNER[0] - 30, CORNER[1] - 30
    m[y0:, x0:] = (a[y0:, x0:].max(axis=2) > thr).astype(np.uint8); m = cv2.dilate(m, np.ones((13, 13), np.uint8))
    return Image.fromarray(cv2.inpaint(a, m, 9, cv2.INPAINT_TELEA))
def shift(bg, dx, dy, fill):
    """Move the picture by (dx, dy) and fill what is uncovered with the flat background colour (40 px feather)."""
    a = np.asarray(bg).astype(np.float32); out = np.empty_like(a); out[:] = fill
    xs, ys = max(0, -dx), max(0, -dy); xd, yd = max(0, dx), max(0, dy); w, h = W - abs(dx), H - abs(dy)
    out[yd:yd + h, xd:xd + w] = a[ys:ys + h, xs:xs + w]
    yy, xx = np.mgrid[0:H, 0:W]; f = 40.0
    t = np.ones((H, W), np.float32)
    if dx < 0: t = np.minimum(t, np.clip((W + dx - xx) / f, 0, 1))
    if dx > 0: t = np.minimum(t, np.clip((xx - dx) / f, 0, 1))
    if dy < 0: t = np.minimum(t, np.clip((H + dy - yy) / f, 0, 1))
    if dy > 0: t = np.minimum(t, np.clip((yy - dy) / f, 0, 1))
    out = out * t[..., None] + np.array(fill, np.float32) * (1 - t[..., None]); return Image.fromarray(out.astype(np.uint8))
def cover(mask, box):
    """An opaque card hides the picture under it: it no longer counts as picture for the text-clearance check."""
    m = mask.copy(); x0, y0, x1, y1 = [int(round(v)) for v in box]; m[max(0, y0):y1, max(0, x0):x1] = False; return m

def c1():
    OR, BL = (254, 135, 23), (8, 136, 253)
    bg = shift(load_bg("c1_head_to_head.png"), -60, 0, BL); bg = clean_corner(bg, BL)
    pic = mask_from(bg, [OR, BL]); a = np.asarray(bg).astype(np.int16)
    blue = (a[..., 2] > 200) & (a[..., 0] < 120)                                # the seam is the edge of the two grounds, not a picture
    for y in range(H):
        xs_ = np.nonzero(blue[y, 600:1300])[0]
        if len(xs_): x = 600 + xs_[0]; pic[y, max(0, x - 34):x + 10] = False
    T = Thumb(bg, pic)
    T.text((90, 40), "FIX", 250, INK, name="FIX")
    T.text((1150, 34), "TRACKER", 140, CREAM, shadow=INK, name="TRACKER")
    # VS disc on the seam, in the plain top band
    cx, cy, r = 958, 104, 78; d = ImageDraw.Draw(T.im)
    disc = (cx - r, cy - r, cx + r + 8, cy + r + 8); sub = T.pic[disc[1] - 40:disc[3] + 40, disc[0] - 40:disc[2] + 40]
    assert not sub.any(), ("C1", "VS disc within 40 px of the picture")
    d.ellipse([cx - r + 8, cy - r + 8, cx + r + 8, cy + r + 8], fill=INK); d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=CREAM, outline=INK, width=8)
    T.text((cx, cy + 4), "VS", 84, INK, anchor="mm", name="VS")
    T.mark(badge=True); return T.check("C1", "FIX")
def c2():
    BG = (16, 20, 32)
    bg = inpaint_corner(load_bg("c2_rates_jump.png"))
    pic = mask_from(bg, [BG], tol=60, extra=lambda a: a.max(axis=2) > 95); pic = cv2.dilate(pic.astype(np.uint8), np.ones((15, 15), np.uint8)).astype(bool)
    T = Thumb(bg, pic)
    T.text((90, 70), "THE TRACKER STARTS", 92, CREAM, name="line1")
    T.text((80, 190), GAP, 270, ORANGE, shadow=INK, glow=ORANGE, name="number")
    T.text((90, 520), "A MONTH CHEAPER", 104, CREAM, name="line3")
    T.stamp(330, 790, "UNTIL RATES JUMP?", BLUE, 540, 116, 6)
    T.text((92, 905), "example: £200,000; early-Nov 2026 average rates", 32, (200, 204, 214), f=OSW, name="assumption")
    T.mark(); return T.check("C2", "number")
def place(bg, src_box, dst_box, fill):
    """Scale and move the picture so src_box lands on dst_box (same scale both ways); uncovered ground = flat colour."""
    s = (dst_box[2] - dst_box[0]) / (src_box[2] - src_box[0]); M = np.float32([[s, 0, dst_box[0] - s * src_box[0]], [0, s, dst_box[1] - s * src_box[1]]])
    a = cv2.warpAffine(np.asarray(bg), M, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_CONSTANT, borderValue=fill); return Image.fromarray(a), M
def c3():
    BL = (1, 118, 253)
    src = load_bg("c3_locked_house.png")
    a0 = np.asarray(src).astype(np.int16); b0 = (a0[..., 2] > 200) & (a0[..., 0] < 150) & (a0[..., 2] - a0[..., 0] > 90)
    ys, xs = np.nonzero(cv2.morphologyEx((~b0).astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))); hb = (xs.min(), ys.min(), xs.max(), ys.max())
    tw_ = 700; bg, M = place(src, hb, (870, 110, 870 + tw_, 110 + tw_ * (hb[3] - hb[1]) / (hb[2] - hb[0])), BL)
    a = np.asarray(bg).astype(np.int16); blueish = (a[..., 2] > 200) & (a[..., 0] < 150) & (a[..., 2] - a[..., 0] > 90)
    pic = cv2.dilate(cv2.morphologyEx((~blueish).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), np.ones((5, 5), np.uint8)).astype(bool)
    T = Thumb(bg, pic)
    T.text((90, 50), "THE PRICE", 132, CREAM, shadow=INK, name="head1")
    T.text((90, 205), "OF A FIX", 132, CREAM, shadow=INK, name="head2")
    T.stamp(410, 465, "OVER 2 YEARS IF RATES HOLD", CREAM, 640, 104, 4)
    # the padlock: lowest grey pixels of the picture, centre of the lock body bottom
    g = (np.abs(a[..., 0] - a[..., 1]) < 18) & (np.abs(a[..., 1] - a[..., 2]) < 22) & (a[..., 0] > 110) & (a[..., 0] < 215)
    gy, gx = np.nonzero(g); low = gy > np.percentile(gy, 90); hook = (float(np.median(gx[low])), float(gy.max()) - 30)
    tag = Image.new("RGBA", (830, 400), (0, 0, 0, 0)); td = ImageDraw.Draw(tag)
    pts = [(0, 0), (730, 0), (820, 195), (730, 390), (0, 390)]
    td.polygon([(x + 10, y + 10) for x, y in pts], fill=INK); td.polygon(pts, fill=CREAM); td.line(pts + [pts[0]], fill=INK, width=8)
    td.ellipse([740, 177, 778, 215], fill=BL, outline=INK, width=6)
    fo = font(ANTON, 224); td.text((388, 160), SAVE, font=fo, anchor="mm", fill=INK); td.text((378, 150), SAVE, font=fo, anchor="mm", fill=ORANGE)
    nb = td.textbbox((378, 150), SAVE, font=fo, anchor="mm"); assert nb[0] >= 60 and nb[2] + 10 <= 700 and nb[1] >= 30, nb
    fa = font(OSW, 34); ab = td.textbbox((365, 330), "£200,000; early-Nov 2026 average rates", font=fa, anchor="mm")
    assert ab[1] >= nb[3] + 24 and ab[0] >= 30 and ab[2] <= 700 and ab[3] <= 370, (ab, nb)       # assumption line on the tag, under the number
    td.text((365, 330), "£200,000; early-Nov 2026 average rates", font=fa, anchor="mm", fill=INK)
    rot = 6; tg = tag.rotate(rot, Image.BICUBIC, expand=True); tx, ty = 70, 560
    c = (tag.width / 2, tag.height / 2); th = math.radians(-rot); hx, hy = 759 - c[0], 196 - c[1]
    hole = (tx + tg.width / 2 + hx * math.cos(th) - hy * math.sin(th), ty + tg.height / 2 + hx * math.sin(th) + hy * math.cos(th))
    d = ImageDraw.Draw(T.im); d.line([hole, hook], fill=INK, width=9)
    T.im.alpha_composite(tg, (tx, ty)); al = tg.getchannel("A").getbbox(); card = (tx + al[0], ty + al[1], tx + al[2], ty + al[3])
    full = np.zeros((H, W), bool); al_ = np.asarray(tg.getchannel("A")) > 40; hh, ww = al_.shape
    full[ty:ty + hh, tx:tx + ww] = al_[:min(hh, H - ty), :min(ww, W - tx)]
    near = cv2.dilate(full.astype(np.uint8), np.ones((81, 81), np.uint8)).astype(bool)
    assert not (near & T.pic).any(), ("C3", "tag within 40 px of the picture")
    for b, n in T.boxes:
        x0, y0, x1, y1 = [int(v) for v in b]; near12 = cv2.dilate(full.astype(np.uint8), np.ones((25, 25), np.uint8)).astype(bool)
        assert not near12[max(0, y0):y1, max(0, x0):x1].any(), ("C3", "tag within 12 px of", n)
    assert full[CORNER[1]:, CORNER[0]:].sum() == 0 and full[:, :2].sum() == 0
    o = (np.asarray(tg)[..., 0] > 230) & (np.asarray(tg)[..., 1] > 110) & (np.asarray(tg)[..., 1] < 160) & (np.asarray(tg)[..., 2] < 80)
    oy, ox = np.nonzero(o); nbox = (tx + ox.min(), ty + oy.min(), tx + ox.max(), ty + oy.max())
    T.pic = cover(T.pic, card); T.boxes.append((nbox, "number"))         # the number sits on the opaque tag
    T.mark(badge=True); return T.check("C3", "number")
PADLOCK_HOOK = (0, 0)
if __name__ == "__main__":
    which = sys.argv[1:] or ["c1", "c2", "c3"]
    for w in which: globals()[w]()
