"""Episode 08 Shorts A, B, C (9:16, 1080x1920) for 'The 1% Fee That Quietly Eats Nearly a Quarter of Your Pension'.

Narration is REUSED from the approved long video (e08/e08_full_from_youtube.mp4): segments are cut at pauses found by
forced alignment (pocketsphinx) of the script's scene narration; no new voice. Visuals are rebuilt in the house-style kit
(branch house-style, read-only) - the 16:9 video is never cropped.

Usage:  python3 build_e08_shorts.py figures|audio|check|stills|render [A|B|C]
Needs: /home/claude/hs/house-style (git archive of origin/house-style), ffmpeg.
"""
import os, sys, json, math, subprocess
os.environ["FF_ORIENT"] = "v"
HS = os.environ.get("FF_HS", "/home/claude/hs/house-style")
OUTD = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(OUTD), "e08_full_from_youtube.mp4")
WORK = os.environ.get("FF_WORK", "/home/claude/work/e08s"); os.makedirs(WORK, exist_ok=True)

# =====================================================================================================
# 1. Figures (asserted; Script: E08 pension fees). £100 at each month end, 6% a year before fees as 0.5% a month,
#    fee = annual % / 12 charged monthly on the opening balance, 480 months.
# =====================================================================================================
def pot(fee):
    p = f = 0.0
    for _ in range(480):
        g = p * .005; c = p * fee / 12; p = p + g - c + 100; f += c
    return p, f
P0, _ = pot(0); P025, _ = pot(.0025); P1, FEES1 = pot(.01); P15, _ = pot(.015)
assert (round(P0), round(P025), round(P1), round(P15)) == (199_149, 186_147, 152_602, 134_115)
GAP = round(P0) - round(P1); assert GAP == 46_547
assert round(FEES1) == 20_920
LOST = GAP - round(FEES1); assert LOST == 25_627 and LOST > GAP / 2          # "more than half is lost growth"
assert round(100 * GAP / round(P0), 2) == 23.37 and round(100 * GAP / round(P0)) == 23
assert 100 * 480 == 48_000                                                    # paid in
assert round(P025) - round(P1) == 33_545
def gbp0(x): return f"£{x:,}"
FIG = dict(NOFEE=gbp0(199_149), ONE=gbp0(152_602), GAP=gbp0(GAP), FEES=gbp0(round(FEES1)), LOST=gbp0(LOST), PCT="23%", FEE="1.00%")
assert FIG == dict(NOFEE="£199,149", ONE="£152,602", GAP="£46,547", FEES="£20,920", LOST="£25,627", PCT="23%", FEE="1.00%")

# =====================================================================================================
# 2. Narration cuts (long-video seconds; boundaries from forced alignment, padded into the pauses)
# =====================================================================================================
CLIPS = {
 "A": [("a1_s14", 373.90, 375.95), ("a2_s6", 150.05, 154.50), ("a3_s5", 107.85, 112.90), ("a4_s5", 122.08, 126.85),
       ("a5_s5", 130.85, 134.30), ("a6_s6", 146.85, 149.90), ("a8_s5", 119.56, 122.05),
       ("a9v_new", 0.00, 6.25)],                       # closing line: ONE new clip approved by Darran (Alistair, Eleven v4 defaults)
 "B": [("b1_s7", 180.89, 208.45), ("b2_s5", 119.56, 122.05), ("b3_s14", 370.25, 373.75)],
 "C": [("c1_s13", 325.25, 346.30)],
}
JG, JF = 0.16, 0.06            # silent gap at each join; fade out/in of voice+music at every cut
END_GAP, END_DUR = 0.35, 3.4   # pause before the end card, end-card length
LEADIN = {"B": 0.15}                # B opens with a 0.15 s lead-in before 'it' (QA B-R1)
def offsets(k):
    o, t = [], LEADIN.get(k, 0.0)
    for i, (_, a, b) in enumerate(CLIPS[k]):
        o.append(t); t += (b - a) + JG
    return o, t - JG
def st(k, clip, s):
    """Short time of long-video second s inside clip `clip` (name prefix)."""
    o, _ = offsets(k)
    for i, (n, a, b) in enumerate(CLIPS[k]):
        if n.startswith(clip):
            assert a - .01 <= s <= b + .01, (k, clip, s); return round(o[i] + s - a, 3)
    raise KeyError(clip)
def narr_end(k): return offsets(k)[1]
def total(k): return round(narr_end(k) + END_GAP + END_DUR, 2)

# Captions: (clip, long-video start, end, text). "per cent" in captions, £ for money. Timed from the alignment.
CAP = {
 "A": [("a1", 374.03, 375.80, "One per cent sounds tiny."),
       ("a2", 150.21, 152.16, "That's 23 per cent:"), ("a2", 152.16, 154.40, "nearly a quarter of the pension, gone."),
       ("a3", 108.14, 109.70, "So let's run the example."), ("a3", 109.75, 112.85, "£100 a month, for 40 years."),
       ("a4", 122.21, 123.61, "With no fee at all,"), ("a4", 123.61, 126.80, "the pot reaches £199,000."),
       ("a5", 131.00, 134.20, "At one per cent: £153,000."),
       ("a6", 146.97, 149.85, "£46,500 smaller."),
       ("a8", 119.64, 122.00, "Not a promise, just a steady example."),
       ("a9v", 0.00, 1.67, "That's what one per cent does"), ("a9v", 1.67, 3.05, "over 40 years:"), ("a9v", 3.30, 6.00, "small each year, big in the end.")],
 "B": [("b1", 180.89, 183.62, "It comes to about £21,000."), ("b1", 183.98, 187.14, "But the pot is £46,500 smaller."),
       ("b1", 187.63, 188.70, "Where did the rest go?"), ("b1", 189.16, 191.15, "It's growth that never happened."),
       ("b1", 191.57, 193.30, "Every pound taken as a fee"), ("b1", 193.30, 194.67, "is a pound that can't grow"),
       ("b1", 194.67, 197.53, "for the next 30, 20, 10 years."), ("b1", 197.76, 200.18, "Think of a snowball rolling downhill,"),
       ("b1", 200.18, 202.50, "with a small scoop taken out every year."), ("b1", 202.95, 204.54, "You don't just lose the scoop."),
       ("b1", 204.80, 206.57, "You lose all the snow that scoop"), ("b1", 206.57, 208.40, "would have gathered on the way down."),
       ("b2", 119.64, 122.00, "Not a promise, just a steady example."),
       ("b3", 370.39, 371.86, "And more than half of that damage"), ("b3", 371.86, 373.70, "is growth that never happened.")],
 "C": [("c1", 325.39, 326.77, "So, where's the number?"), ("c1", 327.04, 329.09, "On a yearly pension statement,"),
       ("c1", 329.09, 330.68, "or in the provider's app,"), ("c1", 330.68, 332.42, "look for a line called something like"),
       ("c1", 332.42, 334.93, "total charges, ongoing charges,"), ("c1", 335.06, 336.88, "or annual management charge."),
       ("c1", 337.30, 338.80, "It's shown as a percentage,"), ("c1", 338.93, 340.73, "and often in pounds too."),
       ("c1", 340.73, 342.42, "If there are several, add them up."), ("c1", 342.83, 344.12, "If it can't be found,"),
       ("c1", 344.12, 346.25, "the provider has to say when asked.")],
}
DISCLOSURE = "The narration is an AI-generated voice. General information only, not financial advice."
LABEL = "Illustration, not real returns"
for k, caps in CAP.items():
    for _, _, _, s in caps:
        for bad in ("%", "ISA", "SIPP", "401", "".join(map(chr, (109, 111, 120, 108, 111, 111, 112)))): assert bad.lower() not in s.lower(), (k, s)
def captions(k):
    out = []
    for clip, a, b, s in CAP[k]:
        out.append((st(k, clip, a), st(k, clip, b), s))
    for (a0, b0, _), (a1, _, _) in zip(out, out[1:]): assert b0 <= a1 + .02, (k, b0, a1)
    return out

