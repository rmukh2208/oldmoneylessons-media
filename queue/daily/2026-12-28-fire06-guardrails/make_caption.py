"""Caption for FIRE No. 06 (Dec 28 idea lab). Every number from fire06_data."""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fire06_data as D
K = lambda v: f"${v * 1000:.0f}K"
K1 = lambda v: f"${v * 1000:.1f}K"
M = lambda v: f"${v:.2f}M"
P = lambda v: f"{v * 100:.0f}%"
sw = [v[0] for v in D.SWEEP.values()]
cap = f"""Mona started retirement spending $50K a year with guardrails and spent a typical {M(D.MED_TOT_M)} over 40 years. Ezra kept a fixed $40K: {M(D.MED_TOT_E)} at most, and he ran out of money in {D.EZRA_OUT} of {D.NS} start years.

Both retire with $1M in 60% S&P 500 and 40% 10-year Treasuries, rebalanced yearly. Ezra spends $40K a year, raised with inflation. Mona starts at $50K, also raised with inflation, with two guardrails: if a year's spending would be more than 6% of her balance, she cuts it 10%; if it would be under 4%, she raises it 10%. We ran both through all {D.NS} forty-year retirements starting 1928 to 1986.

Mona spent more in total than Ezra in {D.MORE} of {D.NS}. The price was lean years. Her typical leanest year was {K1(D.MED_LOW_M)}, and across all {D.NS} retirements about {P(D.SH_BELOW40)} of her years came in under Ezra's $40K. Her worst case was retiring in 1962, 1965 or 1966: in 1966, Ezra ran out in {D.E66_OUT_CAL}, while Mona spent under $40K in {D.M66_BELOW40} of her 40 years and got as low as {K(D.M66_LOW)} in {D.M66_LOW_CAL}. Her cuts followed her balance, which is why it never hit zero. She also left less behind: a typical {M(D.MED_END_M)} vs {M(D.MED_END_E)} for Ezra.

Why it matters: Mona started higher, too, and a fixed $50K ran out in {D.FIX50_OUT} of {D.NS}. The flexibility is what let a 5% start last, and the raises mattered: with cuts only, she spent more than Ezra in just {D.CO_MORE} of {D.NS}. Guardrails only help if the cuts are ones a budget can live with.

Send this to a friend who talks about the 4% rule.

⌛ Old Money Lessons: market history, one chart a day.
Educational only, not financial advice. Past returns don't guarantee future results.
Notes: real (after-inflation) annual returns, spending taken at the start of each year, no fees or taxes. Typical = median of the {D.NS} start years. Ezra's totals include his last partial year. Other guardrail settings we tried (cuts of 5% or 10%, bands from 15% to 30% around the start rate) spent more than Ezra in {min(sw)} to {max(sw)} of {D.NS}. Over 30 years: {D.HOR[30][0]} of {D.HOR[30][1]}; over 50 years: {D.HOR[50][0]} of {D.HOR[50][1]}. With 40% stocks, only {D.MIXES[0.4][0]} of {D.NS}. Mona and Ezra are made up; the returns are real.
Source: Damodaran (NYU Stern) annual returns 1928 to 2025, S&P 500 with dividends and 10-year Treasuries, adjusted with CPI.

#4percentrule #earlyretirement #retirementincome"""
assert "–" not in cap and "—" not in cap
assert not re.search(r"\d-\d", cap)
assert len(cap) <= 2200, len(cap)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'caption.txt'), 'w').write(cap)
print(len(cap)); print(cap)
