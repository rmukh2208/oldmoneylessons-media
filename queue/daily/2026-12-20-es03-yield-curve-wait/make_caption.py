"""Builds caption.txt for ES03 from es03_data (no typed numbers)."""
import os, numpy as np, pandas as pd
import es03_data as D
K = lambda v: f"${v / 1000:,.0f}K"
P = lambda x: f"{round(abs(x) * 100)}%"
def seg(a, b, ser): m = (ser.index > a) & (ser.index <= b); return np.prod(1 + ser[m]) - 1
gap = D.JO_N - D.IVY_N
# Ivy's 17 months out: in how many signals did stocks beat T-bills anyway
ivy_miss = sum(seg(s, s + pd.DateOffset(months=D.IVY_N), D.STK) > seg(s, s + pd.DateOffset(months=D.IVY_N), D.RF) for s in D.SIG)
jo_miss = sum(seg(s + pd.DateOffset(months=D.IVY_N), s + pd.DateOffset(months=D.JO_N), D.STK) > seg(s + pd.DateOffset(months=D.IVY_N), s + pd.DateOffset(months=D.JO_N), D.RF) for s in D.SIG)
leads = [D.lead(s) for s in D.SIG]; ok = [l for l in leads if l is not None]
assert len(ok) == 7 and leads[-1] is None and (min(ok), max(ok)) == (6, 40)
g6 = (D.wealth(D.IVY_N, 6) / D.HAL - 1, D.wealth(D.JO_N, 6) / D.HAL - 1)
assert len(D.starts(6)) == 9 and g6[0] > 0 and g6[1] < 0
ivh, joh = D.IVY / D.HAL - 1, D.JO / D.HAL - 1
yrs = sorted({s.year for s in D.SIG}); w24 = [l for l in ok if l <= 24]; n24, lo24, hi24 = len(w24), min(w24), max(w24)
assert (n24, lo24, hi24) == (6, 6, 17) and leads[0] == 40
ys = ", ".join(str(y) for y in yrs[:-1]) + " and " + str(yrs[-1])
last = D.SPREAD.index[-1]
cap = f"""Ivy and Jo sold their stocks each of the {len(D.SIG)} times the yield curve newly inverted since 1966, the famous recession alarm. Ivy bought back after {D.IVY_N} months, Jo after {D.JO_N}. Ivy ended with {D.IVY / D.JO:.1f}x as much as Jo.

On one common measure, the curve inverts when the 10-year Treasury rate drops below the 3-month rate. In monthly averages, a new inversion (the first in a year or more) started in {ys}. All three start with $10,000 in U.S. stocks in January 1966. Ivy and Jo move to Treasury bills at each new inversion; Hal never sells. After inflation, Ivy has {K(D.IVY)}, Jo {K(D.JO)} and Hal {K(D.HAL)}. Jo's extra {gap} months out mostly landed on rising markets: stocks beat T-bills in {jo_miss} of those {len(D.SIG)} stretches, including the 1975 rebound. Ivy's lead came mostly from sitting out 1969 to 1970, 1973 to 1974 and 2000 to 2001.

Why it matters: a timing rule built on a handful of signals can look brilliant or costly depending on one setting. Of every wait from 1 to 36 months, {D.BEAT} ended ahead of just holding ({D.NARROW} by under 4%, before taxes and costs) and {D.TRAIL} behind. Ivy's was the best, Jo's the worst. As an alarm, {n24} of the {len(D.SIG)} inversions came within 2 years before a recession (the 2020 one set off by the pandemic), the {yrs[0]} one {leads[0]} months before, and the {yrs[-1]} one has no NBER-dated recession so far.

Which market alarm do you hear about most? 👇

Past signals, not a forecast.
⌛ Old Money Lessons: market history, one chart a day.
Educational only, not financial advice. Past performance does not guarantee future results.

Notes: monthly data, {D.START:%b %Y} to {D.END:%b %Y}. Counting the late-1980 re-inversion too (9 signals), Ivy ends {P(g6[0])} ahead of Hal, Jo {P(g6[1])} behind. No inversion in monthly averages before the 1990 recession. No taxes or trading costs.
Sources: FRED (GS10, TB3MS, CPI-U, NBER recessions); Ken French Data Library (CRSP, T-bills).

#yieldcurve #recession #investing #stockmarket #economichistory #personalfinance #economics"""
open(os.path.join(D.HERE, 'caption.txt'), 'w').write(cap)
print(cap)
print('ivy months stocks beat tbills while out:', ivy_miss)
