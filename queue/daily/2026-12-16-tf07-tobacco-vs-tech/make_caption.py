"""Builds caption.txt for TF07 from tf07_data (no typed numbers)."""
import os, tf07_data as D
S, B = D.S, D.B
r = lambda v: f"{v * 100:.1f}%"
cap = f"""Since 1926, tobacco stocks kept pace with tech hardware stocks.

$1 in U.S. tobacco stocks in July 1926 grew to about ${D.REAL['Smoke']:,.0f} after inflation by October 2026, with dividends reinvested. $1 in tech hardware (computers, chips, telecom gear and instruments) grew to about ${D.REAL['BusEq']:,.0f}. Both work out to {r(D.ANN_REAL['Smoke'])} a year. Meanwhile tobacco's slice of the U.S. stock market shrank from {D.SH0[S]:.1f}% to {D.SH1[S]:.1f}%, and tech hardware's grew from {D.SH0[B]:.1f}% to {D.SH1[B]:.1f}%.

Dividends closed the gap. On price alone, $1 in tobacco became ${D.REALP['Smoke']:,.0f} after inflation, and $1 in tech hardware became ${D.REALP['BusEq']:,.0f}.

Why it matters: a growing slice of the market was not a reliable guide to what an industry's investors earned. The whole U.S. market returned {r(D.MKT_ANN_REAL)} a year after inflation. Of the {len(D.HDR)} industries, {len(D.GREW)} grew their slice (one, recreation, by a hair): {len(D.GREW) - D.GREW_LAG} beat the market and {D.GREW_LAG} trailed it. Of the {len(D.SHRANK)} whose slice shrank, {D.SHRANK_BEAT} still beat it. And a price chart leaves dividends out. In a taxable account, the dividend-heavy side would have kept less of its edge.

Tobacco and tech hardware were the top two of all {len(D.HDR)} industries in this data, and the near-tie depends on the end date: one month earlier, tech hardware was about {D.SEP_LEAD:.0f}% ahead, and in 2016 tobacco was more than {D.MAX_TOB_LEAD:.0f} times ahead. Measured at year-ends, the lead changed hands {D.SWAPS} times: tech hardware was ahead at {D.NYE - D.LEAD_S} of {D.NYE}, tobacco at {D.LEAD_S}. Today the tobacco group is just {int(D.NF[D.K1][S])} companies. Software sits in a broad services group in this data (with advertising, staffing and more), which returned {r(D.ANN_REAL['Servs'])} a year after inflation.

Which industry did you think would win?

⌛ Old Money Lessons: market history, one chart a day.
Data: Ken French Data Library, value-weighted 30 industry portfolios (CRSP), industries as defined there; CPI from FRED. No taxes or fees.
Educational only, not financial advice. Past performance does not guarantee future results.

#markethistory #investing #dividends #stockmarket #personalfinance #longterminvesting"""
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "caption.txt"), "w").write(cap + "\n")
print(cap)
