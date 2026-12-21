"""E12 opening render (scenes 1-6, 0:00-3:02.53): frames, effects track, mix, captions, checks, small review copy.
GO from the coordinator (Mon 21 Dec 2026) after QA round 1 FIX 1. Reuses the voice clips in ../audio (no new generation). Method as the E05 opening.
python3 render.py frames | mix | captions | check | all"""
import os, sys, json, math, re, subprocess
if os.environ.get("PYTHONHASHSEED") != "0":
    os.environ["PYTHONHASHSEED"] = "0"; os.execv(sys.executable, [sys.executable] + sys.argv)
sys.dont_write_bytecode = True
import build as B
from timing import VOICED, TEXT, AUD, LEAD, ALIGN
import numpy as np
from PIL import Image, ImageDraw
SEG, OUT, KIT = B.SEG if hasattr(B, "SEG") else os.path.join(B.BD, "seg"), B.OUT, B.KIT
os.makedirs(SEG, exist_ok=True)
TOTAL, FPS = B.TOTAL, 30; NFR = round(TOTAL * FPS); NCH = 24; FULL = B.FULL; PFX = "f" if FULL else "r"; NM = "e12_full" if FULL else "e12_opening"
MASTER = os.path.join(OUT, NM + ".mp4"); SRT = os.path.join(OUT, NM + ".srt"); REVIEW = os.path.join(OUT, NM + "_review.mp4")
DISCLOSURE = "The narration is an AI-generated voice. General information only, not financial advice."
def run(a): return subprocess.run(a, capture_output=True, text=True)
def chunk(j):
    f0, f1 = NFR * j // NCH, NFR * (j + 1) // NCH; out = os.path.join(SEG, f"{PFX}{j:02d}.mp4")
    if os.path.exists(out + ".done"): return out
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{B.W}x{B.H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-threads", "1", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for f in range(f0, f1): p.stdin.write(np.ascontiguousarray(B.frame(f / FPS)).tobytes())
    p.stdin.close(); p.wait(); open(out + ".done", "w").write("ok"); return out
def frames():
    from multiprocessing import Pool
    B.tile2()
    with Pool(2) as p: segs = p.map(chunk, range(NCH), chunksize=1)
    open(os.path.join(SEG, PFX + "list.txt"), "w").write("".join(f"file '{x}'\n" for x in segs))
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(SEG, PFX + "list.txt"), "-c", "copy", os.path.join(SEG, PFX + "silent.mp4")])
VOL = dict(whoosh=.5, pop=.45, ticks=.4, chime=.55, sting=.9, marker=.5, slide=.45)
def sfx_events():
    ev = []
    for i, sh in enumerate(B.SHOTS):
        B.V.COLLECT = []; base = Image.new("RGB", (B.CW, B.CH), B.PAPER); sh["fn"](base, ImageDraw.Draw(base), 9999.0, (960, 540, 1))
        for t0, nm, dd in B.V.COLLECT:
            ta = sh["scene_start"] + t0
            if nm in VOL and sh["start"] - .05 <= ta < sh["end"] - .3: ev.append((ta, nm, dd))
        if i: ev.append((sh["start"] - B.TRD * .55, "whoosh", 0))
    B.V.COLLECT = None; ev.sort(); out = []; gap = dict(marker=.5, slide=.4)
    for e in ev:
        if not any(e[1] == o[1] and abs(e[0] - o[0]) < gap.get(e[1], .25) for o in out): out.append(e)
    return out
