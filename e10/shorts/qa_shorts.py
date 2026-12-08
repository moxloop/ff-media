"""Producer self-checks for the E10 Shorts (run after render): still-spell scan with the camera drift removed and captions
masked (Darran: nothing empty or static for more than about 3 s), sound-off frames at 0.0, 1 and 3 s, a frame at every scene
change, and the pacing table (SHORTS-4). python3 qa_shorts.py A|B|C"""
import os, sys
import build_shorts as B
from PIL import Image, ImageDraw
import numpy as np
_orig_stage = B.stage
def stage_at_nocam(i, t, fit=False):
    a, b, fn = B.BEATS[i]; lt = t - a
    return _orig_stage(lambda base, d, lt_, cam: fn(base, d, t), lt, (B.MX, B.MY, 1.0), None, fit, seed=i + 1)
B.stage_at = stage_at_nocam
def scan(step=.25, thr=24, frac=.0002):
    prev = None; last_change = 0.0; spells = []; t = 0.0
    while t < B.TOTAL - .01:
        f = B.frame(t).astype(np.int16)[290:1340]
        if prev is not None:
            ch = (np.abs(f - prev).max(axis=2) > thr).mean()
            if ch > frac:
                if t - last_change > 3.0: spells.append((round(last_change, 2), round(t, 2)))
                last_change = t
        prev = f; t = round(t + step, 3)
    if B.TOTAL - last_change > 3.0: spells.append((round(last_change, 2), round(B.TOTAL, 2)))
    return spells
if __name__ == "__main__":
    w = B.WHICH; sp = scan()
    print(f"Short {w}: still spells over 3 s (camera removed, captions masked):", sp or "none")
    print("pacing (slide, start, end, last word, transition start, dwell):"); [print("  ", r) for r in B.pacing()]
    ts = [0.0, 1.0, 3.0] + [round(x - .2, 2) for x in B.BEATS_T[1:]] + [round(x + .1, 2) for x in B.BEATS_T[1:]]
    B.stage_at = lambda i, t, fit=False: _orig_stage(lambda base, d, lt_, cam: B.BEATS[i][2](base, d, t), t - B.BEATS[i][0], (B.MX, B.MY, 1.0 + .02 * B.clamp((t - B.BEATS[i][0]) / max(1, B.BEATS[i][1] - B.BEATS[i][0]))), None, fit, seed=i + 1)
    print(B.preview(sorted(ts), os.path.join(B.SHD, f"e10_short{w}_frames.jpg")))
