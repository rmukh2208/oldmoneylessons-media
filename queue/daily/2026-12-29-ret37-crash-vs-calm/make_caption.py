"""Caption for the Glen 1937 vs Bess 1965 retirement Reel (Dec 29 idea lab). Every number from ret37_data."""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ret37_data as D
K = lambda v: f"${v * 1000:.0f}K"
P = lambda v: f"{abs(v) * 100:.0f}%"
P1 = lambda v: f"{v * 100:.1f}%"
outs = D.OUTS; pos = D.OUTS_POS_FIRST
assert outs == [1965, 1966, 1968, 1969] and pos == [1965, 1968]
s5, s7, s8 = D.SENS[0.5], D.SENS[0.7], D.SENS[0.8]
assert s8[1] is None and s5[1] and s7[1]
cap = f"""Glen retired in 1937 and lost {P(D.G1)} after inflation in his first year: {K(D.G['end'])} left after 30 years. Bess retired in 1965 and gained {P(D.B1)} after inflation in hers: she ran out of money in {D.B_OUT}. 📉

Same plan for both: $1M in 60% S&P 500 and 40% 10-year Treasuries, rebalanced yearly, spending $40K a year raised with inflation (the 4% rule). In 1937 stocks fell {P(D.STOCK1_G)} after inflation. In 1965 they rose {P(D.STOCK1_B)} after inflation. Bess's balance was the bigger one in {D.BESS_AHEAD_12} of the first 12 years, but from year {D.AHEAD_FOR_GOOD_N} on Glen stayed ahead. Over her 30 years, prices rose {P1(D.B_INF30)} a year on average vs {P1(D.G_INF30)} over his, and her mix earned {P1(D.B30)} a year after inflation vs his {P1(D.G30)}.

Why it matters: a bad first year rarely sank this plan. Of all {D.NS} thirty-year retirements starting 1928 to 1996, {len(D.NEG)} lost money in year one after inflation, and {D.NEG_LASTED} of those still lasted 30 years; of the {D.NS - len(D.NEG)} that gained, {len(D.OUTS_POS_FIRST)} ran out. The 4 that ran out started in 1965, 1966, 1968 and 1969. All 4 then faced high inflation: prices rose {P1(min(D.INF15_OUTS))} to {P1(max(D.INF15_OUTS))} a year over their first 15 years, vs a median of {P1(D.INF15_MED)} across all start years. Inflation alone didn't decide it, though: {len(D.HIGH_INF_LASTED)} of the {len(D.HIGH_INF)} starts with that much inflation still lasted.

Send this to someone who just retired.

⌛ Old Money Lessons: market history, one chart a day.
Educational only, not financial advice. Past returns don't guarantee future results.
Notes: real (after-inflation) annual returns, spending taken at the start of each year, no fees or taxes. Bess and Glen are picked to show the contrast; the base rate covers every start year. With 50% stocks Glen had {K(s5[0])} left and Bess ran out in {s5[1]}; with 70%, {K(s7[0])} and {s7[1]}; with 80% stocks Bess's money lasted too, barely ({K(D.SENS80_END_B)} left). Glen and Bess are made up; the returns are real.
Source: Damodaran (NYU Stern) annual returns 1928 to 2025, S&P 500 with dividends and 10-year Treasuries, adjusted with CPI.

#4percentrule #sequenceofreturns #retirementplanning"""
assert "–" not in cap and "—" not in cap
assert not re.search(r"\d-\d", cap)
assert len(cap) <= 2200, len(cap)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'caption.txt'), 'w').write(cap)
print(len(cap)); print(cap)
