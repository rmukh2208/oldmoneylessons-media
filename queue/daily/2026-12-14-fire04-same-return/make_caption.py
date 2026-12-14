import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fire04_data as D
from mix_research import RS, RB
def c(r, a, n):
    g = 1.0
    for k in range(a, a + n): g *= 1 + r[k]
    return g ** (1 / n) - 1
SV, BV = c(RS, D.A, 10), c(RB, D.A, 10)
assert SV < 0 and BV < 0
K = lambda v: f"${v * 1000:.0f}K" if v < 1 else f"${v:.2f}M"
r = round(D.CV * 100, 1)
cap = f"""Vera and Hugo both earned {r:g}% a year over 30 years of retirement. Vera ran out of money. Hugo ended with ${D.BARS_H[-1]:.1f}M.

Both retired with $1M in 60% S&P 500 stocks and 40% 10-year Treasuries, reset to that mix every year, and spent $40K a year, raised with inflation. Vera retired in {D.VERA}, Hugo in {D.HUGO}. Over their 30 years, both mixes returned {r:g}% a year after inflation (compounded). On a simple average, Vera's returns were even a bit higher: {D.ARV * 100:.1f}% vs {D.ARH * 100:.1f}%.

The difference was the order. In Vera's first 10 years, stocks and bonds both lost ground to inflation, and her mix returned {D.F10V * 100:.1f}% a year while she kept withdrawing. She was down to {K(D.BARS_V[0])} by year 10, and her money ran out in year {D.GONE_V}. Hugo's first 10 years returned +{D.F10H * 100:.1f}% a year, dot-com crash included, and he had {K(D.BARS_H[0])} at year 10.

What this means for your money: we ran the same plan for every 30-year retirement starting from 1928 to {D.HUGO} ({D.NSTART} start years). {D.N_OUT} ran out of money, and all {D.N_OUT} began with a losing first decade after inflation. None of the {len(D.POS)} that started with a positive decade ran out, though {len(D.NEG) - D.N_OUT} of the {len(D.NEG)} with a losing decade still lasted. Meanwhile {D.LOWER_LASTED} retirements had a lower 30-year return than Vera's and never ran out. For running out of money, the first 10 years of withdrawals told more than the 30-year average, so a plan built on an average return can miss that risk. Spending was the lever that helped most here: at $35K a year instead of $40K, Vera's money lasted all 30 years.

Save this for the next time someone quotes you an average return.

⌛ Old Money Lessons: market history, one chart a day.
Educational only, not financial advice. Past returns don't guarantee future results.
Notes: losing decade = negative 10-year return after inflation. Real (after-inflation) annual returns, $40K taken at the start of each year, rebalanced yearly, no fees or taxes. Taking each year's spending at the end of the year instead, Vera finishes year 30 with about {K(D.END_V)} instead of running out. At $35K a year, she ends with {K(D.R35_V)} vs Hugo's {K(D.R35_H)}. With 50%, 70% or 100% stocks, Vera still ran out and Hugo didn't. Vera and Hugo are illustrations; the returns are real. The counts above are for this exact plan: with other stock shares or withdrawal timing, a few retirements with a positive first decade also ran out.
Source: Damodaran (NYU Stern) annual returns 1928 to 2025, S&P 500 with dividends and 10-year Treasuries, adjusted with CPI.

#retirement #sequenceofreturns #fire #retirementplanning #4percentrule #investing #moneylessons"""
assert "–" not in cap and "—" not in cap
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'caption.txt'), 'w').write(cap + "\n")
print(cap)
