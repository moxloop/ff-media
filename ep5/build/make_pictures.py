"""E05 new pictures, drawn in code (no image credits): trolley (shopping trolley) and the shrinking loaf.
Writes ep5/assets/trolley.png and ep5/assets/loaf_y00.png ... loaf_y10.png (year 0 to year 10).
The loaf keeps its bag (same price, same packet); the bread inside is 20 / 1.035**k slices long in year k, so the
picture is drawn to the script's own sum (figures_check: 20 / 1.035**10 = 14.18, "just over fourteen slices")."""
import os, math
from PIL import Image, ImageDraw, ImageFilter
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets"); os.makedirs(OUT, exist_ok=True)
K = 2   # supersample

def trolley():
    W, H = 1240 * K, 1040 * K; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    s = lambda pts: [(x * K, y * K) for x, y in pts]
    steel, dark, fill = (120, 128, 140, 255), (52, 58, 70, 255), (214, 220, 228, 255)
    # groceries poking out of the basket (drawn first so the basket front covers their lower half)
    d.rounded_rectangle(s([(330, 150), (560, 330)]), 60 * K, fill=(222, 170, 98, 255), outline=dark, width=8 * K)          # loaf
    for x in (380, 430, 480, 530): d.line(s([(x, 168), (x - 10, 240)]), fill=(170, 116, 58, 255), width=6 * K)
    d.rectangle(s([(590, 120), (700, 330)]), fill=(236, 236, 230, 255), outline=dark, width=8 * K)                            # carton
    d.polygon(s([(590, 120), (645, 80), (700, 120)]), fill=(206, 210, 214, 255), outline=dark)
    d.rectangle(s([(740, 90), (800, 330)]), fill=(120, 170, 120, 255), outline=dark, width=8 * K)                             # bottle
    d.rectangle(s([(752, 50), (788, 92)]), fill=(80, 120, 80, 255), outline=dark, width=6 * K)
    for cx, cy in ((870, 270), (950, 285)): d.ellipse(s([(cx - 50, cy - 50), (cx + 50, cy + 50)]), fill=(214, 84, 66, 255), outline=dark, width=8 * K)   # apples
    # basket: solid light body with a wire grid
    bask = [(170, 260), (1110, 260), (990, 700), (300, 700)]
    d.polygon(s(bask), fill=fill)
    for x in range(200, 1100, 46):
        t0 = (x - 170) / 940; xb = 300 + (990 - 300) * t0
        d.line(s([(x, 262), (xb, 698)]), fill=steel, width=7 * K)
    for y in range(300, 700, 50):
        u = (y - 260) / 440; xl = 170 + (300 - 170) * u; xr = 1110 + (990 - 1110) * u
        d.line(s([(xl, y), (xr, y)]), fill=steel, width=7 * K)
    d.line(s(bask + [bask[0]]), fill=dark, width=16 * K, joint="curve")
    # handle
    d.line(s([(170, 260), (90, 190), (60, 190)]), fill=dark, width=16 * K, joint="curve")
    d.rounded_rectangle(s([(20, 165), (110, 215)]), 20 * K, fill=(255, 138, 31, 255), outline=dark, width=6 * K)
    # chassis and wheels
    d.line(s([(300, 700), (270, 860), (1010, 860), (990, 700)]), fill=dark, width=16 * K, joint="curve")
    d.line(s([(320, 790), (990, 790)]), fill=steel, width=10 * K)
    for cx in (320, 960):
        d.line(s([(cx, 860), (cx, 900)]), fill=dark, width=14 * K)
        d.ellipse(s([(cx - 58, 900), (cx + 58, 1016)]), fill=dark); d.ellipse(s([(cx - 22, 936), (cx + 22, 980)]), fill=steel)
    im = im.resize((W // K, H // K), Image.LANCZOS); im.save(os.path.join(OUT, "trolley.png")); return im.size

SLICES, RATE = 20, 0.035
def loaf(k):
    """Year k: the same bag, with 20 / 1.035**k slices of bread inside, left-aligned."""
    n = SLICES / (1 + RATE) ** k
    W, H = 1640 * K, 720 * K; im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    s = lambda pts: [(x * K, y * K) for x, y in pts]
    BX0, BX1, BY0, BY1 = 40, 1400, 110, 650                       # bag body
    L0, L1 = 80, 1360; sw = (L1 - L0) / SLICES; L = L0 + sw * n     # bread: 20 slices fill the bag at year 0
    assert abs((L - L0) / (L1 - L0) - n / SLICES) < 1e-9
    # bag (behind): pale translucent plastic, gathered neck and twist tie on the right
    bag = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(bag)
    bd.rounded_rectangle(s([(BX0, BY0), (BX1, BY1)]), 90 * K, fill=(228, 236, 246, 255))
    bd.polygon(s([(BX1 - 60, BY0 + 40), (1500, 340), (1500, 420), (BX1 - 60, BY1 - 40)]), fill=(228, 236, 246, 255))
    bd.polygon(s([(1500, 340), (1610, 250), (1630, 380), (1610, 510), (1500, 420)]), fill=(232, 240, 248, 255))   # frilled end
    im.alpha_composite(bag); d = ImageDraw.Draw(im)
    # bread: domed top, slice lines on the side, heel crust at the left end
    crust, crumb, line = (140, 84, 30, 255), (218, 162, 92, 255), (96, 56, 18, 255)
    pts = [(L0 + 30, 600)]
    for i in range(41):
        x = L0 + (L - L0) * i / 40; pts.append((x, 215 - 70 * math.sin(math.pi * i / 40) ** .5))
    pts += [(L, 600)]
    body = [(L0, 600), (L0, 260)] + [(L0 + 18, 215)] + pts[1:-1] + [(L - 4, 230), (L, 600)]
    d.polygon(s(body), fill=crumb, outline=None)
    d.line(s(pts[1:-1]), fill=crust, width=26 * K, joint="curve")                                # top crust
    d.rounded_rectangle(s([(L0, 200), (L0 + 46, 600)]), 22 * K, fill=crust)                  # heel
    for j in range(1, int(math.floor(n)) + 1):
        x = L0 + sw * j
        if x < L - 2: d.line(s([(x, 214), (x, 598)]), fill=line, width=7 * K)
    d.line(s([(L, 222), (L, 600)]), fill=crust, width=10 * K)                                # cut face of the last (partial) slice
    d.line(s(body + [body[0]]), fill=(120, 76, 30, 255), width=7 * K, joint="curve")
    # bag front sheen, outline, tie and a blank price sticker (no text on pictures)
    sheen = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sheen)
    sd.rounded_rectangle(s([(BX0, BY0), (BX1, BY1)]), 90 * K, fill=(236, 244, 252, 70))
    sd.line(s([(140, 150), (1250, 150)]), fill=(255, 255, 255, 150), width=14 * K)
    im.alpha_composite(sheen); d = ImageDraw.Draw(im)
    d.rounded_rectangle(s([(BX0, BY0), (BX1, BY1)]), 90 * K, outline=(120, 136, 158, 255), width=7 * K)
    d.line(s([(BX1 - 40, BY0 + 50), (1500, 340)]), fill=(120, 136, 158, 255), width=6 * K); d.line(s([(BX1 - 40, BY1 - 50), (1500, 420)]), fill=(120, 136, 158, 255), width=6 * K)
    d.rounded_rectangle(s([(1478, 318), (1522, 442)]), 12 * K, fill=(23, 138, 253, 255), outline=(30, 40, 60, 255), width=5 * K)   # tie
    d.rounded_rectangle(s([(120, 420), (330, 560)]), 16 * K, fill=(252, 250, 244, 255), outline=(120, 136, 158, 255), width=5 * K)  # sticker
    d.rectangle(s([(120, 420), (330, 456)]), fill=(255, 138, 31, 255))
    for yy in (490, 525): d.line(s([(150, yy), (300, yy)]), fill=(176, 180, 188, 255), width=8 * K)
    im = im.resize((W // K, H // K), Image.LANCZOS); im.save(os.path.join(OUT, f"loaf_y{k:02d}.png")); return n

if __name__ == "__main__":
    print("trolley", trolley())
    ns = [loaf(k) for k in range(11)]
    assert round(ns[10], 2) == 14.18 and 14 < ns[10] < 14.5
    print("loaf slices by year:", [round(x, 2) for x in ns])
