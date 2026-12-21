"""E12 thumbnails, 3 options (approach locked by Darran 14 Dec 2026): fresh flat-vector picture, big number, tilted stamp, assumption shown,
bottom-right corner empty. Pictures are drawn in code (0 credits). Master 1920x1080, upload 1280x720. Figures asserted from build/figures.py."""
import os, sys, json, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); EP = os.path.join(HERE, "..", ".."); KIT = os.path.join(EP, "..", "house-style"); sys.path.insert(0, os.path.join(EP, "build")); sys.dont_write_bytecode = True
import figures as FG
INK=(15,18,24); ORANGE=(255,138,31); DORANGE=(214,98,8); LORANGE=(255,178,92); CREAM=(244,238,226); BLUE=(23,138,253); DBLUE=(12,78,160); LBLUE=(140,198,255); GREY=(200,196,186)
FONTS = {"a": KIT+"/fonts/Anton-Regular.ttf", "xb": "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", "sb": "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"}
W, H, Q = 1920, 1080, 2; CORNER = (1440, 830, 1920, 1080)
F = lambda f, s: ImageFont.truetype(FONTS[f], int(s))
BOXES = []
def base(cx, cy, col=ORANGE):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); r = np.clip(1 - np.hypot(xx-cx, yy-cy)/620, 0, 1)[:, :, None]**2*.30
    return Image.fromarray((np.array(INK, np.float32)*(1-r)+np.array(col, np.float32)*r).astype(np.uint8))
class P:                                                                 # picture layer, drawn at 2x
    def __init__(s): s.im = Image.new("RGBA", (W*Q, H*Q)); s.d = ImageDraw.Draw(s.im)
    def poly(s, pts, col, line=9):
        pts = [(x*Q, y*Q) for x, y in pts]; s.d.polygon(pts, fill=col)
        if line: s.d.line(pts+pts[:2], fill=INK, width=line*Q, joint="curve")
    def line(s, pts, col, w): s.d.line([(x*Q, y*Q) for x, y in pts], fill=col, width=int(w*Q), joint="curve"); [s.d.ellipse([(x-w/2)*Q, (y-w/2)*Q, (x+w/2)*Q, (y+w/2)*Q], fill=col) for x, y in (pts[0], pts[-1])]
    def ell(s, x, y, rx, ry, col, line=0): s.d.ellipse([(x-rx)*Q, (y-ry)*Q, (x+rx)*Q, (y+ry)*Q], fill=col, outline=INK if line else None, width=line*Q)
    def put(s, can): im = s.im.resize((W, H), Image.LANCZOS); can.paste(im, (0, 0), im); return (np.asarray(im.getchannel("A")) > 30).astype(np.uint8)*255
def text(d, xy, s, f, size, col): fo = F(f, size); d.text(xy, s, font=fo, fill=col, anchor="la"); BOXES.append((d.textbbox(xy, s, font=fo, anchor="la"), s))
def big(can, xy, s, size):
    fo = F("a", size); x, y = xy; gl = Image.new("L", (W, H)); ImageDraw.Draw(gl).text((x, y), s, font=fo, fill=255); gl = np.asarray(gl.filter(ImageFilter.GaussianBlur(28)), np.float32)[:, :, None]/255*.5
    can.paste(Image.fromarray((np.asarray(can, np.float32)*(1-gl)+np.array(ORANGE, np.float32)*gl).astype(np.uint8))); d = ImageDraw.Draw(can)
    d.text((x+12, y+12), s, font=fo, fill=(0, 0, 0)); d.text((x, y), s, font=fo, fill=ORANGE); b = d.textbbox((x, y), s, font=fo); BOXES.append(((b[0], b[1], b[2]+12, b[3]+12), s))
def stamp(can, cx, cy, s, size, rot=5):
    fo = F("a", size); b = fo.getbbox(s); w, h = int(b[2]-b[0]+72), int(b[3]-b[1]+50); im = Image.new("RGBA", (w+20, h+20)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 10, w+9, h+9], 14, outline=CREAM+(255,), width=8); d.text(((w+20)/2, (h+20)/2), s, font=fo, fill=CREAM+(255,), anchor="mm")
    im = im.rotate(rot, Image.BICUBIC, expand=True); x, y = int(cx-im.size[0]/2), int(cy-im.size[1]/2); can.paste(im, (x, y), im); bb = im.getchannel("A").getbbox(); BOXES.append(((x+bb[0], y+bb[1], x+bb[2], y+bb[3]), s))
