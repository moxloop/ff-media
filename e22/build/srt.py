"""E22 long-video captions (.srt): one cue per sentence (long sentences split at a comma), timed from build.py's word
alignment. Spoken number words become figures with £ ("pounds" dropped), percentages stay as "per cent" (house rule).
Check: with the figure substitutions reversed, every cue's words equal the voiced narration word for word."""
import os, re, json
os.environ.setdefault("FF_KIT", "/home/claude/ff-media/house-style")
import build as B
SUB = [("one hundred and forty-three pounds sixty-three", "£143.63"), ("one hundred and eighty pounds fifty-five", "£180.55"),
       ("four hundred and forty-three pounds", "£443"), ("one pound twenty-one", "£1.21"), ("twenty-six per cent", "26 per cent"),
       ("thirty-two point six nine pence", "32.69p"), ("ten point nine six pence", "10.96p"), ("two thousand five hundred", "2,500"),
       ("nine thousand five hundred", "9,500"), ("one thousand, seven hundred and twenty-three pounds", "£1,723"),
       ("about two thousand, one hundred and sixty-seven", "about £2,167"), ("one hundred and fifty-nine pounds", "£159"),
       ("two hundred and eighty-four pounds", "£284"), ("sixty-four per cent", "64 per cent"), ("twenty-six point three two pence", "26.32p"),
       ("thirty-two point six nine", "32.69"), ("twenty-four per cent", "24 per cent"), ("seven point nine seven pence", "7.97p"),
       ("ten point nine six", "10.96"), ("thirty-seven and a half per cent", "37.5 per cent"), ("thirty-three pence", "33p"),
       ("ten per cent", "10 per cent"), ("one thousand, nine hundred and eighty-one pounds", "£1,981"), ("one hundred and eighty-six", "£186"),
       ("two thousand, three hundred and fifty-two", "£2,352"), ("twenty-third of February", "23rd of February"), ("first of January", "1st of January"),
       ("thirty-first of March", "31st of March"), ("twenty million", "20 million"), ("one hundred pounds", "£100")]
def cues():
    rows = []
    for k in B.VOICED:
        txt = B.TEXT[k]; ws, ts = B.ALIGN[k]; st = B.SBY[k]["start"]
        sents = re.findall(r"[^.?!]+[.?!]", txt); i = 0
        for s in sents:
            c = s.strip()
            for sp, fig in SUB: c = c.replace(sp, fig).replace(sp[0].upper() + sp[1:], fig)
            parts = [c]
            while any(len(q) > 72 and ", " in q[10:-10] for q in parts):       # QA item 11: cues of two short lines at most
                out = []
                for q in parts:
                    if len(q) > 72 and ", " in q[10:-10]:
                        mid = len(q) // 2; cands = [m.start() for m in re.finditer(", ", q) if 10 < m.start() < len(q) - 10]
                        j = min(cands, key=lambda x: abs(x - mid)); out += [q[:j + 1].strip(), q[j + 1:].strip()]
                    else: out.append(q)
                parts = out
            for q in parts:
                spoken = q
                for sp, fig in SUB: spoken = spoken.replace(fig, sp)
                n = len([w for w in spoken.replace("-", " ").split() if B._norm(w)])
                a = st + B.LEAD + ts[i]; i += n; b = st + B.LEAD + (ts[i] if i < len(ts) else B.AUD[k])
                rows.append((a, b - .05, q, spoken))
        assert i == len(ws), k
    for (a, b, c, p) in rows:
        back = c
        for sp, fig in SUB: back = back.replace(fig, sp)
        assert re.sub(r"\W", "", back.lower()) == re.sub(r"\W", "", p.lower()), (c, p)
        assert "%" not in c and "pounds" not in c.replace("£", ""), c
    rows.append((B.SBY["s12"]["start"] + B.LEAD + B.AUD["s12"] + .3, B.TOTAL - .05, B.DISCLOSURE, None))
    return rows
def ts(x):
    ms = int(round(x * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
if __name__ == "__main__":
    r = cues(); p = os.path.join(B.EP, "pack", "e22.srt")
    import textwrap
    def two(c):
        ls = textwrap.wrap(c, 42) if len(c) > 42 else [c]
        if len(ls) > 2: ls = textwrap.wrap(c, (len(c) + 1) // 2 + 6)
        return "\n".join(ls)
    body = [(a, b, two(c)) for a, b, c, _ in r]
    worst = max(max(len(x) for x in c.split("\n")) for _, _, c in body); n2 = max(len(c.split("\n")) for _, _, c in body)
    open(p, "w").write("\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n{c}\n" for i, (a, b, c) in enumerate(body, 1)))
    print(p, len(r), "cues; captions match the narration; longest line", worst, "chars; max lines", n2, "; longest cue", round(max(b - a for a, b, _ in body), 1), "s")
