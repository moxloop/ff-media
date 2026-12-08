"""E10 "Fixed or variable" YouTube Shorts A, B and C (9:16, 1080x1920), built from the hub tab 'Script: E10 fixed or variable'
section 5 (script approved by Darran 30 Nov 2026 19:37; long video approved 8 Dec 2026 15:16).
Narration: the long video's final voice clips cut at pauses plus six new lines from the section 5 table (see short_cuts.py, cuts.json).
Visuals: house-style kit (branch house-style, unchanged) in the current Vox paper look (E22 Short build as template): paper, taped
cards, Anton capitals, stamps, colour cut-outs. Darran's notes applied: about 1 s hold at each scene change (slide leaves 0.85 s
after the last word, the next lands 0.3 s before its first word), nothing empty or static for more than about 3 s, charts say in
words what is above and below the line, pictures with punch (colour cut-outs and the E10 thumbnail artwork).
Logo position as the approved E08 Short A and E22 Short (visible label top y 168).
python3 build_shorts.py A|B|C check | preview t.. | sheet | render
"""
import os, sys, json, math, subprocess, re
os.environ["FF_ORIENT"] = "v"; sys.dont_write_bytecode = True
HS = os.environ.get("FF_KIT", "/home/claude/kit/house-style")
SHD = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(SHD); BD = os.path.join(EP, "build"); AUDL = os.path.join(EP, "audio"); AUDS = os.path.join(SHD, "audio")
sys.path.insert(0, os.path.join(HS, "components"))
import kit
from kit import *
import shorts as SH
from shorts import TB, fig, cap, fz, tape, _stamp_sprite, INKC, notes
import transitions as TRN
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, inspect
import importlib.util as _ilu
_sp = _ilu.spec_from_file_location("e10figures", os.path.join(BD, "figures.py")); FG = _ilu.module_from_spec(_sp); _sp.loader.exec_module(FG)

WHICH = (sys.argv[1:] or ["A"])[0].upper(); assert WHICH in "ABC"
WORK = os.path.join(SHD, "work_" + WHICH); os.makedirs(WORK, exist_ok=True)

# ---------------- figures (every on-screen figure from figures.py, asserted against the script's section 4) ----------------
g = FG.gbp
FIXP, TRKP, GAPP, SAVE0 = g(FG.FIX_PAY, 2), g(FG.TRK_PAY, 2), g(FG.GAP, 2), g(FG.SAVE0)
assert (FIXP, TRKP, GAPP, SAVE0) == ("£1,284.94", "£1,132.20", "£152.74", "£3,666")
RATE_F, RATE_T = f"{FG.FIX * 100:.2f}%", f"{FG.TRK * 100:.2f}%"; assert (RATE_F, RATE_T) == ("5.97%", "4.68%")
BE = f"{FG.BE7:.2f}"; assert BE == "1.73"
RGAP = f"{(FG.FIX - FG.TRK) * 100:.1f}"; assert RGAP == "1.3"
HEADP = g(FG.HEAD, 2); assert HEADP == "£916.44"
AH = {d: round(FG.AHEAD[d]) for d in FG.FUT}; assert AH == {0: 3666, .005: 2637, .01: 1583, .02: -600, -.01: 5643}
PAYS = {d: g(FG.PAYS[d], 2) for d in FG.FUT}; assert list(PAYS.values()) == ["£1,132.20", "£1,189.34", "£1,247.91", "£1,369.16", "£1,022.36"]
ERCP, ERC0, FB12P, FB12R = g(FG.ERC, 2), g(FG.ERC), g(FG.FB12, 2), g(FG.FB12)
assert (ERCP, ERC0, FB12P, FB12R) == ("£3,928.48", "£3,928", "£196,423.95", "£196,424") and FG.P == 200000
# Short A highlighter loops (stage px): text box of the circled figure, stroke-centre line above and below, side room
_fb = lambda x, ytop, v, size: (x - tw(v, size, "a") / 2, ytop + 4, x + tw(v, size, "a") / 2, ytop + cap("a", size)[1])
HEAD0 = g(FG.HEAD); assert HEAD0 == "£916"                                                   # 6-month head start, whole pounds
assert round(FG.BE7 / .25) == 7 and FG.BE7 / .25 < 7                                           # "nearly seven quarter-point rises"
A_FIG = _fb(540, 600, f"{FG.BE7:.2f}", 250); A_TOP, A_BOT, A_SIDE = 527, 904, 116; A_RISE = 50                  # opening: 1.73 (ABOUT above, POINTS below)
C_HS_Y, C_FIG_Y, C_FIG_SZ = 462, 620, 190
C_FIG = _fb(540, C_FIG_Y, HEAD0, C_FIG_SZ); C_TOP, C_BOT, C_SIDE = 565, 845, 115; C_RISE = 48               # ending: £916 (HEAD START above)
SMALL = "Example deals: 5.97% fix vs 4.68% tracker, £200,000, early-Nov 2026 averages \u00b7 one move, then held \u00b7 a stress case, not a forecast"
assert "5.97%" in SMALL and "4.68%" in SMALL and "£200,000" in SMALL
TITLE = "Fixed or Variable: Who Wins When Rates Move?"                                       # title A, chosen by Darran 7 Dec 21:28
DISCLOSURE = "The narration is an AI-generated voice. General information only, not financial advice."   # script section 7, word for word
LAB_RATES, LAB_ILL = "Example figures, not today's rates", "Illustration, not real returns"     # LABEL-RATES (approved 30 Nov) / standard
SUBLINE = "£200,000 · 25 years · two example deals"
C_SMALL = "Example 2% charge on a £200,000 loan"                                                        # Short C ending on-screen text (8 Dec)
assert FB12R == "£196,424" and FG.P == 200000
B_FALL1, B_RISE2 = "BANK RATE FALLS 1 POINT", "BANK RATE RISES 2 POINTS"                            # rate moves in words (8 Dec 20:36)
B_FUTL = {0: ("NO", "CHANGE"), .005: ("+0.5", "POINT"), .01: ("+1", "POINT"), .02: ("+2", "POINTS"), -.01: ("\u22121", "POINT")}
B_SMALL1, B_SMALL2 = "Over 2 years \u00b7 £200,000 example", "one move six months in, then held"           # Short B ending on-screen text (8 Dec)                                           # scene 1 subtitle
FOOT = "Example deals at early-Nov 2026 averages"                                             # scene 1 footer

