"""E05 loaf v3 (QA round 1, Darran decision 1): a sliced loaf fanned along a bread board.
Each slice is one Runway picture of a bread slice (runway_src/bread_slice.png, task 16313acc-2b00-47c9-99bd-3c74107ff108,
1 image generation); the loaf is built in code so the count is exact: year k shows floor(n) whole slices plus a thin
slice of width frac(n) x slice, with n = 20 / 1.035**k (year 0: 20; year 10: 14.18, "just over fourteen").
The board keeps its length (same price), so the empty board shows what has gone."""
import os, math
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(os.path.dirname(HERE), "assets")
SLICES, RATE = 20, 0.035
import numpy as np
def duotone(im):
    """Same navy-and-cream halftone as the kit's duotone() (lib/vlib.py), applied to the finished loaf picture."""
    a = np.asarray(im, np.float32); g = (a[:, :, 0] * .299 + a[:, :, 1] * .587 + a[:, :, 2] * .114) / 255
    g = np.clip((g - .5) * 1.6 + .43, 0, 1); h, w = g.shape; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); cell = 6.0
    pat = .5 + .5 * np.cos(2 * math.pi * (xx + yy) / (cell * 1.414)) * np.cos(2 * math.pi * (xx - yy) / (cell * 1.414))
    hv = np.clip((g * 1.5 - pat * .9) * 2.2 + .35, 0, 1); og = .62 * g + .38 * hv
    lo = np.array((24, 30, 46), np.float32); hi = np.array((244, 238, 226), np.float32)
    rgb = lo[None, None, :] + (hi - lo)[None, None, :] * og[:, :, None]
    return Image.fromarray(np.dstack([rgb, a[:, :, 3]]).astype(np.uint8), "RGBA")
src = Image.open(os.path.join(HERE, "runway_src", "bread_slice.png")).convert("RGBA"); src = src.crop(src.getchannel("A").getbbox())
SH = 330; SL = src.resize((int(src.size[0] * SH / src.size[1]), SH), Image.LANCZOS); SW = SL.size[0]; STEP = 50
def shadow(im, off=(-7, 4), blur=6, a=.38):
    m = im.getchannel("A").filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * a)); s = Image.new("RGBA", im.size, (40, 26, 10, 0)); s.putalpha(m); return s, off
def thin_slice(w):
    """A slice seen side-on: crust on both edges and a rounded crust top (no lobes, no notch), crumb between, colours
    sampled from the Runway slice so it matches the loaf."""
    a = np.asarray(SL, np.float32); al = a[:, :, 3] > 200
    crumb = a[SH // 2 - 20:SH // 2 + 20, SW // 2 - 20:SW // 2 + 20, :3].reshape(-1, 3).mean(0)
    row = a[SH // 2, :, :]; xs = np.nonzero(row[:, 3] > 200)[0]; crust = a[SH // 2, xs[0] + 3:xs[0] + 9, :3].mean(0)
    top = int(SH * .14); im = Image.new("RGBA", (w, SH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, top, w - 1, SH - 1], int(w * .45), fill=tuple(int(v) for v in crust) + (255,))
    e = max(3, int(w * .16)); d.rounded_rectangle([e, top + e, w - 1 - e, SH - 1 - e], int((w - 2 * e) * .4), fill=tuple(int(v) for v in crumb) + (255,))
    return im
def loaf(k):
    n = SLICES / (1 + RATE) ** k; whole = int(math.floor(n + 1e-9)); frac = n - whole
    W, H = 60 + STEP * (SLICES - 1) + SW + 60, 560; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    bx1 = 40 + STEP * (SLICES - 1) + SW + 30                                  # the board: as long as the full 20-slice loaf
    d.rounded_rectangle([14, 440, bx1, 520], 34, fill=(205, 176, 134, 255), outline=(120, 92, 56, 255), width=5)
    d.ellipse([bx1 - 62, 466, bx1 - 30, 494], fill=(0, 0, 0, 0), outline=(120, 92, 56, 255), width=5)
    for yy in (462, 482, 502): d.line([(40, yy), (bx1 - 90, yy)], fill=(186, 154, 110, 255), width=2)
    placed = 0
    for j in range(whole):                                                    # back (left) to front (right)
        sl = ImageEnhance.Brightness(SL).enhance(.9 + .1 * (j + 1) / max(1, whole)); x = 40 + STEP * j; y = 448 - SH - 2 * math.sin(j * 1.3)
        s, off = shadow(sl); im.alpha_composite(s, (int(x + off[0]), int(y + off[1]))); im.alpha_composite(sl, (int(x), int(y))); placed += 1
    if frac > 1e-6:                                                           # QA r2 item 4: the part slice is a thin slice seen side-on:
        tw = max(2, int(round(SW * frac))); th = thin_slice(tw)                       # frac of a slice's width, seen side-on,
        x = 40 + STEP * (whole - 1) + SW + 14                                 # crust on both edges, standing clear of the front face
        s, off = shadow(th); im.alpha_composite(s, (int(x + off[0]), int(448 - SH + off[1]))); im.alpha_composite(th, (int(x), int(448 - SH)))
    assert placed == whole and abs(whole + (round(SW * frac) / SW if frac > 1e-6 else 0) - n) < .01
    im.save(os.path.join(OUT, f"loaf_y{k:02d}.png")); return n                 # in colour: approved by Darran, 14 Dec 2026 ~16:17
if __name__ == "__main__":
    ns = [loaf(k) for k in range(11)]
    assert round(ns[10], 2) == 14.18 and 14 < ns[10] < 14.5 and ns[0] == 20
    print("slices by year:", [round(x, 2) for x in ns], "slice", SW, "x", SH)
