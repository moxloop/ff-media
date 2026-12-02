"""Find still stretches (> 3 s with no new element): compare frames 0.5 s apart at 160x90 after blur; a 'change' is
more than 25 pixels moving by more than 22 levels (slow camera drift and paper grain stay below that)."""
import subprocess, sys, numpy as np, cv2
f = sys.argv[1]; W, H = 160, 90
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f, "-vf", f"fps=2,scale={W}:{H},format=gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
fr = []
while True:
    b = p.stdout.read(W * H)
    if len(b) < W * H: break
    fr.append(cv2.GaussianBlur(np.frombuffer(b, np.uint8).reshape(H, W).astype(np.float32), (0, 0), 1.0))
ch = [int((np.abs(fr[i] - fr[i - 1]) > 22).sum()) for i in range(1, len(fr))]
out = []; s = None
for i, c in enumerate(ch):
    t = (i + 1) / 2
    if c <= 25:
        if s is None: s = t - .5
    else:
        if s is not None and t - s > 3: out.append((s, t))
        s = None
if s is not None and len(ch) / 2 - s > 3: out.append((s, len(ch) / 2))
for a, b in out: print(f"still {a:6.1f}-{b:6.1f} s ({b - a:.1f} s)")
print("stretches:", len(out))
