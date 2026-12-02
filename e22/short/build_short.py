"""E22 companion Short (9:16, 1080x1920): "Typical energy bill £143.63 to £180.55 a month from 1 Jan".
Script: hub tab 'Script: E22 energy price cap', section 5 (approved Tue 1 Dec 2026 ~19:45 UK).
Narration: the long video's own voice clips (../audio/s01, s03, s06), cut at pauses found by build.py's word alignment
(../build/short_cuts.json), plus ONE new closing line (../audio/short_close.mp3, Alistair, Eleven v4 defaults, 1 credit).
Visuals: house-style kit (branch house-style, unchanged), 9:16 layouts built here. Logo position as E08 Short A
(Darran's approved review round: visible label top y 168; phone-screenshot check still owed per the Decisions log).
python3 build_short.py check | preview t.. | render | srt
"""
import os, sys, json, math, subprocess, re
os.environ["FF_ORIENT"] = "v"
HS = os.environ.get("FF_KIT", "/home/claude/ff-media/house-style")
SHD = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(SHD); BD = os.path.join(EP, "build"); AUD = os.path.join(EP, "audio")
WORK = os.path.join(SHD, "work"); os.makedirs(WORK, exist_ok=True)
sys.path.insert(0, os.path.join(HS, "components"))
import kit
from kit import *
import shorts as SH
from shorts import TB, fig, cap, fz, tape, _stamp_sprite, INKC
from PIL import Image, ImageDraw
import numpy as np, inspect

# ---------------- figures (asserted against the Script writer's figures_check.py) ----------------
import importlib.util as _ilu, io as _io, contextlib as _cl
_sp = _ilu.spec_from_file_location("figures_check", os.path.join(BD, "figures_check.py")); FC = _ilu.module_from_spec(_sp)
with _cl.redirect_stdout(_io.StringIO()): _sp.loader.exec_module(FC)
M_OLD, M_NEW = f"£{FC.F['month_old']:.2f}", f"£{FC.F['month_new']:.2f}"; RISE = f"£{round(FC.rise)}"
SC = f"−{abs(round(FC.F['sc_change'] * 100))}p"; SHARE = round(FC.F["gas_share"]); GAS = f"£{round(FC.ga_n - FC.ga_o)}"
assert (M_OLD, M_NEW, RISE, SC, SHARE, GAS) == ("£143.63", "£180.55", "£443", "−33p", 64, "£284") and round(100 * (FC.tn / FC.to - 1)) == 26
TITLE = "Your Energy Bill from 1 January: the £443 Rise, in One Calculation"      # script title option 1 (working title)
DISCLOSURE = "The narration is an AI-generated voice. General information only, not financial advice."   # R7 / Channel bible, word for word

# ---------------- audio cuts ----------------
CUTS = json.load(open(os.path.join(BD, "short_cuts.json")))
def _dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
CLIPS = [(k, a, (b if b is not None else _dur(os.path.join(AUD, k + ".mp3")))) for k, a, b in CUTS["clips"]]
JG, JF, END_DUR = .16, .05, 3.6
HOLD = 1.0                                   # Darran, 2 Dec: a 1 s hold at every scene change (after clips 0, 1, 2 and before the end card)
HOLD_AFTER = {0, 1, 2}
END_GAP = .35 + HOLD
OFF = []; _t = 0.0
for i, (k, a, b) in enumerate(CLIPS): OFF.append(_t); _t += (b - a) + JG + (HOLD if i in HOLD_AFTER else 0)
NARR_END = _t - JG; TOTAL = round(NARR_END + END_GAP + END_DUR, 2)
CLIP_END = [OFF[i] + CLIPS[i][2] - CLIPS[i][1] for i in range(len(CLIPS))]
def st(i, s):
    k, a, b = CLIPS[i]; assert a - .01 <= s <= b + .01, (i, s, a, b); return OFF[i] + s - a
def ci(k, s):
    for i, (kk, a, b) in enumerate(CLIPS):
        if kk == k and a - .01 <= s <= b + .01: return st(i, s)
    raise KeyError((k, s))
