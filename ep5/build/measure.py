"""Measured clearances for the Producer self-check (frame px, camera applied), over every 0.25 s sample outside the slides."""
import sys, math, json
sys.dont_write_bytecode = True
import build as B, kit
def gap(a, b):
    dx = max(b[0] - a[2], a[0] - b[2], 0); dy = max(b[1] - a[3], a[1] - b[3], 0); return math.hypot(dx, dy) if dx and dy else max(dx, dy)
def inside_margin(t, c): return min(t[0] - c[0], t[1] - c[1], c[2] - t[2], c[3] - t[3])
def run(ts):
    m = dict(text_in_card=(1e9, None), pic_text=(1e9, None), pic_card_outside=(1e9, None), text_frame_edge=(1e9, None), text_logo=(1e9, None), text_disclaimer=(1e9, None))
    lb, db = kit.LOGO_BOX(), kit.DISCLAIMER_BOX(); hudt = kit.hud()[5]
    def upd(k, v, info):
        if v < m[k][0]: m[k] = (round(v, 1), info)
    for t in ts:
        _, items = B.frame(t, True)
        if not items: continue
        cards = [(b, n) for k, b, n in items if k == "c"]; texts = [(b, s) for k, b, s in items if k == "t"]; pics = [(b, n) for k, b, n in items if k == "i"]
        for tb, s in texts:
            upd("text_frame_edge", min(tb[0], tb[1], B.W - tb[2], B.H - tb[3]), (t, s))
            if s != hudt and not s.startswith(("Example figures", "Illustration, not")) or True:
                for c, cn in cards:
                    if cn in ("logo", "disclaimer", "label", "sting"): continue
                    if kit._hit(tb, c): upd("text_in_card", inside_margin(tb, c), (t, s, cn))
            if s != hudt and s not in (B.LBL_RATES, B.LBL_ILL):
                upd("text_logo", gap(tb, lb), (t, s)); upd("text_disclaimer", gap(tb, db), (t, s))
        for ib, n in pics:
            for tb, s in texts: upd("pic_text", gap(ib, tb), (t, n, s))
            for c, cn in cards:
                if not kit._inside(ib, c, 6): upd("pic_card_outside", gap(ib, c), (t, n, cn))
    return m
if __name__ == "__main__":
    ts = [i * .25 for i in range(int(B.TOTAL / .25))]
    from multiprocessing import Pool
    B.tile2()
    with Pool(2) as p: parts = p.map(run, [ts[j::2] for j in range(2)])
    out = {k: min((pp[k] for pp in parts), key=lambda v: v[0]) for k in parts[0]}
    lb = kit.LOGO_BOX(); out["logo_box"] = [round(v, 1) for v in lb]; out["disclaimer_box"] = [round(v, 1) for v in kit.DISCLAIMER_BOX()]
    print(json.dumps(out, indent=1)); json.dump(out, open("measured_margins.json", "w"), indent=1)