# ---------------- audio plan ----------------
CUTS = json.load(open(os.path.join(SHD, "cuts.json"))); SP = CUTS["shorts"][WHICH]
def _dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
def _src(k): return os.path.join(AUDS if k.startswith("sh") else AUDL, k + ".mp3")
CLIPS = [(k, a, (b if b is not None else _dur(_src(k)))) for k, a, b in SP["clips"]]
GROUPS = {"A": [[0], [1, 2], [3, 4], [5], [6]], "B": [[0], [1], [2], [3]], "C": [[0], [1, 2], [3], [4]]}[WHICH]
JG, JF, END_DUR = .3, .05, 3.6
DWELL, TR_, LAND = .85, .4, .3                    # scene change: dwell after the last word, paper slide, land before the next first word
SC_GAP = DWELL + TR_ + LAND                       # 1.55 s between the last word of one scene and the first word of the next
# Darran 8 Dec: Short A's head-start -> cushion join must run straight on (voice to voice under about 0.7 s): short dwell, and the
# slide lands just as the first word starts (land < 0 lets the slide finish 0.1 s into the word).
BRIDGE = {("A", 4), ("B", 3), ("C", 3)}; BRIDGE_DW, BRIDGE_LAND = .05, -.1    # B and C endings bridged too (Darran 8 Dec 20:17)
OFF = [0.0] * len(CLIPS); CLIP_END = [0.0] * len(CLIPS); t = 0.0; BEATS_T = [0.0]
for gi, grp in enumerate(GROUPS):
    for j, i in enumerate(grp):
        OFF[i] = t; t += CLIPS[i][2] - CLIPS[i][1]; CLIP_END[i] = t
        if j < len(grp) - 1: t += JG
    dw, ld = (BRIDGE_DW, BRIDGE_LAND) if (WHICH, gi + 1) in BRIDGE else (DWELL, LAND)
    BEATS_T.append(t + dw + TR_)                   # next scene fully landed
    t += dw + TR_ + ld
NARR_END = CLIP_END[-1]; T_END = BEATS_T[-1]; TOTAL = round(T_END + END_DUR, 2)
MK_KEY = {"A": lambda n: "shA_hook" if n.startswith("h_") else "shA_cushion" if n.startswith("c_") else "s01" if n in ("gap", "cheaper", "trk", "jump", "jumps", "fixwins", "longway") else "s07",
          "B": lambda n: "shB_hook" if n.startswith("h_") else "shB_pay" if n.startswith("c_") else "s01" if n in ("never", "fixcosts", "k3666") else "s06",
          "C": lambda n: "shC_hook" if n.startswith("h_") else "shC_trade" if n.startswith("c_") else "s10"}[WHICH]
def ci(k, s):
    for i, (kk, a, b) in enumerate(CLIPS):
        if kk == k and a - .01 <= s <= b + .25: return OFF[i] + min(s, b) - a
    raise KeyError((k, s))
G = {}
for n, v in SP["marks"].items(): G[n] = [ci(MK_KEY(n), x) for x in v] if isinstance(v, list) else ci(MK_KEY(n), v)

# ---------------- captions: one line, one size; split long cues by width, time by character share; none over a hold ----------------
_CF = {}
def _cfont():
    if 40 not in _CF: _CF[40] = font("o", 40)
    return _CF[40]
CAPW = 620
def _fit_lines(s):
    out, cur = [], ""
    for wd in s.split():
        t2 = (cur + " " + wd).strip()
        if _cfont().getlength(t2) <= CAPW: cur = t2
        else: out.append(cur); cur = wd
    return out + [cur]
def _no_orphans(parts):
    """No one-word caption line (8 Dec): pull words from the line before while it fits, or join the word onto it."""
    parts = list(parts)
    for j in range(1, len(parts)):
        if len(parts[j].split()) == 1:
            prev = parts[j - 1].split()
            if _cfont().getlength(parts[j - 1] + " " + parts[j]) <= CAPW: parts[j - 1] = parts[j - 1] + " " + parts[j]; parts[j] = ""
            else:
                while len(parts[j].split()) < 3 and len(prev) > 2 and _cfont().getlength(prev[-1] + " " + parts[j]) <= CAPW:
                    parts[j] = prev.pop() + " " + parts[j]
                parts[j - 1] = " ".join(prev)
    parts = [q for q in parts if q]
    if len(parts) == 1 and len(parts[0].split()) == 1: pass
    return parts
CAPS = []
for i, cues in enumerate(SP["caps"]):
    k, a, b = CLIPS[i]
    for ca, cb, lines in cues:
        ca, cb = OFF[i] + max(ca, a) - a, OFF[i] + min(cb, b) - a
        parts = _no_orphans([p for ln in lines for p in _fit_lines(ln)]); tot = sum(len(p) for p in parts); tt = ca
        for p in parts: CAPS.append([tt, p, i]); tt += (cb - ca) * len(p) / tot
CAPROWS = []
for j, (a, s, i) in enumerate(CAPS):
    nxt = CAPS[j + 1][0] if j + 1 < len(CAPS) else NARR_END
    CAPROWS.append((a, min(nxt - .02, CLIP_END[i] + .15), s))
for a, b, s in CAPROWS:
    assert _cfont().getlength(s) <= CAPW, s
    for bad in ("%", "ISA", "SIPP", "401", "".join(map(chr, (109, 111, 120, 108, 111, 111, 112)))): assert bad.lower() not in s.lower(), s

