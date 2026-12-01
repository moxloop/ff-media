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
assert (M_OLD, M_NEW, RISE, SC, SHARE, GAS) == ("£143.63", "£180.55", "£443", "−33p", 64, "£284")
TITLE = "Your Energy Bill from 1 January: the £443 Rise, in One Calculation"      # script title option 1 (working title)
DISCLOSURE = ("The narration is an AI-generated voice.", "General information only, not financial advice.")   # Channel bible wording (QA item 6)

# ---------------- audio cuts ----------------
CUTS = json.load(open(os.path.join(BD, "short_cuts.json")))
def _dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
CLIPS = [(k, a, (b if b is not None else _dur(os.path.join(AUD, k + ".mp3")))) for k, a, b in CUTS["clips"]]
JG, JF, END_GAP, END_DUR = .16, .05, .35, 3.6
OFF = []; _t = 0.0
for k, a, b in CLIPS: OFF.append(_t); _t += (b - a) + JG
NARR_END = _t - JG; TOTAL = round(NARR_END + END_GAP + END_DUR, 2)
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
CAPROWS = [(a, (CAPS[j + 1][0] if j + 1 < len(CAPS) else NARR_END) - .02, s) for j, (a, s) in enumerate(CAPS)]
for a, b, s in CAPROWS:
    for bad in ("%", "ISA", "SIPP", "401", "".join(map(chr, (109, 111, 120, 108, 111, 111, 112)))): assert bad.lower() not in s.lower(), s
MK = CUTS["marks"]
T_BRIDGE, T_C, T_CLOSE, T_END = OFF[1], OFF[2], OFF[4], NARR_END + END_GAP
T_NONE, T_UNIT, T_64, T_GAS = ci("s01", MK["none"]), ci("s01", MK["unit"]), ci("s06", MK["sixty"]), ci("s06", MK["gas"]); T_443 = ci("s03", MK["f443"])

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
def b_hook(base, d, t):
    """0 s: number + noun label on the first frame (no count-up). £180.55 settles under its label by 1.5 s."""
    headline(d, t)
    for k, (y0, lab, role, val, pic) in enumerate(((450, "OCT TO DEC", "b", M_OLD, "house"), (840, "FROM 1 JAN", "o", M_NEW, "calendar"))):
        box = (LA, y0, RA, y0 + 330); panel(base, t, box, -1, CARD, seed=4 + 2 * k, sfx=None)
        strip(base, t, (LA, y0, RA, y0 + 80), -1, BLUE if role == "b" else ORANGE, .3, 20 + k, None)
        TB(d, LA + 30, y0 + 22, lab, 44, "o", CARD if role == "b" else INK, "l", 1.0, BLUE if role == "b" else ORANGE)
        cut(base, t, pic, LA + 100, y0 + 205, 120, -1, rot=-4 if k == 0 else 4, disc=("b" if k == 0 else "o", 78), sfx=None)
        if k == 0: sc, a = 1.0, 1.0
        else: u = clamp(t / 1.2); sc, a = 1.0 + .06 * (1 - eout(u)), 1.0
        size = 122 * sc; fcol = BLUE if k == 0 else (214, 104, 8)
        T(d, RA - 30, y0 + 215, val, size, "a", fcol, "rs", a, CARD)
        TB(d, RA - 30, y0 + 245, "a month", 44, "o", INK, "r", 1.0, CARD)
    arrow(d, (CA + 200, 786), (CA + 200, 836), 1.0, ORANGE, 7, .0)
    TC(d, 1236, "Typical household, example", 34, "sb", MUTED, 1.0)
def b_bridge(base, d, t, lt):
    """'Over a year, that's about £443 more': £180.55 shrinks into the header line, the stamp lands on £443."""
    headline(d, t)
    box = (LA, 560, RA, 1020); a = panel(base, lt, box, .05, CARD, seed=17, sfx="slide")
    if a > .5:
        tape(base, CA, 560, fa(lt, .3))
        fig(d, lt, CA, 700, "+" + RISE, 240, T_443 - T_BRIDGE, (214, 104, 8), "m", CARD, maxw=600)
    ts = T_443 - T_BRIDGE + .7; appear(lt, ts, .2, "pop")
    if lt >= ts:
        u = clamp((lt - ts) / .16); sc = 1 + .28 * (1 - eout(u))
        b = rot_paste(base, _stamp_sprite("A YEAR", 110, INKC["o"], -8), CA, 1160, 0, sc, min(1, .35 + u)); rec("t", b, "A YEAR")
    TC(d, 1270, "Typical household, example", 34, "sb", MUTED, fa(lt, .4))
def b_rates(base, d, t, lt):
    """Standing charge −33p a year (the one eased 1.2x zoom) against unit rates: all of the rise; tag 64% is gas."""
    rows = ((340, "STANDING CHARGE", SC + " a year", MUTED, "k", T_NONE - T_C - .2), (650, "UNIT RATES", "all of the rise", (214, 104, 8), "o", T_UNIT - T_C - .2))
    for y0, lab, val, col, role, t0 in rows:
        box = (LA, y0, RA, y0 + 260); a = panel(base, lt, box, t0, CARD, seed=30 + y0 % 7)
        if a < .5: continue
        strip(base, lt, (LA, y0, RA, y0 + 76), t0 + .15, KRAFT if role == "k" else ORANGE, .3, y0, None)
        TB(d, LA + 30, y0 + 20, lab, 42, "o", INK, "l", fa(lt, t0 + .4, .2), KRAFT if role == "k" else ORANGE)
        z = 1.0
        if role == "k":                                                     # SHORTS-1 / FOC-1: one eased 1.2x zoom, small item
            u = clamp((lt - (t0 + .9)) / 1.8); z = 1 + .2 * math.sin(math.pi * u) ** 2
        size = 104 * z; T(d, CA, y0 + 76 + (184 + cap("a", size)[1]) / 2, val, size, "a", col, "ms", fa(lt, t0 + .5, .25), CARD)
    t64 = T_64 - T_C
    tag(base, lt, CA - 90, 1020, "+" + GAS + " gas", 60, T_GAS - T_C + .1, ORANGE, INK, -2, "a", "pop")     # QA item 4: £284 on screen as it is spoken
    cut(base, lt, "flame", RA - 80, 1020, 96, T_GAS - T_C + .3, rot=-5, disc=("o", 64), sfx=None)
    tag(base, lt, CA - 90, 1150, f"{SHARE}% is gas", 60, t64 + .1, ORANGE, INK, 3, "a", "chime")
    TC(d, 1270, "Typical household, example", 34, "sb", MUTED, fa(lt, .4))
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
    for s in DISCLOSURE:
        TB(d, CA, y, s, 34, "sb", MUTED, "m", fa(lt, .5), CARD, maxw=590); y += 52
    assert y < 1270
BEATS = [(0, T_BRIDGE - .2, "hook"), (T_BRIDGE - .2, T_C - .2, "bridge"), (T_C - .2, T_END, "rates"), (T_END, TOTAL, "end")]
TR_ = .4
def draw_beat(name, t, a0):
    def fn(base, d, lt, cam):
        if name == "hook": b_hook(base, d, t)
        elif name == "bridge": b_bridge(base, d, t, lt)
        elif name == "rates": b_rates(base, d, t, lt)
        else: b_end(base, d, t, lt)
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
    rows = CAPROWS + [(T_END, TOTAL - .05, " ".join(DISCLOSURE))]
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
