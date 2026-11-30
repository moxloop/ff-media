"""E10 figures: computed from scratch and asserted against the Script tab's section 4 'Figures and assumptions'
(hub tab 'Script: E10 fixed or variable', rev 41). Every figure drawn on screen in build.py is taken from here.
Assumptions as the script: £200,000 repayment, 300 months, yearly rate / 12 monthly; one Bank move at the start of
month 7 (month 13 in the timing variation), then held; payment recalculated on the remaining balance and term."""
P, N = 200000, 300
FIX, TRK, BANK = .0597, .0468, .0400
def r2(x): return round(x + 1e-9, 2)
def pmt(pr, r, n): i = r / 12; return pr * i / (1 - (1 + i) ** -n)
def bal(pr, r, pay, k):
    b = pr
    for _ in range(k): b = b * (1 + r / 12) - pay
    return b
def tracker(delta, m=6, months=24):
    """Total paid over `months`, payment after the move, balance left, with the move after m payments."""
    p0 = pmt(P, TRK, N); b = bal(P, TRK, p0, m); p1 = pmt(b, TRK + delta, N - m)
    return p0 * m + p1 * (months - m), p1, bal(b, TRK + delta, p1, months - m)
PF, PT = pmt(P, FIX, N), pmt(P, TRK, N)
FIX_PAY, TRK_PAY = r2(PF), r2(PT); GAP = r2(FIX_PAY - TRK_PAY)
FIX_TOT, TRK_TOT = PF * 24, PT * 24
assert (FIX_PAY, TRK_PAY, GAP) == (1284.94, 1132.20, 152.74)
assert round(TRK - BANK, 4) == .0068 and round((FIX - TRK) * 100, 2) == 1.29
assert (r2(FIX_TOT), r2(TRK_TOT)) == (30838.50, 27172.73) and r2(FIX_TOT - TRK_TOT) == 3665.77
SAVE0 = round(FIX_TOT - TRK_TOT); assert SAVE0 == 3666
FUT = {d: tracker(d) for d in (0, .005, .01, .02, -.01)}
AHEAD = {d: FIX_TOT - v[0] for d, v in FUT.items()}                       # + = tracker ahead
PAYS = {d: r2(v[1]) for d, v in FUT.items()}
assert PAYS == {0: 1132.20, .005: 1189.34, .01: 1247.91, .02: 1369.16, -.01: 1022.36}
assert {d: round(a) for d, a in AHEAD.items()} == {0: 3666, .005: 2637, .01: 1583, .02: -600, -.01: 5643}
assert r2(-AHEAD[.02]) == 599.58 and sum(a > 0 for a in AHEAD.values()) == 4
def bisect(f, lo=0.0, hi=.05):
    for _ in range(80):
        mid = (lo + hi) / 2
        if f(mid) > 0: lo = mid
        else: hi = mid
    return (lo + hi) / 2
BE7 = bisect(lambda dl: FIX_TOT - tracker(dl)[0]) * 100
BE13 = bisect(lambda dl: FIX_TOT - tracker(dl, 12)[0]) * 100
assert round(BE7, 4) == 1.7296 and round(BE7, 2) == 1.73 and BE7 < 1.75 and BE7 > (FIX - TRK) * 100
assert round(BE13, 4) == 2.5872 and round(BE13, 2) == 2.59 and round(BE13, 1) == 2.6
HEAD = r2(6 * GAP); assert HEAD == 916.44 and HEAD > 900
STEPS = BE7 / .25; assert round(STEPS, 2) == 6.92 and 6.5 < STEPS < 7
assert round(FIX_TOT - tracker(.02, 12)[0]) == 869
PEQ = bisect(lambda dl: PF - pmt(bal(P, TRK, PT, 6), TRK + dl, N - 6)) * 100
assert round(PEQ, 4) == 1.3101 and round(PEQ, 2) == 1.31
WORST = r2(PAYS[.02] - FIX_PAY); assert WORST == 84.22
LO, HI = min(PAYS.values()), max(PAYS.values()); SWING = r2(HI - LO)
assert (LO, HI, SWING) == (1022.36, 1369.16, 346.80) and round(SWING) == 347
FB12 = r2(bal(P, FIX, PF, 12)); assert FB12 == 196423.95 and round(FB12, -2) == 196400
ERC = r2(.02 * FB12); assert ERC == 3928.48 and ERC > SAVE0
FB24 = bal(P, FIX, PF, 24); assert r2(FB24) == 192628.47
LEFT = {d: round(v[2] - FB24) for d, v in FUT.items()}
assert LEFT == {0: -1471, .005: -1023, .01: -598, .02: 184, -.01: -2441} and sum(v < 0 for v in LEFT.values()) == 4
def gbp(x, d=0): return f"£{x:,.{d}f}"
if __name__ == "__main__": print("ALL FIGURES OK", FIX_PAY, TRK_PAY, GAP, SAVE0, round(BE7, 4), round(PEQ, 4), ERC)
