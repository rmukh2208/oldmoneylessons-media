"""Builds caption.txt for PT03 from pt03_data (no typed numbers)."""
import os
import pt03_data as D
K = lambda v: f"${v / 1000:,.0f}K"
P = lambda x: f"{round(x * 100)}%"
be_m = round(D.BE_MONTHS)                      # months after 62
be_y, be_mo = 62 + be_m // 12, be_m % 12
assert (be_y, be_mo) == (80, 4)
head = D.DEE * 12 * 8                           # Dee's lead at 70
men, wom = D.alive(D.M, D.BE), D.alive(D.F, D.BE)
assert (round(men * 10), round(wom * 10)) == (6, 7)
avg_m, avg_w = 62 + D.M[62][1], 62 + D.F[62][1]
evm = D.expected_total(D.M, D.VIC, 70) / D.expected_total(D.M, D.DEE, 62) - 1
evw = D.expected_total(D.F, D.VIC, 70) / D.expected_total(D.F, D.DEE, 62) - 1
b2, b3 = D.be_discounted(0.02), D.be_discounted(0.03)
m2, w2, m3, w3 = D.alive(D.M, b2), D.alive(D.F, b2), D.alive(D.M, b3), D.alive(D.F, b3)
assert 0.5 <= m2 < 0.55 and 0.6 <= w2 < 0.65 and m3 < 0.5 and 0.55 <= w3 < 0.6 and (round(b2), round(b3)) == (83, 84)
i75, i90 = D.AGES.index(75), D.AGES.index(90)
cap = f"""Dee took Social Security at 62. Vic waited until 70, so he got no checks for 8 years. His total still pulled ahead just after age 80, and most people who reach 62 live past 80.

Both have the same full benefit of ${D.FULL:,.0f} a month at 67, in today's dollars. Claiming at 62 pays {P(D.PCT62)} of it for life: ${D.DEE:,.0f}. Waiting past 67 adds {P(D.DRC)} a year, so at 70 it's ${D.VIC:,.0f}. By 70, Dee has collected {K(head)} and Vic nothing. Vic's bigger checks close that gap at about {be_y} years and {be_mo} months. If both die at 75, Dee is ahead {K(D.T_DEE[i75])} to {K(D.T_VIC[i75])}. If both live to 90, Vic is ahead {K(D.T_VIC[i90])} to {K(D.T_DEE[i90])}.

Why it matters: at 2023 death rates, about {round(men * 10)} in 10 men and {round(wom * 10)} in 10 women who reach 62 live past that age. The average 62-year-old man lives to about {avg_m:.0f}, the average woman to about {avg_w:.0f}. Weighted by the odds of living to each age, and with no investment return, waiting to 70 would have paid about {P(evm)} more in total for a man and {P(evw)} more for a woman. The trade-off shifts if the early checks are invested: at a 2% yearly return after inflation, the break-even moves to about {round(b2)} (reached by about half of men and 6 in 10 women who reach 62); at 3%, about {round(b3)} (fewer than half of men and under 6 in 10 women).

At what age did your parents or grandparents claim? 👇

⌛ Old Money Lessons: market history, one chart a day.
Educational only, not financial advice.

Notes: rules for people born in 1960 or later (full retirement age 67). Period life table built from one year's death rates (2023); if older-age death rates keep falling, real lifespans come out longer. Totals leave out taxes, the earnings limit for people who claim early and keep working, and spousal and survivor benefits (when the higher earner waits, a surviving spouse's check is bigger too). Assumes benefits are paid as scheduled; an across-the-board cut would shrink both totals. Waiting also works like insurance: it buys a bigger inflation-adjusted check for whoever lives longest, and the years before 70 have to be paid for some other way. These are national averages; health and family history move any one person's odds a lot.
Sources: Social Security Administration: 2023 period life table (Office of the Chief Actuary, 2026 Trustees Report), Benefits Planner (born 1960 or later), and early or late retirement credits.

#socialsecurity #retirement #retirementplanning #lifeexpectancy #personalfinance #demographics"""
open(os.path.join(D.HERE, 'caption.txt'), 'w').write(cap)
print(cap)
