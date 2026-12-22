"""Shorts B and C: sound-only rebuild (QA render round 1). The picture streams of the master and review copy are copied, never re-encoded.
python3 shorts_bc_remix.py B|C [write]   without 'write' it only mixes and measures every pop against everything else playing."""
import os, sys
if os.environ.get("PYTHONHASHSEED") != "0" or os.environ.get("FF_ORIENT") != "v": os.environ.update(PYTHONHASHSEED="0", FF_ORIENT="v"); os.execv(sys.executable, [sys.executable] + sys.argv)
import json, subprocess, numpy as np
import shorts_bc as B
W_ = B.WHICH; BANDS = ((100, 300), (300, 1000), (1000, 3000), (3000, 8000)); N = 2880                 # first 60 ms, four bands
def pcm(f): return np.frombuffer(subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", f, "-map", "0:a", "-ac", "1", "-ar", "48000", "-f", "f32le", "-"]), np.float32).astype(np.float64)
def lev(x, lo, hi): s = np.abs(np.fft.rfft(x)) ** 2; f = np.fft.rfftfreq(len(x), 1 / 48000); return 10 * np.log10(s[(f >= lo) & (f < hi)].sum() * 2 / len(x) ** 2 + 1e-14)
def measure(evs, master, gain):
    """evs: [(time, base gain, layer dB or None)]. The pop is subtracted from the master, which leaves voice, music and other effects."""
    p, b = pcm(f"{B.WORK}/pop.wav"), pcm(f"{B.WORK}/popb.wav"); stem = np.zeros(len(master) + 96000)
    for t, base, db in evs:
        i = int(t * 1000) * 48; stem[i:i + len(p)] += p * base * gain
        if db is not None: stem[i:i + len(b)] += b * 10 ** (db / 20) * gain
    stem = stem[:len(master)]; rest = master - stem; out = []
    for t, base, db in evs:
        i = int(t * 1000) * 48; d = [round(float(lev(stem[i:i + N], *q) - lev(rest[i:i + N], *q)), 1) for q in BANDS]; out.append(dict(at=round(t, 3), best_dB=max(d), band=["100-300", "300-1000", "1000-3000", "3000-8000"][int(np.argmax(d))], level_1_3kHz_dB=d[2], overall_dB=round(float(lev(stem[i:i + N], 50, 20000) - lev(rest[i:i + N], 50, 20000)), 1)))
    return out
if __name__ == "__main__":
    fin, m = B.mix_audio(); ev = sorted(e for e in B.sfx_events() if e[1] == "pop"); fx = B.POP_FIX[W_]; new, old = [], []
    for t, _, _ in ev: h = [v for k, v in fx.items() if abs(k - t) < .02]; at, db = h[0] if h else (None, None); new.append((at or t, 1.0, db)); old.append((t, 1.0, None))
    au, pre = pcm(fin), pcm(f"{B.WORK}/premix.wav"); k = min(len(au), len(pre)); lag = 48; g = float(au[lag:k] @ pre[:k - lag] / (pre[:k - lag] @ pre[:k - lag])); au = au[lag:]
    om = pcm(subprocess.os.environ.get("PREV", B.OUTV))[lag:]; a, o = measure(new, au, g), measure(old, om, g)
    rows = [dict(before=x, after=y) for x, y in zip(o, a)]; print(m)
    for r in rows: print(r["before"]["at"], r["before"]["best_dB"], "->", r["after"]["at"], r["after"]["best_dB"], r["after"]["band"], "| overall", r["before"]["overall_dB"], "->", r["after"]["overall_dB"])
    if "write" in sys.argv:
        assert min(y["best_dB"] for y in a) >= 3 and abs(m["mix_loudness_LUFS"] + 16) <= .1 and m["mix_true_peak_dBTP"] <= -1.5, a
        rev = B.OUTV[:-4] + "_review.mp4"; vm = lambda f: subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", f, "-map", "0:v", "-c", "copy", "-f", "md5", "-"], text=True).strip()
        for f, br in ((B.OUTV, "192k"), (rev, "128k")):
            h = vm(f); subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", f, "-i", fin, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", br, "-ar", "48000", "-t", f"{B.TOTAL:.2f}", "-movflags", "+faststart", f + ".tmp.mp4"]); assert vm(f + ".tmp.mp4") == h; os.replace(f + ".tmp.mp4", f)
        json.dump(dict(short=W_, note="pop level against everything else playing, first 60 ms, best of four bands", mix=m, pops=rows), open(f"{B.SHD}/e12_short{W_}_pop_checks.json", "w"), indent=1)
