"""Caption for the Ada 1969 vs Rex 1982 saver Reel (Dec 30 idea lab). Every number from sav69_data."""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sav69_data as D
M = lambda v: f"${v / 1e6:.2f}M" if v >= 1e6 else f"${v / 1000:.0f}K"
P0 = lambda v: f"{abs(v) * 100:.0f}%"
P1 = lambda v: f"{abs(v) * 100:.1f}%"
pf = round(100 * D.F10_LESS / D.NP); pl = round(100 * D.L10_MORE / D.NP)
assert D.F10[D.A] < 0 and D.L10[D.R] > 0
best = max(D.END, key=D.END.get); worst = min(D.END, key=D.END.get)
import numpy as np
med = float(np.median(list(D.END.values())))
cap = f"""Ada began saving in {D.A}, into a decade that lost money after inflation: {M(D.END[D.A])} after 30 years. Rex began in {D.R}, into a booming one: {M(D.END[D.R])}. 📊

Both put $10K a year (in 2025 dollars) into the S&P 500 for 30 years, $300K in all, with dividends reinvested. Ada's first 10 years lost {P1(D.F10[D.A])} a year after inflation; Rex's gained {P1(D.F10[D.R])}. Over the full 30 years Rex's stocks even earned more a year, {P1(D.AVG[D.R])} vs {P1(D.AVG[D.A])}. The difference was timing: Ada's last 10 years ({D.A + 20} to {D.A_LAST}) gained {P1(D.L10[D.A])} a year, when she had the most money in. Rex's ({D.R + 20} to {D.R_LAST}, with losses of {P0(D.RS[2002 - D.Y0])} in 2002 and {P0(D.RS[2008 - D.Y0])} in 2008 after inflation) gained {P1(D.L10[D.R])}.

Why it matters: a saver's balance is usually biggest in the last decade, so a bad early decade hits a small balance while a bad late decade hits the most money. Across every pair of the {D.NS} thirty-year saving stretches starting 1928 to 1996 ({D.NP:,} pairs), the one with the better first 10 years ended with less money {pf}% of the time, and the one with the better last 10 years ended with more {pl}% of the time.

Send this to someone who just started saving.

⌛ Old Money Lessons: market history, one chart a day.
Educational only, not financial advice. Past returns don't guarantee future results.
Notes: real (after-inflation) annual returns, money added at the start of each year, no fees or taxes. The 30-year stretches overlap, so the pairs are not independent tests. Ada and Rex are picked to show the contrast (Ada's ending ranks {D.RANK_A} of {D.NS}, Rex's {D.RANK_R}); the median ending was {M(med)}, the best {M(D.END[best])} (started {best}), the worst {M(D.END[worst])} (started {worst}). Ada and Rex are made up; the returns are real.
Source: Damodaran (NYU Stern) annual returns 1928 to 2025, S&P 500 with dividends, adjusted with CPI.

#stockmarkethistory #sequenceofreturns #investingforbeginners"""
assert "–" not in cap and "—" not in cap
assert not re.search(r"\d-\d", cap)
assert len(cap) <= 2200, len(cap)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'caption.txt'), 'w').write(cap)
print(len(cap)); print(cap)
