"""Per-scene voice alignment and caption sync, measured on a voice-only stem built with the render's own delays."""
import os, sys, re, json, subprocess
if os.environ.get("PYTHONHASHSEED") != "0":
    os.environ["PYTHONHASHSEED"] = "0"; os.execv(sys.executable, [sys.executable] + sys.argv)
import build as B
from timing import VOICED, LEAD, AUD
SEG = os.path.join(B.BD, "seg"); stem = os.path.join(SEG, "voice_stem.wav")
ins, filt, lab = [], [], []
for i, k in enumerate(VOICED):
    ins += ["-i", os.path.join(B.EP, "audio", k + ".mp3")]; ms = int((B.SBY[k]["start"] + LEAD) * 1000)
    filt.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=mono,adelay={ms}[a{i}]"); lab.append(f"[a{i}]")
filt.append("".join(lab) + f"amix=inputs={len(lab)}:normalize=0,apad=whole_dur={B.TOTAL:.2f}[o]")
subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(filt), "-map", "[o]", "-t", f"{B.TOTAL:.2f}", stem])
e = subprocess.run(["ffmpeg", "-hide_banner", "-i", stem, "-af", "silencedetect=noise=-38dB:d=0.18", "-f", "null", "-"], capture_output=True, text=True).stderr
ends = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", e)]
cues = []
for blk in open(os.path.join(B.OUT, "e05_full.srt")).read().strip().split("\n\n"):
    t = blk.split("\n")[1].split(" --> ")[0]; h, m, s_ = t.replace(",", ".").split(":"); cues.append(int(h) * 3600 + int(m) * 60 + float(s_))
rep = {}
for k in VOICED:
    planned = B.SBY[k]["start"] + LEAD; onset = min((x for x in ends if x >= planned - .05), default=None)
    first_cue = min((c for c in cues if c >= planned - .05), default=None)
    rep[k] = dict(scene_start=round(B.SBY[k]["start"], 2), voice_planned=round(planned, 2), voice_onset_measured=round(onset, 2) if onset else None,
                  first_caption=round(first_cue, 2) if first_cue else None, clip_s=round(AUD[k], 2))
print(json.dumps(rep, indent=1)); json.dump(rep, open(os.path.join(B.OUT, "e05_full_voice_alignment.json"), "w"), indent=1)
