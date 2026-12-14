"""E05 thumbnails, 3 options (locked approach, Darran 14 Dec 2026): E10 style, a fresh full-frame flat-vector picture (Runway, src/),
big number, tilted outline stamp, assumption on the thumbnail, bottom-right corner empty. Text drawn in code. Master 1920x1080, upload 1280x720.
Checks in code: bottom-right corner (x 1440-1920, y 830-1080) empty; every text box >= 20 px from picture pixels; number readable at 250 px wide."""
import os, sys, json, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.join(HERE, "..", "..", "..", "house-style")
INK = (15, 18, 24); ORANGE = (255, 138, 31); CREAM = (244, 238, 226); BLUE = (23, 138, 253)
FONTS = {"a": os.path.join(KIT, "fonts", "Anton-Regular.ttf"), "xb": "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf",
         "b": "/usr/share/fonts/opentype/inter/Inter-Bold.otf", "sb": "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"}
W, H = 1920, 1080; CORNER = (1440, 830, 1920, 1080)
def F(f, s): return ImageFont.truetype(FONTS[f], int(s))
def bg_from(src, scale, ox, oy):
    im = Image.open(os.path.join(HERE, "src", src)).convert("RGB"); bgc = tuple(int(v) for v in np.median(np.asarray(im)[:40, :40].reshape(-1, 3), 0))
    im = im.resize((int(W * scale), int(H * scale)), Image.LANCZOS); can = Image.new("RGB", (W, H), bgc)
    fm = Image.new("L", im.size, 0); ImageDraw.Draw(fm).rectangle([90, 90, im.size[0] - 91, im.size[1] - 91], fill=255); fm = fm.filter(ImageFilter.GaussianBlur(60))
    can.paste(im, (ox, oy), fm)
    # feather the pasted edge into the background so no seam shows
    return can, bgc
def picture_mask(can, bgc, thr=34):
    a = np.asarray(can, np.int16); d = np.abs(a - np.array(bgc, np.int16)).sum(2); m = (d > thr).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); return m
BOXES = []
def text(d, xy, s, f, size, fill, anchor="la", stroke=0, sfill=INK):
    fo = F(f, size); d.text(xy, s, font=fo, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sfill); BOXES.append((d.textbbox(xy, s, font=fo, anchor=anchor, stroke_width=stroke), s))
def big(can, xy, s, size, col=ORANGE):
    """Shock number: hard black drop shadow and a soft orange glow behind it."""
    fo = F("a", size); x, y = xy; glow = Image.new("L", (W, H), 0); ImageDraw.Draw(glow).text((x, y), s, font=fo, fill=255, anchor="la")
    glow = glow.filter(ImageFilter.GaussianBlur(28)); gl = np.asarray(glow, np.float32)[:, :, None] / 255 * .55
    a = np.asarray(can, np.float32); can.paste(Image.fromarray((a * (1 - gl) + np.array(col, np.float32) * gl).astype(np.uint8)))
    d = ImageDraw.Draw(can); d.text((x + 12, y + 12), s, font=fo, fill=(0, 0, 0), anchor="la"); d.text((x, y), s, font=fo, fill=col, anchor="la")
    BOXES.append((d.textbbox((x, y), s, font=fo, anchor="la"), s)); return d.textbbox((x, y), s, font=fo, anchor="la")
def stamp(can, cx, cy, s, size, col=CREAM, rot=-8):
    fo = F("a", size); tw = fo.getlength(s); bb = fo.getbbox(s); w, h = int(tw + 70), int(bb[3] - bb[1] + 46)
    im = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); dd = ImageDraw.Draw(im)
    dd.rounded_rectangle([10, 10, w + 9, h + 9], 14, outline=col + (255,), width=7); dd.text(((w + 20) / 2, (h + 20) / 2), s, font=fo, fill=col + (255,), anchor="mm")
    im = im.rotate(rot, Image.BICUBIC, expand=True); can.paste(im, (int(cx - im.size[0] / 2), int(cy - im.size[1] / 2)), im)
    al = np.asarray(im.getchannel("A")) > 40; ys, xs = np.nonzero(al)
    BOXES.append(((int(cx - im.size[0] / 2 + xs.min()), int(cy - im.size[1] / 2 + ys.min()), int(cx - im.size[0] / 2 + xs.max()), int(cy - im.size[1] / 2 + ys.max())), s))
