"""Narration word timing for E12 (same method as the house-style reference library and the E10 build)."""
import os, re, json, subprocess
BD = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(BD); AUD_DIR = os.path.join(EP, "audio")
SEG = os.path.join(BD, "seg"); os.makedirs(SEG, exist_ok=True)
LEAD = .3
NARR = json.load(open(os.path.join(BD, "narration.json")))
FULL = os.environ.get("FF_PART", "open") == "full"
VOICED = ["s01", "s03", "s04", "s05", "s06"] + (["s07", "s08", "s09", "s10", "s11", "s12", "s13", "s14"] if FULL else [])   # scene 2 is the sting; FF_PART=full adds 7-14
TEXT = {k: NARR[str(int(k[1:]))]["text"] for k in VOICED}
WC = {1: 59, 3: 61, 4: 136, 5: 159, 6: 86, 7: 122, 8: 139, 9: 32, 10: 145, 11: 71, 12: 89, 13: 76, 14: 5}
for k in VOICED: assert len(TEXT[k].split()) == WC[int(k[1:])], k
assert sum(len(v["text"].split()) for n, v in NARR.items() if n != "2") == 1180 and not any(re.search(r"[0-9£%]", t) for t in TEXT.values())
def _run(a): return subprocess.run(a, capture_output=True, text=True)
def probe():
    p = os.path.join(SEG, "probe.json")
    out = json.load(open(p)) if os.path.exists(p) else {}
    if all(k in out for k in VOICED): return out
    for k in VOICED:
        if k in out: continue
        f = os.path.join(AUD_DIR, k + ".mp3"); d = float(_run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).stdout)
        e = _run(["ffmpeg", "-hide_banner", "-i", f, "-af", "silencedetect=noise=-38dB:d=0.18", "-f", "null", "-"]).stderr
        st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", e)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", e)]
        out[k] = dict(dur=d, sil=list(zip(st, en + [d] * (len(st) - len(en)))))
    json.dump(out, open(p, "w")); return out
PROBE = probe(); AUD = {k: PROBE[k]["dur"] for k in VOICED}
def _norm(w): return re.sub(r"[^a-z0-9']", "", w.lower().replace("’", "'"))
def _align(k):
    raw = TEXT[k].replace("-", " ").split(); words = [(_norm(w), w[-1] in ".,:?") for w in raw if _norm(w)]
    d = AUD[k]; sil = [s for s in PROBE[k]["sil"] if s[1] - s[0] > .05]; runs = []; t = 0.0
    for a, b in sil:
        if a - t > .12: runs.append((t, a))
        t = b
    if d - t > .12: runs.append((t, d))
    n, m = len(words), len(runs); ch = [len(w) + 1.5 for w, _ in words]; cum = [0]
    for c in ch: cum.append(cum[-1] + c)
    rate = sum(b - a for a, b in runs) / cum[-1]; INF = 1e18
    best = [[INF] * (n + 1) for _ in range(m + 1)]; bk = [[0] * (n + 1) for _ in range(m + 1)]; best[0][0] = 0
    for j in range(1, m + 1):
        rd = runs[j - 1][1] - runs[j - 1][0]
        for e in range(j, n + 1):
            pen = 0 if (e == n or words[e - 1][1]) else .6
            for s0 in range(j - 1, e):
                if best[j - 1][s0] >= INF: continue
                c = best[j - 1][s0] + (rd - rate * (cum[e] - cum[s0])) ** 2 + pen
                if c < best[j][e]: best[j][e] = c; bk[j][e] = s0
    times = [0.0] * n; e = n
    for j in range(m, 0, -1):
        s0 = bk[j][e]; a, b = runs[j - 1]; tot = cum[e] - cum[s0]
        for i in range(s0, e): times[i] = a + (b - a) * (cum[i] - cum[s0]) / tot
        e = s0
    return [w for w, _ in words], times
ALIGN = {k: _align(k) for k in VOICED}
def Wt(k, phrase, nth=1):
    """Scene-local time at which `phrase` starts being spoken (LEAD included)."""
    ws, ts = ALIGN[k]; ph = [_norm(w) for w in phrase.replace("-", " ").split()]; c = 0
    for i in range(len(ws) - len(ph) + 1):
        if ws[i:i + len(ph)] == ph:
            c += 1
            if c == nth: return LEAD + ts[i]
    raise KeyError(f"{k}: {phrase!r} not in the narration")
def We(k, phrase, nth=1):
    ws, ts = ALIGN[k]; ph = [_norm(w) for w in phrase.replace("-", " ").split()]; c = 0
    for i in range(len(ws) - len(ph) + 1):
        if ws[i:i + len(ph)] == ph:
            c += 1
            if c == nth: j = i + len(ph); return LEAD + (ts[j] if j < len(ts) else AUD[k])
    raise KeyError(f"{k}: {phrase!r} not in the narration")
if __name__ == "__main__":
    for k in VOICED:
        ws, ts = ALIGN[k]; print(k, round(AUD[k], 2), " ".join(f"{w}@{LEAD + t:.1f}" for w, t in zip(ws, ts)))
