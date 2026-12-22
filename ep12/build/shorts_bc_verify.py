"""Checks a rendered Short B or C against the QA-passed stills and the drawn frames, and makes the review copy. python3 shorts_bc_verify.py B|C"""
import os, sys
if os.environ.get("PYTHONHASHSEED") != "0" or os.environ.get("FF_ORIENT") != "v": os.environ.update(PYTHONHASHSEED="0", FF_ORIENT="v"); os.execv(sys.executable, [sys.executable] + sys.argv)
import json, re, subprocess, numpy as np
from PIL import Image
import shorts_bc as B
W_, OUT = B.WHICH, B.OUTV; REV = OUT[:-4] + "_review.mp4"
def loud(f):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-filter_complex", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr; e = e[e.rindex("Summary:"):]
    return [float(re.search(r"I:\s+(-?[0-9.]+) LUFS", e).group(1)), float(re.search(r"Peak:\s+(-?[0-9.]+) dBFS", e).group(1))]
def pcm(f): return np.frombuffer(subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", f, "-map", "0:a", "-ac", "1", "-ar", "48000", "-f", "f32le", "-"]), np.float32)
subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", OUT, "-c:v", "libx264", "-crf", "28", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", REV])
psnr = lambda a, b: float(10 * np.log10(65025 / max(1e-9, ((a.astype(np.float32) - b) ** 2).mean())))
still = {}; bad = 0
for n, t in B.still_times().items(): still.setdefault(int(round(t * B.FPS)), []).append((n, f"{B.STD}/e12_short{W_}_t{t:05.2f}s_{n}.jpg", t))
p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", OUT, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE); k = B.W * B.H * 3; i = black = 0; lo = []; vs = {}
while len(b := p.stdout.read(k)) == k:
    f = np.frombuffer(b, np.uint8).reshape(B.H, B.W, 3); black += f.mean() < 20; lo.append((round(psnr(f, B.frame(i / B.FPS)), 1), i))
    for n, pth, t in still.get(i, ()): vs[os.path.basename(pth)] = round(psnr(f, np.asarray(Image.open(pth).convert("RGB"))), 1)
    i += 1
st, au = pcm(os.path.join(B.WORK, "voice_stem.wav")), pcm(OUT); a = int(1.5 * 48000); x = st[a:a + 96000]; lag = max(((x @ au[a + l:a + l + 96000]) / np.linalg.norm(au[a + l:a + l + 96000]), l) for l in range(-4800, 4800, 4))[1]
info = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,r_frame_rate,nb_frames:format=duration", "-of", "json", OUT]))
r = dict(short=W_, file=info, frames=i, near_black_frames=int(black), frames_vs_drawn_min_psnr_dB=min(lo), stills_vs_master_psnr_dB=vs, stills_min=min(vs.values()), stills=len(vs), master_LUFS_dBTP=loud(OUT), review_LUFS_dBTP=loud(REV), voice_vs_plan_offset_ms=round(lag / 48, 2), dwell_mixed_s=[q["mixed_track_dwell_50dB"] for q in B.dwell_measured()["rows"]])
json.dump(r, open(f"{B.SHD}/e12_short{W_}_render_checks.json", "w"), indent=1)
for t in (0, 1, 3): Image.fromarray(B.frame(float(t))).save(f"{B.SHD}/render_frames/e12_short{W_}_{t}.0s.jpg", quality=92)
print(json.dumps({k_: v for k_, v in r.items() if k_ != "stills_vs_master_psnr_dB"}))
