"""E10 chapters from the built timeline (build/timeline.json scene starts, the same numbers build.py placed the scenes
with). Each chapter starts at the first whole second inside its scene; every chapter is at least 10 s (YouTube rule),
so scene 12 (the 8.7 s comment question) stays inside "Fair to both deals"."""
import json, math, os
EP = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = json.load(open(os.path.join(EP, "build", "timeline.json")))
S = T["scenes"]
CH = [("s01", "Fix or tracker: the same loan, £152.74 a month apart"), ("s03", "If rates rise a full point"),
      ("s04", "What each deal promises"), ("s05", "The price of the promise"), ("s06", "Five futures"),
      ("s07", "The break-even"), ("s08", "Paying for the rise up front"), ("s09", "What the budget could carry"),
      ("s10", "The exit"), ("s11", "Fair to both deals"), ("s13", "Honest limits"), ("s14", "Three numbers to work out"),
      ("s15", "In short"), ("s16", "Next time")]
st = [0 if k == "s01" else math.ceil(S[k][0]) for k, _ in CH]; ends = st[1:] + [T["TOTAL"]]
assert st[0] == 0 and all(b - a >= 10 for a, b in zip(st, ends)) and all(S[k][0] <= s < S[k][0] + S[k][1] for (k, _), s in zip(CH, st))
if __name__ == "__main__":
    for (k, t), s in zip(CH, st): print(f"{s // 60}:{s % 60:02d} {t}")
