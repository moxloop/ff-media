"""Figures check, Episode 12 (refresh, Script writer, Mon 21 Dec 2026). Run: python3 -I figures_check.py"""
r2 = lambda x: round(x + 1e-9, 2)
mr = lambda apr: (1 + apr) ** (1 / 12) - 1          # yearly effective rate -> monthly rate
def lp(P, apr, n):                                    # level monthly payment
    r = mr(apr); return P * r / (1 - (1 + r) ** -n)
def true_apr(received, pm, n):                        # APR = yearly IRR of the cash flows (CONC App 1 method, monthly)
    lo, hi = 1e-9, 0.05
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if pm * (1 - (1 + mid) ** -n) / mid > received else (lo, mid)
    return ((1 + mid) ** 12 - 1) * 100
# Loan A: 5.9%, no fee; terms 3, 5, 7 years
A = {n: lp(10000, 0.059, n) for n in (36, 60, 84)}
assert [r2(A[n]) for n in (36, 60, 84)] == [303.07, 192.15, 144.87]
IA = {n: A[n] * n - 10000 for n in A}
assert [r2(IA[n]) for n in (36, 60, 84)] == [910.55, 1529.01, 2169.25]
assert round(true_apr(10000, A[60], 60), 2) == 5.90                 # no fee: APR = rate
# Loan B: 4.9% with a £400 fee added to the loan (£10,400 borrowed, £10,000 received)
B = {n: lp(10400, 0.049, n) for n in (36, 60, 84)}
assert r2(B[60]) == 195.28 and r2(B[60] * 60) == 11716.64 and r2(B[60] * 60 - 10000) == 1716.64
assert r2((B[60] * 60 - 10000) - IA[60]) == 187.63                   # spoken "a hundred and eighty-eight pounds"
aprB = {n: true_apr(10000, B[n], n) for n in (36, 60, 84)}
assert [round(aprB[n], 2) for n in (36, 60, 84)] == [7.69, 6.61, 6.15]
assert round(aprB[60], 1) == 6.6 and round(aprB[36], 1) == 7.7
# fee paid up front instead (alternative, not used): pay 400 now, borrow 10,000 at 4.9%
up = lp(10000, 0.049, 60); assert round(true_apr(9600, up, 60), 2) == 6.68
# Loan C: 0% for 12 months, then 24% a year, paying loan A's £192.15 a month
pm = A[60]; bal, n, intr = 10000.0, 0, 0.0
while bal > 0.005:
    n += 1; i = bal * (0 if n <= 12 else mr(0.24)); intr += i
    bal = bal + i - min(pm, bal + i)
    if n == 12: b12 = bal
assert r2(b12) == 7694.20 and n == 84 and r2(intr) == 6115.95
assert round(b12 / 10000 * 100) == 77                               # "most of it still owed" (77%)
assert round(intr / IA[60], 1) == 4.0                                # "four times loan A"
assert r2(10000 / 12) == 833.33                                      # clear inside the 0% year
# Term comparison ratios (scene 7, Short C)
assert A[84] / A[36] < 0.5 and IA[84] / IA[36] > 2                   # payment less than half; interest more than twice
assert round(A[84] / A[36], 2) == 0.48 and round(IA[84] / IA[36], 2) == 2.38
# Representative APR example (scene 10): advert 6.6% representative; someone offered 9.9% APR
R66 = lp(10000, 0.066, 60); R99 = lp(10000, 0.099, 60)
assert r2(R66) == 195.23 and r2(R99) == 209.91
assert r2(R66 * 60 - 10000) == 1713.96 and r2(R99 * 60 - 10000) == 2594.46   # "about £1,700" / "about £2,600"
assert r2((R99 - R66) * 60) == 880.50                                # spoken "nearly nine hundred pounds more"
# Added checks for the refreshed narration (21 Dec 2026)
assert round(B[60] - A[60]) == 3 and r2((B[60] - A[60]) * 60) == 187.63   # "about three pounds apart", x60 = £188
assert 5.90 < round(aprB[60], 2) and IA[60] < B[60] * 60 - 10000           # loan A wins on APR and total
assert IA[84] > 2 * IA[36]                                                # "more than twice the interest of three"
assert round(intr, -2) == 6100                                          # Short B: "about six thousand, one hundred"
print("Episode 12 figures: all pass")