def build_audio():
    inp, fc = [], ""
    for i, (k, a, b) in enumerate(CLIPS):
        inp += ["-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", _src(k)]; ms = int(round(OFF[i] * 1000))
        fc += f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d={JF},afade=t=out:st={b - a - JF:.3f}:d={JF},adelay={ms}|{ms}[c{i}];"
    n = len(CLIPS); fc += "".join(f"[c{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0,apad=whole_dur={TOTAL},asplit=2[v1][v2];"
    inp += ["-stream_loop", "-1", "-i", os.path.join(HS, "sfx", "music.mp3")]
    fc += f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{TOTAL},asetpts=PTS-STARTPTS,volume=0.12,afade=t=in:d=1,afade=t=out:st={TOTAL - 1.2}:d=1.2[m];"
    fc += "[m][v2]sidechaincompress=threshold=0.02:ratio=10:attack=30:release=600[duck];[v1][duck]amix=inputs=2:normalize=0,atrim=0:" + str(TOTAL) + "[o]"
    raw = os.path.join(WORK, "raw.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inp, "-filter_complex", fc, "-map", "[o]", "-ar", "48000", raw], check=True)
    r = subprocess.run(["ffmpeg", "-i", raw, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"):r.rindex("}") + 1]); out = os.path.join(WORK, "mix.wav")
    lf = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=192000,alimiter=limit=0.79:level=false,aresample=48000")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", lf, "-ar", "48000", out], check=True); return out

# ---------------- logo: as E08 Short A / E22 Short (visible label top y 168), disclaimer on the same row ----------------
LOGO_Y, DISC_Y = 143, 180
_src_h = inspect.getsource(kit.hud).replace("(SAFE[0], 196)", "(SAFE[0], LOGO_Y)").replace("(SAFE[2] - w2, 214, SAFE[2], 214 + h2)", "(SAFE[2] - w2, DISC_Y, SAFE[2], DISC_Y + h2)")
assert "LOGO_Y" in _src_h and "DISC_Y" in _src_h
kit.__dict__["LOGO_Y"] = LOGO_Y; kit.__dict__["DISC_Y"] = DISC_Y; exec(compile(_src_h, "hud", "exec"), kit.__dict__); kit._HUD = None

# ---------------- pictures: E10 colour cut-outs and thumbnail artwork (shorts/assets), then the kit ----------------
_orig = V._asset
@lru_cache(maxsize=None)
def _asset(name):
    p = os.path.join(SHD, "assets", name + ".png"); return Image.open(p).convert("RGBA") if os.path.exists(p) else _orig(name)
V._asset = _asset

CA, LA, RA = 540, 210, 870
CAP_BAND = (210, 1352, 870, 1436)
DORANGE = (214, 104, 8)
def TC(d, ytop, s, size, f="a", fill=INK, a=1.0, on=PAPER, maxw=640):
    size = fz(s, size, f, maxw); TB(d, CA, ytop, s, size, f, fill, "m", a, on)
def label(d, t, s, t0):
    TB(d, CA, 1298, s, 28, "sb", MUTED, "m", fa(t, t0, .3), PAPER)
def bump(t, t0, dd=.7): u = clamp((t - t0) / dd); return math.sin(math.pi * u) ** 2 if 0 < u < 1 else 0.0
def pulse(t, ts, amp=.08): return 1 + amp * sum(bump(t, x) for x in ts)
def stampv(base, t, text, size, role, x, y, t0, rot=-8, a_=1.0):
    if t < t0: return
    appear(t, t0, .2, "pop"); u = clamp((t - t0) / .16); sc = 1 + .28 * (1 - eout(u))
    bb = rot_paste(base, _stamp_sprite(text, size, INKC[role], rot), x, y, 0, sc, min(1, .35 + u) * a_); rec("t", bb, text)
def write_on(s, t, t0, cps=28): n = int(clamp((t - t0) * cps / max(1, len(s))) * len(s)); return s[:n]
def hcard(base, d, t, box, t0, role, head, seed, hsize=40, note=None):
    """Card with a coloured header strip (fix orange / tracker blue / kraft)."""
    a = panel(base, t, box, t0, CARD, seed=seed)
    if a > .5:
        fill = {"o": ORANGE, "b": BLUE, "k": KRAFT}[role]; strip(base, t, (box[0], box[1], box[2], box[1] + 70), t0 + .1, fill, .3, seed, None)
        mw = box[2] - box[0] - 60
        if note:                                    # small "example deal" note at the right of the header strip (QA minor, 8 Dec)
            TB(d, box[2] - 28, box[1] + 24, note, 32, "c", CARD if role == "b" else INK, "r", fa(t, t0 + .4, .2), fill); mw -= tw(note, 32, "c") + 30
        TB(d, box[0] + 28, box[1] + 20, head, hsize, "o", CARD if role == "b" else INK, "l", fa(t, t0 + .3, .2), fill, maxw=mw)
    return a

def _hloop(fbox, top, bot, side, seed, rise=60):
    """Stage points, angles and width factors of a hand-drawn highlighter loop round the text box fbox: an irregular, lopsided,
    slightly tilted oval (stroke centre about y=top above and y=bot below, side px beyond the box at the sides). It starts at the
    top right, goes clockwise round once and finishes outside and above its start with a clear gap, flicking off: the ends never
    meet, as when a person circles something. Wobble and pressure are low-frequency and fixed per seed (no frame-to-frame jitter)."""
    r = __import__("random").Random(seed); ph = [r.uniform(0, 6.3) for _ in range(5)]
    cx, cy = (fbox[0] + fbox[2]) / 2, (top + bot) / 2; ry0 = (bot - top) / 2; rx0 = (fbox[2] - fbox[0]) / 2 + side; tilt = math.radians(-3.5)
    A0, SW, N = -50.0, 390.0, 160
    pts, ang, wf = [], [], []
    for i in range(N + 1):
        u = i / N; deg = A0 + SW * u; a = math.radians(deg); c, s_ = math.cos(a), math.sin(a)
        rx = rx0 * (1.02 if c > 0 else 1.0); ry = ry0 * (1.0 if s_ < 0 else .985)                  # lopsided: fuller right, flatter bottom
        k = .99 + .018 * math.sin(2 * a + ph[0]) + .011 * math.sin(3 * a + ph[1])
        x, y = rx * k * c, ry * k * s_
        f = clamp((deg - 282) / 58); f = 1 - (1 - f) ** 2; x += 10 * f; y -= rise * f                               # second time round: rides above the start
        if u > .95: fl = (u - .95) / .05; x += 16 * fl * fl; y -= 24 * fl * fl                    # flick off, up and out
        pts.append((cx + x * math.cos(tilt) - y * math.sin(tilt), cy + x * math.sin(tilt) + y * math.cos(tilt))); ang.append(deg)
        wf.append((1 + .10 * math.sin(1.7 * a + ph[2]) + .05 * math.sin(4.3 * a + ph[3])) * (.8 + .2 * clamp(u / .03)) * (1 - .5 * clamp((u - .94) / .06)))
    return pts, ang, wf
HRING_ALPHA = .70
def hring(base, fbox, top, bot, side, p, col=ORANGE, w=22, seed=11, rise=60):
    """Highlighter-pen loop (Darran 8 Dec: thicker, like a highlighter, not quite joined, as if a person drew it). Drawn on over p
    like the old ring; pressure varies along the stroke and tapers at the flick. Multiplied onto the paper (HRING_ALPHA) so the ink
    under it stays black."""
    if p <= .01: return
    pts, ang, wf = _hloop(fbox, top, bot, side, seed, rise); n = max(2, int(round(len(pts) * clamp(p))))
    m = Image.new("L", base.size, 0); md = ImageDraw.Draw(m)
    for (a0, b0), (a1, b1), f in zip(pts[:n - 1], pts[1:n], wf[1:n]):
        wp = max(2, w * f * S); x0, y0, x1, y1 = X(a0), X(b0), X(a1), X(b1)
        md.line([(x0, y0), (x1, y1)], fill=255, width=int(round(wp)))
        md.ellipse([x1 - wp / 2, y1 - wp / 2, x1 + wp / 2, y1 + wp / 2], fill=255)
    q = pts[0]; wp = w * wf[0] * S; md.ellipse([X(q[0]) - wp / 2, X(q[1]) - wp / 2, X(q[0]) + wp / 2, X(q[1]) + wp / 2], fill=255)
    a = (np.asarray(m.filter(ImageFilter.GaussianBlur(1.3))).astype(np.float32) / 255 * HRING_ALPHA)[..., None]
    tint = np.array(col, np.float32) / 255
    arr = np.asarray(base).astype(np.float32) * (1 - a + a * tint)
    base.paste(Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)))
def hring_clear(fbox, top, bot, side, w, seed, boxes, gap=6, rise=60):
    """Fit check for the loop: smallest distance (stage px) from the stroke edge to any text box; asserted >= gap."""
    pts, _, wf = _hloop(fbox, top, bot, side, seed, rise); best = 1e9
    for (x, y), f in zip(pts, wf):
        for b in boxes:
            dx = max(b[0] - x, 0, x - b[2]); dy = max(b[1] - y, 0, y - b[3]); best = min(best, math.hypot(dx, dy) - w * f / 2 - 1.5)   # 1.5 px for the soft edge
    assert best >= gap, (round(best, 1), fbox); return round(best, 1)

# =============================== Short A: the break-even rise (scenes 1 and 7) ===============================
def a_open(base, d, t):
    TC(d, 320, "THE BREAK-EVEN RISE", 84)
    box = (LA, 430, RA, 1000); panel(base, t, box, -1, CARD, seed=17, sfx=None); tape(base, CA, 430, 1.0)
    TB(d, CA, 452, "ABOUT", 60, "o", MUTED, "m", 1.0, CARD)                    # 38 px higher (room for the loop)
    TB(d, CA, 600, BE, 250, "a", INK, "m", 1.0, CARD); ch = cap("a", 250)[1]
    TB(d, CA, 600 + ch + 100, "POINTS", 76, "o", INK, "m", 1.0, CARD)          # 60 px lower than before (room for the loop)
    hring(base, A_FIG, A_TOP, A_BOT, A_SIDE, appear(t, G["h_far"], .6, "marker"), ORANGE, 22, 11, A_RISE)
    for x, txt, fill, fg, t0, rot in ((380, f"{RATE_F} FIX", ORANGE, INK, .85, -2), (700, f"{RATE_T} TRACKER", BLUE, CARD, 1.05, 2)):
        tag(base, t, x, 1090, ((txt, 46, "a"), ("example deal", 32, "c")), 46, t0, fill, fg, rot)
    TB(d, CA, 1190, "below: tracker; above: fix", 56, "c", INK, "m", fa(t, G["h_before"], .3), PAPER)
    label(d, t, LAB_RATES, -1)