CAPS = []
for k, s0, txt in CUTS["caps"]: CAPS.append((ci(k, s0), txt))
_cl_d = CLIPS[4][2] - CLIPS[4][1]
CAPS.append((OFF[4], "The full breakdown is in our video")); CAPS.append((OFF[4] + _cl_d * .66, "on the channel."))   # split by character share (no alignment for the new clip)
def _clip_end_of(t): return min(e for e in CLIP_END if e >= t - .01)
CAPROWS = [(a, min((CAPS[j + 1][0] if j + 1 < len(CAPS) else NARR_END) - .02, _clip_end_of(a) + .15), s) for j, (a, s) in enumerate(CAPS)]   # no caption over a hold
for a, b, s in CAPROWS:
    for bad in ("%", "ISA", "SIPP", "401", "".join(map(chr, (109, 111, 120, 108, 111, 111, 112)))): assert bad.lower() not in s.lower(), s
MK = CUTS["marks"]
T_CLOSE, T_END = OFF[4], NARR_END + END_GAP
T_UP = ci("s01", MK["goes_up"]); T_NONE, T_UNIT = ci("s01", MK["none"]), ci("s01", MK["unit"])
T_CALC, T_443 = OFF[2], ci("s03", MK["f443"]); T_GAS, T_284, T_64 = ci("s06", MK["gas"]), ci("s06", MK["f284"]), ci("s06", MK["sixty"])
HEAD_S = "Ofgem: typical bills up 26% from 1 January"

def build_audio():
    inp, fc = [], ""
    for i, (k, a, b) in enumerate(CLIPS):
        inp += ["-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", os.path.join(AUD, k + ".mp3")]; ms = int(round(OFF[i] * 1000))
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

# ---------------- logo: as E08 Short A (visible label top y 168), disclaimer on the same row ----------------
LOGO_Y, DISC_Y = 143, 180
_src = inspect.getsource(kit.hud).replace("(SAFE[0], 196)", "(SAFE[0], LOGO_Y)").replace("(SAFE[2] - w2, 214, SAFE[2], 214 + h2)", "(SAFE[2] - w2, DISC_Y, SAFE[2], DISC_Y + h2)")
assert "LOGO_Y" in _src and "DISC_Y" in _src
kit.__dict__["LOGO_Y"] = LOGO_Y; kit.__dict__["DISC_Y"] = DISC_Y; exec(compile(_src, "hud", "exec"), kit.__dict__); kit._HUD = None

# ---------------- pictures: kit assets plus the E22 flame (drawn in code) ----------------
_orig = V._asset
@lru_cache(maxsize=None)
def _asset(name):
    p = os.path.join(BD, "assets", name + ".png"); return Image.open(p).convert("RGBA") if os.path.exists(p) else _orig(name)
V._asset = _asset

CA, LA, RA = 540, 210, 870                 # column centred on 540 inside the safe area (x 110-870), as E08 Short A
CAP_BAND = (210, 1352, 870, 1436)
def TC(d, ytop, s, size, f="a", fill=INK, a=1.0, on=PAPER, maxw=640, cx=CA, dy=0.0):
    size = fz(s, size, f, maxw); T(d, cx, ytop + cap(f, size)[0] + cap(f, size)[1] + dy, s, size, f, fill, "ms", a, on)
    w = tw(s, size, f); return (cx - w / 2, ytop + dy, cx + w / 2, ytop + cap(f, size)[1] + dy)
def headline(d, t, a=1.0):
    TC(d, 330, "TYPICAL ENERGY BILL", 84, "a", INK, a)

# ---------------- beats ----------------
def b_open(base, d, t, lt):
    """Frame 0: the headline and the hero +26% (Ofgem's figure). First change: the stamp UP lands beside it at about 1.0 s."""
    TC(d, 330, "OFGEM: TYPICAL BILLS", 88, "a", INK, 1.0); TC(d, 450, "UP 26% FROM 1 JANUARY", 88, "a", INK, 1.0)
    box = (LA, 600, RA, 1120); panel(base, lt, box, -1, CARD, seed=17, sfx=None); tape(base, CA, 600, 1.0)
    T(d, CA, 880, "+26%", fz("+26%", 240, "a", 560), "a", ORANGE, "ms", 1.0, CARD)
    ts = 1.0; appear(lt, ts, .2, "pop")
    if lt >= ts:
        u = clamp((lt - ts) / .16); sc = 1 + .28 * (1 - eout(u))
        bb = rot_paste(base, _stamp_sprite("UP", 76, INKC["o"], -10), CA, 985, 0, sc, min(1, .35 + u)); rec("t", bb, "UP")
    underline(d, LA + 80, RA - 80, 1160, appear(lt, T_UP + .1, .4, "marker"), INK, 6)
