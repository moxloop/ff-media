"""E12 Short B: a kitchen, drawn in code (0 credits). A small ray-marched scene: real perspective, window light, soft shadows and contact shade.
python3 kitchen.py -> ../assets/kitchen.png. Generic room, no brand or logo."""
import os, sys, numpy as np, cv2
SS = float(os.environ.get("KQ", "1.5")); W, H = int(720 * SS), int(430 * SS); f32 = np.float32
CAB, OAK, TOP, STEEL, WALL, TILE, FLOOR, GLASS, BRASS, PLANT, CREAMY, SKY = range(12)
B = []                                                                    # boxes: centre, half size, rounding, material. metres; x right, y up, z into the room
def box(x0, x1, y0, y1, z0, z1, m, r=.004): B.append((((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), ((x1 - x0) / 2, (y1 - y0) / 2, (z1 - z0) / 2), r, m))
def doors(xs, y0, y1, z, m=CAB, handle="h"):
    for a, b in zip(xs, xs[1:]):
        g = .006; box(a + g, b - g, y0 + g, y1 - g, z - .02, z, m, .004); i = .055                                   # shaker front: rails stand proud of the panel
        for q in ((a + g, a + i, y0 + g, y1 - g), (b - i, b - g, y0 + g, y1 - g), (a + g, b - g, y1 - i, y1 - g), (a + g, b - g, y0 + g, y0 + i)): box(*q, z - .034, z - .018, m, .003)
        c = (a + b) / 2; hy = y1 - .10 if handle == "h" else y0 + .09; box(c - .07, c + .07, hy, hy + .012, z - .066, z - .054, BRASS, .005)
box(-2.4, -.62, .1, .86, 2.42, 3.0, CAB); box(.02, 1.62, .1, .86, 2.42, 3.0, CAB); box(-2.4, 1.62, 0, .1, 2.5, 3.0, CAB)
doors([-2.4, -1.8, -1.2, -.62], .1, .86, 2.42); doors([.02, .56, 1.09, 1.62], .1, .86, 2.42)
box(-2.45, 1.64, .86, .90, 2.37, 3.0, TOP, .006)                                                                      # worktop
box(-.60, 0, .1, .85, 2.44, 3.0, STEEL); box(-.57, -.03, .16, .64, 2.40, 2.44, STEEL, .006); box(-.52, -.08, .22, .56, 2.392, 2.402, GLASS, .002); box(-.53, -.07, .665, .685, 2.35, 2.37, STEEL, .008)      # oven
for i in range(4): box(-.50 + i * .115, -.455 + i * .115, .745, .79, 2.405, 2.44, STEEL, .012)
box(-.58, -.02, .90, .908, 2.50, 2.92, GLASS, .002)                                                                   # hob
box(-.45, -.15, 1.75, 2.7, 2.72, 3.0, STEEL); box(-.62, .02, 1.62, 1.69, 2.52, 3.0, STEEL); box(-.55, -.05, 1.69, 1.75, 2.62, 3.0, STEEL)          # hood
box(.30, 1.62, 1.48, 2.2, 2.68, 3.0, CAB); doors([.30, .74, 1.18, 1.62], 1.48, 2.2, 2.68, handle="l")                # wall cupboards
box(1.64, 2.5, 0, 2.2, 2.36, 3.0, CAB); doors([1.64, 2.07, 2.5], .1, 1.3, 2.36); doors([1.64, 2.07, 2.5], 1.3, 2.2, 2.36, handle="l")
box(-1.72, -.86, 1.34, 1.37, 2.80, 3.0, OAK); box(-1.72, -.86, 1.78, 1.81, 2.80, 3.0, OAK)                             # oak shelves
for x, h, m in ((-1.64, .15, CREAMY), (-1.52, .11, OAK), (-1.40, .17, CREAMY), (-.98, .13, CAB)): box(x - .045, x + .045, 1.37, 1.37 + h, 2.86, 2.95, m, .02)
for x, h, m in ((-1.62, .10, CAB), (-1.20, .16, CREAMY), (-1.06, .12, CREAMY)): box(x - .05, x + .05, 1.81, 1.81 + h, 2.86, 2.96, m, .025)
box(-1.33, -1.13, 1.37, 1.45, 2.86, 2.96, CREAMY, .02); box(.62, .98, .90, .925, 2.55, 2.80, OAK, .01); box(1.18, 1.28, .90, 1.10, 2.72, 2.82, CREAMY, .03); box(-.95, -.80, .90, 1.04, 2.70, 2.85, CREAMY, .03)
box(-1.35, -.15, .86, .92, .98, 1.62, TOP, .01); box(-1.30, -.20, .1, .86, 1.06, 1.56, OAK)                            # island
for x in (-1.02, -.42): box(x - .005, x + .005, 1.96, 2.72, 1.295, 1.305, GLASS, .004)          # pendant cords
SPH = [((-1.23, 1.52, 2.91), .085, PLANT), ((-1.17, 1.57, 2.90), .06, PLANT), ((-1.29, 1.58, 2.92), .055, PLANT), ((-.95, .985, 1.30), .045, 12), ((-.86, .98, 1.24), .043, 12), ((-.90, .98, 1.36), .043, 13)]
SPH += [((-1.02, 1.86, 1.30), .11, 14), ((-.42, 1.86, 1.30), .11, 14)]
SPH += [((1.23, 1.15 + .05 * k, 2.77 + .03 * (k % 2)), .05 - .006 * k, PLANT) for k in range(4)]
NOPEND = False
def sdf(p, mat=False):
    d = np.minimum(np.minimum(p[:, 1], 3.0 - p[:, 2]), np.minimum(2.7 - p[:, 1], np.minimum(p[:, 0] + 2.5, 2.52 - p[:, 0]))); m = None
    if mat: m = np.select([d == p[:, 1], d == 3.0 - p[:, 2]], [FLOOR, TILE], WALL)
    for c, h, r, k in B:
        q = np.abs(p - np.array(c, f32)) - (np.array(h, f32) - r); e = np.sqrt((np.maximum(q, 0) ** 2).sum(1)) + np.minimum(q.max(1), 0) - r
        if mat: m = np.where(e < d, k, m)
        d = np.minimum(d, e)
    for c, r, k in SPH:
        if k == 14 and NOPEND: continue                          # no stray lamp reflections in the hood
        q = p - np.array(c, f32); e = np.sqrt((q ** 2).sum(1)) - r
        if k == PLANT: e = e + .012 * np.sin(p[:, 0] * 95) * np.sin(p[:, 1] * 88) * np.sin(p[:, 2] * 91)
        if k == 14: e = np.maximum(np.abs(e) - .004, -(p[:, 1] - c[1] + .03))
        if mat: m = np.where(e < d, k, m)
        d = np.minimum(d, e)
    return (d, m) if mat else d
def march(o, v, n, far):
    t = np.full(len(v), .01, f32); live = np.arange(len(v))
    for _ in range(n):
        d = sdf(o[live] + v[live] * t[live, None]); t[live] += d * .95; live = live[(d > .0008) & (t[live] < far)]
        if not len(live): break
    return t
def normal(p):
    e = .0012; k = [np.array(a, f32) for a in ((1, -1, -1), (-1, -1, 1), (-1, 1, -1), (1, 1, 1))]; n = sum(a * sdf(p + a * e)[:, None] for a in k); return n / np.linalg.norm(n, axis=1, keepdims=True)
def soft(p, v, far, k):
    t = np.full(len(p), .02, f32); r = np.ones(len(p), f32)
    for _ in range(34): d = sdf(p + v * t[:, None]); r = np.minimum(r, k * np.maximum(d, 0) / t); t = np.minimum(t + np.clip(d, .015, .25), far)
    return r * r * (3 - 2 * r)
def hsh(a, b): return np.mod(np.sin(a * 127.1 + b * 311.7) * 43758.5453, 1)
def albedo(p, m, n):
    x, y, z = p.T; col = np.zeros((len(p), 3), f32); C = {CAB: (.085, .165, .235), OAK: (.55, .34, .17), TOP: (.84, .82, .78), STEEL: (.50, .51, .52), WALL: (.80, .765, .70), GLASS: (.018, .02, .025), BRASS: (.80, .56, .24), PLANT: (.12, .30, .10), CREAMY: (.80, .75, .66), 12: (.88, .34, .05), 13: (.80, .16, .06), 14: (.90, .42, .08)}
    for k, c in C.items(): col[m == k] = c
    g = np.sin((x * 3 + z * 9) * 9 + 3 * np.sin(x * 6) + y * 60) * .5 + .5; o = m == OAK; col[o] *= (.93 + .07 * g[o] + .05 * np.sin(x[o] * 31 + np.sin(y[o] * 7) * 2))[:, None]
    v = np.abs(np.sin(x * 3.1 + z * 4.3 + 1.3 * np.sin(x * 5 + z * 2.2) + .6 * np.sin(z * 17))); s = m == TOP; col[s] *= (1 - .22 * np.exp(-v[s] * 16))[:, None]
    w = m == TILE; bw, bh = .20, .075; row = np.floor(y / bh); u = x / bw + .5 * np.mod(row, 2); fu, fv = np.mod(u, 1), np.mod(y / bh, 1); grout = (fu < .018) | (fv < .045); tl = np.array((.83, .81, .76), f32) * (.93 + .09 * hsh(np.floor(u), row))[:, None]; tl[grout] = (.60, .57, .52); tl[y > 2.2] = C[WALL]; col[w] = tl[w]
    fl = m == FLOOR; pw = .16; pl = np.floor(x / pw); s_ = z / 1.3 + hsh(pl, 3) * 3; gr = .5 + .5 * np.sin(x * 260 + 5 * np.sin(z * 3 + pl)); fc = np.array((.50, .335, .20), f32) * (.80 + .28 * hsh(pl, np.floor(s_)) + .06 * gr)[:, None]; fc[(np.mod(x / pw, 1) < .02) | (np.mod(s_, 1) < .004)] *= .5; col[fl] = fc[fl]
    return col
WIN = np.array((-2.48, 1.75, 1.35), f32); PEND = [np.array((-1.02, 1.80, 1.30), f32), np.array((-.42, 1.80, 1.30), f32)]
def shade(o, v, depth=0):
    global NOPEND
    if depth: NOPEND = True
    t = march(o, v, 90 if depth == 0 else 45, 9); p = o + v * t[:, None]; _, m = sdf(p, True); n = normal(p); a = albedo(p, m, n); q = p + n * .004
    L = WIN - q; dl = np.linalg.norm(L, axis=1); L /= dl[:, None]; sun = np.clip((n * L).sum(1), 0, 1) * np.clip(L[:, 0] * -1, 0, 1) ** .5 * 7.6 / (1 + dl ** 2) * (soft(q, L, 0, 0) if False else 1)
    sh = np.ones(len(q), f32); tt = np.full(len(q), .03, f32)
    for _ in range(32): d = sdf(q + L * tt[:, None]); sh = np.minimum(sh, np.clip(.5 + 5 * d / tt, 0, 1)); tt = np.minimum(tt + np.clip(d, .02, .3), dl - .06)
    ao = np.ones(len(q), f32)
    for i, h in enumerate((.02, .06, .14, .3)): ao -= np.clip(h - sdf(q + n * h), 0, 1) / h * (.27, .2, .17, .13)[i]
    ao = np.clip(ao, .06, 1); amb = np.array((.34, .36, .40), f32) * (.62 + .38 * n[:, 1:2]) + np.array((.20, .15, .10), f32) * np.clip(-n[:, 1:2] * .5 + .5, 0, 1); c = a * (sun[:, None] * sh[:, None] * np.array((1.0, .93, .82), f32) + amb * ao[:, None] * 1.5)
    for P in PEND + [np.array((-.3, 1.58, 2.7), f32)]:
        l = P - q; dd = np.linalg.norm(l, axis=1); l /= dd[:, None]; c += a * (np.clip((n * l).sum(1), 0, 1) * .26 / (.12 + dd ** 2) * np.clip(l[:, 1] * 1.5, 0, 1) * ao)[:, None] * np.array((1.0, .74, .44), f32)
    r = v - 2 * (v * n).sum(1)[:, None] * n; hl = np.clip((r * L).sum(1), 0, 1); fr = .04 + .96 * (1 - np.clip(-(v * n).sum(1), 0, 1)) ** 5
    sp = np.select([m == STEEL, m == BRASS, m == GLASS, m == TOP, m == CAB, m == TILE], [1.2, 1.4, 1.2, .5, .22, .45], .1); po = np.select([m == STEEL, m == CAB], [26, 20], 60); c += (sp * hl ** po * sh)[:, None] * np.array((1, .95, .86), f32)
    if depth == 0:
        k = np.select([m == STEEL, m == GLASS, m == BRASS, m == TOP, m == FLOOR, m == TILE], [.42, .16, .5, .10, .10, .08], 0) + fr * np.isin(m, (GLASS, TOP, FLOOR, TILE, STEEL, CAB)) * .35; i = np.where(k > .02)[0]
        if len(i): c[i] = c[i] * (1 - .5 * k[i, None]) + shade(q[i], r[i], 1) * k[i, None] * np.where((m[i] == STEEL)[:, None], np.array((.92, .94, .97), f32), 1)
    c[m == 14] += np.array((.35, .15, .03), f32); NOPEND = False; return c.astype(f32)
def main():
    cam, tgt = np.array((.42, 1.52, -1.62), f32), np.array((-.12, 1.15, 2.6), f32); w = tgt - cam; w /= np.linalg.norm(w); u = np.cross((0, 1, 0), w); u /= np.linalg.norm(u); vv = np.cross(w, u); out = np.zeros((H * W, 3), f32); AA = [(.25, .25), (.75, .75)] if SS >= 1 else [(.5, .5)]
    for ax, ay in AA:
        yy, xx = np.mgrid[0:H, 0:W]; sx = (xx + ax - W / 2) / H * .74; sy = -(yy + ay - H / 2) / H * .74; d = (w + sx[..., None] * u + sy[..., None] * vv).reshape(-1, 3).astype(f32); d /= np.linalg.norm(d, axis=1, keepdims=True)
        for i in range(0, len(d), 60000): out[i:i + 60000] += shade(np.broadcast_to(cam, d[i:i + 60000].shape).astype(f32), d[i:i + 60000]) / len(AA)
    im = out.reshape(H, W, 3) * .74; glow = cv2.GaussianBlur(np.maximum(im - .9, 0), (0, 0), 14 * SS); im = im + glow * .5; im = im * (2.51 * im + .03) / (im * (2.43 * im + .59) + .14); im = np.clip(im, 0, 1) ** (1 / 2.2)
    yy, xx = np.mgrid[0:H, 0:W]; im *= (1 - .22 * (((xx / W - .5) ** 2 + (yy / H - .5) ** 2) * 2))[..., None]; o = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets"); os.makedirs(o, exist_ok=True)
    cv2.imwrite(sys.argv[1] if len(sys.argv) > 1 else o + "/kitchen.png", (im[..., ::-1] * 255).astype(np.uint8))
if __name__ == "__main__": main()