def mix():
    x = os.path.join(KIT, "sfx"); sd = SEG
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{x}/whoosh.mp3", "-af", "atrim=0.08:0.62,asetpts=PTS-STARTPTS,atempo=1.9,highpass=f=2400,lowpass=f=9000,afade=t=in:d=0.03,afade=t=out:st=0.16:d=0.12,volume=1.6", f"{sd}/marker.wav"])
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{x}/whoosh.mp3", "-af", "atempo=0.7,highpass=f=300,lowpass=f=1500,afade=t=in:d=0.08,afade=t=out:st=0.5:d=0.5,volume=1.2", f"{sd}/slide.wav"])
    src = lambda nm: f"{sd}/{nm}.wav" if nm in ("marker", "slide") else f"{x}/{nm}.mp3"
    ev = sfx_events(); ins, filt, lab = [], [], []
    for j, (tt, nm, dd) in enumerate(ev):
        ins += ["-i", src(nm)]; ms = int(max(0, tt) * 1000)
        trim = f"atrim=0:{dd:.2f},afade=t=out:st={max(0, dd - .15):.2f}:d=0.15," if nm == "ticks" else ""
        filt.append(f"[{j}:a]{trim}aformat=sample_rates=48000:channel_layouts=stereo,adelay={ms}|{ms},volume={VOL[nm]}[s{j}]"); lab.append(f"[s{j}]")
    filt.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0,apad=whole_dur={TOTAL:.2f}[out]")
    open(f"{sd}/sfx_filter.txt", "w").write(";".join(filt))
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex_script", f"{sd}/sfx_filter.txt", "-map", "[out]", "-t", f"{TOTAL:.2f}", f"{sd}/sfx_track.wav"])
    ins, filt, lab = [], [], []
    for i, k in enumerate(VOICED):
        ins += ["-i", os.path.join(B.EP, "audio", k + ".mp3")]; ms = int((B.SBY[k]["start"] + LEAD) * 1000)
        filt.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={ms}|{ms}[a{i}]"); lab.append(f"[a{i}]")
    nv = len(VOICED); ins += ["-stream_loop", "-1", "-i", f"{x}/music.mp3", "-i", f"{sd}/sfx_track.wav"]; mi, si = nv, nv + 1
    filt.append("".join(lab) + f"amix=inputs={nv}:normalize=0,apad=whole_dur={TOTAL:.2f},asplit=2[v1][v2]")
    filt.append(f"[{mi}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{TOTAL:.2f},asetpts=PTS-STARTPTS,volume=0.12,afade=t=in:d=2,afade=t=out:st={TOTAL-1.5:.2f}:d=1.5[mus]")
    filt.append("[mus][v2]sidechaincompress=threshold=0.02:ratio=10:attack=30:release=600[duck]")
    filt.append(f"[v1][duck][{si}:a]amix=inputs=3:normalize=0,atrim=0:{TOTAL:.2f}[aout]")
    pre = f"{sd}/premix.wav"
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(filt), "-map", "[aout]", "-ar", "48000", pre])
    e = run(["ffmpeg", "-hide_banner", "-i", pre, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"]).stderr
    m = json.loads(e[e.rindex("{"):e.rindex("}") + 1])
    ln = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    fin = f"{sd}/final_audio.wav"
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", pre, "-af", f"{ln},aresample=192000,alimiter=limit=0.79:attack=1:release=60:level=false,aresample=48000", "-ar", "48000", fin])
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(SEG, PFX + "silent.mp4"), "-i", fin, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                           "-ar", "48000", "-t", f"{TOTAL:.2f}", "-movflags", "+faststart", MASTER])
    from collections import Counter
    json.dump(dict(effects=len(ev), by_kind=dict(Counter(e_[1] for e_ in ev))), open(os.path.join(SEG, "sfx_count.json"), "w"))
def ts(t): h, r = divmod(t, 3600); m, s = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")
def captions():
    """Cues from the narration word timing: up to 2 lines of 42 characters, broken at punctuation where possible; text word for word."""
    cues = []
    for k in VOICED:
        words = TEXT[k].split(); ws, tms = ALIGN[k]; st = B.SBY[k]["start"] + LEAD
        # map raw words to aligned token times (hyphenated words count as several tokens)
        times = []; j = 0
        for w in words:
            times.append(tms[j]); j += len([p for p in w.replace("-", " ").split() if B.V.__dict__ and re.sub(r"[^a-z0-9']", "", p.lower().replace("\u2019", "'"))])
        cur = []; 
        for i, w in enumerate(words):
            cur.append(i); txt = " ".join(words[c] for c in cur)
            end_here = i == len(words) - 1 or (len(txt) > 50 and w[-1] in ".,:?") or len(txt) + 1 + len(words[i + 1]) > 84
            if end_here:
                t0 = st + times[cur[0]]; t1 = st + (times[i + 1] if i + 1 < len(words) else AUD[k]) - .02
                cues.append([t0, t1, txt]); cur = []
    for a, b_ in zip(cues, cues[1:]): a[1] = min(a[1], b_[0] - .02)
    cues.append([max(cues[-1][1] + .02, TOTAL - (12.0 if FULL else 1.2)), TOTAL, DISCLOSURE])          # opening: disclosure in the last cue (the end card comes with the full video)
    def two(t):
        if len(t) <= 42: return t
        best = min(range(1, len(t.split())), key=lambda n: abs(len(" ".join(t.split()[:n])) - len(t) / 2)); w = t.split()
        return " ".join(w[:best]) + "\n" + " ".join(w[best:])
    open(SRT, "w").write("".join(f"{n + 1}\n{ts(a)} --> {ts(b_)}\n{two(t)}\n\n" for n, (a, b_, t) in enumerate(cues)))
    joined = " ".join(t for _, _, t in cues[:-1]); assert joined == " ".join(TEXT[k] for k in VOICED), "captions differ from the narration"
    return len(cues)
