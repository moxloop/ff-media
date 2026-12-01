"""Cut points for the E22 companion Short, from the long video's own voice clips and word alignment (build.py).
Writes short_cuts.json: clip (source mp3, start, end in clip seconds) and caption phrase start times."""
import json, os, sys
os.environ.setdefault("FF_KIT", "/home/claude/ff-media/house-style")
import build as B
def sil_after(k, t):
    """Cut point in the pause that ends a phrase; t = start of the next word (or the clip end). 0.12 s into the pause."""
    if t >= B.AUD[k] - .05: return B.AUD[k]
    c = [(abs(b - t), a, b) for a, b in B.PROBE[k]["sil"] if a < t + .1 and b > t - .4]
    if not c: return t - .05
    _, a, b = min(c); return min(b - .02, a + .12)
def sil_before(k, t):
    """Cut point in the pause before the word starting at t: 0.1 s before the word (never before the pause start)."""
    c = [(abs(b - t), a, b) for a, b in B.PROBE[k]["sil"] if b < t + .3 and b > t - .4]
    if not c: return max(0.0, t - .08)
    _, a, b = min(c); return max(a, b - .1)
L = B.LEAD
w = lambda k, ph, n=1: B.Wt(k, ph, n) - L          # clip-local word start
e = lambda k, ph, n=1: B.We(k, ph, n) - L
clips = [("s01", 0.0, sil_after("s01", e("s01", "eighty pounds fifty five"))),
         ("s03", sil_before("s03", w("s03", "over a year")), sil_after("s03", e("s03", "forty three pounds more"))),
         ("s01", sil_before("s01", w("s01", "and none of that")), sil_after("s01", e("s01", "every unit you use"))),
         ("s06", sil_before("s06", w("s06", "gas adds")), sil_after("s06", e("s06", "from gas alone"))),
         ("short_close", 0.0, None)]
caps = [("s01", "from the first of january", "From 1 January,"),
        ("s01", "the energy price cap", "the energy price cap goes up."),
        ("s01", "for a typical household", "For a typical household,"),
        ("s01", "spread evenly over", "spread evenly over a year,"),
        ("s01", "that's one hundred", "that's £143.63 a month"),
        ("s01", "becoming one hundred", "becoming £180.55."),
        ("s03", "over a year", "Over a year, that's about £443 more."),
        ("s01", "and none of that", "And none of that rise"),
        ("s01", "is in the standing", "is in the standing charge."),
        ("s01", "it's in the price", "It's in the price of every unit you use."),
        ("s06", "gas adds", "Gas adds £284."),
        ("s06", "that's sixty four", "That's 64 per cent of the rise,"),
        ("s06", "from gas alone", "from gas alone.")]
out = dict(clips=clips, caps=[(k, w(k, ph), s) for k, ph, s in caps],
           marks=dict(gas=w("s06", "gas adds"), none=w("s01", "and none of that"), sixty=w("s06", "that's sixty four"), unit=w("s01", "it's in the price"),
                      over=w("s03", "over a year"), f443=w("s03", "four hundred")))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "short_cuts.json"), "w"), indent=1)
print(json.dumps(out["clips"]))
