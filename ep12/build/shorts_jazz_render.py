"""E12 Short A final render with the box look Darran approved on 22 Dec 2026 (shorts_jazz.py: hook and bill slides). QA round 1 fixes: hook pictures 40 px
clear of the 4.9% block, and the kit pop on the coin landing and the fee hop. Voice, captions and timing unchanged; compared with commit 5da4fa6. FF_GO=1 python3 shorts_jazz_render.py"""
import os, sys
if os.environ.get("PYTHONHASHSEED") != "0" or os.environ.get("FF_ORIENT") != "v":
    os.environ.update(PYTHONHASHSEED="0", FF_ORIENT="v"); os.execv(sys.executable, [sys.executable] + sys.argv)
import json, subprocess, hashlib, numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw
import shorts_jazz as J
import shorts_build as B
sys.path.insert(0, B.WORK); import shorts_jazz_prev as K      # git show 5da4fa6:ep12/build/shorts_jazz.py
PRV = [K.a1j, J.OLD[1], K.a3j, J.OLD[3]]
NEW = [J.a1j, J.OLD[1], J.a3j, J.OLD[3]]; N = int(round(B.TOTAL * B.FPS)); PREV = os.path.join(B.WORK, "prev_master.mp4"); PREVR = os.path.join(B.WORK, "prev_review.mp4")
ff = lambda *a: subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", *a])
def git(p, out): open(out, "wb").write(subprocess.check_output(["git", "-C", B.EP, "show", f"5da4fa6:./shorts/{p}"]))
def amd5(f): return subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", f, "-map", "0:a", "-c", "copy", "-f", "md5", "-"], text=True).strip()
def look(n): B.BEATS[:] = NEW if n else PRV
def differs(f):
    look(0); a = B.frame(f / B.FPS); look(1); return not np.array_equal(a, B.frame(f / B.FPS))
def clear(f):
    """Smallest distance between the hook pictures and the 4.9%/fee block, in this frame."""
    it = B.frame(f / B.FPS, True)[1]; bar = [b for k, b, n in it if n == "bar"]; return min(B._dist(b, q) for k, b, n in it if k == "i" and n in ("bank", "coins") for q in bar)
def loud_pops():
    """The kit's pop.mp3 peaks at -41.5 dBFS, about 30 dB under the other effects, so at the usual setting nobody hears it. Same sound, raised to a
    -20 dBFS peak, for the two reveals QA asked for only (coins 1.30 s, fee hop 18.57 s). The five earlier pops keep their approved level."""
    hs = os.path.join(B.KIT_DIR, "sfx"); f = os.path.abspath(f"{B.WORK}/pop_up.wav"); ff("-i", f"{hs}/pop.mp3", "-af", "volume=21.5dB", "-ar", "48000", f)
    os.replace(f, f[:-4] + ".mp3"); nm = os.path.relpath(f[:-4], hs); B.VOL[nm] = 1.0; ev = B.sfx_events(); new = [(t, nm if k == "pop" and min(abs(t - 1.3), abs(t - 18.568)) < .02 else k, dd) for t, k, dd in ev]      # wav data under the .mp3 name mix_audio looks for
    assert sum(k == nm for _, k, _ in new) == 2; B.sfx_events = lambda: new