def a_deals(base, d, t):
    TB(d, CA, 318, SUBLINE, 44, "o", INK, "m", 1.0, PAPER, maxw=640)
    for (y0, role, head, val, pic, disc, t0, pt) in ((380, "o", f"2-YEAR FIX {RATE_F}", FIXP, "padlock", "o", BEATS_T[1] - .2, [G["fixwins"], G["longway"]]),
                                                     (780, "b", f"TRACKER {RATE_T}", TRKP, "house3d", "b", BEATS_T[1] - .2, [G["trk"], G["cheaper"], G["jumps"]])):
        box = (LA, y0, RA, y0 + 260); a = hcard(base, d, t, box, t0, role, head, 21 + y0 % 9, note="example deal")
        if a < .5: continue
        z = pulse(t, pt, .1); vt = y0 + 95; TB(d, LA + 30, vt, val, 96 * z, "a", INK, "l", 1.0, CARD); ch = cap("a", 96)[1]
        TB(d, LA + 30, vt + ch + 18, "a month", 34, "o", MUTED, "l", 1.0, CARD)
        cut(base, t, pic, RA - 95, y0 + 186 + hop(t, pt, 5), 100, t0 + .45, rot=-6 if role == "o" else 5, duo=False, disc=(disc, 62), sfx=None)
        if role == "o": underline(d, LA + 30 + tw("a month", 34, "o") + 20, LA + 30 + tw(val, 96, "a"), vt + ch + 30, appear(t, G["fixwins"] + .3, .5, "marker"), ORANGE, 6)
    tg = tag(base, t, CA, 728, (("Tracker starts", 30, "c"), (f"{GAPP} a month cheaper", 44, "a")), 44, G["gap"] - .1, DISC["g"], INK, -1.5, pad=(22, 9))
    cut(base, t, "rates_jump", CA, 1185 + hop(t, [G["jump"], G["jumps"]], 12), 150 * pulse(t, [G["jump"]], .05), BEATS_T[1] - .1, rot=-3, duo=False, sfx="pop")
    label(d, t, LAB_RATES, -1)
def hop(t, ts, h=16): return -h * sum(bump(t, x, .6) for x in ts)
def a_be(base, d, t):
    TB(d, CA, 318, "How far must rates rise", 46, "o", INK, "m", 1.0, PAPER); TB(d, CA, 376, "before the fix wins?", 46, "o", INK, "m", 1.0, PAPER)
    box = (LA, 450, RA, 1210); a = panel(base, t, box, BEATS_T[2] - .3, CARD, seed=33)
    if a < .5: return
    t0 = BEATS_T[2]
    def yr(r): return 1110 - r * 200
    yb = yr(float(BE)); AX = 420
    if t >= G["below"]: hl(d, AX + 6, yb + 3, RA - 24, yr(0) + 12, mix(CARD, HLC["b"], .55), appear(t, G["below"] + .1, .5, "marker"))
    if t >= G["above"]: hl(d, AX + 6, yr(3.0), RA - 24, yb - 3, mix(CARD, HLC["o"], .55), appear(t, G["above"] + .1, .5, "marker"))
    graph(d, box, a=fa(t, t0, .25))
    d.line([X(AX), X(yr(3.0)), X(AX), X(yr(0))], fill=mix(CARD, INK, fa(t, t0 + .1)), width=int(4 * S))
    for i, (r, nm) in enumerate(((0, "NO CHANGE"), (.5, "+0.5"), (1.0, "+1.0"), (2.0, "+2.0"))):
        ta = t0 + .25 + .22 * i; a_ = fa(t, ta, .25)
        d.line([X(AX - 14), X(yr(r)), X(AX + 14), X(yr(r))], fill=mix(CARD, INK, a_), width=int(4 * S))
        TB(d, AX - 26, yr(r) - cap("o", 30)[1] / 2, nm, 30, "o", INK, "r", a_, CARD, maxw=170)
        zc = BLUE if r < float(BE) else DORANGE; zt = G["below"] if r < float(BE) else G["above"]
        if t >= zt: d.ellipse([X(AX - 11), X(yr(r) - 11), X(AX + 11), X(yr(r) + 11)], fill=mix(CARD, zc, fa(t, zt + .2)))
    TB(d, 650, 680, "?", 240, "c", MUTED, "m", fa(t, t0 + .5, .3) * (1 - fa(t, G["be"], .3)), CARD)
    p = appear(t, G["be"], .8, "marker")
    if p > .01: d.line([X(AX), X(yb), X(AX + (RA - 24 - AX) * ease(p)), X(yb)], fill=INK, width=int(7 * S))
    TB(d, 650, yb - 16 - cap("a", 44)[1], f"ABOUT {BE} POINTS", 44, "a", INK, "m", fa(t, G["be"] + .5, .3), CARD)
    TB(d, 650, yb - 200, "ABOVE THE LINE:", 30, "o", DORANGE, "m", fa(t, G["above"] + .3), CARD)
    TB(d, 650, yb - 160, "FIX CHEAPER", 52, "a", DORANGE, "m", fa(t, G["above"] + .4), CARD)
    TB(d, 650, yb + 40, "BELOW THE LINE:", 30, "o", BLUE, "m", fa(t, G["below"] + .3), CARD)
    TB(d, 650, yb + 80, "TRACKER CHEAPER", 52, "a", BLUE, "m", fa(t, G["below"] + .4), CARD)
    TB(d, CA, 1150, "Example deals; one move, then held", 40, "c", MUTED, "m", fa(t, G["sixm"], .3), CARD)
    label(d, t, LAB_RATES, -1)
def a_head(base, d, t):
    t0 = BEATS_T[3]; box = (LA, 330, RA, 1150); a = panel(base, t, box, t0 - .3, CARD, seed=41)
    if a < .5: return
    tape(base, CA, 330, fa(t, t0)); ruled(d, box, fa(t, t0, .3))
    TB(d, CA, 372, "FIGURES FORWARD CALCULATION", 38, "o", INK, "m", 1.0, CARD); TB(d, CA, 426, "worked example", 42, "c", MUTED, "m", 1.0, CARD)
    rows = ((520, "Gap between the rates", f"about {RGAP} points", G["gap13"]), (690, "Tracker's 6-month head start", HEADP, G["head"]))
    for y0, lab, val, tt in rows:
        TB(d, LA + 40, y0, lab, 38, "o", MUTED, "l", fa(t, tt - .1), CARD); fig(d, t, LA + 40, y0 + 56, val, 76, tt + .1, INK, "l", CARD, snd=True)
    cut(base, t, "coin", RA - 105 + 8 * bump(t, G["nine"]), 832, 110, G["nine"] - .2, rot=-8, duo=False, disc=("k", 70), sfx="pop")
    # (8 Dec QA must-fix: the "Break-even rise / about 1.73 points" row came in on the last word and flashed before the slide; dropped)
    TB(d, CA, 1095, FOOT, 38, "c", MUTED, "m", 1.0, CARD)
    label(d, t, LAB_RATES, -1)