REP = {}
def finish(can, pm, nm):
    mk = Image.open(KIT+"/assets/mark_gradient_on-dark.png").convert("RGBA"); mk = mk.resize((int(mk.size[0]*130/mk.size[1]), 130), Image.LANCZOS); mx = W-70-mk.size[0]; can.paste(mk, (mx, 70), mk)
    dist = cv2.distanceTransform(255-pm, cv2.DIST_L2, 5); gaps = [(round(float(dist[max(0, y0):y1, max(0, x0):x1].min()), 1), s) for (x0, y0, x1, y1), s in BOXES]
    tt = min(max(max(a[0], b[0])-min(a[2], b[2]), max(a[1], b[1])-min(a[3], b[3])) for i, (a, _) in enumerate(BOXES) for b, _ in BOXES[i+1:])
    r = dict(corner_empty=bool(pm[CORNER[1]:, CORNER[0]:].max() == 0 and not any(b[2] > CORNER[0] and b[3] > CORNER[1] for b, _ in BOXES)), min_text_to_picture=min(gaps), min_text_to_text=round(tt, 1),
             mark_to_picture=round(float(dist[70:200, mx:mx+mk.size[0]].min()), 1), picture_inside=bool(max(pm[0].max(), pm[-1].max(), pm[:, 0].max(), pm[:, -1].max()) == 0))
    for suf, sz in (("", None), ("_1280", (1280, 720)), ("_250", (250, 141))): im = can if not sz else can.resize(sz, Image.LANCZOS); im.save(f"{HERE}/e12_thumb_{nm}{suf}.png", optimize=True)
    r["upload_bytes"] = os.path.getsize(f"{HERE}/e12_thumb_{nm}_1280.png"); assert r["corner_empty"] and min(gaps)[0] >= 20 and tt >= 4 and r["mark_to_picture"] >= 20 and r["picture_inside"] and r["upload_bytes"] < 2e6, r; REP[nm] = r; BOXES.clear()
