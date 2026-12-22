"""E12 Short A, livelier boxes: STILLS ONLY for Darran to judge (22 Dec 2026). Overrides the hook slide and the bill slide of
shorts_build.py at run time; that file, its stills and the QA-passed render are not touched. No render command here on purpose.
Hook pictures 40 px clear of the block since QA round 1 (the approved stills in jazz_stills/ show them slightly larger). House parts only: textured paper panels, torn receipt (evidence.payslip), cut-outs on discs, tape, marker strokes. Text word for word.
python3 shorts_jazz.py"""
import os, sys, json
os.environ.setdefault("FF_ORIENT", "v")
if os.environ.get("PYTHONHASHSEED") != "0": os.environ.update(PYTHONHASHSEED="0", FF_ORIENT="v"); os.execv(sys.executable, [sys.executable] + sys.argv)
sys.argv = [sys.argv[0], "A"]; sys.dont_write_bytecode = True
from shorts_build import *
import shorts_build as B
import evidence, numpy as np
from PIL import Image, ImageDraw
OLD = list(B.BEATS); SLIP = evidence._slip_sprite; GREY = (206, 210, 217); STRIPE = (240, 118, 14)
def paper(base, box, fill, seed, a=1.0, shadow=.38, stripes=False, frac=1.0):
    """Textured paper block with a soft shadow; stripes: the fee's diagonal print; frac: how much of it is drawn, left to right."""
    w, h = int((box[2] - box[0]) * S), int((box[3] - box[1]) * S); sp = panel_sprite(w, h, fill, seed, False, shadow).copy()
    if stripes:
        ov = Image.new("RGBA", sp.size); q = ImageDraw.Draw(ov); st = int(46 * S)
        for x in range(-h, w + h, st): q.polygon([(PAD + x, PAD + h), (PAD + x + st // 2, PAD + h), (PAD + x + st // 2 + h, PAD), (PAD + x + h, PAD)], fill=STRIPE + (120,))
        al = sp.getchannel("A").point(lambda v: 255 if v > 250 else 0); ov.putalpha(Image.fromarray(np.minimum(np.asarray(ov.getchannel("A")), np.asarray(al)))); sp.alpha_composite(ov)
    if frac < 1: sp = sp.crop((0, 0, max(2, int(PAD + w * frac)), sp.size[1]))
    paste(base, sp, X(box[0]) - PAD, X(box[1]) - PAD, a)
def a1j(base, d, lt, cam):
    shorts.blob(base, cam, "blobO", 300, 1150, .12); card(base, lt, (140, 300, 940, 1245), seed=33)
    shorts.TB(d, CX, 346, FG.HOOK["start"] + " LOAN,", 84, "a", MUTED, "m", 1, CARD); z = 1 + .05 * bump(lt, B.T_A66, .9)
    ch = shorts.cap("a", 122)[1]; w = tw("REALLY " + FG.HOOK["result"], 122, "a"); hl(d, CX + w / 2 - tw(FG.HOOK["result"], 122, "a") - 8, 478, CX + w / 2 + 8, 484 + ch + 12, mix(CARD, HLC["o"], .95), appear(lt, B.T_A66 + .1, .45, "marker"))
    T(d, CX, 484 + ch / 2, "REALLY " + FG.HOOK["result"], 122 * z, "a", INK, "mm", 1, CARD); shorts.TB(d, CX, 661, "TRUE YEARLY COST (APR)", 50, "o", INK, "m", 1, CARD)
    y1, h, bw = 1212, 480, 400; hl_ = h * B.LOW / B.HIGH; hf = h - hl_; x0, x1 = CX - bw / 2, CX + bw / 2; ty = y1 - hl_      # same size, same scale, same flush join
    u = ease((lt - 1.0) / .35); appear(lt, 1.0, .35, "slide")
    paper(base, (x0, ty, x1, y1), GREY, 61); [d.line([X(x0 + 22), X(yy), X(x1 - 22), X(yy)], fill=mix(GREY, INK, .12), width=int(3 * S)) for yy in (ty + 34, ty + 46, y1 - 46, y1 - 34)]
    T(d, CX, (ty + y1) / 2, FG.HOOK["start"], 150, "a", INK, "mm", 1, GREY); pic(base, lt, "bank", 225, 1108, 124, -2, (), ("k", 73), -5)
    if u > 0:
        fx = 200 * (1 - u); paper(base, (x0 + fx, ty - hf, x1 + fx, ty), ORANGE, 62, min(1, u * 2), stripes=True); w = tw("£400 FEE", 80, "a")
        T(d, CX + fx, ty - hf / 2, "£400 FEE", 80, "a", INK, "mm", u, ORANGE)
        if lt > 1.3: pic(base, lt, "coins", 856, ty - hf / 2 + 66, 114, 1.3, (), ("o", 69), 5)
        if u >= 1: d.line([X(x0), X(ty), X(x1), X(ty)], fill=INK, width=int(4 * S))
    d.rectangle([X(x0 + (200 * (1 - u) if 0 < u < 1 else 0)), X(ty - hf if u >= 1 else ty), X(x1), X(y1)], outline=INK, width=int(4 * S)) if u >= 1 or u <= 0 else d.rectangle([X(x0), X(ty), X(x1), X(y1)], outline=INK, width=int(4 * S))
    rec("g", (x0, ty - hf if u >= 1 else ty, x1, y1), "bar"); rec("b", (x0, ty, x1, y1), "bar"); SF.label(base, d, lt)
def a3j(base, d, lt, cam):
    """The bill card is now a torn till receipt; the rows are two paper slips with their own picture; the fee slip prints orange as it is counted."""
    shorts.blob(base, cam, "blobO", 300, 1150, .12); box = (140, 300, 940, 1252)
    paste(base, SLIP(int((box[2] - box[0]) * S), int((box[3] - box[1]) * S)), X(box[0]) - PAD, X(box[1]) - PAD); rec("c", (box[0], box[1], box[2], box[3] - 13), "receipt"); rec("b", box, "card"); shorts.tape(base, CX, box[1], 1.0)
    for i, s_ in enumerate(("THE APR", "IS THE BILL")): shorts.TB(d, CX, 338 + 108 * i, s_, 96, "a", INK, "m", 1, CARD)
    for i, (l, v, pn, dk, rot) in enumerate((("Interest rate", FG.HOOK["start"], "bank", "k", -4), ("+ Fee", g(FG.FEE), "coins", "o", 4))):
        y = 652 + 158 * i; bx = (186, y - 68, 894, y + 68); q = ease((lt - B.T_AFILL) / .8) if i else 0.0
        if i: appear(lt, B.T_AFILL, .8, "slide")
        paper(base, bx, GREY, 71 + i)
        if q > .01: paper(base, bx, ORANGE, 71 + i, 1, .0 if q < 1 else .38, True, q)
        fill = mix(GREY, ORANGE, q); rec("g", bx, "row")
        dk_ = "k" if (i == 0 or q < .5) else "w"; pic(base, lt, pn, 262, y, 92, -2, (B.T_AFILL + .7,) if i else (), (dk_, 56), rot)
        T(d, 340, y, l, 52, "o", INK, "lm", 1, fill); T(d, 866, y, v, 90 * (1 + (.08 * bump(lt, B.T_AFILL + .5, .8) if i else 0)), "a", INK, "rm", 1, fill)
    for k, yy in enumerate((914, 926)): stroke(d, [(190, yy), (540, yy - 2), (890, yy + 1)], 1, INK, 5 - 2 * k, 9 + k, .8)
    rec("b", (186, 600, 894, 930), "bill rows"); z = 1 + .14 * ease((lt - B.T_ACNT) / .35); appear(lt, B.T_ACNT, .35, "chime"); w = tw("APR " + FG.HOOK["result"], 146, "a")
    hl(d, CX - w * 1.14 / 2 - 8, 1078 - 84, CX + w * 1.14 / 2 + 8, 1078 + 90, mix(CARD, HLC["o"], .95), appear(lt, B.T_ACNT + .25, .45, "marker"))
    T(d, CX, 1078, "APR " + FG.HOOK["result"], 146 * z, "a", INK, "mm", 1, CARD); rec("b", (CX - 200, 1000, CX + 200, 1140), "apr"); SF.label(base, d, lt)
OUT = os.path.join(B.SHD, "jazz_stills")
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); NEW = [a1j, OLD[1], a3j, OLD[3]]; st = B.still_times(); pick = {n: t for n, t in st.items() if t < B.BEATS_T[1] - B.TR_ or B.BEATS_T[2] <= t < B.BEATS_T[3] - B.TR_}
    B.BEATS[:] = OLD; before = {n: B.frame(t) for n, t in pick.items()}; keep = {n: B.frame(t) for n, t in st.items() if n not in pick}
    B.BEATS[:] = NEW; same = all(np.array_equal(keep[n], B.frame(st[n])) for n in keep)
    for n, t in pick.items():
        a = B.frame(t); Image.fromarray(before[n]).save(f"{OUT}/t{t:05.2f}s_{n}_before.jpg", quality=93); Image.fromarray(a).save(f"{OUT}/t{t:05.2f}s_{n}_after.jpg", quality=93)
    def pair(t, nm):
        B.BEATS[:] = OLD; a = B.frame(t); B.BEATS[:] = NEW; b = B.frame(t); o = Image.new("RGB", (2200, 1500), INK); dd = ImageDraw.Draw(o)
        for i, (f, s_) in enumerate(((a, "BEFORE"), (b, "AFTER"))): o.paste(Image.fromarray(f[60:1470]), (10 + 1100 * i, 80)); dd.text((550 + 1100 * i, 42), s_, font=font("o", 48), fill=CREAM, anchor="mm")
        o.save(f"{OUT}/{nm}", quality=93)
    pair(6.0, "compare_1_hook.jpg"); pair(20.6, "compare_2_bill.jpg")
    B.BEATS[:] = NEW; c = B.checks(1 / 30); c["unlisted_texts"] = B.unlisted(c.pop("texts")); ev, mx = B.pacing()
    r = dict(samples=c["samples"], fit_problems=c["problems"], largest_empty_band_px=c["largest_empty_band_px"], blocks_off_centre=c["blocks_off_540_by_more_than_2px"], min_margins_px=c["min_margins_px"],
             scene1_sway=c["scene1_sway_range_px"], unlisted_texts=c["unlisted_texts"], longest_spell_s=mx, other_slides_identical=bool(same), stills_pairs=len(pick), logo=[round(x) for x in B.kit.hud()[2]])
    r["row_label_to_value_px"] = {l: round((866 - tw(v, 90 * 1.08, "a")) - (340 + tw(l, 52, "o")), 1) for l, v in (("Interest rate", FG.HOOK["start"]), ("+ Fee", g(FG.FEE)))}; assert min(r["row_label_to_value_px"].values()) >= 40
    assert not r["fit_problems"] and r["largest_empty_band_px"][0] <= 150 and not r["blocks_off_centre"] and not r["unlisted_texts"] and same, r
    json.dump(r, open(f"{OUT}/jazz_checks.json", "w"), indent=1); print(json.dumps(r))