def a_close(base, d, t):
    """Ending 'The cushion' (Darran 8 Dec 16:37): head start circled, then the quarter-point rises, then the small print."""
    t0 = BEATS_T[4]; TC(d, 320, "THE CUSHION", 84)                       # heading per coordinator 8 Dec
    box = (LA, 430, RA, 1060); panel(base, t, box, t0 - .3, CARD, seed=51); tape(base, CA, 430, fa(t, t0))
    TB(d, CA, C_HS_Y, "6-MONTH HEAD START", 54, "o", INK, "m", fa(t, t0 - .2), CARD)
    TB(d, CA, C_FIG_Y, HEAD0, C_FIG_SZ, "a", INK, "m", fa(t, t0 - .2), CARD)
    hring(base, C_FIG, C_TOP, C_BOT, C_SIDE, appear(t, G["c_cush"], .6, "marker"), ORANGE, 20, 23, C_RISE)
    p7 = fa(t, G["c_seven"] - .1, .3)
    TB(d, CA, 870, "\u2248 7 QUARTER-POINT RISES", 62, "a", DORANGE, "m", p7, CARD, dy=-18 * (1 - p7), maxw=600)
    TB(d, CA, 950, "IN 6 MONTHS", 62, "a", DORANGE, "m", fa(t, G["c_seven"] + .25, .3), CARD, maxw=600)
    w6 = tw("IN 6 MONTHS", 62, "a"); underline(d, CA - w6 / 2, CA + w6 / 2, 1024, appear(t, G["c_big"], .5, "marker"), ORANGE, 6)   # on "big, fast jump"
    if fa(t, G["c_jump"] + .2) > .03:
        a = panel(base, t, (LA, 1090, RA, 1240), G["c_jump"] + .2, KRAFT, seed=57, sfx=None)
        for k, ln in enumerate(V.wrap(SMALL, 28, "o", 600)): TB(d, CA, 1106 + 40 * k, ln, 28, "o", INK, "m", fa(t, G["c_jump"] + .4, .3), KRAFT)
    label(d, t, LAB_RATES, -1)

# =============================== Short B: five futures (scene 6) ===============================
FUTS = [(0, "NO CHANGE"), (.005, "+0.5"), (.01, "+1.0"), (.02, "+2.0"), (-.01, "\u22121.0")]
def b_open(base, d, t):
    for (y0, role, head, val, sub, t0, mk) in ((330, "b", B_FALL1, g(AH[-.01]), "TRACKER AHEAD", -1, G["h_ahead"]),          # Darran 8 Dec 20:36:
                                              (800, "o", B_RISE2, g(-AH[.02]), "TRACKER BEHIND", .55, G["h_behind"])):       # say what moves, and by how much
        box = (LA, y0, RA, y0 + 420); a = panel(base, t, box, t0, CARD, seed=60 + y0 % 7, sfx=None if t0 < 0 else "slide")
        if a < .5: continue
        fill = BLUE if role == "b" else ORANGE; strip(base, t, (LA, y0, RA, y0 + 76), t0, fill, .01 if t0 < 0 else .3, y0, None)
        TB(d, LA + 30, y0 + 22, head, 44, "o", CARD if role == "b" else INK, "l", 1.0 if t0 < 0 else fa(t, t0 + .2, .2), fill)
        size = 190 if sub else 130; TB(d, CA, y0 + 130, val, size * pulse(t, [mk] + ([G["h_tracker"] + .2, G["h_tracker"] + 1.7] if sub else []), .06), "a", INK, "m", 1.0 if t0 < 0 else fa(t, t0 + .25, .2), CARD, maxw=600)
        if sub: TB(d, CA, y0 + 130 + cap("a", 190)[1] + 30, sub, 58, "o", BLUE if role == "b" else DORANGE, "m", 1.0 if t0 < 0 else fa(t, t0 + .3, .2), CARD)
        yy = y0 + 130 + cap("a", size)[1] + (110 if sub else 40)
        underline(d, CA - 220, CA + 220, yy, appear(t, mk + .2, .5, "marker"), BLUE if role == "b" else ORANGE, 6)
    label(d, t, LAB_ILL, -1)
def b_ctx(base, d, t):
    t0 = BEATS_T[1]; TB(d, CA, 318, SUBLINE, 44, "o", INK, "m", 1.0, PAPER, maxw=640)
    for (x0, x1, role, head, rate, pay, pic, pt) in ((LA, 525, "o", "2-YEAR FIX", RATE_F, FIXP, "padlock", [G["fixcosts"]]), (555, RA, "b", "TRACKER", RATE_T, TRKP, "house3d", [])):
        box = (x0, 420, x1, 900); a = hcard(base, d, t, box, t0 - .3, role, head, 70 + x0 % 5)
        if a < .5: continue
        cx = (x0 + x1) / 2; z = pulse(t, pt, .1)
        TB(d, cx, 520, rate, 96 * z, "a", INK, "m", 1.0, CARD); TB(d, cx, 600, "example deal", 34, "c", MUTED, "m", 1.0, CARD)
        TB(d, cx, 660, pay, 44, "o", INK, "m", 1.0, CARD); TB(d, cx, 716, "a month", 32, "o", MUTED, "m", 1.0, CARD)
        cut(base, t, pic, cx, 834, 90, t0, rot=-6 if role == "o" else 5, duo=False, disc=(role, 56), sfx=None)
    tag(base, t, CA, 1050, ((f"about {SAVE0} over 2 years", 54, "a"), ("if nothing moves", 40, "c")), 54, G["k3666"] - .1, DISC["g"], INK, -1.5)
    underline(d, CA - 230, CA + 230, 1135, appear(t, G["k3666"] + 2.2, .5, "marker"), DGREEN, 5)
    label(d, t, LAB_RATES, -1)