assert (f"{FG.APRB[60]:.1f}%", FG.gbp(FG.intrC), FG.gbp(FG.DIFF)) == ("6.6%", "£6,116", "£188")
# ---- A (percentage): iceberg, a small tip above the water and a big orange body below
can = base(1390, 640); p = P(); wl = 430
p.poly([(1010, wl+30), (1700, wl+30), (1660, 600), (1555, 740), (1430, 790), (1290, 800), (1130, 660), (1050, 540)], ORANGE)
p.poly([(1010, wl+30), (1290, wl+30), (1230, 610), (1130, 660), (1050, 540)], DORANGE, 0); p.poly([(1480, wl+30), (1700, wl+30), (1660, 600), (1555, 740), (1500, 600)], LORANGE, 0); p.poly([(1290, wl+30), (1480, wl+30), (1500, 600), (1430, 790), (1290, 800), (1230, 610)], ORANGE, 0)
p.line([(1290, wl+36), (1230, 610), (1290, 796)], INK, 5); p.line([(1480, wl+36), (1500, 600), (1430, 786)], INK, 5); p.line([(1230, 610), (1130, 660)], INK, 5); p.line([(1500, 600), (1555, 738)], INK, 5)
p.poly([(1190, wl), (1260, 320), (1330, 280), (1385, 235), (1450, 330), (1530, wl)], CREAM); p.poly([(1385, 235), (1450, 330), (1530, wl), (1410, wl), (1370, 330)], LBLUE, 0); p.line([(1385, 240), (1370, 330), (1410, wl-4)], INK, 5)
wv = [(930+i*4.3, wl+16+11*math.sin(i*.36)) for i in range(201)]; p.line(wv, INK, 34); p.line(wv, BLUE, 18)
for x, y, r in ((1010, 640, 9), (985, 700, 6), (1735, 600, 8), (1765, 660, 5)): p.ell(x, y, r, r, BLUE)
pm = p.put(can); d = ImageDraw.Draw(can)
text(d, (90, 100), "THE 4.9% LOAN", "a", 104, CREAM); big(can, (80, 232), "6.6%", 350); stamp(can, 390, 780, "TRUE APR", 104); d = ImageDraw.Draw(can); text(d, (92, 940), "with a £400 fee, £10,000 over 5 years", "sb", 38, GREY); finish(can, pm, "A_percent")
# ---- B (pounds, scripted): a gift with a lit fuse
can = base(1380, 620); p = P()
p.poly([(1130, 480), (1390, 520), (1390, 800), (1130, 740)], DBLUE); p.poly([(1390, 520), (1650, 480), (1650, 740), (1390, 800)], BLUE)
p.poly([(1095, 400), (1390, 440), (1390, 535), (1095, 490)], DBLUE); p.poly([(1390, 440), (1685, 400), (1685, 490), (1390, 535)], BLUE); p.poly([(1095, 400), (1390, 350), (1685, 400), (1390, 440)], LBLUE)
p.poly([(1225, 419), (1285, 427), (1285, 777), (1225, 763)], ORANGE); p.poly([(1500, 427), (1560, 419), (1560, 763), (1500, 777)], LORANGE)
p.poly([(1385, 395), (1230, 300), (1215, 385), (1290, 420)], ORANGE); p.poly([(1395, 395), (1500, 312), (1560, 372), (1490, 418)], DORANGE); p.ell(1390, 395, 36, 27, LORANGE, 9)
fz = [(1390+165*u+18*math.sin(9*u), 370-175*u-20*math.sin(5*u)) for u in [i/50 for i in range(51)]]; p.line(fz, INK, 24); p.line(fz, CREAM, 13); sx, sy = fz[-1]
for rr, col in ((66, ORANGE), (40, LORANGE), (20, CREAM)): p.poly([(sx+(rr if i % 2 == 0 else rr*.45)*math.cos(i*math.pi/8), sy+(rr if i % 2 == 0 else rr*.45)*math.sin(i*math.pi/8)) for i in range(16)], col, 0)
for a in (-150, -110, -70, 10, 60): a = math.radians(a); p.line([(sx+80*math.cos(a), sy+80*math.sin(a)), (sx+104*math.cos(a), sy+104*math.sin(a))], ORANGE, 8)
pm = p.put(can); d = ImageDraw.Draw(can)
text(d, (90, 100), "0% FOR 12 MONTHS", "a", 104, CREAM); big(can, (80, 240), "£6,116", 330); stamp(can, 440, 795, "INTEREST LATER", 96); d = ImageDraw.Draw(can); text(d, (92, 950), "then 24%, paying £192 a month on £10,000", "sb", 38, GREY); finish(can, pm, "B_pounds")
# ---- C (pounds, on screen in the first 30 s): the low rate as bait on a hook
can = base(1400, 560); p = P(); xh = 1520
p.line([(xh, 235), (xh, 330)], GREY, 7); p.ell(xh, 352, 27, 27, CREAM); p.ell(xh, 352, 12, 12, INK)
hook = [(xh, 378), (xh, 640)] + [(xh-125+125*math.cos(a), 640+135*math.sin(a)) for a in [i*math.pi/40 for i in range(41)]] + [(xh-250, 585)]
p.line(hook, INK, 58); p.line(hook, CREAM, 38); p.line([(x+9, y) for x, y in hook[:22]], LBLUE, 10); p.poly([(xh-250, 520), (xh-205, 615), (xh-292, 602)], CREAM)
tg = [(950, 545), (1050, 425), (1400, 362), (1441, 588), (1090, 651)]; p.poly(tg, ORANGE, 12); p.ell(1046, 530, 22, 22, INK)
im = Image.new("RGBA", (300*Q, 150*Q)); ImageDraw.Draw(im).text((150*Q, 75*Q), "4.9%", font=F("a", 124*Q), fill=INK+(255,), anchor="mm"); im = im.rotate(10, Image.BICUBIC, expand=True); p.im.alpha_composite(im, (int(1243*Q-im.size[0]/2), int(506*Q-im.size[1]/2)))
pm = p.put(can); d = ImageDraw.Draw(can)
text(d, (90, 100), "THE LOWER RATE", "a", 104, CREAM); big(can, (80, 232), "£188", 350); stamp(can, 410, 780, "COSTS MORE", 104); d = ImageDraw.Draw(can); text(d, (92, 926), "4.9% + £400 fee vs 5.9% and no fee,", "sb", 38, GREY); text(d, (92, 976), "£10,000 over 5 years (example)", "sb", 38, GREY); finish(can, pm, "C_bait")
json.dump(REP, open(HERE+"/thumb_checks.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(REP, ensure_ascii=False))
o = Image.new("RGB", (1920, 1080), (70, 70, 70))
import shutil; os.makedirs(HERE+"/not_used", exist_ok=True); [shutil.move(f"{HERE}/e12_thumb_B_pounds{x}.png", f"{HERE}/not_used/e12_thumb_B_pounds{x}.png") for x in ("", "_1280", "_250")]     # B dropped by Darran, 21 Dec
for i, n in enumerate(("A_percent", "C_bait")): o.paste(Image.open(f"{HERE}/e12_thumb_{n}.png").resize((950, 534)), (i*970, 0))
o.save("/tmp/thumbs.jpg")
