"""E10 thumbnails A and B (Producer, Mon 7 Dec 2026), from the script tab section 6 word for word, in the look Darran
approved for E22 on Wed 2 Dec (paper ground, taped paper card, Anton capitals, big orange number, rubber stamp, cut-out
on a disc; the 10:25 balanced layout: equal gaps tape -> number -> stamp). Same layout code as e22/pack/thumbs2.py.
Fresh pictures (Darran's E22 review, 2 Dec; Learnings row THUMB-1): a brass balance scale (A, in place of the stock
`scale`) and a blue padlock (B, in place of the stock `lock`), generated in Runway (nano-banana-2.1, 1K) and cut out
(sam3), alpha cleaned (stray specks under 2% of the subject removed) and metadata stripped (pack/assets/), styled by the kit's cut_sprite.
Asserted: figures from build/figures.py; F mark top-right, 130 px high, 70 px margin; bottom-right x 1440-1920,
y 830-1080 left as plain paper; picture at least 40 px from every card and text; no text touching text; on frame;
stamp inside the card with 30 px margin and not touching the number; legible at 250 px; upload PNG < 2 MB.
Run from e10/: FF_KIT=<house-style folder> python3 -I pack/thumbs.py"""
import os, sys, importlib.util
os.environ["FF_ORIENT"] = "h"
HS = os.environ.get("FF_KIT", "/tmp/prod_e10/kit/house-style"); sys.path.insert(0, os.path.join(HS, "components"))
from kit import *
import kit, reveals
from PIL import Image, ImageDraw
import numpy as np
PK = os.path.dirname(os.path.abspath(__file__)); BD = os.path.join(os.path.dirname(PK), "build")
sp = importlib.util.spec_from_file_location("fg", os.path.join(BD, "figures.py")); FG = importlib.util.module_from_spec(sp); sp.loader.exec_module(FG)
BE, SAVE = f"{FG.BE7:.2f}", FG.gbp(FG.SAVE0); assert (BE, SAVE) == ("1.73", "£3,666")
assert f"{FG.FIX * 100:.2f}% fix vs {FG.TRK * 100:.2f}% tracker, {FG.gbp(FG.P)}" == "5.97% fix vs 4.68% tracker, £200,000"
_o = V._asset
def _asset(name):
    p = os.path.join(PK, "assets", name + ".png"); return Image.open(p).convert("RGBA") if os.path.exists(p) else _o(name)