B_BASE, B_X0, B_X1 = 880, 300, 860
def b_chart(base, d, t):
    t0 = BEATS_T[2]; TC(d, 320, "FIVE FUTURES", 84)
    box = (LA, 420, RA, 1270); a = panel(base, t, box, t0 - .3, CARD, seed=81)
    if a < .5: return
    slot = (B_X1 - B_X0) / 5; bw = 64; scale = 280 / max(abs(v) for v in AH.values())
    f, pay, val = G["f"], G["pay"], G["val"]
    if t >= G["fixwins"]:                                                       # the scene's one moment: orange tint on the +2.0 bar
        x = B_X0 + slot * 3.5; hl(d, x - slot / 2 + 4, B_BASE - 50, x + slot / 2 - 4, 1042, mix(CARD, HLC["o"], .6), appear(t, G["fixwins"] + .2, .45, "marker"))
    graph(d, box, a=fa(t, t0, .25))
    TB(d, CA, 448, "DIFFERENCE OVER 2 YEARS", 30, "o", MUTED, "m", fa(t, t0 + .1), CARD)
    assert all((FG.AHEAD[dl] > 0) == (dl != .02) for dl, _ in FUTS)                # direction asserted: + = tracker ahead
    for s_, yy, col, up_, ta in (("TRACKER CHEAPER BY", 498, BLUE, True, t0 + .3), ("FIX CHEAPER BY", 1066, DORANGE, False, t0 + .4)):
        TB(d, CA + 18, yy, s_, 38, "o", col, "m", fa(t, ta), CARD); ax = CA + 18 - tw(s_, 38, "o") / 2 - 26; ch_ = cap("o", 38)[1]
        arrow(d, (ax, yy + ch_ + 4) if up_ else (ax, yy - 4), (ax, yy - 6) if up_ else (ax, yy + ch_ + 6), appear(t, ta, .4, None), col, 5, 0)
    if t >= t0 + .2:
        d.line([X(220), X(B_BASE), X(B_X1), X(B_BASE)], fill=mix(CARD, INK, fa(t, t0 + .2, .3)), width=int(4 * S))
        TB(d, 258, B_BASE - 64, "FIX =", 22, "o", INK, "m", fa(t, t0 + .3), CARD); TB(d, 258, B_BASE - 34, "TRACKER", 22, "o", INK, "m", fa(t, t0 + .3), CARD)
    for i, (dl, name) in enumerate(FUTS):
        x = B_X0 + slot * (i + .5); v = AH[dl]; hgt = abs(v) * scale; up = v > 0; tm = f[i]
        top, bot = (B_BASE - hgt, B_BASE) if up else (B_BASE, B_BASE + hgt)
        aa = appear(t, tm + .2, .36, "pop")
        if t >= tm + .2:
            w_, h_ = max(4, int(bw * S)), max(4, int((bot - top) * S))
            rot_paste(base, panel_sprite(w_, h_, DISC["b"] if up else DISC["o"], 31 + i, False, .3), x, (top + bot) / 2, 0, .82 + .18 * back(clamp((t - tm - .2) / .36)), min(1, aa * 2.2))
        tv = max(tm + .3, val[i]); vs = g(abs(v)); vsz = fz(vs, 40, "a", slot - 10); vp = [val[i] + .1] + ([(val[i] + f[i + 1]) / 2] if i < 4 else [])
        if up: TB(d, x, top - 12 - cap("a", vsz)[1], vs, vsz * pulse(t, vp, .1), "a", INK, "m", fa(t, tv, .25), CARD)
        else:
            TB(d, x, bot + 12, vs, vsz * pulse(t, vp, .1), "a", INK, "m", fa(t, tv, .25), CARD)
            TB(d, x, bot + 12 + cap("a", vsz)[1] + 10, "FIX AHEAD", 20, "o", DORANGE, "m", fa(t, tv, .25), CARD)
        nl = B_FUTL[dl]; nz = fz("CHANGE", 22, "o", slot - 12); nz1 = 28 if nl[0] != "NO" else nz
        for j, s_ in enumerate(nl):
            zz = nz1 if j == 0 else nz
            ny = (B_BASE + 16 + (0 if j == 0 else cap("o", nz1)[1] + 8)) if up else (B_BASE - 16 - cap("o", nz)[1] - (cap("o", nz)[1] + 8 if j == 0 else 0))
            TB(d, x, ny, s_, zz * pulse(t, [tm + 2.0], .12), "o", INK, "m", fa(t, tm + .3, .25), CARD, maxw=slot - 10)
        tp = max(tm + .5, pay[i] + (.9 if i in (0, 4) else 0)); ap = fa(t, tp, .3)
        if ap > .03:
            ps = PAYS[dl]; psz = fz(ps, 27, "o", slot - 26); hh = cap("o", psz)[1] / 2 + 9                # enlarged 8 Dec (was 20)
            py = (B_BASE + 100) if up else (bot + 12 + cap("a", vsz)[1] + 10 + 24 + 34); hw = tw(ps, psz, "o") / 2 + 9; col = mix(CARD, MUTED, ap)
            d.rounded_rectangle([X(x - hw), X(py - hh), X(x + hw), X(py + hh)], radius=int(7 * S), outline=col, width=int(2 * S))
            TB(d, x, py - cap("o", psz)[1] / 2, ps, psz * pulse(t, [tp + 2.0], .1), "o", INK, "m", ap, CARD)
        if i != 3 and up:
            tickmark(d, x, top - 12 - cap("a", vsz)[1] - 22, appear(t, G["four"] + .4 + .18 * [0, 1, 2, 0, 3][i], .3, "marker"), BLUE)
    kp = fa(t, pay[0] + .9, .3)
    if kp > .03:
        km = mix(CARD, MUTED, kp); d.rounded_rectangle([X(246), X(1112), X(294), X(1144)], radius=int(6 * S), outline=km, width=int(2 * S))
        TB(d, 308, 1128 - cap("o", 30)[1] / 2, "= TRACKER'S MONTHLY PAYMENT", 30, "o", INK, "l", kp, CARD)                   # enlarged 8 Dec (was 24)
    TB(d, 250, 1160, "BAR LABELS: CHANGE IN BANK RATE, SIX MONTHS IN", 26, "o", INK, "l", fa(t, t0 + .5), CARD, maxw=600)   # axis label (8 Dec 20:36)
    TB(d, CA, 1200, "4 of 5: tracker ahead", 50, "c", INK, "m", fa(t, G["four"], .4), CARD)
    label(d, t, LAB_ILL, -1)
def tickmark(d, x, y, p, col=INK, w=6, k=.6, seed=31): stroke(d, [(x - 15 * k, y - 13 * k), (x, y), (x + 30 * k, y - 36 * k)], p, col, w, seed, .6)
def b_close(base, d, t):
    """Ending (Darran 8 Dec 20:17): the small print moves on screen; the line says what the fix's extra cost buys."""
    t0 = BEATS_T[3]
    for (x0, x1, role, head, val, sub) in ((LA, 525, "b", "BANK RATE \u22121 POINT", g(AH[-.01]), "TRACKER AHEAD"), (555, RA, "o", "BANK RATE +2 POINTS", g(-AH[.02]), "TRACKER BEHIND")):
        box = (x0, 330, x1, 740); a = hcard(base, d, t, box, t0 - .3, role, head, 90 + x0 % 7, hsize=34)
        if a < .5: continue
        cx = (x0 + x1) / 2; TB(d, cx, 450, val, 110, "a", INK, "m", 1.0, CARD, maxw=280); TB(d, cx, 600, sub, 60, "o", BLUE if role == "b" else DORANGE, "m", 1.0, CARD, maxw=270)
    TB(d, CA, 780, B_SMALL1, 48, "o", INK, "m", fa(t, t0 - .2), PAPER, maxw=640)
    TB(d, CA, 846, B_SMALL2, 44, "c", MUTED, "m", fa(t, t0 - .1), PAPER, maxw=640)
    tag(base, t, CA, 990, (("the fix's extra cost buys", 34, "c"), ("A PAYMENT THAT CAN'T JUMP", 50, "a")), 50, G["c_pay"] - .1, DISC["o"], INK, -1.5)
    rk = round(5 * math.sin(2.2 * (t - G["c_nobody"]))) if t > G["c_nobody"] else -3
    cut(base, t, "scale_brass", CA, 1200, 120, G["c_nobody"] - .2, rot=rk, duo=False, disc=("k", 76), sfx="pop")
    label(d, t, LAB_ILL, -1)