def b_rows(base, d, t, lt):
    """STANDING CHARGE: no rise / UNIT RATES: all of the rise, each on its spoken words."""
    rows = ((420, "STANDING CHARGE", "no rise", MUTED, "k", T_NONE - BEATS_T[1]), (760, "UNIT RATES", "all of the rise", (214, 104, 8), "o", T_UNIT - BEATS_T[1]))
    for y0, lab, val, col, role, t0 in rows:
        tp = -1 if role == "k" else t0 - .15                                 # the first card is already on the page when the slide lands
        box = (LA, y0, RA, y0 + 280); a = panel(base, lt, box, tp, CARD, seed=30 + y0 % 7)
        if a < .5: continue
        strip(base, lt, (LA, y0, RA, y0 + 80), tp, KRAFT if role == "k" else ORANGE, .3, y0, None)
        TB(d, LA + 30, y0 + 22, lab, 44, "o", INK, "l", fa(lt, tp + .25, .2), KRAFT if role == "k" else ORANGE)
        T(d, CA, y0 + 80 + (200 + cap("a", 110)[1]) / 2, val, 110, "a", col, "ms", fa(lt, t0 + .35, .25), CARD)
def b_443(base, d, t, lt):
    """+£443 A YEAR with the label our calculation (stamp lands as £443 is spoken)."""
    box = (LA, 460, RA, 980); a = panel(base, lt, box, .05, CARD, seed=19)
    if a > .5:
        tape(base, CA, 460, fa(lt, .3))
        TB(d, CA, 520, "our calculation", 50, "c", MUTED, "m", fa(lt, .2), CARD, maxw=600)
        fig(d, lt, CA, 620, "+" + RISE, 240, T_443 - BEATS_T[2] - .2, (214, 104, 8), "m", CARD, maxw=600)
    ts = T_443 - BEATS_T[2] + .5; appear(lt, ts, .2, "pop")
    if lt >= ts:
        u = clamp((lt - ts) / .16); sc = 1 + .28 * (1 - eout(u))
        bb = rot_paste(base, _stamp_sprite("A YEAR", 110, INKC["o"], -8), CA, 1120, 0, sc, min(1, .35 + u)); rec("t", bb, "A YEAR")
def b_gas(base, d, t, lt):
    """GAS +£284 a year · 64% of the rise · our calculation. One eased 1.2x zoom on +£284 as it is spoken (FOC-1)."""
    box = (LA, 420, RA, 1080); a = panel(base, lt, box, .05, CARD, seed=23)
    if a < .5: return
    strip(base, lt, (LA, 420, RA, 500), .15, ORANGE, .3, 23, None)
    TB(d, LA + 30, 442, "GAS", 46, "o", INK, "l", fa(lt, .35, .2), ORANGE)
    cut(base, lt, "flame", RA - 100, 975, 100, .3, rot=-5, disc=("o", 64), sfx=None)
    t2 = T_284 - BEATS_T[3]; u = clamp((lt - (t2 + .1)) / 1.8); z = 1 + .2 * math.sin(math.pi * u) ** 2
    T(d, LA + 40, 800, "+" + GAS, 150 * z, "a", (214, 104, 8), "ls", fa(lt, t2 - .1, .2), CARD)
    TB(d, LA + 40, 830, "a year", 52, "o", INK, "l", fa(lt, t2 + .2), CARD)
    TB(d, LA + 40, 920, f"{SHARE}% of the rise", 64, "a", INK, "l", fa(lt, T_64 - BEATS_T[3]), CARD)
    TB(d, LA + 40, 1010, "our calculation", 46, "c", MUTED, "l", fa(lt, T_64 - BEATS_T[3] + .4), CARD)
_LOCK = None
def b_end(base, d, t, lt):
    global _LOCK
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
BEATS_T = [0, OFF[1] - .35, OFF[2] - .35, OFF[3] - .35, T_END]          # each change lands inside its 1 s hold
BEATS = [(BEATS_T[0], BEATS_T[1], "open"), (BEATS_T[1], BEATS_T[2], "rows"), (BEATS_T[2], BEATS_T[3], "f443"), (BEATS_T[3], T_END, "gas"), (T_END, TOTAL, "end")]
TR_ = .4
def draw_beat(name, t, a0):
    def fn(base, d, lt, cam):
        {"open": b_open, "rows": b_rows, "f443": b_443, "gas": b_gas, "end": b_end}[name](base, d, t, lt)
    return fn