V._asset = _asset
DO = (214, 104, 8); TAPE_BOTTOM = 250 + 25                                  # tape strip y 225-275
def hit(a, b, pad=0): return not (a[2] + pad <= b[0] or a[0] - pad >= b[2] or a[3] + pad <= b[1] or a[1] - pad >= b[3])
def make(name, top, big, stamp_word, note, pic, disc, balanced=False):
    box = {}
    def fn(base, d, lt, cam):
        deco(base, cam, "blobO", 1600, 520, .0); deco(base, cam, "dots", 180, 960, .0)
        hs = fit_size_(top, 118, 1250); T(d, 110, 70, top, hs, "a", INK, "la", 1.0, PAPER)
        CB = (110, 250, 1250, 860); panel(base, lt, CB, -5, CARD, sfx=None, seed=17); rec("c", CB, "card")
        tp = kit.panel_sprite(int(170 * S), int(50 * S), (236, 226, 190), 5); paste(base, tp, X(680 - 85) - PAD, X(250 - 25) - PAD, .75)
        bs = 340                                                                # Darran 2 Dec 10:05: number up, stamp fully inside the card
        while tw(big, bs, "a") > 1000: bs -= 10
        spr = reveals._stamp_sprite(stamp_word, DO, 300 if len(stamp_word) < 8 else (520 if len(stamp_word) < 16 else (660 if len(stamp_word) < 22 else 800)), 106)
        srot = spr.rotate(-5, Image.BICUBIC, expand=True); sa = srot.getchannel("A").point(lambda v: 255 if v > 60 else 0).getbbox()
        sh = (sa[3] - sa[1]) / S                                                # visible stamp height
        bb = F("a", bs).getbbox(big); nh = (bb[3] - bb[1]) / S + 12             # number height incl. its drop shadow
        if balanced:                                                            # Darran 10:12: equal gaps tape -> number -> stamp
            while (CB[3] - 30 - TAPE_BOTTOM - nh - sh) / 2 < 30 and bs > 260:   # E10: long stamps; shrink the number only as far as needed
                bs -= 10; bb = F("a", bs).getbbox(big); nh = (bb[3] - bb[1]) / S + 12
            g = (CB[3] - 30 - TAPE_BOTTOM - nh - sh) / 2; assert g >= 24, g
            top_ = TAPE_BOTTOM + g
        else: top_ = 290
        bx = 680 - tw(big, bs, "a") / 2; by = top_ - bb[1] / S
        T(d, bx + 12, by + 12, big, bs, "a", INK, "la", 1.0, CARD); T(d, bx, by, big, bs, "a", ORANGE, "la", 1.0, CARD)
        big_box = (bx + bb[0] / S, by + bb[1] / S, bx + bb[2] / S + 12, by + bb[3] / S + 12); rec("t", big_box, big)
        gap = (top_ - TAPE_BOTTOM) if balanced else 26
        scy = (big_box[3] + gap + sh / 2 + ((srot.size[1] / 2 - (sa[1] + sa[3]) / 2) / S)) if balanced else (big_box[3] + 26 + srot.size[1] / S / 2)
        sb = rot_paste(base, spr, 680, scy, -5, 1.0, .95); sb = (sb[0], big_box[3] + gap, sb[2], big_box[3] + gap + sh) if balanced else sb; rec("t", sb, stamp_word)
        box["stamp"], box["big"], box["card"] = sb, big_box, CB
        T(d, 112, 905, note, 46, "sb", INK, "la", 1.0, PAPER)
        cut(base, lt, pic, 1600, 540, 380, -5, rot=4, disc=(disc, 230), sfx=None)
    V.FIT = []; out = stage(fn, 9.0, (960, 540, 1.0), None, False, seed=3)
    items = [(k, b, n) for k, b, n in V.FIT]; V.FIT = None
    im = Image.fromarray(out).convert("RGBA")
    mark = V._asset("mark_gradient_on-dark"); mark = mark.crop(mark.getbbox()); mh = 130; mark = mark.resize((int(mark.size[0] * mh / mark.size[1]), mh), Image.LANCZOS)
    mx, my = 1920 - 70 - mark.size[0], 70; im.alpha_composite(mark, (mx, my)); items.append(("m", (mx, my, mx + mark.size[0], my + mh), "mark"))
    texts = [(b, n) for k, b, n in items if k == "t"]; pics = [b for k, b, n in items if k == "i"]; cards = [b for k, b, n in items if k == "c"]
    for pb in pics:
        for tb, n in texts: assert not hit(pb, tb, 40), (name, "picture within 40 px of", n)
        for cb in cards: assert not hit(pb, cb, 40), (name, "picture within 40 px of a card")
        assert not hit(pb, items[-1][1], 40), (name, "picture near the F mark")
    for i, (a, n) in enumerate(texts):
        assert a[0] >= 0 and a[1] >= 0 and a[2] <= 1920 and a[3] <= 1080, (name, n, "off frame")
        assert not hit(a, (1440, 830, 1920, 1080)), (name, n, "in the bottom-right corner")
        for b, n2 in texts[i + 1:]:
            if n != n2: assert not hit(a, b, 8), (name, n, n2)
    for b in pics + cards: assert not hit(b, (1440, 830, 1920, 1080)), (name, "element in the bottom-right corner")
    st_, bg_, cb_ = box["stamp"], box["big"], box["card"]
    assert st_[0] >= cb_[0] + 30 and st_[2] <= cb_[2] - 30 and st_[1] >= cb_[1] + 30 and st_[3] <= cb_[3] - 30 + 1e-6, (name, "stamp not inside the card with 30 px margin", st_)
    assert not hit(st_, bg_, 8), (name, "stamp touches the big number")
    k250 = 250 / 1920; assert (bg_[3] - bg_[1]) * k250 >= 25 and (st_[3] - st_[1]) * k250 >= 6, (name, "not legible at 250 px")
    if balanced:
        g1, g2 = bg_[1] - TAPE_BOTTOM, st_[1] - bg_[3]; assert abs(g1 - g2) <= 2 and g1 >= 24, (name, g1, g2); print(name, "gap tape->number", round(g1, 1), "number->stamp", round(g2, 1))
    print(name, "stamp", [round(v) for v in st_], "card", cb_, "number", [round(v) for v in bg_], "number height at 250 px", round((bg_[3] - bg_[1]) * k250, 1))
    o = os.path.join(PK, f"e10_thumb_{name}.png"); im.convert("RGB").save(o)
    up = os.path.join(PK, f"e10_thumb_{name}_1280.png"); im.convert("RGB").resize((1280, 720), Image.LANCZOS).save(up, optimize=True); assert os.path.getsize(up) < 2_000_000
    return o, up
def fit_size_(s, size, maxw):
    while tw(s, size, "a") > maxw: size -= 2
    return size
print(make("A", "FIX OR TRACKER?", BE, "POINTS OF RISE TO BREAK EVEN", "example: 5.97% fix vs 4.68% tracker, £200,000, 2 years", "brass_scale", "b", balanced=True))
print(make("B", "THE PRICE OF A FIX", SAVE, "OVER 2 YEARS IF RATES HOLD", "£200,000; early-Nov 2026 average rates", "padlock", "o", balanced=True))
print("E10 THUMBS PASS")