# =============================== Short C: the exit charge (scene 10) ===============================
ASIDE = f"A YEAR IN \u00b7 2% OF {FB12R}"
def c_open(base, d, t):
    fu = math.sin(math.pi * clamp((t - 1.0) / 1.5)) ** 2 if 1.0 <= t <= 2.5 else 0.0       # FOC-1: the aside grows while the rest dims
    box = (LA, 330, RA, 900); panel(base, t, box, -1, CARD, seed=17, sfx=None); tape(base, CA, 330, 1.0)
    TB(d, CA, 392, "EXAMPLE 2% CHARGE", 46, "o", MUTED, "m", 1.0, CARD)
    TB(d, CA, 474, ERC0, 210, "a", INK, "m", 1.0, CARD)
    stampv(base, t, "EXIT CHARGE", 78, "o", CA, 782, -1, -5, 1.0)
    cut(base, t, "locked_house", CA, 1165, 180, G["h_leave"] - .3, rot=-3, duo=False, sfx="pop")
    if fu > .01:                                                                         # dim everything but the aside
        base.paste(Image.new("RGB", base.size, PAPER), (0, 0), Image.new("L", base.size, int(150 * fu)))
    s = write_on(ASIDE, t, 1.0, 30); sz = fz(ASIDE, 58, "c", 520) * (1 + .22 * fu) * pulse(t, [G["h_leave"] + 1.5], .07)
    if s: T(d, CA - tw(ASIDE, sz, "c") / 2, 1000 + 10 * fu, s, sz, "c", INK, "ls", 1.0, PAPER)
    label(d, t, LAB_RATES, -1)
def c_exit(base, d, t):
    t0 = BEATS_T[1]; TC(d, 318, "THE EXIT", 96)
    box = (LA, 440, RA, 730); a = hcard(base, d, t, box, G["leave"] - .1, "o", "LEAVE THE FIX AFTER A YEAR", 101, 38)
    if a > .5:
        pe = fa(t, G["leave"] + .3, .3) * (1 - fa(t, G["say"] - .3, .3))                          # 8 Dec: no bare card 7-11 s
        if pe > .03: TB(d, CA, 560, "EARLY REPAYMENT", 64, "a", DORANGE, "m", pe, CARD); TB(d, CA, 640, "CHARGE", 64, "a", DORANGE, "m", pe, CARD)
        p1 = "example: 2% of "; s1 = write_on(p1, t, G["say"], 22); TB(d, LA + 40, 540, s1, 50, "c", INK, "l", 1.0, CARD)
        if t >= G["c196"]: TB(d, LA + 40 + tw(p1, 50, "c"), 540, FB12P, 50 * pulse(t, [G["owed"]], .1), "c", INK, "l", fa(t, G["c196"], .3), CARD)
        # number transformation (house style): the balance still owed, then the 2% charge on it
        if t < G["charge"]: fig(d, t, CA, 612, FB12P, 104 * pulse(t, [G["owed"]], .05), G["c196"] + .3, MUTED, "m", CARD, maxw=560)
        else:
            bx = fig(d, t, CA, 612, ERCP, 104, G["charge"], INK, "m", CARD, maxw=560)
            underline(d, bx[0], bx[2], bx[3] + 14, appear(t, G["charge"] + 2.0, .5, "marker"), ORANGE, 6)
    stampv(base, t, "EXIT CHARGE", 74, "o", CA, 830, G["walk"] + .15, -5)
    cut(base, t, "padlock", 720, 1050 + hop(t, [G["erc"]], 18), 150, G["leave"] + .3, rot=-4, duo=False, disc=("o", 88), sfx="pop")
    cut(base, t, "calendar", 360, 1050 + hop(t, [G["year"] + .5], 14), 130, G["year"] - .1, rot=4, duo=True, disc=("k", 82), sfx="pop")
    label(d, t, LAB_RATES, -1)
def c_trade(base, d, t):
    t0 = BEATS_T[2]
    for (y0, role, head, word, pic, tin, pt) in ((330, "o", "2-YEAR FIX", "CERTAINTY", "padlock", G["cert"] - .2, [G["cost"]]),
                                                (690, "b", "TRACKER", "FLEXIBILITY", "house3d", t0 - .3, [G["flex"]])):
        box = (LA, y0, RA, y0 + 300); a = hcard(base, d, t, box, tin, role, head, 110 + y0 % 7)
        if a < .5: continue
        TB(d, LA + 34, y0 + 140, word, 84 * pulse(t, pt, .08), "a", DORANGE if role == "o" else BLUE, "l", fa(t, tin + .3), CARD, maxw=420)
        cut(base, t, pic, RA - 100, y0 + 196 + hop(t, pt, 6), 110, tin + .5, rot=-6 if role == "o" else 5, duo=False, disc=(role, 68), sfx=None)
    for x, pic, disc, tt in ((330, "house", "b", G["house"]), (540, "coins", "k", G["lump"]), (750, "chart", "o", G["switch"])):
        cut(base, t, pic, x, 1160 + hop(t, [G["cost"] + .1]), 120, tt - .1, rot=(-5 if x < 540 else 5 if x > 540 else 0), duo=True, disc=(disc, 74), sfx="pop")
def c_close(base, d, t):
    """Ending (Darran 8 Dec 20:17): the charge's basis moves on screen; the line names the trade."""
    t0 = BEATS_T[3]
    box = (LA, 360, RA, 900); a = hcard(base, d, t, box, t0 - .3, "o", "LEAVE THE FIX AFTER A YEAR", 121, 38)
    if a > .5:
        TB(d, CA, 462, C_SMALL, 40, "o", MUTED, "m", 1.0, CARD, maxw=600)
        TB(d, CA, 540, ERCP, 150, "a", INK, "m", 1.0, CARD, maxw=600)
        TB(d, CA, 730, "charged on what's still owed:", 38, "c", MUTED, "m", 1.0, CARD)
        TB(d, CA, 790, f"2% of {FB12P}", 50, "c", INK, "m", 1.0, CARD)
    for x, fill, fg, top_, big, tt in ((375, ORANGE, INK, "a fix buys", "A STEADY RATE", G["c_steady"] - .1), (705, KRAFT, INK, "leaving early is", "PART OF THE PRICE", G["c_price"] - .1)):
        tag(base, t, x, 1000, ((top_, 32, "c"), (big, 44, "a")), 44, tt, fill, fg, -1.5 if x < CA else 1.5)
    if t >= G["c_real"] - .1:
        a2 = panel(base, t, (LA, 1110, RA, 1250), G["c_real"] - .1, CARD, seed=127, sfx="slide")
        if a2 > .5: TB(d, CA, 1150, "The real charge is in each mortgage offer", 44, "c", INK, "m", fa(t, G["c_real"] + .1, .3), CARD, maxw=600)
        if a2 > .5:                                                                               # keeps the last 3 s moving
            sz_ = fz("The real charge is in each mortgage offer", 44, "c", 600); wl = tw("each mortgage offer", sz_, "c"); xr = CA + tw("The real charge is in each mortgage offer", sz_, "c") / 2
            underline(d, xr - wl, xr, 1150 + cap("c", sz_)[1] + 16, appear(t, G["c_real"] + 1.4, .5, "marker"), ORANGE, 6)
    label(d, t, LAB_RATES, -1)