def stage_at(i, t, fit=False):
    a, b, name = BEATS[i]; lt = t - a; z = 1.0 + .02 * clamp(lt / max(1, b - a))
    return stage(draw_beat(name, t, a), lt, (MX, MY, z), None, fit, seed=i + 1)
_CF = {}
def draw_caption(out, s, items=None):
    x0, y0, x1, y1 = CAP_BAND; size = 40
    if size not in _CF: _CF[size] = font("o", size)
    fo = _CF[size]
    assert fo.getlength(s) <= (x1 - x0) - 40, ("caption too long for one size", s)      # QA item 11: one caption size throughout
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
    i = next(j for j, (a, b, _) in enumerate(BEATS) if a <= t < b or j == len(BEATS) - 1); a, b, name = BEATS[i]
    if i + 1 < len(BEATS) and t >= b - TR_:
        p = (t - (b - TR_)) / TR_; A = stage_at(i, t); Bf = stage_at(i + 1, BEATS[i + 1][0])
        out = np.ascontiguousarray(kit.transitions_paper_slide(A, Bf, p)) if hasattr(kit, "transitions_paper_slide") else np.ascontiguousarray(_slide(A, Bf, p))
        items = [] if fit else None; logo = 1.0 if BEATS[i + 1][2] != "end" else 1 - p
    else:
        r = stage_at(i, t, fit); out, items = (r if fit else (r, None)); logo = 0.0 if name == "end" else 1.0
    out = kit.finish(out, logo, items)
    s = caption_at(t)
    if s: out = draw_caption(out, s, items)
    return (out, items) if fit else out
import transitions as TRN
def _slide(a, b, p): return TRN.paper_slide(a, b, p, (1, 0))

def fit_check(step=.2):
    bad = {}; n = 0; t = 0.0
    while t < TOTAL:
        _, items = frame(t, True); n += 1
        for s, why in kit.fit_items(items): bad.setdefault((s, why), t)
        t = round(t + step, 3)
    for (s, why), tt in sorted(bad.items(), key=lambda kv: kv[1]): print(f"FIT FAIL @{tt:.2f}s: {s!r} {why}")
    print(f"short fit check ({n} samples):", "PASS" if not bad else f"{len(bad)} problems"); return not bad
def srt():
    def ts(x):
        ms = int(round(x * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    rows = CAPROWS + [(T_END, TOTAL - .05, DISCLOSURE)]
    p = os.path.join(SHD, "e22_short.srt"); open(p, "w").write("\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n{s}\n" for i, (a, b, s) in enumerate(rows, 1))); return p
def render():
    assert fit_check(), "fit check failed"
    aud = build_audio(); silent = os.path.join(WORK, "silent.mp4"); n = int(round(TOTAL * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", silent], stdin=subprocess.PIPE)
    for f in range(n): p.stdin.write(np.ascontiguousarray(frame(f / FPS)).tobytes())
    p.stdin.close(); p.wait(); out = os.path.join(SHD, "e22_short.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", aud, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-t", f"{TOTAL:.2f}", "-movflags", "+faststart", out], check=True)
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", out, "-filter_complex", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    tail = e[e.rindex("Summary:"):]; print("short", TOTAL, "s; loudness", re.search(r"I:\s+(-?[0-9.]+) LUFS", tail).group(1), "LUFS; true peak", re.search(r"Peak:\s+(-?[0-9.]+) dBFS", tail).group(1))
    srt(); return out
def preview(ts, path):
    ims = [Image.fromarray(frame(t)).resize((360, 640), Image.LANCZOS) for t in ts]; sh = Image.new("RGB", (360 * len(ims), 640), INK)
    for j, im in enumerate(ims): sh.paste(im, (360 * j, 0))
    sh.save(path, quality=88); return path
if __name__ == "__main__":
    m = (sys.argv[1:] or ["check"])[0]
    if m == "check": print("total", TOTAL, "beats", [(round(a, 2), round(b, 2), n) for a, b, n in BEATS]); fit_check()
    elif m == "preview": print(preview([float(x) for x in sys.argv[2:]], os.path.join(SHD, "preview.jpg")))
    elif m == "render": print(render())
    elif m == "srt": print(srt())
