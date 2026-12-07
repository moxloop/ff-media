"""E10 long-video captions (.srt), Producer, Mon 7 Dec 2026. One cue per sentence (long sentences split at a comma),
timed from build.py's word alignment (the same alignment that placed every on-screen cue in the built master).
Spoken money becomes £ figures ("pounds" dropped); percentages stay "per cent" (house rule); "nearly one and
three-quarter points" stays in words, as spoken. Check: with each cue's figures turned back into the spoken words,
every cue equals the voiced narration word for word, and all words of every scene are used exactly once.
Run: FF_KIT=<house-style folder> python3 -I pack/srt.py  (from e10/)."""
import os, re, sys, textwrap
EP = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(EP, "build"))
os.environ.setdefault("FF_KIT", "/tmp/prod_e10/kit/house-style")
import build as B
SUB = [("one hundred and fifty-two pounds seventy-four", "£152.74"), ("three thousand, six hundred and sixty-six pounds", "£3,666"),
       ("one thousand, five hundred and eighty-three pounds", "£1,583"), ("five point nine seven per cent", "5.97 per cent"),
       ("four point six eight per cent", "4.68 per cent"), ("four per cent", "4 per cent"), ("nought point six eight", "0.68"),
       ("one point three points", "1.3 points"), ("two hundred thousand pounds", "£200,000"), ("twenty-five years", "25 years"),
       ("one thousand, two hundred and eighty-four pounds ninety-four", "£1,284.94"), ("one thousand, one hundred and thirty-two pounds twenty", "£1,132.20"),
       ("one thousand, one hundred and eighty-nine pounds thirty-four", "£1,189.34"), ("two thousand, six hundred and thirty-seven pounds", "£2,637"),
       ("one thousand, two hundred and forty-seven pounds ninety-one", "£1,247.91"), ("one thousand, three hundred and sixty-nine pounds sixteen", "£1,369.16"),
       ("six hundred pounds", "£600"), ("five thousand, six hundred and forty-three", "£5,643"), ("nine hundred pounds", "£900"),
       ("two point six points", "2.6 points"), ("one point three", "1.3"), ("eighty-four pounds twenty-two", "£84.22"),
       ("one thousand and twenty-two pounds", "£1,022"), ("one thousand, three hundred and sixty-nine pounds", "£1,369"),
       ("one thousand, three hundred and sixty-nine", "£1,369"), ("three hundred and forty-seven pounds", "£347"),
       ("one thousand, two hundred and eighty-five", "£1,285"), ("two per cent", "2 per cent"),
       ("one hundred and ninety-six thousand, four hundred pounds", "£196,400"), ("three thousand, nine hundred and twenty-eight pounds forty-eight", "£3,928.48"),
       ("one hundred and fifty-three pounds", "£153")]
SUB.sort(key=lambda p: -len(p[0]))
def tokenise(s):
    """Spoken phrases -> placeholder tokens, so a split never cuts a number and each cue can be turned back exactly."""
    used = []
    for sp, fig in SUB:
        pat = re.compile(r"\b" + re.escape(sp) + r"\b", re.I)
        def rep(m): used.append((fig, m.group(0))); return f"\x00{len(used) - 1}\x00"
        s = pat.sub(rep, s)
    return s, used
def render(s, used, which): return re.sub(r"\x00(\d+)\x00", lambda m: used[int(m.group(1))][which], s)
def cues():
    rows = []
    for k in B.VOICED:
        txt = B.TEXT[k]; ws, ts = B.ALIGN[k]; st = B.SBY[k]["start"]
        sents = re.findall(r"[^.?!]+[.?!]", txt); i = 0
        assert "".join(sents).replace(" ", "") == txt.replace(" ", ""), k
        for s in sents:
            tok, used = tokenise(s.strip()); parts = [tok]
            L = lambda q: len(render(q, used, 0))
            def cut_at(q):                                                      # a comma or colon first, else the middle space
                mid = len(q) // 2
                for pat in ((", ", ": ") if L(q) > 56 else ()) + ((" ",) if L(q) > 80 else ()):
                    c = [m.start() for p in pat.split("|") for m in re.finditer(re.escape(p), q) if 10 < m.start() < len(q) - 10]
                    if c: return min(c, key=lambda x: abs(x - mid))
                return None
            while any(cut_at(q) is not None for q in parts):                    # cues of two short lines at most
                out = []
                for q in parts:
                    j = cut_at(q)
                    if j is None: out.append(q)
                    else: out += [q[:j + 1].strip(), q[j + 1:].strip()]
                parts = out
            for q in parts:
                cap, spoken = render(q, used, 0), render(q, used, 1)
                n = len([w for w in spoken.replace("-", " ").split() if B._norm(w)])
                a = st + B.LEAD + ts[i]; i += n; b = st + B.LEAD + (ts[i] if i < len(ts) else B.AUD[k])
                assert [B._norm(w) for w in spoken.replace("-", " ").split() if B._norm(w)] == ws[i - n:i], (k, spoken)
                assert "%" not in cap and "pounds" not in cap and not re.search(r"\x00", cap), cap
                rows.append((a, b - .05, cap))
        assert i == len(ws), (k, i, len(ws))
    e = B.SBY["end"]; rows.append((e["start"] + .2, B.TOTAL - .05, B.DISCLOSURE))
    for (a, b, c), (a2, _, _) in zip(rows, rows[1:]): assert a < b <= a2 + 1e-6, (a, b, a2, c)
    return rows
def ts(x):
    ms = int(round(x * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
def two(c):
    if len(c) <= 42: return c
    for w in range((len(c) + 1) // 2, 49):                                    # balanced two lines, no orphan word
        ls = textwrap.wrap(c, w)
        if len(ls) <= 2: return "\n".join(ls)
    return "\n".join(textwrap.wrap(c, 48))
if __name__ == "__main__":
    r = cues(); p = os.path.join(EP, "pack", "e10.srt")
    body = [(a, b, two(c)) for a, b, c in r]
    worst = max(max(len(x) for x in c.split("\n")) for _, _, c in body); n2 = max(len(c.split("\n")) for _, _, c in body)
    assert n2 <= 2 and worst <= 48, (n2, worst)
    with open(p, "w", encoding="utf-8") as f: f.write("\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n{c}\n" for i, (a, b, c) in enumerate(body, 1)))
    print(p, len(r), "cues; captions match the narration word for word; longest line", worst, "chars; max lines", n2,
          "; longest cue", round(max(b - a for a, b, _ in body), 1), "s; last cue ends", ts(body[-1][1]))
