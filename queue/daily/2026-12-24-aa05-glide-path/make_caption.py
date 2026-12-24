"""Caption for AA05. Every number from aa05_data."""
import os, numpy as np, aa05_data as D
k_t = int(np.argmin([D.sim(k, D.THEO)[2][-5:].min() for k in D.STARTS])); k_n = int(np.argmin([D.sim(k, D.NORA)[2][-5:].min() for k in D.STARTS]))
yr = lambda k, w: D.Y[k + 35 + int(np.argmin(D.sim(k, w)[2][-5:]))]
WY_T, WY_N = yr(k_t, D.THEO), yr(k_n, D.NORA)
M = lambda v: f"${v / 1e6:.2f}M" if v >= 1e6 else f"${v / 1e3:.0f}K"
P = lambda x: f"{abs(x) * 100:.0f}%"
lose = D.LOSE_YEARS
assert lose == [1935, 1936, 1937, 1938, 1939, 1940, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1951, 1963, 1969, 1970, 1971, 1972, 1973]
assert D.BIGY_T == [1974, 2008, 2022] and D.BIGY_N == [2022]
yrs = lambda L: ", ".join(map(str, L[:-1])) + " and " + str(L[-1])
cap = f"""Nora cut her stocks from 80% to 20% over 40 years of saving. Theo did the reverse. Theo ended with more in {D.THEO_WINS} of {D.NS} overlapping 40-year stretches since 1928.

Each saved $10K a year, after inflation ({M(D.PUT_IN)} put in). Stocks are the S&P 500 with dividends, bonds are 10-year Treasuries, rebalanced every year. Counting each year equally, both averaged 50% stocks. But Nora held her 80% when her balance was small and 20% when it was big. Weighted by the account balance each year, a typical Nora was {D.MW_N * 100:.0f}% in stocks and Theo {D.MW_T * 100:.0f}%. Typical ending: Theo {M(D.MED_T)}, Nora {M(D.MED_N)}. The order itself wasn't the edge: a steady {D.MWr_T:.0%} stock mix beat Theo's path in {D.FLAT_T_BEATS_T} of {D.NS}.

Why it matters: a mix's average over the years can hide how much money actually sat in stocks, and that drove the typical ending here. The other side is loss risk near the finish, which is what "safer as you age" paths aim to cut. Theo had a year down 20% or more in his last 5 years in {D.BIG_T} of {D.NS} stretches ({yrs(D.BIGY_T)}); Nora in {D.BIG_N}, all from 2022, when bonds fell too. His worst ending was also lower: {M(D.MIN_T)} vs {M(D.MIN_N)} (1942 to 1981).

Notes: U.S. only, start-of-year deposits, no fees or taxes. The study stops at year 40; withdrawals in retirement were not modeled. Overlapping stretches rest on a few episodes. Nora ended ahead for starts 1935 to 1940, 1942 to 1949, 1951, 1963 and 1969 to 1973. With 3-month T-bills in place of bonds, Theo ended ahead in {D.WINS_TB} of {D.NS}; with the same paths over 30 years, {D.WINS30} of {D.NS30}. "Typical" is the median; best and worst bars are each saver's own stretch.

Save this. Near retirement, which would you weigh more: a bigger typical pot or fewer deep losses?

⌛ Old Money Lessons: market history, one chart a day.
Educational only, not financial advice. Past performance does not guarantee future results.

#assetallocation #investing #retirementplanning #stocksandbonds #personalfinance #markethistory"""
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'caption.txt'), 'w').write(cap)
print(cap); print(len(cap), "chars")
