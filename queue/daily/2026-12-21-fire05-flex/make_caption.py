"""Caption for FIRE No. 05 (Dec 21 idea lab). Every number from fire05_data."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fire05_data as D
K = lambda v: f"${v * 1000:.0f}K"
M = lambda v: f"${v:.2f}M"
assert D.LESS == D.NS and D.FLO_OUT == 0
cap = f"""Flo started at $50K a year and never ran out of money. Wes's $40K ran out in 9 of 59 start years. Flo still spent less in total in all 59.

Both retire with $1M in 60% S&P 500 and 40% 10-year Treasuries. Wes takes $40K a year, raised with inflation. Flo starts at $50K, cuts 10% after every year her mix lost money after inflation, and never raises it back. We ran both through all {D.NS} forty-year retirements starting 1928 to 1986.

A 40-year retirement had {D.MIN_NEG} to {D.MAX_NEG} losing years (typically {D.MED_NEG:.0f}), and each cut that followed stuck. Flo's typical spending fell below Wes's $40K by year {D.MED_BELOW:.0f} and was {K(D.BARS_F[-1])} by year 40 (as low as {K(D.LAST_MIN_F)}). Over 40 years she spent a typical {M(D.MED_TOT_F)} vs {M(D.MED_TOT_W)} for Wes, and less than Wes even in the {D.WES_OUT} where he ran out. She left a typical {M(D.MED_END_F)} unspent, vs {M(D.MED_END_W)} for Wes.

Why it matters: in these tests, how a cut worked mattered more than whether there was one. Flo's cuts only went down, so her budget kept shrinking. Many published guardrail rules also raise spending after good years; hers never did. A one-year 10% cut that came back the next year barely helped: starting at $50K it ran out in {D.BACK_OUT} of {D.NS}, vs {D.FIX50_OUT} with no cuts. A 5% version of her rule, also from $50K, ran out in {D.C5_OUT} of {D.NS} and spent more than Wes in {D.C5_MORE}.

Which matters more to you: never running out, or a budget that holds steady?

⌛ Old Money Lessons: market history, one chart a day.
Educational only, not financial advice. Past returns don't guarantee future results.
Notes: real (after-inflation) annual returns, spending taken at the start of each year, rebalanced yearly, no fees or taxes. Losing year = the 60/40 mix's return after inflation was below zero. Typical = median of the {D.NS} start years. Wes's totals include his last partial year. Over 30 years instead of 40, Flo's total beat Wes's in only {D.MORE30} of {D.NS30}. With 40%, 80% or 100% stocks, Flo spent less in at least {min(v[0] for v in D.MIXES.values())} of {D.NS}. Flo and Wes are illustrations; the returns are real.
Source: Damodaran (NYU Stern) annual returns 1928 to 2025, S&P 500 with dividends and 10-year Treasuries, adjusted with CPI.

#retirement #fire #earlyretirement #4percentrule #retirementplanning #investing #moneylessons"""
assert "–" not in cap and "—" not in cap
import re; assert not re.search(r"\d-\d", cap)
assert len(cap) <= 2200, len(cap)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'caption.txt'), 'w').write(cap)
print(len(cap)); print(cap)
