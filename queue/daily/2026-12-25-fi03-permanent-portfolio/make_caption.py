"""Caption for FI03, every number from fi03_data."""
import os, fi03_data as D
k = lambda x: f"${10 * x:.1f}K"
pct = lambda x: f"{abs(x) * 100:.0f}%"
assert D.WYY_P == 2022 and D.WYY_C == 1974 and D.P20_AHEAD_STARTS == [1972] and D.W20Y_P == D.W20Y_C == 1999
gp = (1 - D.M20_P / D.M20_C) * 100
cap = f"""Harry Browne's Permanent Portfolio never lost money over any calendar 5-year stretch since 1972, after inflation. A plain 60/40 mix still beat it over 20 years in {D.C20_AHEAD} of {D.N20} stretches.

Browne's mix, laid out in the 1980s and again in his 1999 book Fail-Safe Investing: 25% each in stocks, long-term Treasuries, cash and gold, reset every year. Pia holds it; Cole holds 60% stocks and 40% bonds. Per $10K, Pia's worst 5 years ended at {k(D.W5_P)} ({D.W5Y_P} to {D.W5Y_P + 4}), Cole's at {k(D.W5_C)} ({D.W5Y_C} to {D.W5Y_C + 4}). Over 20 years the typical (median) result was {k(D.M20_P)} vs {k(D.M20_C)}, and even the worst 20 years favored Cole: {k(D.W20_P)} vs {k(D.W20_C)} (both 1999 to 2018). Pia's worst year after inflation was {D.WYY_P} (down {pct(D.WY_P)}); Cole's was {D.WYY_C} (down {pct(D.WY_C)}).

Why it matters: how soon the money is needed changes which number counts. For money needed within about 5 years, the worst 5-year result is the risk to watch. For money left 20 years or more, the typical result matters more, and there the smoother mix ended {gp:.0f}% lower.

Notes: Cole's 4 losing 5-year stretches all started 1972 to 1977, during the 1970s inflation; from 1999 on, neither mix lost over 5 years. We start in 1972, the first full year after the U.S. stopped swapping dollars for gold at $35 an ounce. Before that, with gold's price mostly held near $35, the same mix lost money in {D.PRE72['p_lost']} of the {D.PRE72['n5']} five-year stretches that ended by 1971 (60/40: {D.PRE72['c_lost']}). From 1975, when Americans could own gold again: Pia lost in {D.ROB75['p_lost']} of {D.ROB75['n5']}, Cole in {D.ROB75['c_lost']}. 10-year Treasuries stand in for the 20 to 30 year bonds Browne used, and T-bills for cash; with long bonds, results would differ, and 2022 would likely have been worse. Browne built the mix around 1980, so the early stretches are hindsight, and they include gold's jump after the $35 link ended. S&P 500 with dividends, year-end data, overlapping stretches, no fees or taxes, U.S. only.

Which would you weigh more: the worst 5 years or the typical 20?

⌛ Old Money Lessons: market history, one chart a day.
Educational only, not financial advice. Past performance does not guarantee future results.

#harrybrowne #permanentportfolio #assetallocation #investing #gold #personalfinance #markethistory"""
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'caption.txt'); open(p, 'w').write(cap)
print(cap); print(len(cap), 'chars')
import re
assert not re.search('[\u2013\u2014]', cap) and not re.search(r'\d-\d', cap)
# check 'about a third'
gap = 1 - D.M20_P / D.M20_C; print('gap', gap)
