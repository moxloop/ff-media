"""E22 thumbnails A and B, Stamp house style (script section 6): ink ground, huge orange number with a hard black drop shadow
and a soft orange glow, tilted outline stamp, top line naming the subject, a cream assumption line, F mark top right
(130 px high, 70 px margin), bottom-right corner empty. Built from the read-only kit (cut-outs, stamp sprite, fonts).
Checks (asserted): figures from figures_check.py; bottom-right x 1440-1920, y 830-1080 is plain ink; the picture is at least
40 px from every text box and the mark; nothing touches text; every element on the frame. Outputs 1920x1080 masters and
1280x720 upload PNGs (< 2 MB)."""
import os, sys, io, contextlib, importlib.util
HS = os.environ.get("FF_KIT", "/home/claude/ff-media/house-style"); sys.path.insert(0, os.path.join(HS, "components"))
from kit import *
import reveals
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
PK = os.path.dirname(os.path.abspath(__file__)); BD = os.path.join(os.path.dirname(PK), "build")
sp = importlib.util.spec_from_file_location("fc", os.path.join(BD, "figures_check.py")); FC = importlib.util.module_from_spec(sp)
with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(FC)
RISE, M_OLD, M_NEW = f"+£{round(FC.rise)}", f"£{FC.F['month_old']:.2f}", f"£{FC.F['month_new']:.2f}"
assert (RISE, M_OLD, M_NEW) == ("+£443", "£143.63", "£180.55")
_o = V._asset
def _asset(name):
    p = os.path.join(BD, "assets", name + ".png"); return Image.open(p).convert("RGBA") if os.path.exists(p) else _o(name)
V._asset = _asset
TW, TH = 1920, 1080; BLK = "/usr/share/fonts/opentype/inter/Inter-Black.otf"; SBF = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
from PIL import ImageFont
def IF(p, s): return ImageFont.truetype(p, int(s))
def make(name, top, small_above, big, stamp, note, pic, disc):
    im = Image.new("RGBA", (TW, TH), INK + (255,)); d = ImageDraw.Draw(im); boxes = []
    def text(xy, s, f, fill, anchor="la"):
        d.text(xy, s, font=f, fill=fill, anchor=anchor); b = d.textbbox(xy, s, font=f, anchor=anchor); boxes.append(("t", b, s)); return b
    text((110, 96), top, IF(BLK, 92), CREAM)
    y_big = 300
    if small_above: text((118, 236), small_above, IF(BLK, 76), CREAM); y_big = 320
    fb = IF(BLK, 280); bb = d.textbbox((110, y_big), big, font=fb)
    glow = Image.new("RGBA", (TW, TH), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow); gd.text((110, y_big), big, font=fb, fill=ORANGE + (150,))
    glow = glow.filter(ImageFilter.GaussianBlur(38)); im.alpha_composite(glow); d = ImageDraw.Draw(im)
    d.text((110 + 14, y_big + 14), big, font=fb, fill=(0, 0, 0, 255)); d.text((110, y_big), big, font=fb, fill=ORANGE + (255,)); boxes.append(("t", bb, big))
    st = reveals._stamp_sprite(stamp, ORANGE, 420 if len(stamp) < 8 else (520 if len(stamp) < 12 else 640), 150).rotate(-9, Image.BICUBIC, expand=True)
    st = st.resize((int(st.size[0] / S), int(st.size[1] / S)), Image.LANCZOS); sx, sy = bb[2] - st.size[0] + 30, bb[3] + 24
    if sx + st.size[0] > 1370: sx = 1370 - st.size[0]
    im.alpha_composite(st, (int(sx), int(sy))); sbb = st.getchannel("A").point(lambda v: 255 if v > 60 else 0).getbbox(); boxes.append(("t", (sx + sbb[0], sy + sbb[1], sx + sbb[2], sy + sbb[3]), stamp))
    d = ImageDraw.Draw(im); nb = text((118, 930), note, IF(SBF, 44), CREAM)
    mark = V._asset("mark_gradient_on-dark"); mark = mark.crop(mark.getbbox()); mh = 130; mark = mark.resize((int(mark.size[0] * mh / mark.size[1]), mh), Image.LANCZOS)
    mx, my = TW - 70 - mark.size[0], 70; im.alpha_composite(mark, (mx, my)); boxes.append(("m", (mx, my, mx + mark.size[0], my + mh), "mark"))
    cs, cbb = cut_sprite(pic, 220, 5.0, True, disc, False); cs = cs.resize((int(cs.size[0] / S), int(cs.size[1] / S)), Image.LANCZOS)
    pcx, pcy = 1680, 540; im.alpha_composite(cs, (int(pcx - cs.size[0] / 2), int(pcy - cs.size[1] / 2)))
    pb = (pcx + cbb[0], pcy + cbb[1], pcx + cbb[2], pcy + cbb[3])
    # checks
    def hit(a, b, pad=0): return not (a[2] + pad <= b[0] or a[0] - pad >= b[2] or a[3] + pad <= b[1] or a[1] - pad >= b[3])
    for k, b, s in boxes:
        assert not hit(pb, b, 40), (name, "picture within 40 px of", s)
        assert b[0] >= 0 and b[1] >= 0 and b[2] <= TW and b[3] <= TH, (name, s, "off frame")
        assert not hit(b, (1440, 830, 1920, 1080)), (name, s, "in the bottom-right corner")
    assert pb[3] < 830 or pb[0] > 1920 or pb[2] < 1440
    for i, (_, a, s) in enumerate(boxes):
        for _, b, s2 in boxes[i + 1:]:
            assert not hit(a, b, 8), (name, s, s2)
    arr = np.asarray(im.convert("RGB")).astype(int); corner = arr[830:1080, 1440:1920]; assert np.abs(corner - np.array(INK)).max() <= 6, (name, "corner not empty")
    out = os.path.join(PK, f"e22_thumb_{name}.png"); im.convert("RGB").save(out)
    up = os.path.join(PK, f"e22_thumb_{name}_1280.png"); im.convert("RGB").resize((1280, 720), Image.LANCZOS).save(up, optimize=True)
    assert os.path.getsize(up) < 2_000_000
    sm = im.convert("RGB").resize((250, 141), Image.LANCZOS); sm.save(os.path.join(PK, f"e22_thumb_{name}_250check.png"))
    return out, up
print(make("A", "ENERGY BILL FROM 1 JAN", None, RISE, "A YEAR", "typical home, Ofgem cap, our calculation", "calendar", ("k", 140)))
PCT = f"+{round(100 * (FC.tn / FC.to - 1))}%"; assert PCT == "+26%"                     # Ofgem's own headline (Revision 1, R6)
print(make("B", "OFGEM: TYPICAL BILLS", None, PCT, "FROM 1 JANUARY", "dual fuel, Direct Debit, typical use", "flame", ("o", 140)))
print("THUMBS PASS")
