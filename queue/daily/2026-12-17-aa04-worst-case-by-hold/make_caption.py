"""Caption for Asset Allocation No. 04; every number computed from aa04_data."""
import os, numpy as np, aa04_data as D
w5s, y5s = D.worst(D.STK, 5); w5m, y5m = D.worst(D.MIX, 5)
k = D.Y.index(D.Y20M); bond20 = np.prod(1 + D.RB[k:k + 20]) - 1; stk20 = np.prod(1 + D.RS[k:k + 20]) - 1
def mdd(r):
    v = np.concatenate([[1], np.cumprod(1 + r)]); pk = np.maximum.accumulate(v); dd = v / pk - 1; i = int(dd.argmin()); j = int(v[:i + 1].argmax())
    return dd.min(), 1927 + j, 1927 + i
DDS, DDS0, DDS1 = mdd(D.STK); DDM, DDM0, DDM1 = mdd(D.MIX)
p = lambda x: f"{abs(x) * 100:.0f}%"
assert D.W1M - 1 > D.W1S - 1 and D.W20S > 1 > D.W20M and bond20 < 0
w14s, _ = D.worst(D.STK, 14); w14m, _ = D.worst(D.MIX, 14)
k2 = D.Y.index(D.Y20S); owen_in_ivy20 = np.prod(1 + D.MIX[k2:k2 + 20]) - 1
assert D.CROSS == 14 and w14s > w14m
cap = f"""Over every hold of 15 to 40 years since 1928, the worst all-stock stretch still beat the worst 60/40 stretch.

Ivy holds 100% stocks (S&P 500 with dividends). Owen holds 60% stocks and 40% 10-year Treasuries, rebalanced every year. We checked every hold of 1 to 40 calendar years, 1928 to 2025, after inflation. Up to 13 years, Owen's worst case was milder: his worst year lost {p(D.W1M - 1)} ({D.Y1M}) vs Ivy's {p(D.W1S - 1)} ({D.Y1S}), and his worst 5 years lost {p(w5m - 1)} vs her {p(w5s - 1)}. At 14 years it was close to a tie (Ivy's worst lost {p(w14s - 1)}, Owen's {p(w14m - 1)}). From 15 years on, Ivy's worst was better. Her worst 20 years ({D.Y20S} to {D.Y20S + 19}) still ended up {p(D.W20S - 1)}. Owen's worst 20 years ({D.Y20M} to {D.Y20M + 19}) ended down {p(D.W20M - 1)}, while the bonds alone lost {p(bond20)} after inflation over those years.

Why it matters: how risky a mix is depends on how long the money stays put. The all-stock worst case only came out ahead for someone who sat through the deeper falls on the way: Ivy's deepest year-end drop was {p(DDS)} after inflation (end of {DDS0} to end of {DDS1}), Owen's {p(DDM)} (end of {DDM0} to end of {DDM1}).

Notes: U.S. only, one record of 98 years; other countries' stock markets had worse stretches. Long holds overlap, so the 20 to 40 year results rest on a few episodes (1929 to 1932, the 1970s inflation). The worst stretches are different years for each: in Ivy's worst 20 years, Owen made {p(owen_in_ivy20)}. Over 20 years, Ivy ended ahead of Owen in {D.WINS20} of {D.N20} start years. Money left untouched, no deposits or withdrawals, no fees or taxes; monthly data or a different bond index would shift the crossover.

Save this: which mix had the milder worst case depended on how long the money stayed invested.

⌛ Old Money Lessons: market history, one chart a day.
Educational only, not financial advice. Past performance does not guarantee future results.

#assetallocation #investing #stockmarket #bonds #personalfinance #retirementplanning #markethistory"""
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'caption.txt'), 'w').write(cap)
print(cap); print('stocks same 20y', stk20)
