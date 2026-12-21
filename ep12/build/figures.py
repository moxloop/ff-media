"""E12 figures shown on screen in the opening (scenes 1 to 6), computed with the same method as the script's
figures_check.py (section 4 of 'Script: E12 APR') and asserted against the exact on-screen strings of the scene plan.
figures_check.py (same folder, unchanged) must also pass."""
r2 = lambda x: round(x + 1e-9, 2)
mr = lambda apr: (1 + apr) ** (1 / 12) - 1
def lp(P, apr, n): r = mr(apr); return P * r / (1 - (1 + r) ** -n)
def true_apr(received, pm, n):
    lo, hi = 1e-9, 0.05
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if pm * (1 - (1 + mid) ** -n) / mid > received else (lo, mid)
    return ((1 + mid) ** 12 - 1) * 100
def gbp(x, d=0): return f"£{x:,.{d}f}"

P, FEE, RA, RB = 10000, 400, 0.059, 0.049
A60 = lp(P, RA, 60); IA60 = A60 * 60 - P
B = {n: lp(P + FEE, RB, n) for n in (36, 60, 84)}; COSTB = B[60] * 60 - P; DIFF = COSTB - IA60
APRB = {n: true_apr(P, B[n], n) for n in (36, 60, 84)}

# scene 1 hook and scene 13 use "6.6%"; scene 3 "7.7%"; scene 6 bars to two decimals
assert f"{RB*100:.1f}%" == "4.9%" and f"{RA*100:.1f}%" == "5.9%" and gbp(FEE) == "£400" and gbp(P) == "£10,000" and gbp(P + FEE) == "£10,400"
assert f"{APRB[60]:.1f}%" == "6.6%" and f"{APRB[36]:.1f}%" == "7.7%"
assert [f"{APRB[n]:.2f}%" for n in (84, 60, 36)] == ["6.15%", "6.61%", "7.69%"]
assert gbp(A60, 2) == "£192.15" and gbp(IA60) == "£1,529" and gbp(B[60], 2) == "£195.28" and gbp(COSTB) == "£1,717" and gbp(DIFF) == "£188"
assert APRB[60] > RA * 100                                   # "higher than loan A all along"
HOOK = dict(start="4.9%", result="6.6%", more=gbp(DIFF) + " MORE")
assert HOOK["more"] == "£188 MORE"
BARS = [("7 YEARS", APRB[84]), ("5 YEARS", APRB[60]), ("3 YEARS", APRB[36])]

# ---- stage 2 (scenes 7 to 14), same sums as figures_check.py
A = {n: lp(P, RA, n) for n in (36, 60, 84)}; IA = {n: A[n] * n - P for n in A}
TERMS7 = [("3 YEARS", f"{gbp(A[36])} a month", f"{gbp(IA[36])}"), ("5 YEARS", f"{gbp(A[60])} a month", f"{gbp(IA[60])}"), ("7 YEARS", f"{gbp(A[84])} a month", f"{gbp(IA[84])}")]
assert TERMS7 == [("3 YEARS", "£303 a month", "£911"), ("5 YEARS", "£192 a month", "£1,529"), ("7 YEARS", "£145 a month", "£2,169")]
assert A[84] / A[36] < .5 and IA[84] / IA[36] > 2
pm = A[60]; bal, nC, intrC = 10000.0, 0, 0.0
while bal > 0.005:
    nC += 1; i_ = bal * (0 if nC <= 12 else mr(0.24)); intrC += i_; bal = bal + i_ - min(pm, bal + i_)
    if nC == 12: B12 = bal
assert gbp(B12) == "£7,694" and nC == 84 and gbp(intrC) == "£6,116" and round(intrC / IA[60]) == 4 and gbp(P / 12) == "£833" and gbp(pm, 2) == "£192.15"
R66, R99 = lp(P, .066, 60) * 60 - P, lp(P, .099, 60) * 60 - P
assert round(R66, -2) == 1700 and round(R99, -2) == 2600 and round(R99 - R66, -2) == 900 and R99 - R66 < 900       # "about", "nearly"