def srt(k):
    def ts(t):
        ms = int(round(t * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    rows = captions(k) + [(narr_end(k) + END_GAP, total(k) - .05, DISCLOSURE)]
    return "\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n{s}\n" for i, (a, b, s) in enumerate(rows, 1))

if __name__ == "__main__" and (sys.argv[1:] or ["figures"])[0] == "figures":
    for k in "ABC": print(k, "narration", round(narr_end(k), 2), "s; total", total(k), "s")
    print("FIGURES PASS", FIG); sys.exit(0)

# =====================================================================================================
# 3. Audio: cut, crossfade, end-card music tail, loudness (-16 LUFS, <= -1.5 dBTP)
# =====================================================================================================
def build_closing():
    """New voice clip (raw mp3 kept in audio/) on a kit-music bed that starts at the long video's bed level and ramps
    up 6 dB over 1.2 s, so there is no step at the join; voice +1.8 dB to match the surrounding narration."""
    raw = os.path.join(OUTD, "audio", "e08_shortA_a9v_closing_voice_raw.mp3"); out = os.path.join(OUTD, "audio", "e08_shortA_a9v_closing.wav")
    fc = ("[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.8dB,apad=pad_dur=0.1[v];"
          "[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:6.3,asetpts=PTS-STARTPTS,"
          "volume='-22.8+6*min(1,max(0,(t-0.3)/1.2))':eval=frame:precision=float,afade=t=in:d=0.3,afade=t=out:st=5.9:d=0.4[m];"
          "[v][m]amix=inputs=2:duration=first:normalize=0,atrim=0:6.29")
    fc = fc.replace("volume='-22.8+6*min(1,max(0,(t-0.3)/1.2))'", "volume='pow(10,(-22.8+6*min(1,max(0,(t-0.3)/1.2)))/20)'")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-ss", "30", "-i", os.path.join(HS, "sfx", "music.mp3"), "-filter_complex", fc, "-c:a", "pcm_s16le", out], check=True)
    return out

def build_audio(k):
    full = os.path.join(WORK, "full.wav")
    if not os.path.exists(full): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", SRC, "-vn", "-c:a", "pcm_s16le", "-ar", "48000", full], check=True)
    parts = []
    for n, a, b in CLIPS[k]:
        if n == "a9v_new":                                   # the new voice clip, gain-matched, on a ramped kit-music bed
            parts.append(build_closing()); continue
        p = os.path.join(OUTD, "audio", f"e08_short{k}_{n}.wav"); os.makedirs(os.path.dirname(p), exist_ok=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", full, "-c:a", "pcm_s16le", p], check=True); parts.append(p)
    inp = sum([["-i", p] for p in parts], []); fc = ""; o, _ = offsets(k)
    for i, (n, a, b) in enumerate(CLIPS[k]):
        ms = int(round(o[i] * 1000))
        fc += f"[{i}:a]afade=t=in:d={JF},afade=t=out:st={b - a - JF:.3f}:d={JF},adelay={ms}|{ms}[c{i}];"
    fc += "".join(f"[c{i}]" for i in range(len(parts))) + f"amix=inputs={len(parts)}:duration=longest:normalize=0[cat];"; last = "[cat]"
    T = total(k); ne = narr_end(k)
    music = os.path.join(HS, "sfx", "music.mp3"); inp += ["-i", music]; mi = len(parts)
    fc += f"{last}afade=t=out:st={ne - .25:.2f}:d=0.25,apad=whole_dur={T}[v];"
    fc += f"[{mi}:a]aresample=48000,atrim=0:{END_GAP + END_DUR + .6},asetpts=PTS-STARTPTS,volume=0.22,afade=t=in:d=0.5,afade=t=out:st={END_GAP + END_DUR - .9:.2f}:d=0.9,adelay={int((ne - .3) * 1000)}|{int((ne - .3) * 1000)}[m];"
    fc += f"[v][m]amix=inputs=2:duration=first:normalize=0,atrim=0:{T}[o]"
    raw = os.path.join(WORK, f"short{k}_raw.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inp, "-filter_complex", fc, "-map", "[o]", "-ar", "48000", "-ac", "2", raw], check=True)
    r = subprocess.run(["ffmpeg", "-i", raw, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    out = os.path.join(WORK, f"short{k}_mix.wav")
    lf = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.83:level=false")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", lf, "-ar", "48000", out], check=True)
    return out

# =====================================================================================================
# 4. Visuals (house-style kit, unchanged; Shorts components copied here where an extra cue time was needed)
# =====================================================================================================
sys.path.insert(0, os.path.join(HS, "components"))
import kit
from kit import *
import shorts as SH
from shorts import TB, fig, head, notes, blob, cap, fz, L_, R_, CXS, FILL, FG, INKC
from PIL import Image, ImageDraw
import numpy as np, inspect

# Logo: Decisions log (Facebook Shorts logo position) - "a little higher than the current position, but not back to the top".
# Kit box y=196 puts the VISIBLE dark label at y 221-285. Darran review round: visible label top at y 168 (53 px higher),
# below the top platform overlay taken as y 0-150 (status bar / camera island). Disclaimer centred on the same row.
LOGO_Y, DISC_Y = 143, 180
_src = inspect.getsource(kit.hud).replace("(SAFE[0], 196)", "(SAFE[0], LOGO_Y)").replace("(SAFE[2] - w2, 214, SAFE[2], 214 + h2)", "(SAFE[2] - w2, DISC_Y, SAFE[2], DISC_Y + h2)")
assert "LOGO_Y" in _src and "DISC_Y" in _src
kit.__dict__["LOGO_Y"] = LOGO_Y; kit.__dict__["DISC_Y"] = DISC_Y; exec(compile(_src, "hud", "exec"), kit.__dict__); kit._HUD = None

# Whole-layout scale so every Short layout sits in stage y 330-1380 -> frame ~360-1330, leaving the caption band clear.
ZK, CXZ, CYZ = .924, 544, 979
CAP_BAND = (130, 1352, 850, 1436)          # frame px, inside the Shorts safe area (x 110-870, y 290-1440)
def camz(lt, dur):
    k = [(0, 1.03), (1.1, 1.0), (max(1.2, dur - 1.6), 1.0), (dur, 1.02)]
    z = pw(lt, k) * ZK
    return CXZ + 5 * math.sin(.6 * lt), CYZ + 3 * math.sin(.43 * lt + 1), z

def labelnote(d, lt, x, ytop, t0, al="l", maxw=420, text=LABEL, size=46):
    return notes(d, lt, x, ytop, (text,), size, t0, MUTED, al=al, maxw=maxw)

# ---- A1: myth vs reality (copy of shorts.myth_vs_reality with a cue for the highlighter) ----
def c_myth(base, d, lt, cam, myth="A 1% FEE IS NOTHING", reality_lead="OVER 40 YEARS IT TAKES", figure="23%", figure_sub="OF THE POT",
           picture="piggybank", role="o", t_cross=3.0, t_lab=-1):
    blob(base, cam, "blobO", 760, 1150)
    size = 84; lines = wrap(myth, size, "a", 640)
    while len(lines) > 3: size -= 4; lines = wrap(myth, size, "a", 640)
    ct, ch = cap("a", size); oy = (3 - len(lines)) * ch * 1.34
    box = (L_, 332 + oy, R_, 752); panel(base, lt, box, -1, CARD, seed=14)
    dim = ease((lt - t_cross - .3) / .5); y = 420 + oy
    for i, s in enumerate(lines):
        TB(d, 170, y, s, size, "a", mix(INK, LIGHT, dim * .8), "l", 1, CARD)
        stroke(d, [(160, y + ch * .56), (170 + tw(s, size, "a") / 2, y + ch * .44), (182 + tw(s, size, "a"), y + ch * .52)],
               appear(lt, t_cross + i * .16, .3, "marker" if i == 0 else None), RED, 10, 30 + i, 1.6)
        y += ch * 1.34
    tag(base, lt, 716, 398 + oy, "MYTH", 60, t_cross + .35, RED, CARD, -7, "a", "pop", (20, 12))
    tag(base, lt, L_ + tw("REALITY", 56, "a") / 2 + 34, 846, "REALITY", 56, -1, FILL[role], FG[role], 3, "a", None, (24, 14))
    ls = fz(reality_lead, 76, "a", 700); kline(d, lt, L_, 914 - cap("a", ls)[0], [(reality_lead, -1, INK, None)], ls, "a")
    fig(d, lt, L_ + 8, 1010, figure, 220, -1, INK, "l", maxw=410, snd=False)
    TB(d, L_ + 8, 1238, figure_sub, 58, "o", INK, "l", 1, maxw=410)
    cut(base, lt, picture, 704, 1150, 170, -1, rot=5, disc=(role, 110), sfx=None)
    labelnote(d, lt, L_ + 8, 1318, t_lab, maxw=560)

# ---- versus card (copy of shorts.versus_card: shorter cards, per-card cues, optional ring/tag, label line) ----
def c_versus(base, d, lt, cam, a_label, a_value, a_sub, a_pic, a_role, b_label, b_value, b_sub, b_pic, b_role,
             t_a=-1, t_b=-1, t_fa=-1, t_fb=-1, t_vs=-1, t_ring=None, t_tag=None, win_text=None, t_lab=-1):
    H_ = 415
    for k, (y0, t0, tf, lab, val, sub, pic, role, sd) in enumerate(((330, t_a, t_fa, a_label, a_value, a_sub, a_pic, a_role, 4),
                                                                 (835, t_b, t_fb, b_label, b_value, b_sub, b_pic, b_role, 6))):
        box = (L_, y0, R_, y0 + H_); a = panel(base, lt, box, t0, CARD, seed=sd, frm=((-60, 0) if k == 0 else (60, 0)))
        if a < .5: continue
        p = strip(base, lt, (L_, y0, R_, y0 + 88), t0 + .3, FILL[role], .45, sd + 20, None)
        if p >= .999: TB(d, 164, y0 + 27, lab, 48, "o", FG[role], "l", fa(lt, t0 + .75, .2), FILL[role], maxw=440 if k == 1 and t_tag else 600)
        cut(base, lt, pic, 262, y0 + 262, 140, t0 + .55, rot=-4 if k == 0 else 4, disc=(role if role in DISC else "k", 92), sfx=None)
        bx = fig(d, lt, 806, y0 + 150, val, 140, tf, INK, "r", CARD, maxw=380, snd=False)
        fh = cap("a", fz(val, 140, "a", 380))[1]; rb = (bx[0] - 44, y0 + 150 - 40, 806 + 30, y0 + 150 + fh + 36)
        TB(d, 806, rb[3] + 26 if (k == 1 and t_ring is not None) else y0 + 150 + fh + 30, sub, 38, "o", MUTED, "r", fa(lt, t0 + .8), CARD, maxw=380)
        if k == 1 and t_ring is not None:
            ring(d, rb, appear(lt, t_ring, .5, "marker"), ORANGE, 8, 4); rec("r", rb, "ring")
        if k == 1 and t_tag is not None and p >= .999:
            tag(base, lt, 812 - tw(win_text, 30, "o") / 2 - 12, y0 + 44, win_text, 30, t_tag, ORANGE, INK, -3, "o", "chime", (16, 9))
    e = back(clamp((lt - t_vs) / .4))
    if lt >= t_vs and e > .05:
        r = 58; rot_paste(base, panel_sprite(int(2 * r * S), int(2 * r * S), INK, 11, True), CXS, 790, 0, e); rec("c", (CXS - r * e, 790 - r * e, CXS + r * e, 790 + r * e), "vs disc")
        chh = cap("a", 50 * e)[1]; T(d, CXS, 790 + chh / 2, "VS", 50 * e, "a", CREAM, "ms", min(1, e), INK)
    labelnote(d, lt, CXS, 1290, t_lab, al="m", maxw=640)

# ---- circled figure (copy of shorts.circled_figure: string value pops, cue for ring, label line) ----
def c_circled(base, d, lt, cam, headline, value, sub, note_lines, picture, role="o", t_head=-1, t_fig=-1, t_ring=1.0, t_sub=-1, t_note=2.0,
              t_lab=None, lab_text=LABEL):
    blob(base, cam, "blobO", 220, 1260)
    head(d, lt, 348, headline, 96, t_head)
    hy = 348 + len(headline) * 120
    bx = fig(d, lt, CXS, max(610, hy + 90), value, 230, t_fig, INK, "m", maxw=560, snd=False)
    ring(d, (bx[0] - 46, bx[1] - 52, bx[2] + 40, bx[3] + 56), appear(lt, t_ring, .6, "marker"), INKC[role], 10, 3)
    yb = bx[3] + 56 * 1.06 + 40
    if sub: TB(d, CXS + 60, yb, sub, 54, "o", INK, "m", fa(lt, t_sub), maxw=440)
    ny = max(1080, yb + 100); nb = notes(d, lt, 150, ny, note_lines, 64, t_note, INK, maxw=380)
    arrow(d, (236, ny - 22), (212, bx[3] + 80), appear(lt, t_note + .35, .5, "marker"), INK, 6, bend=-.22, seed=8)
    cut(base, lt, picture, 700, 1196, 150, -1 if t_fig < 0 else t_fig + .4, rot=5, disc=(role if role in DISC else "k", 100), sfx=None)
    if t_lab is not None: labelnote(d, lt, 150, nb + 14, t_lab, maxw=380, text=lab_text, size=42)
    chime(lt, t_ring + .5)

# ---- B2: where the £46,547 went (vertical take on the scene 7 waterfall text) ----
def c_where(base, d, lt, cam, t_fees=.2, t_lost=1.0, t_hl=2.6, t_snow=6.4, t_aside=13.3, t_lab=.4, t_sum=.4):
    blob(base, cam, "blobO", 800, 520)
    head(d, lt, 340, (("WHERE THE", None), (f"{FIG['GAP']} WENT", "o")), 96, -1)
    box = (L_, 600, R_, 1010); panel(base, lt, box, -1, CARD, seed=31)
    ruled(d, box, 1.0)
    TB(d, 170, 640, "FEES TAKEN", 44, "o", MUTED, "l", fa(lt, t_fees), CARD, maxw=380)
    fig(d, lt, 812, 632, FIG["FEES"], 88, t_fees, INK, "r", CARD, maxw=300, snd=False)
    TB(d, 170, 772, "GROWTH THOSE FEES WOULD HAVE EARNED", 42, "o", MUTED, "l", fa(lt, t_lost), CARD, maxw=640)
    fig(d, lt, 812, 850, FIG["LOST"], 100, t_lost, INK, "r", CARD, maxw=340, hk="o", t_hk=t_hl, snd=False)
    # snowball with a scoop missing, drawn in code
    a = appear(lt, t_snow, .5, "pop")
    if a > .02:
        cx, cy, r = 290, 1185, 82 * (.6 + .4 * back(clamp((lt - t_snow) / .5)))
        d.ellipse([X(cx - r), X(cy - r), X(cx + r), X(cy + r)], fill=mix(PAPER, (250, 252, 255), a), outline=mix(PAPER, INK, a), width=int(5 * S))
        sr = r * .42; d.ellipse([X(cx + r * .62 - sr), X(cy - r * .62 - sr), X(cx + r * .62 + sr), X(cy - r * .62 + sr)], fill=mix(PAPER, PAPER, a))
        for j in range(5):
            ang = 2.2 + j * .9; d.ellipse([X(cx + r * .5 * math.cos(ang) - 6), X(cy + r * .5 * math.sin(ang) - 6), X(cx + r * .5 * math.cos(ang) + 6), X(cy + r * .5 * math.sin(ang) + 6)], fill=mix(PAPER, GRID2, a))
        rec("i", (cx - 86, cy - 86, cx + 86, cy + 86), "snowball")
    notes(d, lt, 430, 1130, ("more than half", "is lost growth"), 60, t_aside, INK, maxw=400)
    TB(d, CXS, 1024, f"{FIG['FEES']} + {FIG['LOST']} = {FIG['GAP']}", 50, "o", INK, "m", fa(lt, t_sum), maxw=700)
    labelnote(d, lt, CXS, 1300, t_lab, al="m", maxw=640)

# ---- A3 (round 2): the reveal, hero figure without a ring (FOC-1), sum line, label from the start ----
def c_reveal(base, d, lt, cam, t_fig=.1, t_sum=.6):
    blob(base, cam, "blobO", 230, 1180)
    head(d, lt, 344, (("POT WITH A 1% FEE IS", None), ("SMALLER BY", "o")), 96, -1)
    bx = fig(d, lt, CXS, 600, FIG["GAP"], 250, t_fig, INK, "m", maxw=640, snd=False)
    TB(d, CXS, bx[3] + 46, f"{FIG['NOFEE']} − {FIG['ONE']}", 54, "o", MUTED, "m", fa(lt, t_sum), maxw=640)
    cut(base, lt, "calculator", CXS, 1095, 190, t_sum, rot=4, disc=("o", 124), sfx=None)
    labelnote(d, lt, CXS, 1290, -1, al="m", maxw=640)

# ---- C2: what the line can be called (narration's own wording) ----
def c_line(base, d, lt, cam, t_rows=(.0, .0, .0), t_hl=.4, t_pct=.3, t_add=3.6, t_ask=5.8):
    blob(base, cam, "blobB", 800, 520)
    head(d, lt, 340, (("FIND THIS LINE", "o"),), 100, -1)
    box = (L_, 500, R_, 900); panel(base, lt, box, -1, CARD, seed=33); ruled(d, box, 1.0)
    rows = ("Total charges", "Ongoing charges", "Annual management charge")
    for i, (s, t0) in enumerate(zip(rows, t_rows)):
        y = 548 + i * 112
        if i == 0:
            w = min(tw(s, 52, "o"), 470); ch = cap("o", 52)[1]; ph = appear(lt, t_hl, .45, "marker")
            if ph > .01 and lt >= t0: hl(d, 164, y - ch * .2, 170 + w + 6, y + ch * 1.2, mix(CARD, HLC["o"], .95), ph)
        TB(d, 170, y, s, 52, "o", INK if i == 0 else MUTED, "l", fa(lt, t0), CARD, maxw=470 if i == 0 else 640)
        if i == 0:
            fig(d, lt, 812, y - 8, FIG["FEE"], 72, t_pct, ORANGE, "r", CARD, maxw=200, snd=False)
    notes(d, lt, 150, 950, ("a percentage, often in £ too",), 56, t_pct, INK, maxw=700)
    notes(d, lt, 150, 1040, ("several? add them up",), 60, t_add, INK, maxw=520)
    notes(d, lt, 150, 1130, ("missing? the provider", "has to say when asked"), 60, t_ask, INK, maxw=520)
    cut(base, lt, "calculator", 730, 1160, 120, t_add, rot=5, disc=("b", 84), sfx=None)
    labelnote(d, lt, CXS, 1300, -1, al="m", maxw=640, text="example figure")

# ---- end card: AI-voice disclosure (exact wording from the script) ----
_LOCK = None
def c_end(base, d, lt, cam):
    global _LOCK
    if _LOCK is None:
        lk = Image.open(os.path.join(HS, "assets", "lockup_horizontal_on-dark.png")).convert("RGBA"); h = int(96 * S)
        lk = lk.resize((int(lk.size[0] * h / lk.size[1]), h), Image.LANCZOS)
        a = panel_sprite(lk.size[0] + int(60 * S), h + int(44 * S), INK, 77).copy(); a.alpha_composite(lk, (PAD + int(30 * S), PAD + int(22 * S))); _LOCK = a.rotate(1.5, Image.BICUBIC, expand=True)
    sc = min(1.0, 680 / (_LOCK.size[0] / S)); bb = rot_paste(base, _LOCK, CXS, 560, 0, sc, 1.0)
    rec("c", bb, "end logo")
    box = (L_, 760, R_, 1160); panel(base, lt, box, .1, CARD, seed=41, sfx=None)
    lines = wrap(DISCLOSURE, 50, "o", 600); y = 800
    for s in lines:
        TB(d, CXS, y, s, 50, "o", INK, "m", fa(lt, .3), CARD, maxw=620); y += 72
    assert " ".join(lines) == DISCLOSURE

# =====================================================================================================
# 5. Beats per Short (Short seconds; cue times converted from long-video seconds by st())
# =====================================================================================================
def beats(k):
    ne = narr_end(k); E = ne + END_GAP; L = lambda c, s: st(k, c, s)
    if k == "A":
        b2, b3 = L("a3", 109.55), L("a6", 146.85)
        return [
         (0, b2, c_myth, dict(t_cross=L("a2", 150.21))),
         (b2, b3, c_versus, dict(a_label="POT WITH NO FEE", a_value=FIG["NOFEE"], a_sub="£100 A MONTH, 40 YEARS", a_pic="piggybank", a_role="k",
                                 b_label="POT WITH A 1% FEE", b_value=FIG["ONE"], b_sub="6% A YEAR BEFORE FEES", b_pic="tap", b_role="o",
                                 t_a=.1, t_b=.3, t_vs=.6, t_fa=L("a4", 124.38) - b2 - .3, t_fb=L("a5", 132.23) - b2 - .3, t_lab=.6)),
         (b3, E, c_reveal, dict(t_fig=.1, t_sum=.7)),
         (E, E + END_DUR, c_end, {})], {}
    if k == "B":
        b2 = L("b1", 191.57) - .25
        return [
         (0, b2, c_versus, dict(a_label="FEES TAKEN", a_value=FIG["FEES"], a_sub="OVER 40 YEARS", a_pic="tap", a_role="o",
                                b_label="POT SMALLER BY", b_value=FIG["GAP"], b_sub="THAN NO FEE", b_pic="piggybank", b_role="n",
                                t_ring=L("b1", 186.50), t_tag=L("b1", 189.36), win_text="FEES + LOST GROWTH", t_lab=-1)),
         (b2, E, c_where, dict(t_fees=-1, t_lost=.25, t_sum=.5, t_hl=L("b1", 193.98) - b2, t_snow=L("b1", 198.28) - b2, t_aside=L("b1", 204.80) - b2, t_lab=-1)),
         (E, E + END_DUR, c_end, {})], dict(B1=("ring + FEES + LOST GROWTH tag on £46,547", L("b1", 186.50)), B2=("highlighter on £25,627", L("b1", 193.98)))
    if k == "C":
        b2 = L("c1", 330.68) - .25
        return [
         (0, b2, c_circled, dict(headline=(("FIND THIS LINE", "o"),), value=FIG["FEE"], sub=None, note_lines=("total charges",), picture="calculator",
                                 role="b", t_ring=L("c1", 326.35), t_note=-1, t_lab=-1, lab_text="example figure")),
         (b2, E, c_line, dict(t_rows=(L("c1", 332.42) - b2, L("c1", 333.81) - b2, L("c1", 335.45) - b2), t_hl=L("c1", 332.42) - b2 + .3,
                              t_pct=L("c1", 337.47) - b2, t_add=L("c1", 341.02) - b2, t_ask=L("c1", 342.83) - b2)),
         (E, E + END_DUR, c_end, {})], dict(C1=("ring on 1.00%", L("c1", 326.35)), C2=("highlighter on 'Total charges'", L("c1", 332.72)))

TR = .45   # paper-slide between beats
def beat_at(k, t):
    bs, _ = beats(k)
    for i, (a, b, fn, p) in enumerate(bs):
        if a <= t < b or i == len(bs) - 1: return i, bs
def stage_beat(bs, i, t, fit=False):
    a, b, fn, p = bs[i]; lt = t - a
    return stage(fn, lt, camz(lt, b - a), p, fit, seed=i + 1)

# caption band drawn in frame px
_CF = {}
def cfont(sz):
    if sz not in _CF: _CF[sz] = font("o", sz)
    return _CF[sz]
def draw_caption(out, s, items=None, cx=None, band=None):
    x0, y0, x1, y1 = band or CAP_BAND; size = 46; CXS_ = cx or CXS
    while cfont(size).getlength(s) > (x1 - x0) - 40 and size > 30: size -= 2
    fo = cfont(size); w = fo.getlength(s); bw = w + 40
    im = Image.fromarray(out); dd = ImageDraw.Draw(im, "RGBA")
    bx = (CXS_ - bw / 2, y0 + 6, CXS_ + bw / 2, y1 - 6); dd.rounded_rectangle(bx, 14, fill=(15, 18, 24, 225))
    ib = dd.textbbox((0, 0), s, font=fo, anchor="lm"); tx = CXS_ - (ib[0] + ib[2]) / 2
    dd.text((tx, (y0 + y1) / 2), s, font=fo, fill=CREAM, anchor="lm")
    tb = dd.textbbox((tx, (y0 + y1) / 2), s, font=fo, anchor="lm")
    if items is not None: items += [("c", bx, "caption"), ("t", tb, s)]
    return np.asarray(im)

# =====================================================================================================
# 6. Short A, Darran review round: own full-safe-width layout, centred on x = 540 in frame px (identity camera),
#    shared-element hook -> main transition on the spoken bridge "So let's run the example.", eased zooms on small figures.
# =====================================================================================================
CA, LA, RA = 540, 210, 870                 # centre and column: widest box centred on 540 inside the safe area (x 110-870)
CAMA = (MX, MY, 1.0)                       # stage px == frame px
def _ink(s, size, f):
    bb = F(f, size).getbbox(s, anchor="ls"); return bb[0] / S, bb[1] / S, bb[2] / S, bb[3] / S
def TC(d, ytop, s, size, f="a", fill=INK, a=1.0, on=PAPER, maxw=640, cx=CA):
    """Text whose INK box is centred on cx, placed by its ink top. Returns the ink box."""
    size = fz(s, size, f, maxw); l, t, r, b = _ink(s, size, f); x = cx - (l + r) / 2; yb = ytop - t
    T(d, x, yb, s, size, f, fill, "ls", a, on); return (cx - (r - l) / 2, ytop, cx + (r - l) / 2, ytop + b - t)
def TCm(d, ymid, s, size, f="a", fill=INK, a=1.0, on=PAPER, cx=CA):
    """Same, placed by its ink centre (for zooming figures)."""
    l, t, r, b = _ink(s, size, f); x = cx - (l + r) / 2; yb = ymid - (t + b) / 2
    T(d, x, yb, s, size, f, fill, "ls", a, on)
def cutc(base, lt, name, cy, size, t0, rot=0, disc=None):
    sp, bb = cut_sprite(name, size, rot, True, disc, False); off = (bb[0] + bb[2]) / 2
    return cut(base, lt, name, CA - off, cy, size, t0, rot=rot, disc=disc, sfx=None)
def zoom(t, t0, dur=1.8, k=.25):
    """Eased zoom-in and back out: 1 -> 1+k -> 1 over dur seconds from t0."""
    u = clamp((t - t0) / dur); return 1 + k * (math.sin(math.pi * u) ** 2)

def a_times():
    L = lambda c, s: st("A", c, s)
    return dict(cross=L("a2", 150.21), t0=L("a3", 108.10), t1=L("a3", 109.70), fa=L("a4", 124.38) - .3, za=L("a4", 124.38) + .1,
                fb=L("a5", 132.23) - .3, zb=L("a5", 132.23) + .1, r0=L("a6", 146.85) - .30, r1=L("a6", 146.85) + .15, fig=L("a6", 146.97),
                c0=L("a9v", 0.0) - .30, c1=L("a9v", 0.0) + .15, tiny=L("a9v", .55), big=L("a9v", 1.67),
                end=narr_end("A") + END_GAP)

def a_hook(base, d, t, TM, p):
    """Hook layout; p = 0..1 progress of the shared-element move into the main layout (the hook text clears first,
    then 23% rises and shrinks onto its place in the main header line, then hands over to it)."""
    fade = 1 - ease(p / .3); up = -60 * ease(p / .3)
    if fade > .02:
        panel(base, t, (LA, 300 + up, RA, 450 + up), -1, CARD, seed=14, sfx=None) if fade > .5 else None
        dim = ease((t - TM["cross"] - .3) / .5)
        bx = TC(d, 344 + up, "A 1% FEE IS NOTHING", 84, "a", mix(INK, LIGHT, dim * .8), fade, CARD if fade > .5 else PAPER, maxw=600)
        if fade > .5:
            stroke(d, [(bx[0] - 10, (bx[1] + bx[3]) / 2 + 4), (CA, (bx[1] + bx[3]) / 2 - 4), (bx[2] + 10, (bx[1] + bx[3]) / 2 + 2)],
                   appear(t, TM["cross"], .3, "marker"), RED, 10, 30, 1.6)
            tag(base, t, CA, 512 + up, "REALITY", 56, -1, ORANGE, INK, 0, "a", None, (24, 14))
            cutc(base, t, "piggybank", 1160 + up, 120, -1, rot=0, disc=("o", 84))
        TC(d, 572 + up, "OVER 40 YEARS IT TAKES", 80, "a", INK, fade, maxw=640)
        TC(d, 962 + up, "OF THE POT", 84, "a", INK, fade, maxw=640)
    q = ease(clamp((p - .2) / .6)); hand = ease(clamp((p - .8) / .2))
    if hand < .999:                                             # shared element: 23% -> its place in "23% OF THE POT"
        hs = fz("23% OF THE POT", 96, "a", 640); l0, t0_, r0, _ = _ink("23% OF THE POT", hs, "a"); l1, t1_, r1, _ = _ink(FIG["PCT"], hs, "a")
        tx = CA - (l0 + r0) / 2 + (l1 + r1) / 2; ty = 300 + (t1_ - t0_)
        size = 330 + (hs - 330) * q; ytop = 664 + (ty - 664) * q; cx = CA + (tx - CA) * q
        TC(d, ytop, FIG["PCT"], size, "a", INK, 1 - hand, maxw=640, cx=cx)
    if p < .5: TC(d, 1268, LABEL, 54, "c", MUTED, 1, maxw=640)

def a_main(base, d, t, TM, dy=0.0, a_in=1.0, head_a=1.0):
    """Main layout: header line, assumptions, two pot cards with eased zooms on the figures as spoken."""
    TC(d, 300 + dy, "23% OF THE POT", 96, "a", INK, a_in, maxw=640)
    TC(d, 420 + dy, "£100 A MONTH, 40 YEARS, 6% A YEAR BEFORE FEES", 40, "o", MUTED, a_in, maxw=640)
    sl = (1 - a_in) * 600
    for k, (y0, lab, val, role, tf, tz) in enumerate(((490, "POT WITH NO FEE", FIG["NOFEE"], "k", TM["fa"], TM["za"]),
                                                     (890, "POT WITH A 1% FEE", FIG["ONE"], "o", TM["fb"], TM["zb"]))):
        y0 = y0 + dy + sl
        panel(base, t, (LA, y0, RA, y0 + 330), -1, CARD, seed=4 + 2 * k, sfx=None)
        strip(base, t, (LA, y0, RA, y0 + 84), -1, FILL[role], .45, 24 + k, None)
        TC(d, y0 + 22, lab, 50, "o", FG[role], 1, FILL[role], maxw=600)
        u = ease(clamp((t - tf) / .15))                         # assumption line: body centre until the figure lands, then the top
        TCm(d, (y0 + 207) * (1 - u) + (y0 + 113) * u, "£100 a month, 6% a year", 54 + (40 - 54) * u, "o", MUTED, 1, CARD)
        tf2 = tf + .15                                             # the figure pops once the assumption line has moved up
        if t >= tf2:
            e = .6 + .4 * back(clamp((t - tf2) / .32)); sc = zoom(t, tz) * e; other = zoom(t, TM["zb"] if k == 0 else TM["za"])
            col = mix(INK, LIGHT, .55 * (other - 1) / .25)         # the other figure dims while one is in focus
            TCm(d, y0 + 226, val, fz(val, 132, "a", 640 / 1.25) * sc, "a", col, min(1, (t - tf2) / .2), CARD)
    e = 1.0; r = 30; yv = 855 + dy + sl                             # VS disc sits in the 70 px gap between the cards
    rot_paste(base, panel_sprite(int(2 * r * S), int(2 * r * S), INK, 11, True), CA, yv, 0, e); rec("c", (CA - r, yv - r, CA + r, yv + r), "vs disc")
    TCm(d, yv, "VS", 30, "a", CREAM, 1, INK)
    TC(d, 1268, LABEL, 54, "c", MUTED, 1, maxw=640)

def a_reveal(base, d, t, TM, dy=0.0):
    TC(d, 300 + dy, "POT WITH A 1% FEE IS", 96, "a", INK, 1, maxw=640)
    l_, t_, r_, b_ = _ink("SMALLER BY", 96, "a"); w_ = r_ - l_; h_ = b_ - t_
    hl(d, CA - w_ / 2 - 12, 420 + dy - 8, CA + w_ / 2 + 12, 420 + dy + h_ + 10, mix(PAPER, HLC["o"], .95), 1.0)
    TC(d, 420 + dy, "SMALLER BY", 96, "a", INK, 1, maxw=640)
    if t >= TM["fig"] or dy:
        e = .6 + .4 * back(clamp((t - TM["fig"]) / .32)) if not dy else 1.0
        TCm(d, 660 + dy, FIG["GAP"], fz(FIG["GAP"], 280, "a", 640) * e, "a", INK, 1)
    TC(d, 830 + dy, f"{FIG['NOFEE']} − {FIG['ONE']}", 70, "o", MUTED, 1, maxw=640)
    cutc(base, t, "calculator", 1065 + dy, 190, -1, rot=0, disc=("o", 124))
    TC(d, 1268, LABEL, 54, "c", MUTED, 1, maxw=640)

def a_closure(base, d, t, TM, dy=0.0):
    """Closing beat: 1% a year sounds tiny; over 40 years it takes 23% of the pot, £46,547 smaller (existing figures).
    The lower group is on screen from the start of the beat (quiet), and lands with a pulse on 'Over forty years'."""
    TC(d, 300 + dy, "1% A YEAR", 130, "a", INK, 1, maxw=640)
    TC(d, 430 + dy, "SOUNDS TINY", 64, "o", MUTED, 1, maxw=640)
    on = ease(clamp((t - TM["big"]) / .3)) if not dy else 0.0
    col = mix(LIGHT, INK, .35 + .65 * on); pulse = 1 + .08 * math.sin(math.pi * clamp((t - TM["big"]) / .5)) if not dy else 1.0
    TC(d, 545 + dy, "OVER 40 YEARS IT TAKES", 76, "a", col, 1, maxw=640)
    TCm(d, 790 + dy, FIG["PCT"], fz(FIG["PCT"], 290, "a", 590) * pulse, "a", col, 1)
    TC(d, 960 + dy, "OF THE POT", 84, "a", col, 1, maxw=640)
    TC(d, 1090 + dy, f"{FIG['GAP']} SMALLER THAN NO FEE", 56, "o", mix(LIGHT, MUTED, .35 + .65 * on), 1, maxw=640)
    TC(d, 1268, LABEL, 54, "c", MUTED, 1, maxw=640)

def a_end(base, d, t):
    global _LOCK
    if _LOCK is None:
        lk = Image.open(os.path.join(HS, "assets", "lockup_horizontal_on-dark.png")).convert("RGBA"); h = int(96 * S)
        lk = lk.resize((int(lk.size[0] * h / lk.size[1]), h), Image.LANCZOS)
        a = panel_sprite(lk.size[0] + int(60 * S), h + int(44 * S), INK, 77).copy(); a.alpha_composite(lk, (PAD + int(30 * S), PAD + int(22 * S))); _LOCK = a
    sc = min(1.0, 600 / (_LOCK.size[0] / S)); bb = rot_paste(base, _LOCK, CA, 410, 0, sc, 1.0); rec("c", bb, "end logo")
    panel(base, t, (LA, 540, RA, 1210), -1, CARD, seed=41, sfx=None)
    lines = wrap(DISCLOSURE, 60, "o", 580); y = 640
    for s_ in lines: TC(d, y, s_, 60, "o", INK, 1, CARD, maxw=600); y += 112
    assert " ".join(lines) == DISCLOSURE

def fnA(base, d, lt, cam):
    t = lt; TM = a_times()
    if t >= TM["end"]: return a_end(base, d, t)
    if t < TM["t0"]: return a_hook(base, d, t, TM, 0.0)
    if t < TM["t1"]:
        p = (t - TM["t0"]) / (TM["t1"] - TM["t0"]); a_hook(base, d, t, TM, p)
        if p > .5: a_main(base, d, t, TM, a_in=ease((p - .5) / .5), head_a=ease(clamp((p - .8) / .2)))
        return
    if t < TM["r0"]: return a_main(base, d, t, TM)
    if t < TM["r1"]:                                            # vertical paper slide: the pots lift away, the reveal rises in
        p = eout((t - TM["r0"]) / (TM["r1"] - TM["r0"])); a_main(base, d, t, TM, dy=-1500 * p); a_reveal(base, d, t, TM, dy=1500 * (1 - p)); return
    if t < TM["c0"]: return a_reveal(base, d, t, TM)
    if t < TM["c1"]:                                            # same slide into the closing beat
        p = eout((t - TM["c0"]) / (TM["c1"] - TM["c0"])); a_reveal(base, d, t, TM, dy=-1500 * p); a_closure(base, d, t, TM, dy=1500 * (1 - p)); return
    a_closure(base, d, t, TM)

A_FOCUS = lambda: dict(A1=("eased zoom 1.25x on £199,149 as it is spoken", round(a_times()["za"], 2)),
                       A2=("eased zoom 1.25x on £152,602 as it is spoken", round(a_times()["zb"], 2)))
def a_quiet(t):
    """True when Short A is in a steady state (not mid transition or entrance) - used by the fill check."""
    TM = a_times()
    for a, b in ((TM["t0"] - .05, TM["t1"] + .4), (TM["r0"] - .05, TM["r1"] + .4), (TM["c0"] - .05, TM["c1"] + .4), (TM["end"] - .05, TM["end"] + .5)):
        if a <= t <= b: return False
    return True
def a_measure_logo(out):
    r = out[100:285, 100:420].astype(int); ys, xs = np.where(r.sum(2) < 120)
    return int(ys.min()) + 100, int(ys.max()) + 100, int(xs.min()) + 100, int(xs.max()) + 100

# =====================================================================================================
# 7. Short B (Learnings row SHORTS-1, the approved Short A standard): centred on x = 540, full column, identity camera.
#    Hook (two cards) -> spoken bridge "Where did the rest go?" with £46,547 carried into the header -> breakdown card
#    -> limitation -> closing line from scene 14 over a closing card -> end card. Beat changes fade in place (nothing
#    passes over the label or the caption band).
# =====================================================================================================
LAB_B = 1200                                   # 'Illustration, not real returns' line in Short B
def cardf(base, box, fill, seed, a=1.0, dy=0.0):
    if a <= .02: return
    w, h = int((box[2] - box[0]) * S), int((box[3] - box[1]) * S)
    paste(base, panel_sprite(w, h, fill, seed), X(box[0]) - PAD, X(box[1] + dy) - PAD, min(1, a))
    if a > .5: rec("c", (box[0], box[1] + dy, box[2], box[3] + dy))
def b_times():
    L = lambda c, s: st("B", c, s)
    return dict(hz=L("b1", 181.75) + .1, br0=L("b1", 187.50), br1=L("b1", 188.85), mz=L("b1", 189.36) + .1,
                snow=L("b1", 198.28), c0=L("b3", 370.25) - .10, c1=L("b3", 370.25) + .50, cg=L("b3", 372.06), end=narr_end("B") + END_GAP)
B_FOCUS = lambda: dict(B1=("eased zoom 1.2x on £20,920 as it is spoken", round(b_times()["hz"], 2)),
                       B2=("eased zoom 1.2x on £25,627 on 'growth that never happened'", round(b_times()["mz"], 2)))
YA, YB = 300, 750                              # hook card tops: A 300-680, B 750-1150 (with tag); VS disc in the 70 px gap
def b_hook(base, d, t, TM, a=1.0, carry=False):
    for k, (y0, lab, val, sub, role, z) in enumerate(((YA, "FEES TAKEN", FIG["FEES"], "over 40 years at a 1% fee", "o", TM["hz"]),
                                                      (YB, "POT SMALLER BY", FIG["GAP"], "than with no fee", "n", None))):
        h = 380 if k == 0 else 400; fyc = y0 + (285 if k == 0 else 225)
        cardf(base, (LA, y0, RA, y0 + h), CARD, 4 + 2 * k, a); cardf(base, (LA, y0, RA, y0 + 84), FILL[role], 24 + k, a)
        TC(d, y0 + 22, lab, 50, "o", FG[role], a, FILL[role], maxw=600)
        TC(d, y0 + 110, sub, 40, "o", MUTED, a, CARD, maxw=600)
        if not (k == 1 and carry):
            sc = zoom(t, z, k=.2) if z is not None else 1.0
            TCm(d, fyc, val, fz(val, 120, "a", 640 / 1.2) * sc, "a", INK, a, CARD)
        if k == 1 and a > .5: tag(base, t, CA, y0 + h - 50, "FEES + LOST GROWTH", 36, -1, ORANGE, INK, 0, "o", None, (18, 10))
    if a > .5:
        r = 30; yv = (YA + 380 + YB) / 2
        rot_paste(base, panel_sprite(int(2 * r * S), int(2 * r * S), INK, 11, True), CA, yv, 0, 1.0); rec("c", (CA - r, yv - r, CA + r, yv + r), "vs disc")
        TCm(d, yv, "VS", 30, "a", CREAM, 1, INK)
def b_header(d, a=1.0):
    TC(d, 300, "WHERE THE", 96, "a", INK, a, maxw=640)
    s2 = f"{FIG['GAP']} WENT"; l_, t_, r_, b_ = _ink(s2, fz(s2, 96, "a", 640), "a"); w_ = r_ - l_; h_ = b_ - t_
    if a > .5: hl(d, CA - w_ / 2 - 12, 410 - 8, CA + w_ / 2 + 12, 410 + h_ + 10, mix(PAPER, HLC["o"], .95), 1.0)
    TC(d, 410, s2, 96, "a", INK, a, maxw=640)
def snowball(d, cx, cy, r, a=1.0, spin=0.0):
    d.ellipse([X(cx - r), X(cy - r), X(cx + r), X(cy + r)], fill=mix(PAPER, (250, 252, 255), a), outline=mix(PAPER, INK, a), width=int(5 * S))
    sr = r * .42; ang = -.8 + spin; sx, sy = cx + r * .75 * math.cos(ang), cy + r * .75 * math.sin(ang)
    d.ellipse([X(sx - sr), X(sy - sr), X(sx + sr), X(sy + sr)], fill=mix(PAPER, PAPER, a))
    for j in range(5):
        an = 2.2 + j * .9 + spin; d.ellipse([X(cx + r * .5 * math.cos(an) - 5), X(cy + r * .5 * math.sin(an) - 5), X(cx + r * .5 * math.cos(an) + 5), X(cy + r * .5 * math.sin(an) + 5)], fill=mix(PAPER, GRID2, a))
    if a > .5: rec("i", (cx - r - 3, cy - r - 3, cx + r + 3, cy + r + 3), "snowball")
def b_main(base, d, t, TM, a=1.0, dy=0.0, head=True):
    if head: b_header(d, a)
    cardf(base, (LA, 540, RA, 1010), CARD, 31, a, dy)
    TC(d, 566 + dy, "FEES TAKEN", 44, "o", MUTED, a, CARD, maxw=600)
    TCm(d, 676 + dy, FIG["FEES"], 96, "a", INK, a, CARD)
    TC(d, 748 + dy, "GROWTH THOSE FEES WOULD HAVE EARNED", 40, "o", MUTED, a, CARD, maxw=600)
    sc = zoom(t, TM["mz"], k=.2); other = (sc - 1) / .2
    TCm(d, 858 + dy, FIG["LOST"], fz(FIG["LOST"], 96, "a", 600 / 1.2) * sc, "a", INK, a, CARD)
    TC(d, 940 + dy, f"{FIG['FEES']} + {FIG['LOST']} = {FIG['GAP']}", 50, "o", mix(INK, LIGHT, .5 * other), a, CARD, maxw=600)
    roll = clamp((t - TM["snow"]) / 2.0) * 2 * math.pi
    snowball(d, CA, 1100 + dy, 46, a, roll)
def b_close(base, d, t, TM, a=1.0, dy=0.0):
    TC(d, 300 + dy, "MORE THAN HALF", 110, "a", INK, a, maxw=640)
    TCm(d, 540 + dy, FIG["LOST"], fz(FIG["LOST"], 250, "a", 640), "a", INK, a)
    TC(d, 668 + dy, f"OF THE {FIG['GAP']}", 64, "o", MUTED, a, maxw=640)
    on = ease(clamp((t - TM["cg"]) / .3)); pulse = 1 + .06 * math.sin(math.pi * clamp((t - TM["cg"]) / .5))
    col = mix(LIGHT, INK, .35 + .65 * on)
    TCm(d, 820 + dy, "IS GROWTH THAT", 84 * pulse, "a", col, a)
    TCm(d, 920 + dy, "NEVER HAPPENED", 84 * pulse, "a", col, a)
    snowball(d, CA, 1080 + dy, 46, a, 0.0)
def fnB(base, d, lt, cam):
    t = lt; TM = b_times()
    if t >= TM["end"]: return a_end(base, d, t)
    if t < TM["br0"]: b_hook(base, d, t, TM)
    elif t < TM["br1"]:                                            # bridge: cards clear, £46,547 rises into the header
        p = (t - TM["br0"]) / (TM["br1"] - TM["br0"]); fade = 1 - ease(p / .25)
        b_hook(base, d, t, TM, a=fade, carry=True)
        hs = fz(f"{FIG['GAP']} WENT", 96, "a", 640); l0, t0_, r0, _ = _ink(f"{FIG['GAP']} WENT", hs, "a"); l1, t1_, r1, b1_ = _ink(FIG["GAP"], hs, "a")
        tx = CA - (l0 + r0) / 2 + (l1 + r1) / 2; ty = 410 + (t1_ - t0_) + (b1_ - t1_) / 2
        q = ease(clamp((p - .2) / .6)); hand = ease(clamp((p - .8) / .2)); s0 = fz(FIG["GAP"], 120, "a", 640 / 1.2)
        if hand < .999: TCm(d, (YB + 225) + (ty - YB - 225) * q, FIG["GAP"], s0 + (hs - s0) * q, "a", INK, 1 - hand, cx=CA + (tx - CA) * q)
        if p > .45: b_main(base, d, t, TM, a=ease((p - .45) / .55), dy=40 * (1 - ease((p - .45) / .55)), head=False)
        if hand > .01: b_header(d, hand)
    elif t < TM["c0"]: b_main(base, d, t, TM)
    elif t < TM["c1"]:                                             # fade through, in place
        p = ease((t - TM["c0"]) / (TM["c1"] - TM["c0"]))
        if p < .5: b_main(base, d, t, TM, a=1 - p * 2)
        else: b_close(base, d, t, TM, a=(p - .5) * 2)
    else: b_close(base, d, t, TM)
    TC(d, LAB_B, LABEL, 54, "c", MUTED, 1, maxw=640)
def b_quiet(t):
    TM = b_times()
    for a, b in ((TM["br0"] - .05, TM["br1"] + .3), (TM["c0"] - .05, TM["c1"] + .3), (TM["end"] - .05, TM["end"] + .5)):
        if a <= t <= b: return False
    return True

def frame_at(k, t, fit=False):
    i, bs = beat_at(k, t); a = bs[i][0]; items = None
    if k in ("A", "B"):
        r = stage(fnA if k == "A" else fnB, t, CAMA, {}, fit, seed=1); out, items = r if fit else (r, None)
        out = finish(np.ascontiguousarray(out), 0.0 if t >= (a_times() if k == "A" else b_times())["end"] else 1.0, items)
        for (c0, c1, s) in captions(k):
            if c0 <= t < c1: out = draw_caption(out, s, items, cx=CA, band=(LA, 1352, RA, 1436)); break
        return (out, items) if fit else out
    if i > 0 and t < a + TR and not fit:
        p = eout((t - a) / TR)
        old = stage_beat(bs, i - 1, t); new = stage_beat(bs, i, t); sh = int(round(p * W))
        out = np.concatenate([old[:, sh:], new[:, :sh]], axis=1) if sh > 0 else old
    else:
        r = stage_beat(bs, i, t, fit); out, items = r if fit else (r, None)
    end = i == len(bs) - 1
    out = finish(np.ascontiguousarray(out), 0.0 if end else 1.0, items)
    for (c0, c1, s) in captions(k):
        if c0 <= t < c1: out = draw_caption(out, s, items); break
    return (out, items) if fit else out

def fit_check(k, step=.2):
    bad = {}; n = 0; t = 0.0; bs, _ = beats(k)
    while t < total(k):
        i, _ = beat_at(k, t)
        if k != "A" and i > 0 and t < bs[i][0] + TR: t += step; continue
        if k in ("A", "B") and not (a_quiet(t) if k == "A" else b_quiet(t)): t += step; continue
        out_, items = frame_at(k, t, True); n += 1
        probs = kit.fit_items(items)
        if k in ("A", "B"):
            hudn = (hud()[5], "logo", "disclaimer")
            for kind, b, nm in items:                                     # every element centred on x = 540 (+-2 px)
                if nm in hudn or kind not in "tci" or (kind == "c" and b == LOGO_BOX()) or (kind == "c" and b == DISCLAIMER_BOX()): continue
                if abs((b[0] + b[2]) / 2 - CA) > 2: probs.append((nm or kind, f"centre x {(b[0] + b[2]) / 2:.1f}, not 540"))
            ys = sorted((b[1], b[3]) for kind, b, nm in items if kind in "tci" and nm not in hudn and nm != "caption" and b[1] < 1352
                        and b not in (LOGO_BOX(), DISCLAIMER_BOX()))
            y = 290; gap = 0                                              # content fill: no empty band > 150 px in y 290-1340
            for a_, b_ in ys:
                gap = max(gap, a_ - y); y = max(y, b_)
            gap = max(gap, 1340 - y)
            if gap > 150: probs.append(("layout", f"empty band {gap:.0f} px"))
            cards = [b for kind, b, nm in items if kind == "c" and (b[3] - b[1]) > 200 and nm not in hudn and b not in (LOGO_BOX(), DISCLAIMER_BOX())]
            for cb in cards:                                              # no blank band > 150 px inside any card body
                inner = sorted((b[1], b[3]) for kind, b, nm in items if kind in "tci" and b != cb and b[0] >= cb[0] - 1 and b[2] <= cb[2] + 1 and b[1] >= cb[1] - 1 and b[3] <= cb[3] + 1)
                yy = cb[1]; g = 0
                for a_, b_ in inner: g = max(g, a_ - yy); yy = max(yy, b_)
                g = max(g, cb[3] - yy)
                if g > 150: probs.append(("card body", f"blank band {g:.0f} px in card at y {cb[1]:.0f}"))
            for kind, db, nm in items:                                    # VS disc >= 20 px from any text
                if nm != "vs disc": continue
                for kind2, tb2, nm2 in items:
                    if kind2 == "t" and nm2 != "VS" and kit._hit(db, tb2, 20): probs.append((nm2, "within 20 px of the VS disc"))
            if k == "B":                                                  # SHORTS-1: text-to-text >= 20 px (captions excepted)
                tb_ = [(b, nm) for kind, b, nm in items if kind == "t" and nm not in hudn]
                for j, (b1, n1) in enumerate(tb_):
                    for b2_, n2 in tb_[j + 1:]:
                        if kit._hit(b1, b2_, 20) and not kit._hit(b1, b2_, -2): probs.append((n1, f"under 20 px from text {n2!r}"))
            lg = a_measure_logo(out_) if t < (a_times() if k == "A" else b_times())["end"] else None
            if lg and not (160 <= lg[0] <= 176 and lg[1] <= 270): probs.append(("logo", f"visible label y {lg[0]}-{lg[1]}"))
        for kind, b, nm in items:                                         # layout must stay 20 px clear of the caption band
            if nm not in ("caption", "disclaimer") and kind in "tci" and not (kind == "t" and b[1] >= CAP_BAND[1]) and b[3] > CAP_BAND[1] - 20 and nm != hud()[5]:
                probs.append((nm or kind, "within 20 px of the caption band"))
        lb = LOGO_BOX()
        for kind, b, nm in items:
            if kind == "t" and nm != hud()[5] and b[0] < lb[2] + 20 and b[1] < lb[3] + 20: probs.append((nm, "within 20 px of the logo"))
        tx = [(b, nm) for kind, b, nm in items if kind == "t"]
        for kind, rb, _ in items:                                         # rings stay >= 20 px clear of other text
            if kind != "r": continue
            for b1, n1 in tx:
                if kit._hit(rb, b1, 20) and not kit._inside(b1, rb, 0): probs.append((n1, "within 20 px of a ring"))
        for j, (b1, n1) in enumerate(tx):                                 # no text on text
            for b2_, n2 in tx[j + 1:]:
                if kit._hit(b1, b2_, -2): probs.append((n1, f"overlaps text {n2!r}"))
        for s, why in probs: bad.setdefault((s, why), round(t, 2))
        t += step
    for (s, why), tt in sorted(bad.items(), key=lambda kv: kv[1]): print(f"  FIT FAIL {k} @{tt}s: {s!r} {why}")
    print(f"fit Short {k}: {n} samples ->", "PASS" if not bad else f"{len(bad)} problems"); return not bad

def render(k):
    import multiprocessing as mp
    T = total(k); nf = int(round(T * FPS)); outs = []
    def seg(j, f0, f1):
        p = os.path.join(WORK, f"short{k}_v{j}.mp4")
        pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", p], stdin=subprocess.PIPE)
        for f in range(f0, f1): pr.stdin.write(np.ascontiguousarray(frame_at(k, f / FPS)).tobytes())
        pr.stdin.close(); pr.wait()
    half = nf // 2; ps = [mp.Process(target=seg, args=(0, 0, half)), mp.Process(target=seg, args=(1, half, nf))]
    [p.start() for p in ps]; [p.join() for p in ps]
    lst = os.path.join(WORK, f"short{k}_list.txt"); open(lst, "w").write("".join(f"file '{os.path.join(WORK, f'short{k}_v{j}.mp4')}'\n" for j in (0, 1)))
    aud = build_audio(k); out = os.path.join(OUTD, f"e08_short{k}.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", aud, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    open(os.path.join(OUTD, f"e08_short{k}.srt"), "w").write(srt(k)); return out

if __name__ == "__main__":
    mode = sys.argv[1]; ks = sys.argv[2] if len(sys.argv) > 2 else "ABC"
    for k in ks:
        if mode == "check": fit_check(k)
        elif mode == "audio": print(build_audio(k))
        elif mode == "stills":
            bs, foc = beats(k); ts = [0.0, 1.0, 3.0] + [a + 2.5 for a, _, _, _ in bs[1:]] + [v[1] + .8 for v in foc.values()]
            for t in ts:
                p = os.path.join(WORK, f"still_{k}_{t:05.2f}.jpg"); Image.fromarray(frame_at(k, t)).save(p, quality=85); print(p)
        elif mode == "focus": print(k, A_FOCUS() if k == "A" else B_FOCUS() if k == "B" else beats(k)[1])
        elif mode == "render": print(render(k))
