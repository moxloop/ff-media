"""Figures check, E22 energy price cap special. Run: python3 -I figures_check.py
Inputs (Ofgem, checked 1 Dec 2026): unit rates and standing charges, Direct Debit, GB average;
electricity excludes VAT (none charged 1 Oct 2026 to 30 Jun 2027), gas includes 5% VAT.
Oct-Dec 2026 and Jan-Mar 2027. Ofgem typical use: 2,500 kWh electricity, 9,500 kWh gas a year.
Annual figures use 365 days. Monthly = annual / 12 (a year's typical use spread evenly)."""
r2 = lambda x: round(x + 1e-9, 2)
E, G = 2500, 9500
old = dict(ue=26.32, se=54.83, ug=7.97, sg=29.68)
new = dict(ue=32.69, se=54.77, ug=10.96, sg=29.65)
def parts(p):
    return E*p['ue']/100, 365*p['se']/100, G*p['ug']/100, 365*p['sg']/100
po, pn = parts(old), parts(new)
to, tn = sum(po), sum(pn); rise = tn - to
el_o, el_n = po[0]+po[1], pn[0]+pn[1]; ga_o, ga_n = po[2]+po[3], pn[2]+pn[3]
unit_o, unit_n = po[0]+po[2], pn[0]+pn[2]; sc_o, sc_n = po[1]+po[3], pn[1]+pn[3]
bill = lambda f, u, s: u*f + s
F = {
 'annual_old': r2(to), 'annual_new': r2(tn), 'rise': r2(rise), 'pct': round(100*(tn/to-1), 1),
 'month_old': r2(to/12), 'month_new': r2(tn/12), 'month_rise': r2(rise/12), 'day_rise': r2(rise/365),
 'elec_old': r2(el_o), 'elec_new': r2(el_n), 'elec_rise': r2(el_n-el_o),
 'gas_old': r2(ga_o), 'gas_new': r2(ga_n), 'gas_rise': r2(ga_n-ga_o),
 'gas_share': round(100*(ga_n-ga_o)/rise, 1),
 'ue_pct': round(100*(new['ue']/old['ue']-1), 1), 'ug_pct': round(100*(new['ug']/old['ug']-1), 1),
 'unit_rise': r2(unit_n-unit_o), 'sc_change': r2(sc_n-sc_o), 'unit_share': round(100*(unit_n-unit_o)/rise, 1),
 'b90': r2(bill(.9, unit_n, sc_n)), 'b110': r2(bill(1.1, unit_n, sc_n)),
 'save10': r2(tn - bill(.9, unit_n, sc_n)), 'extra10': r2(bill(1.1, unit_n, sc_n) - tn),
 'pay100_pct': round(100*100/rise, 1), 'pay100_months': round(100/(rise/12), 1),
 'sc_new_year': r2(sc_n), 'sc_old_year': r2(sc_o),
}
for k, v in F.items(): print(f"{k:14} {v}")
assert round(to) == 1724 and abs(to - 1723) < 1          # Ofgem states £1,723 (its rates are rounded)
assert F['annual_new'] == 2166.58 and round(tn) == 2167  # OUR CALCULATION; no Ofgem annual level found 1 Dec
assert round(rise) == 443 and round(100*(tn/to-1)) == 26  # Ofgem headline 26%
assert (F['month_old'], F['month_new']) == (143.63, 180.55) and round(F['month_rise']) == 37
assert F['day_rise'] == 1.21
assert (round(el_o), round(el_n), round(el_n-el_o)) == (858, 1017, 159)
assert (round(ga_o), round(ga_n), round(ga_n-ga_o)) == (865, 1149, 284)
assert round(F['gas_share']) == 64
assert round(F['ue_pct']) == 24 and F['ug_pct'] == 37.5
assert F['sc_change'] == -0.33 and F['unit_share'] > 100  # standing charges fall 33p a year; unit rates carry all of the rise
assert (round(F['b90']), round(F['b110'])) == (1981, 2352)
assert round(F['save10']) == 186 and round(F['extra10']) == 186
assert round(F['pay100_pct']) == 23 and F['pay100_months'] == 2.7
assert abs((el_n-el_o) + (ga_n-ga_o) - rise) < 1e-6 and abs((unit_n-unit_o) + (sc_n-sc_o) - rise) < 1e-6
print("E22 figures: all pass")
