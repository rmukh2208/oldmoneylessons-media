"""Writes caption.txt with every number computed from fi02_data."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fi02_data import table, worst_year, yearly
t = {w: table(30, w) for w in (0.04, 0.045, 0.05)}
a, b = t[0.04]['90/10'], t[0.04]['60/40']
P = a['periods']; f = lambda w, m: t[w][m]['fails']
only90 = sorted(set(a['failyears']) - set(b['failyears']))
wy9, wr9 = worst_year('90/10'); wy6, wr6 = worst_year('60/40')
d9 = sum(x < -0.2 for x in yearly('90/10')); d6 = sum(x < -0.2 for x in yearly('60/40'))
higher = sum(x[1] > y[1] for x, y in zip(a['rows'], b['rows']))
assert only90 == [1929], only90
only90b = sorted(set(t[0.045]['90/10']['failyears']) - set(t[0.045]['60/40']['failyears'])); assert only90b == [1929, 1930], only90b
H = {n: [(table(n, w)['90/10']['fails'], table(n, w)['60/40']['fails']) for w in (0.04, 0.045, 0.05)] for n in range(20, 41)}
assert all(b <= a for n in range(20, 27) for a, b in H[n]) and all(a <= b for n in range(28, 41) for a, b in H[n])
s20 = table(20, 0.05)
cap = f"""Over 30 years, Buffett's 90% stocks plan for his wife ran out of money less often than a 60/40.

In his 2013 letter, Warren Buffett said money left in trust for his wife should go 90% into a very low-cost S&P 500 index fund and 10% into short-term government bonds. We ran $1M through every 30-year retirement starting 1928 to 1996, spending 4% of the start each year, raised with inflation. His mix ran out in {f(0.04,'90/10')} of {P}; a mix of 60% S&P 500 and 40% 10-year Treasuries ran out in {f(0.04,'60/40')} ({f(0.045,'90/10')} vs {f(0.045,'60/40')} spending 4.5%, {f(0.05,'90/10')} vs {f(0.05,'60/40')} spending 5%).

What it means for your money: over long retirements, 90% stocks didn't mean more run-outs than the 60/40, but the ride was rougher, and over shorter stretches the 60/40 held up as well or better. Buffett's mix lost {-wr9*100:.0f}% after inflation in its worst year ({wy9}) vs {-wr6*100:.0f}% for the 60/40 ({wy6}), and lost more than 20% in {d9} years vs {d6}.

Could you hold 90% stocks through a {-wr9*100:.0f}% drop? 👇

⌛ Old Money Lessons: market history, one chart a day.
Educational only, not financial advice. Past returns don't guarantee future results.
Notes: 3-month T-bills stand in for the short-term government bonds. Horizon matters: from 28 to 40 years, Buffett's mix never ran out more often than the 60/40 at these spending levels; from 20 to 26 years, the 60/40 ran out as often or less (over 20 years spending 5%, the 60/40 ran out {s20['60/40']['fails']} times vs {s20['90/10']['fails']}, of {s20['90/10']['periods']}). Not every start agreed: spending 4%, a 1929 retiree ran out on Buffett's mix but not on the 60/40 (at 4.5%, 1930 too). Typical money left after 30 years: about ${a['med']:.1f}M vs ${b['med']:.1f}M after inflation (Buffett's mix ahead in {higher} of {P}).
Sources: Berkshire Hathaway 2013 shareholder letter; Damodaran (NYU Stern) S&P 500, 3-month T-bill and 10-year Treasury returns; BLS CPI. Annual data 1928 to 2025, rebalanced yearly, spending taken at the start of each year, no taxes or fees.

#WarrenBuffett #retirement #assetallocation #4percentrule #investing #personalfinance #moneylessons"""
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'caption.txt'), 'w').write(cap)
print(cap)
