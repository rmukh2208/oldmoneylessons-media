"""Caption for Famous Investors No. 04, Jill (held stocks) vs Otto (perfect foresight of shrinking-economy years). Every number from fi04_data."""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fi04_data as D
M = lambda v: f"${v / 1e6:.2f}M"
N = D.N_SHRANK; UP = D.UP_REAL_IN_SHRANK
miss = D.BIG_MISSED  # (real %, year) sorted high to low
assert D.OTTO_AHEAD30 == 0 and all(v < D.JILL for _, (_, v) in D.SWEEP.items()) and D.REC[1] < D.JILL and D.POSTWAR[1] < D.POSTWAR[0]
import math
rnd = lambda p: int(math.floor(abs(p) + 0.5)) * (1 if p > 0 else -1)
dodged = ", ".join(f"{y} ({rnd(float(D.SR[D.Y.index(y)]) * 100)}%)" for y, p in D.DOWN_SHRANK)
assert all(y not in D.TB_WIN_YEARS for y in (1954, 1933, 2009, 2020))
assert [miss[i][1] for i in (0, 1, 7, 10)] == [1954, 1933, 2009, 2020]
tbw = ', '.join(str(y) for y in D.TB_WIN_YEARS[:-1]) + f' and {D.TB_WIN_YEARS[-1]}'
w20 = [y for y, j, o in D.W20 if o > j]
cap = f"""Jill ignored the economy and turned $10K into {M(D.JILL)}. Otto knew in advance which years the economy would shrink, stepped aside each time, and ended with {M(D.OTTO)}.

Jill and Otto are made up; the returns are real. Both start with $10K in the S&P 500 in {D.Y[0]} (the first year of BEA growth figures) and hold to the end of {D.Y[-1]}. Otto moves to 3-month T-bills in each of the {N} calendar years when U.S. real GDP fell, then comes back. Every amount is after inflation, with no taxes or fees.

T-bills beat stocks in only {len(D.TB_WIN_YEARS)} of those {N} years: {tbw}. Stocks did better in the other {N - len(D.TB_WIN_YEARS)}, including {miss[0][1]} (stocks +{miss[0][0]:.0f}% after inflation), {miss[1][1]} (+{miss[1][0]:.0f}%), {miss[7][1]} (+{miss[7][0]:.0f}%) and {miss[10][1]} (+{miss[10][0]:.0f}%).

Peter Lynch put it this way in a PBS Frontline interview: "If you spend 13 minutes a year on economics, you've wasted 10 minutes." He was talking about economic forecasts.

Why it matters: in this test, Otto knew every shrinking year in advance and still ended with less than Jill. Otto never ended ahead over any 30-year stretch ({D.OTTO_AHEAD30} of {len(D.W30)}) and led in only {len(w20)} of {len(D.W20)} twenty-year stretches (starts {w20[0]}, {w20[1]}, {w20[2]}). Dodging every year with growth under 1%, 2% or 3% also ended with less. Skipping every year that had any recession month (NBER dates) came closest: {M(D.REC[1])}.

Send this to someone who times stocks by the economy.

⌛ Old Money Lessons: market history, one chart a day.
Educational only, not financial advice. Past returns don't guarantee future results.
Notes: year-end values, U.S. only, GDP is the yearly average vs the year before (BEA, current vintage; early years revised many times). Otto's foresight is imaginary. From 1947 on: {M(D.POSTWAR[0])} vs ${D.POSTWAR[1] / 1000:.0f}K. The stretches overlap, so they are not independent tests.
Source: Damodaran (NYU Stern) annual returns, S&P 500 with dividends, 3-month T-bills, CPI; BEA real GDP via FRED.

#peterlynch #investinghistory #stockmarkethistory"""
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'caption.txt'), 'w').write(cap + "\n")
bad = re.findall(r"[\u2013\u2014]|\d-\d", cap)
print(cap); print('\nchars', len(cap), 'dash hits', bad)