# =============================== end card ===============================
_LOCK = None
def b_end(base, d, t):
    global _LOCK
    lt = t - T_END
    if _LOCK is None:
        lk = Image.open(os.path.join(HS, "assets", "lockup_horizontal_on-dark.png")).convert("RGBA"); h = int(96 * S)
        lk = lk.resize((int(lk.size[0] * h / lk.size[1]), h), Image.LANCZOS)
        a = panel_sprite(lk.size[0] + int(60 * S), h + int(44 * S), INK, 77).copy(); a.alpha_composite(lk, (PAD + int(30 * S), PAD + int(22 * S))); _LOCK = a.rotate(1.5, Image.BICUBIC, expand=True)
    sc = min(1.0, 640 / (_LOCK.size[0] / S)); bb = rot_paste(base, _LOCK, CA, 430, 0, sc, 1.0); rec("c", bb, "end logo")
    TC(d, 580, "Full video on the channel", 66, "a", INK, fa(lt, .15))
    box = (LA, 700, RA, 1290); panel(base, lt, box, .1, CARD, seed=41, sfx=None); y = 750
    for s in wrap(TITLE, 54, "o", 580):
        TB(d, CA, y, s, 54, "o", INK, "m", fa(lt, .3), CARD, maxw=590); y += 74
    y += 40
    for s_ in wrap(DISCLOSURE, 34, "sb", 580):
        TB(d, CA, y, s_, 34, "sb", MUTED, "m", fa(lt, .5), CARD, maxw=590); y += 52
    assert y < 1270

FN = {"A": [a_open, a_deals, a_be, a_head, a_close], "B": [b_open, b_ctx, b_chart, b_close], "C": [c_open, c_exit, c_trade, c_close]}[WHICH] + [b_end]
BEATS = [(BEATS_T[i], BEATS_T[i + 1] if i + 1 < len(BEATS_T) else TOTAL, FN[i]) for i in range(len(FN))]
assert len(BEATS) == len(GROUPS) + 1
def stage_at(i, t, fit=False):
    a, b, fn = BEATS[i]; lt = t - a; z = 1.0 + .02 * clamp(lt / max(1, b - a))
    return stage(lambda base, d, lt_, cam: fn(base, d, t), lt, (MX, MY, z), None, fit, seed=i + 1)
def draw_caption(out, s, items=None):
    x0, y0, x1, y1 = CAP_BAND; fo = _cfont()
    im = Image.fromarray(out); dd = ImageDraw.Draw(im, "RGBA"); w = fo.getlength(s); bw = w + 40
    bx = (CA - bw / 2, y0 + 6, CA + bw / 2, y1 - 6); dd.rounded_rectangle(bx, 14, fill=(15, 18, 24, 225))
    ib = dd.textbbox((0, 0), s, font=fo, anchor="lm"); tx = CA - (ib[0] + ib[2]) / 2
    dd.text((tx, (y0 + y1) / 2), s, font=fo, fill=CREAM, anchor="lm"); tb = dd.textbbox((tx, (y0 + y1) / 2), s, font=fo, anchor="lm")
    if items is not None: items += [("c", bx, "caption"), ("t", tb, s)]
    return np.asarray(im)
def caption_at(t):
    for a, b, s in CAPROWS:
        if a <= t < b: return s
    return None
def frame(t, fit=False):
    i = next(j for j, (a, b, _) in enumerate(BEATS) if a <= t < b or j == len(BEATS) - 1); a, b, fn = BEATS[i]
    if i + 1 < len(BEATS) and t >= b - TR_:
        p = (t - (b - TR_)) / TR_; A_ = stage_at(i, t); B_ = stage_at(i + 1, BEATS[i + 1][0])
        out = np.ascontiguousarray(TRN.paper_slide(A_, B_, p, (0, 1))); items = [] if fit else None    # SHORTS-3: slide-up
        logo = 1.0 if i + 1 < len(BEATS) - 1 else 1 - p
    else:
        r = stage_at(i, t, fit); out, items = (r if fit else (r, None)); logo = 0.0 if fn is b_end else 1.0
    out = kit.finish(out, logo, items)
    s = caption_at(t)
    if s: out = draw_caption(out, s, items)
    return (out, items) if fit else out

def fit_check(step=.2):
    bad = {}; n = 0; t = 0.0
    while t < TOTAL:
        _, items = frame(t, True); n += 1
        for s, why in kit.fit_items(items): bad.setdefault((s, why), t)
        t = round(t + step, 3)
    for (s, why), tt in sorted(bad.items(), key=lambda kv: kv[1]): print(f"FIT FAIL @{tt:.2f}s: {s!r} {why}")
    print(f"Short {WHICH} fit check ({n} samples):", "PASS" if not bad else f"{len(bad)} problems"); return not bad
def srt():
    def ts(x):
        ms = int(round(x * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    rows = CAPROWS + [(T_END, TOTAL - .05, DISCLOSURE)]
    p = os.path.join(SHD, f"e10_short{WHICH}.srt"); open(p, "w").write("\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n{s}\n" for i, (a, b, s) in enumerate(rows, 1))); return p
def render():
    assert fit_check(), "fit check failed"
    aud = build_audio(); silent = os.path.join(WORK, "silent.mp4"); n = int(round(TOTAL * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", silent], stdin=subprocess.PIPE)
    for f in range(n): p.stdin.write(np.ascontiguousarray(frame(f / FPS)).tobytes())
    p.stdin.close(); p.wait(); out = os.path.join(SHD, f"e10_short{WHICH}.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", aud, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-t", f"{TOTAL:.2f}", "-movflags", "+faststart", out], check=True)
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", out, "-filter_complex", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    tail = e[e.rindex("Summary:"):]; print(f"Short {WHICH}", TOTAL, "s; loudness", re.search(r"I:\s+(-?[0-9.]+) LUFS", tail).group(1), "LUFS; true peak", re.search(r"Peak:\s+(-?[0-9.]+) dBFS", tail).group(1))
    srt(); return out
def preview(ts, path):
    ims = [Image.fromarray(frame(t)).resize((360, 640), Image.LANCZOS) for t in ts]; cols = min(6, len(ims)); rows = (len(ims) + cols - 1) // cols
    sh = Image.new("RGB", (360 * cols, 640 * rows), INK)
    for j, im in enumerate(ims):
        sh.paste(im, (360 * (j % cols), 640 * (j // cols))); ImageDraw.Draw(sh).text((360 * (j % cols) + 8, 640 * (j // cols) + 6), f"{ts[j]:.1f}s", fill=(255, 60, 60))
    sh.save(path, quality=88); return path
def pacing():
    """SHORTS-4 table: slide, start, end, last word, transition start, dwell after the last word."""
    rows = []
    for gi, grp in enumerate(GROUPS):
        last = CLIP_END[grp[-1]]; tr = BEATS_T[gi + 1] - TR_
        rows.append((gi + 1, round(BEATS_T[gi], 2), round(BEATS_T[gi + 1], 2), round(last, 2), round(tr, 2), round(tr - last, 2)))
    rows.append(("end", round(T_END, 2), TOTAL, "-", "-", "-")); return rows
if __name__ == "__main__":
    m = (sys.argv[2:] or ["check"])[0]
    if m == "check": print("total", TOTAL, "beats", [round(x, 2) for x in BEATS_T]); [print(r) for r in pacing()]; fit_check()
    elif m == "preview": print(preview([float(x) for x in sys.argv[3:]], os.path.join(WORK, "preview.jpg")))
    elif m == "render": print(render())
    elif m == "srt": print(srt())
