"""E22 pictures drawn in code (0 Runway credits): a gas flame and a plug, as glossy icons on transparent ground.
The kit's cut_sprite() turns them into the house duotone cut-outs (white border, shadow, disc), like every other picture."""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets"); os.makedirs(OUT, exist_ok=True)
N = 800
def shade(mask, top, bot, hi=.35):
    h = np.linspace(0, 1, N)[:, None]; g = np.asarray(top, np.float32)[None, None] * (1 - h[..., None]) + np.asarray(bot, np.float32)[None, None] * h[..., None]
    g = np.broadcast_to(g, (N, N, 3)).copy(); xx = np.linspace(-1, 1, N)[None, :]
    g *= (1 + hi * np.exp(-((xx + .35) ** 2) / .05))[..., None]; g = np.clip(g, 0, 255)
    a = np.asarray(mask, np.float32)[..., None]; return Image.fromarray(np.dstack([g, a]).astype(np.uint8), "RGBA")
# gas flame: outer flame (deep blue), inner flame (light blue), on a burner ring
m = Image.new("L", (N, N), 0); d = ImageDraw.Draw(m)
def flame(d, cx, base, w, h, fill):
    pts = []                                             # rounded tip (no thin spike: the cut-out border made a pale stub on it)
    wf = lambda t: w * (math.sin(math.pi * min(1, t * 1.15)) ** .8) * max(0.0, 1 - t) ** .55
    for i in range(121):
        t = .86 * i / 120; y = base - h * t; pts.append((cx + wf(t) + 10 * math.sin(t * 7) * (1 - t), y))
    for i in range(120, -1, -1):
        t = .86 * i / 120; y = base - h * t; pts.append((cx - wf(t) + 8 * math.sin(t * 6 + 1) * (1 - t), y))
    d.polygon(pts, fill=fill)
flame(d, 400, 640, 230, 560, 255); m = m.filter(ImageFilter.GaussianBlur(3))
outer = shade(m, (90, 170, 255), (20, 60, 200))
m2 = Image.new("L", (N, N), 0); flame(ImageDraw.Draw(m2), 400, 640, 120, 330, 255); m2 = m2.filter(ImageFilter.GaussianBlur(3))
inner = shade(m2, (230, 245, 255), (120, 200, 255), .2)
ring = Image.new("RGBA", (N, N), (0, 0, 0, 0)); rd = ImageDraw.Draw(ring)
rd.rounded_rectangle([170, 630, 630, 700], 30, fill=(70, 74, 84, 255)); rd.rounded_rectangle([190, 640, 610, 662], 10, fill=(130, 136, 148, 255))
im = Image.new("RGBA", (N, N), (0, 0, 0, 0)); im.alpha_composite(outer); im.alpha_composite(inner); im.alpha_composite(ring)
a_ = np.asarray(im).copy(); a_[..., 3][a_[..., 3] < 48] = 0; im = Image.fromarray(a_, "RGBA")          # no faint fringe
im.crop(im.getbbox()).save(os.path.join(OUT, "flame.png"))
# plug: UK three-pin plug seen from the front-ish, with its cable
im = Image.new("RGBA", (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
m = Image.new("L", (N, N), 0); ImageDraw.Draw(m).rounded_rectangle([210, 250, 590, 600], 60, fill=255)
im.alpha_composite(shade(m, (250, 250, 252), (170, 174, 184), .25))
for x0, y0, x1, y1 in ((380, 120, 420, 262), (262, 150, 300, 262), (500, 150, 538, 262)):
    m = Image.new("L", (N, N), 0); ImageDraw.Draw(m).rectangle([x0, y0, x1, y1], fill=255); im.alpha_composite(shade(m, (225, 205, 140), (150, 120, 60), .5))
d = ImageDraw.Draw(im); d.rounded_rectangle([300, 330, 500, 420], 18, fill=(205, 208, 216, 255)); d.line([(320, 470), (480, 470)], fill=(150, 154, 164, 255), width=10)
m = Image.new("L", (N, N), 0); md = ImageDraw.Draw(m); md.rounded_rectangle([330, 590, 470, 680], 26, fill=255)
md.line([(400, 670), (400, 720), (360, 760), (300, 780)], fill=255, width=48, joint="curve")
im.alpha_composite(shade(m, (60, 64, 74), (20, 22, 28), .3))
im.crop(im.getbbox()).save(os.path.join(OUT, "plug.png"))
print("pictures:", sorted(os.listdir(OUT)))
