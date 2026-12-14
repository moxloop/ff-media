"""Figures check, Episode 05 (inflation), re-run Mon 14 Dec 2026. Run: python3 -I figures_check.py"""
r2 = lambda x: round(x + 1e-9, 2)
P, R, I, BETTER = 10000, 0.0253, 0.035, 0.045          # labelled example (approved brief)
CPI_OCT26, MF_DEC26, BANK_RATE = 0.036, 0.0268, 0.04    # real figures shown beside it
bal1, goods1 = P*(1+R), P*(1+I)
bal10 = P*(1+R)**10
bp = bal10/(1+I)**10
zero = P/(1+I)**10
good = P*((1+BETTER)/(1+I))**10
assert r2(P*R) == 253.00 and r2(bal1) == 10253.00 and r2(goods1) == 10350.00
assert r2(goods1-bal1) == 97.00 and r2(P*I) == 350.00
assert r2(bal10) == 12838.36 and r2(bp) == 9101.36 and r2(P-bp) == 898.64
assert r2(zero) == 7089.19 and r2(P-zero) == 2910.81
assert r2(good) == 11009.29 and r2(good-zero) == 3920.10
assert r2(100*(1+I)) == 103.50 and r2(20/(1+I)**10) == 14.18
assert 14 < 20/(1+I)**10 < 14.5          # twenty-slice loaf: "just over fourteen slices" after 10 years
assert abs(((1+R)/(1+I)-1)*100 - (-0.937)) < 0.001
assert abs((R-I)*100 - (-0.97)) < 1e-9
assert abs(((1+R)/1.02-1)*100 - 0.520) < 0.001 and r2(P*(1+R)**10/1.02**10) == 10531.93
# real figures (shown beside the example, never replacing it)
real_gap = (MF_DEC26 - CPI_OCT26)*100
assert abs(real_gap - (-0.92)) < 1e-9                    # 2.68 - 3.6 = -0.92 points
real10 = P*(1+MF_DEC26)**10/(1+CPI_OCT26)**10
assert r2(real10) == 9146.63 and r2(P*(1+MF_DEC26)**10) == 13027.43 and r2(P-real10) == 853.37
print("Episode 05 figures: all pass")