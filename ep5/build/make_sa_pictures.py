"""E05 standalone Shorts: pictures drawn in code (no image generation, 0 credits).

  payslip_generic.png  a generic slip of paper with a torn bottom edge, ruled placeholder bars and a plain disc: no words, no
                       employer, no numbers (never a real document)
  envelope_card.png    an open birthday-card envelope: back, open flap, a birthday card peeking out (balloon and confetti), and
                       the front pocket
  envelope_front.png   the front pocket alone, on the same canvas, so a note card can be tucked between back and front

All three are run through the house cut-out treatment (duotone, white border, shadow) by the kit, like every library picture.
The canvases carry two alpha-1 corner pixels so the kit's crop keeps back and front aligned.
python3 make_sa_pictures.py  -> ../assets/*.png
"""
import os, math
from PIL import Image, ImageDraw
EP = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(EP, "assets")
INK = (15, 18, 24)

def _corners(im):
    w, h = im.size; im.putpixel((0, 0), (0, 0, 0, 1)); im.putpixel((w - 1, h - 1), (0, 0, 0, 1)); return im

def payslip():
    W, H = 600, 900; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = [(40, 30), (560, 30)]; k = 13; st = 520 / k
    for i in range(k + 1): pts.append((560 - i * st, 850 - (26 if i % 2 else 0)))
    d.polygon(pts, fill=(250, 247, 238), outline=INK); d.line(pts + [pts[0]], fill=INK, width=6)
    d.rectangle([40, 30, 560, 150], fill=(40, 52, 78))                       # header band
    d.ellipse([440, 52, 520, 132], fill=(250, 247, 238)); d.ellipse([462, 74, 498, 110], outline=(40, 52, 78), width=6)
    for j, (x1, wd) in enumerate(((420, 9), (360, 9), (460, 9), (300, 9), (400, 9))):
        y = 220 + j * 92; d.rounded_rectangle([90, y, 90 + (x1 - 90) * .55, y + 26], 8, fill=(150, 156, 168))
        d.rounded_rectangle([380, y, 510, y + 26], 8, fill=(90, 96, 110))
        for xx in range(250, 370, 22): d.ellipse([xx, y + 10, xx + 6, y + 16], fill=(190, 194, 202))
    d.line([90, 690, 510, 690], fill=INK, width=6); d.line([90, 702, 510, 702], fill=INK, width=3)
    d.rounded_rectangle([90, 730, 260, 770], 10, fill=(40, 52, 78)); d.rounded_rectangle([340, 724, 510, 778], 10, fill=(255, 138, 31))
    return _corners(im)

def envelope(front_only=False):
    W, H = 900, 760; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    back, flap, front, card = (226, 200, 170), (214, 184, 150), (240, 222, 198), (255, 216, 178)
    if not front_only:
        d.polygon([(60, 300), (840, 300), (450, 40)], fill=flap, outline=INK); d.line([(60, 300), (450, 40), (840, 300)], fill=INK, width=6)
        d.rectangle([60, 300, 840, 720], fill=back, outline=INK, width=6)
        # birthday card peeking out: folded card, balloon, confetti
        d.polygon([(170, 330), (700, 250), (740, 560), (200, 620)], fill=card, outline=INK); d.line([(170, 330), (700, 250), (740, 560), (200, 620), (170, 330)], fill=INK, width=5)
        d.ellipse([300, 300, 400, 412], fill=(255, 138, 31), outline=INK, width=5); d.polygon([(342, 410), (358, 410), (350, 426)], fill=INK)
        d.line([(350, 426), (340, 470), (362, 520)], fill=INK, width=4)
        d.ellipse([430, 330, 510, 420], fill=(84, 166, 255), outline=INK, width=5); d.line([(470, 420), (480, 480), (462, 530)], fill=INK, width=4)
        for i, (x, y) in enumerate(((560, 320), (610, 380), (590, 450), (650, 420), (250, 380), (230, 470), (540, 500), (640, 500))):
            c = [(80, 200, 140), (255, 138, 31), (84, 166, 255)][i % 3]; d.rectangle([x, y, x + 16, y + 16], fill=c)
    d.polygon([(60, 470), (450, 600), (840, 470), (840, 720), (60, 720)], fill=front, outline=INK)
    d.line([(60, 470), (450, 600), (840, 470)], fill=INK, width=6); d.rectangle([60, 300 if not front_only else 470, 840, 720], outline=INK, width=6)
    d.line([(60, 720), (380, 560)], fill=(200, 176, 146), width=4); d.line([(840, 720), (520, 560)], fill=(200, 176, 146), width=4)
    return _corners(im)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    payslip().save(os.path.join(OUT, "payslip_generic.png")); envelope().save(os.path.join(OUT, "envelope_card.png"))
    envelope(True).save(os.path.join(OUT, "envelope_front.png")); print("wrote payslip_generic, envelope_card, envelope_front")
