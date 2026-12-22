"""E12 thumbnail A, realistic iceberg drawn in code (0 credits): a lit 3D-style relief (faceted ice, fractures, snow) split by the waterline.
render() returns (RGB float layer, alpha, solid mask) at 1920x1080. Everything seeded: same picture every run."""
import numpy as np, cv2
W, H = 1920, 1080; Q = 2; X0, Y0, X1, Y1 = 880, 130, 1920, 900; WL = 430     # window and waterline, 1920x1080 px
w, h = (X1 - X0) * Q, (Y1 - Y0) * Q; rng = np.random.default_rng(12)
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); px, py = xx / Q + X0, yy / Q + Y0
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def noise(cx, cy, oct_=5, gain=.5):
    out = np.zeros((h, w), np.float32); a = 1; tot = 0
    for o in range(oct_):
        nx, ny = max(2, int(w / Q / cx * 2 ** o) + 3), max(2, int(h / Q / cy * 2 ** o) + 3); out += a * cv2.resize(rng.standard_normal((ny, nx)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); tot += a * a; a *= gain
    return out / tot ** .5
def mask(pts, amp):
    """Outline broken up at several scales, so the edge is chipped rather than ruled."""
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.array([((x - X0) * Q, (y - Y0) * Q) for x, y in pts], np.int32)], 255)
    dx, dy = noise(60, 60, 5, .55) * amp * Q, noise(60, 60, 5, .55) * amp * Q
    return cv2.GaussianBlur(cv2.remap(m, xx + dx, yy + dy, cv2.INTER_LINEAR), (0, 0), 1.0).astype(np.float32) / 255
def facets(n, sx, sy, slope, box, sharp):
    """Broken planes: each pixel follows the tilt of the nearest fracture cells, blended over a narrow ridge so faces meet in edges, not in cracks."""
    qx, qy = px + noise(80, 80, 4) * 12, py + noise(80, 80, 4) * 12; r = np.sqrt((box[2] - box[0]) * (box[3] - box[1]) / n); num = np.zeros((h, w), np.float32); den = num + 1e-20
    for _ in range(n):
        cx, cy = rng.uniform(box[0], box[2]), rng.uniform(box[1], box[3]); gx, gy = rng.normal(0, slope, 2)
        g = np.exp(-sharp * np.minimum((((qx - cx) / sx) ** 2 + ((qy - cy) / sy) ** 2) / r ** 2, 80 / sharp)).astype(np.float32); num += g * (gx * (px - cx) + gy * (py - cy)); den += g
    return num / den
def shade(hgt, L):
    hgt = hgt.astype(np.float32); gx = cv2.Sobel(hgt, cv2.CV_32F, 1, 0, ksize=3, scale=1 / 8) * Q; gy = cv2.Sobel(hgt, cv2.CV_32F, 0, 1, ksize=3, scale=1 / 8) * Q; n = np.sqrt(gx ** 2 + gy ** 2 + 1); L = np.array(L, np.float32); L /= np.linalg.norm(L)
    ao = np.clip((hgt - cv2.GaussianBlur(hgt, (0, 0), 14 * Q)) / 16, -1, 1); return (-gx * L[0] - gy * L[1] + L[2]) / n, -gy / n, ao