def pcm(f): return np.frombuffer(subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", f, "-map", "0:a", "-ac", "1", "-ar", "48000", "-f", "f32le", "-"]), np.float32)
def runs(fs):
    out = []
    for f in fs:
        if out and f == out[-1][1] + 1: out[-1][1] = f
        else: out.append([f, f])
    return out
def decode(f):
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", f, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE); k = B.W * B.H * 3
    while len(b := p.stdout.read(k)) == k: yield np.frombuffer(b, np.uint8).reshape(B.H, B.W, 3)
def psnr(a, b): m = ((a.astype(np.float32) - b) ** 2).mean(); return 99.0 if m == 0 else float(10 * np.log10(65025 / m))
if __name__ == "__main__":
    assert os.environ.get("FF_GO") == "1", "render needs FF_GO=1"
    git("e12_shortA.mp4", PREV); git("e12_shortA_review.mp4", PREVR)
    look(0); e0 = B.sfx_events(); look(1); e1 = B.sfx_events()
    print("effects old vs new", [e for e in e0 if e not in e1], [e for e in e1 if e not in e0], flush=True)
    c = B.checks(1 / 30); c["unlisted_texts"] = B.unlisted(c.pop("texts")); ev, mx = B.pacing()
    assert not c["problems"] and c["largest_empty_band_px"][0] <= 150 and not c["unlisted_texts"] and not c["blocks_off_540_by_more_than_2px"], c
    cl = min((round(clear(f), 1), f) for f in range(int((B.BEATS_T[1] - B.TR_) * B.FPS))); print("clearance", cl, flush=True); assert cl[0] >= 40, cl
    with Pool(2) as p: ch = [f for f, x in enumerate(p.map(differs, range(N), chunksize=20)) if x]
    look(1)
    with Pool(2) as p: segs = p.map(B._chunk, [(j, N * j // 6, N * (j + 1) // 6) for j in range(6)], chunksize=1)
    lst = f"{B.WORK}/list.txt"; open(lst, "w").write("".join(f"file '{x}'\n" for x in segs)); sil = f"{B.WORK}/silent.mp4"; ff("-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", sil)
    rev = B.OUTV[:-4] + "_review.mp4"
    loud_pops(); fin, mrep = B.mix_audio(); mrep["by_kind"] = {"pop (raised)" if "pop_up" in k else k: v for k, v in mrep["by_kind"].items()}; dm = B.dwell_measured(); assert mrep["mix_true_peak_dBTP"] <= -1.5 and abs(mrep["mix_loudness_LUFS"] + 16) <= .1, mrep
    ff("-i", sil, "-i", fin, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{B.TOTAL:.2f}", "-movflags", "+faststart", B.OUTV)
    ff("-i", B.OUTV, "-map", "0:v", "-map", "0:a", "-c:v", "libx264", "-crf", "28", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", rev)
    x, y = pcm(PREV), pcm(B.OUTV); k = min(len(x), len(y)); x, y = x[:k], y[:k]; q = np.ones(k, bool)
    for s_ in (1.3, 18.567): q[int((s_ - .05) * 48000): int((s_ + 1.2) * 48000)] = False
    gn = float(np.dot(x[q], y[q]) / np.dot(x[q], x[q])); hp = 4800; d_ = (y - gn * x)[:k // hp * hp].reshape(-1, hp); sd = [round(float(i * .1), 1) for i, v in enumerate(20 * np.log10(np.sqrt((d_ ** 2).mean(1)) + 1e-9)) if v > -35]
    aud = dict(mix=mrep, level_change_dB=round(float(20 * np.log10(gn)), 3), seconds_where_sound_differs_above_minus35dB=sd, dwell_mixed_track_s=[r_["mixed_track_dwell_50dB" if "mixed_track_dwell_50dB" in r_ else "mixed_track_dwell_-50dB"] for r_ in dm["rows"]]); print(aud, flush=True)
    st = B.still_times(); at = {int(round(t * B.FPS)): n for n, t in st.items()}; cs = set(ch); un, vs, blk, n = [], {}, 0, 0
    for f, (a, b) in enumerate(zip(decode(B.OUTV), decode(PREV))):
        n += 1; blk += a.mean() < 20
        if f not in cs: un.append((round(psnr(a, b), 1), f))
        if f in at: vs[at[f]] = round(psnr(a, B.frame(f / B.FPS)), 1)
    old = {x: hashlib.sha256(open(f"{B.STD}/{x}", "rb").read()).hexdigest() for x in os.listdir(B.STD)}
    rows = B.stills(); same = [x for x in old if hashlib.sha256(open(f"{B.STD}/{x}", "rb").read()).hexdigest() == old[x]]
    sc = f"{B.STD}/e12_shortA_stills_checks.json"; r = json.load(open(sc)); r.update(stills=rows, checks_every_0_1s=c, longest_spell_without_development_s=mx); json.dump(r, open(sc, "w"), indent=1, ensure_ascii=False)
    for t in (0, 1, 3): Image.fromarray(B.frame(float(t))).save(f"{B.SHD}/render_frames/e12_shortA_{t}.0s.jpg", quality=92)
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", B.OUTV, "-filter_complex", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr; e = e[e.rindex("Summary:"):]
    rep = dict(look="shorts_jazz.py, approved by Darran 22 Dec 2026 09:12 UK; QA round 1 fixes added", frames=n, near_black_frames=int(blk), changed_frame_count=len(ch),
        changed_frames=[dict(frames=x, seconds=[round(x[0] / B.FPS, 3), round(x[1] / B.FPS, 3)]) for x in runs(ch)], unchanged_vs_previous_render_min_psnr_dB=min(un), sound_events_missing_or_new=[[x for x in e0 if x not in e1], [x for x in e1 if x not in e0]],
        audio=aud, hook_pictures_to_block_px=cl[0], loudness=" ".join(e.split()), samples=c["samples"], fit_problems=c["problems"], largest_empty_band_px=c["largest_empty_band_px"],
        min_margins_px=c["min_margins_px"], longest_spell_s=mx, stills_psnr_dB=vs, stills_unchanged_byte_for_byte=len([x for x in same if x.endswith(".jpg") and "sheet" not in x]), stills_total=len(rows))
    json.dump(rep, open(f"{B.SHD}/e12_shortA_render_checks.json", "w"), indent=1); print(json.dumps({k: v for k, v in rep.items() if k != "stills_psnr_dB"})); print("worst still", min(vs.values()), len(vs))