def check():
    rep = {}
    d = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", MASTER]).stdout); rep["duration_s"] = round(d, 2)
    pr = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-of", "json", MASTER]).stdout)["streams"]
    v = [s for s in pr if s["codec_type"] == "video"][0]; a = [s for s in pr if s["codec_type"] == "audio"][0]
    rep["video"] = f"{v['codec_name']} {v['width']}x{v['height']} {v['r_frame_rate']} {v['pix_fmt']}"; rep["audio"] = f"{a['codec_name']} {a['sample_rate']} Hz {a['channels']} ch"
    e = run(["ffmpeg", "-hide_banner", "-nostats", "-i", MASTER, "-filter_complex", "ebur128=peak=true", "-f", "null", "-"]).stderr; tail = e[e.rindex("Summary:"):]
    rep["loudness_LUFS"] = float(re.search(r"I:\s+(-?[0-9.]+) LUFS", tail).group(1)); rep["true_peak_dBTP"] = float(re.search(r"Peak:\s+(-?[0-9.]+) dBFS", tail).group(1))
    # every still against the same time in the render (PSNR, dB)
    ps = {}
    for nm, t, sd in [(n, t, "stills") for n, t in B.still_list()] + ([(n, t, "stills_full") for n, t in B.still_list2()] if FULL else []):
        t = round(t * FPS) / FPS - .01 if t else 0.0                                    # nearest frame, sought 10 ms early so ffmpeg returns that frame
        f = [x for x in os.listdir(os.path.join(OUT, sd)) if f"_{nm}_" in x][0]
        raw = run_bytes(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", MASTER, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
        fr = np.frombuffer(raw, np.uint8).reshape(B.H, B.W, 3).astype(np.float32); st = np.asarray(B.frame(round((t + .01) * FPS) / FPS if t else 0.0), np.float32)
        mse = ((fr - st) ** 2).mean(); ps[nm] = round(10 * math.log10(255 ** 2 / max(mse, 1e-9)), 1)
        if nm == "s01_hook_t0":
            hud = B.kit.hud(); db = hud[3]; lb = hud[2]
            rep["disclaimer_frame0_psnr"] = round(10 * math.log10(255 ** 2 / max(((fr - st)[int(db[1]):int(db[3]), int(db[0]):int(db[2])] ** 2).mean(), 1e-9)), 1)
            rep["logo_frame0_psnr"] = round(10 * math.log10(255 ** 2 / max(((fr - st)[int(lb[1]):int(lb[3]), int(lb[0]):int(lb[2])] ** 2).mean(), 1e-9)), 1)
    rep["stills_vs_render_psnr_dB"] = ps
    rep.update(json.load(open(os.path.join(SEG, "sfx_count.json"))))
    n = sum(1 for l in open(SRT) if "-->" in l); rep["caption_cues"] = n
    json.dump(rep, open(os.path.join(OUT, NM + "_checks.json"), "w"), indent=1); print(json.dumps(rep, indent=1))
def review():
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", MASTER, "-c:v", "libx264", "-preset", "slow", "-tune", "animation", "-crf", "32", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", REVIEW])
def run_bytes(a): return subprocess.run(a, capture_output=True).stdout
if __name__ == "__main__":
    m = (sys.argv[1:] or ["all"])[0]
    if m in ("frames", "all"): frames()
    if m in ("mix", "all"): mix()
    if m in ("captions", "all"): print("caption cues", captions())
    if m in ("check", "all"): check()
    if m in ("review", "all"): review()