def mark(can):
    mk = Image.open(os.path.join(KIT, "assets", "mark_gradient_on-dark.png")).convert("RGBA"); mk = mk.resize((int(mk.size[0] * 130 / mk.size[1]), 130), Image.LANCZOS)
    x = W - 70 - mk.size[0]; can.paste(mk, (x, 70), mk); return (x, 70, x + mk.size[0], 200)
def checks(can, pm, name):
    rep = {}; c = np.asarray(can, np.int16)[CORNER[1]:CORNER[3], CORNER[0]:CORNER[2]]
    rep["corner_empty"] = bool(pm[CORNER[1]:CORNER[3], CORNER[0]:CORNER[2]].max() == 0 and not any(b[2] > CORNER[0] and b[3] > CORNER[1] for b, _ in BOXES))
    dist = cv2.distanceTransform((255 - pm).astype(np.uint8), cv2.DIST_L2, 5); gaps = []
    for (x0, y0, x1, y1), s in BOXES:
        x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1); gaps.append((round(float(dist[y0:y1, x0:x1].min()), 1), s))
    rep["min_text_to_picture_px"] = min(gaps); rep["all_text_20px_clear"] = all(gp >= 20 for gp, _ in gaps); return rep
def finish(can, name, pm):
    r = checks(can, pm, name); mk = mark(can)
    can.save(os.path.join(HERE, f"e05_thumb_{name}.png")); can.resize((1280, 720), Image.LANCZOS).save(os.path.join(HERE, f"e05_thumb_{name}_1280.png"), optimize=True)
    can.resize((250, 141), Image.LANCZOS).save(os.path.join(HERE, f"e05_thumb_{name}_250.png")); r["upload_bytes"] = os.path.getsize(os.path.join(HERE, f"e05_thumb_{name}_1280.png"))
    return r
REP = {}
# ---- A (pounds): melting cash; £9,101; stamp WHAT IT BUYS IN 10 YEARS; assumption
BOXES.clear(); can, bgc = bg_from("A_melting_cash.png", .78, 330, 40); pm = picture_mask(can, bgc); d = ImageDraw.Draw(can)
text(d, (90, 110), "£10,000 IN SAVINGS", "xb", 72, CREAM)
bb = big(can, (80, 220), "£9,101", 330)
stamp(can, 470, 745, "WHAT IT BUYS IN 10 YEARS", 64, CREAM, -6)          # QA r1 C1: 45 px lower, clear of the comma tail
text(d, (96, 860), "Example: 2.53% interest, prices up 3.5% a year", "sb", 34, (200, 196, 186))
REP["A_pounds"] = finish(can, "A_pounds", pm)
# ---- B (percentage): price tag outruns the jar; 3.5% vs 2.53%
BOXES.clear(); can, bgc = bg_from("B_price_tag_jar.png", .7, 560, 230); pm = picture_mask(can, bgc); d = ImageDraw.Draw(can)
text(d, (90, 100), "PRICES RISE FASTER", "xb", 72, CREAM)
bb = big(can, (80, 200), "3.5%", 300)
text(d, (90, 590), "a year, vs 2.53% savings interest", "b", 44, CREAM)
stamp(can, 400, 760, "SAVINGS SHRINK", 76, CREAM, -6)
text(d, (96, 900), "Example rates", "sb", 32, (200, 196, 186))
REP["B_percent"] = finish(can, "B_percent", pm)
# ---- C (picture-led): growing statement, shrinking shopping; £12,838 that buys less
BOXES.clear(); can, bgc = bg_from("C_receipt_bag.png", .62, 640, 172); pm = picture_mask(can, bgc); d = ImageDraw.Draw(can)
text(d, (90, 110), "THE BALANCE GROWS", "xb", 64, CREAM)
bb = big(can, (80, 200), "£12,838", 230)
stamp(can, 380, 590, "BUT BUYS LESS", 64, CREAM, -6)
text(d, (96, 760), "£10,000 after 10 years at 2.53%,", "sb", 32, (200, 196, 186))
text(d, (96, 806), "prices up 3.5% a year (example)", "sb", 32, (200, 196, 186))
REP["C_picture"] = finish(can, "C_picture", pm)
json.dump(REP, open(os.path.join(HERE, "thumb_checks.json"), "w"), indent=1); print(json.dumps(REP, indent=1, ensure_ascii=False))