mix = lambda a, b, t: a + (b - a) * np.clip(t, 0, 1)[..., None]
C = lambda *c: np.array(c, np.float32)
TOP = [(1118, 445), (1150, 404), (1182, 388), (1206, 336), (1246, 318), (1268, 262), (1302, 246), (1330, 196), (1356, 178), (1384, 210), (1408, 222), (1432, 282), (1470, 302), (1490, 352), (1538, 366), (1566, 404), (1604, 445)]
LOW = [(1062, 415), (1650, 415), (1700, 470), (1712, 540), (1676, 610), (1640, 640), (1610, 704), (1552, 742), (1500, 792), (1428, 806), (1372, 818), (1310, 780), (1262, 772), (1200, 712), (1140, 676), (1098, 610), (1050, 560), (1030, 490)]
def render():
    surf = WL + 3 * np.sin(px / 46) + 2 * np.sin(px / 19 + 1) + noise(90, 40, 3) * 1.6; rgb = np.zeros((h, w, 3), np.float32); al = np.zeros((h, w), np.float32)
    # sky glow, then the sea seen from the side: bright under the surface, falling away with depth; both fade out before the text and the corner
    side = ss(905, 1080, px) * (1 - ss(1690, 1850, px)); dep = np.clip((py - surf) / 400, 0, 1); sea = mix(mix(np.broadcast_to(C(40, 158, 196), (h, w, 3)), C(10, 72, 128), dep * 2.4), C(8, 26, 52), dep * 1.5 - .35)
    ang = (px - 1330) / (py - 40 + 1e-3); ray = np.clip(np.sin(ang * 46 + 1) * .5 + np.sin(ang * 83) * .35 + np.sin(ang * 21 + 2) * .4, 0, 1) * (1 - ss(.05, .85, dep)); sea = sea + ray[..., None] * C(26, 66, 74)
    ell = 1 - ss(.55, 1.0, np.sqrt(((px - 1370) / 480) ** 2 + ((py - WL) / 425) ** 2)); und = py > surf; al = np.where(und, ell * side * .96, 0); rgb = np.where(und[..., None], sea, rgb)
    # ice under water
    m2 = mask(LOW, 7); dt = cv2.distanceTransform((m2 > .5).astype(np.uint8), cv2.DIST_L2, 5) / Q; f1 = facets(26, .8, 1.35, .62, (1000, 380, 1740, 840), 9); f2 = facets(130, .75, 1.4, .42, (1000, 380, 1740, 840), 7)
    hg = 150 * np.sqrt(1 - (1 - np.clip(dt / 230, 0, 1)) ** 2) + cv2.GaussianBlur(f1, (0, 0), 2.2) + .7 * cv2.GaussianBlur(f2, (0, 0), 1.5) + noise(60, 70, 6, .55) * 4.5
    df, up, ao = shade(hg, (-.45, -.75, .55)); lit = np.clip(.22 + .85 * df + .16 * ao - .16 * ss(1380, 1680, px), 0, 1.25); d2 = np.clip((py - surf) / 385, 0, 1)
    ice = mix(mix(np.broadcast_to(C(6, 52, 96), (h, w, 3)), C(38, 152, 190), lit * 1.25), C(190, 242, 244), (lit - .62) * 1.7); ice = mix(ice, C(9, 50, 98), d2 ** 1.3 * .66)
    rim = np.exp(-dt / 11) * (1 - d2 * .7); ice += rim[..., None] * C(34, 92, 100); ice += (np.exp(-(py - surf) / 34) * und)[..., None] * C(70, 96, 88)          # thin edges and the top layer let light through
    ca = np.abs(noise(26, 14, 3)); ice += (np.exp(-ca * 7) * np.exp(-np.clip(py - surf, 0, 999) / 95) * np.clip(up + .5, 0, 1))[..., None] * C(80, 100, 90)
    a2 = m2 * und; rgb = rgb * (1 - a2[..., None]) + ice * a2[..., None]; al = np.maximum(al, a2)
    # ice above water
    m1 = mask(TOP, 5); dt1 = cv2.distanceTransform((m1 > .5).astype(np.uint8), cv2.DIST_L2, 5) / Q; g1 = facets(22, .7, 1.6, .85, (1100, 170, 1620, 450), 10); g2 = facets(110, .65, 1.6, .6, (1100, 170, 1620, 450), 8)
    h1 = 95 * np.sqrt(1 - (1 - np.clip(dt1 / 130, 0, 1)) ** 2) + cv2.GaussianBlur(g1, (0, 0), 1.6) + .65 * cv2.GaussianBlur(g2, (0, 0), 1.1) + noise(38, 60, 6, .55) * 3.2
    df, up, ao = shade(h1, (-.72, -.52, .46)); lit = np.clip(.16 + .92 * df + .15 * ao, 0, 1.3)
    top = mix(mix(np.broadcast_to(C(42, 84, 128), (h, w, 3)), C(150, 196, 222), lit * 1.5), C(252, 253, 252), (lit - .5) * 2.0); top = mix(top, C(250, 252, 252), ss(.35, .75, up) * .55)
    top += (ss(.25, .8, (px - 1360) / 260) * np.clip(1 - lit, 0, 1) * .5)[..., None] * C(120, 62, 14); wet = np.exp(-np.clip(surf - py, 0, 999) / 15); top = mix(top, C(58, 148, 178), wet * .62)       # warm bounce on the shaded side, wet band at the waterline
    a1 = m1 * ~und; rgb = rgb * (1 - a1[..., None]) + top * a1[..., None]; al = np.maximum(al, a1)
    # the surface: a thin bright meniscus with a soft underside
    band = np.exp(-((py - surf) / 2.6) ** 2) * side; soft = np.exp(-np.clip(py - surf, 0, 999) / 9) * und * side; rgb += soft[..., None] * C(60, 84, 80); rgb = mix(rgb, C(214, 246, 250), band * .92); al = np.maximum(al, band)
    k = lambda a: cv2.resize(a.astype(np.float32), (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_AREA); R = np.zeros((H, W, 3), np.float32); A = np.zeros((H, W), np.float32); M = A.copy()
    A[Y0:Y1, X0:X1] = k(al); R[Y0:Y1, X0:X1] = np.stack([k(np.clip(rgb[..., i], 0, 255) * al) for i in range(3)], -1); M[Y0:Y1, X0:X1] = k(np.maximum(a1, a2)); return R, A, M
