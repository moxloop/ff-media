"""E05 figures used on screen (opening, scenes 1-6), computed from the script's section 4 and asserted.
The script writer's figures_check.py (same folder, unchanged) must also pass."""
P, R, I = 10000, 0.0253, 0.035
CPI_OCT26, MF_DEC26, BANK_RATE, BANK_PREV = 0.036, 0.0268, 0.04, 0.0375
def gbp(x, d=0): return f"£{x:,.{d}f}"
BAL10 = P * (1 + R) ** 10; BP10 = BAL10 / (1 + I) ** 10; ZERO10 = P / (1 + I) ** 10
SHOP = 100 * (1 + I); NOTE = 20 / (1 + I) ** 10; SLICES10 = 20 / (1 + I) ** 10
assert (gbp(P), gbp(BAL10), gbp(BP10), gbp(ZERO10)) == ("£10,000", "£12,838", "£9,101", "£7,089")
assert (gbp(SHOP, 2), gbp(NOTE, 2)) == ("£103.50", "£14.18") and 14 < SLICES10 < 14.5
assert (f"{R*100:.2f}%", f"{I*100:.1f}%", f"{CPI_OCT26*100:.1f}%", f"{MF_DEC26*100:.2f}%") == ("2.53%", "3.5%", "3.6%", "2.68%")
assert (f"{BANK_PREV*100:.2f}%", f"{BANK_RATE*100:.2f}%") == ("3.75%", "4.00%")
# ---- stage 2 (scenes 7-15), same sums as figures_check.py
INT1, BAL1, GOODS1 = P * R, P * (1 + R), P * (1 + I); SHORT1 = GOODS1 - BAL1
BAL = [P * (1 + R) ** k for k in range(11)]; BUYS = [BAL[k] / (1 + I) ** k for k in range(11)]
REAL10 = P * (1 + MF_DEC26) ** 10 / (1 + CPI_OCT26) ** 10; BETTER = 0.045; GOOD10 = P * ((1 + BETTER) / (1 + I)) ** 10; GAP = GOOD10 - ZERO10
assert (gbp(INT1), gbp(BAL1), gbp(GOODS1), gbp(SHORT1), gbp(P * I)) == ("£253", "£10,253", "£10,350", "£97", "£350")
assert (gbp(BAL[10]), gbp(BUYS[10]), gbp(P - BUYS[10]), gbp(REAL10)) == ("£12,838", "£9,101", "£899", "£9,147")
assert (gbp(GOOD10), gbp(GAP), f"{(R - I) * 100:.2f}%") == ("£11,009", "£3,920", "-0.97%") and round(((1 + R) / (1 + I) - 1) * 100) == -1
assert gbp(BAL1, 2) == "£10,253.00"
