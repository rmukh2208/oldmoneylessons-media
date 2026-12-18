"""Builds caption.txt for MM01 from mm01_data (no typed numbers)."""
import os, statistics
import mm01_data as D
r = round
k = D.K30
post = [a for a in D.POST if a <= 1989]
assert all(k[a] <= 500 for a in post) and [a for a in D.POST if k[a] > 500] == [1990, 1991]
assert D.MULT_MAE >= 4 and 2 < D.MULT_GUS < 3   # quadrupled, more than doubled
RUN0 = min(a for a in range(1913, 1990) if all(k[b] <= 500 for b in range(a, 1990)))
assert RUN0 == 1932
cap = f"""The first two Back to the Future films each jumped 30 years: back to 1955, then ahead to 2015. Prices quadrupled across the first jump and more than doubled across the second.

Mae and Gus each get a pension of $1,000 a month that never rises with prices. Mae's starts in 1955, Gus's in 1985. After 30 years, Mae's $1,000 bought what ${r(D.K_MAE[-1])} bought in 1955. Gus's bought what ${r(D.K_GUS[-1])} bought in 1985. Gus actually lost more in his first 10 years (${r(D.K_GUS[0])} left vs Mae's ${r(D.K_MAE[0])}), but over the next 20 years Mae's fell from ${r(D.K_MAE[0])} to ${r(D.K_MAE[-1])}.

What this means for your money: in the median 30-year stretch, a fixed $1,000 kept the buying power of ${r(D.K30_MED)}. Since 1913, a fixed income lost half or more of its buying power in {D.N_HALF} of {len(D.STARTS)} stretches of 30 years. Every stretch that began from {RUN0} to 1989 lost at least half; 1990 and 1991 starts kept just over half (${r(k[1990])} and ${r(k[1991])}). The full range was ${r(k[D.K30_MIN_Y])} ({D.K30_MIN_Y} start) to ${r(k[D.K30_MAX_Y])} ({D.K30_MAX_Y} start: it began at a price peak, and prices fell in many years of the 1920s and 1930s). Social Security benefits get a yearly cost-of-living adjustment (automatic since 1975). A pension or annuity without a cost-of-living adjustment works like Mae's and Gus's, so that adjustment is the thing to look for.

Notes: U.S. consumer price index (CPI-U), yearly averages, 1913 to 2025 (2025 averages 11 months; October 2025 was never published). Buying power is in the prices of the year each pension started. The 83 stretches overlap, so they are not 83 separate tests. No taxes. The films supply the years only. Past inflation does not predict future inflation.

Save this: after 30 years, a fixed $1,000 a month bought what ${r(k[D.K30_MIN_Y])} to ${r(k[D.K30_MAX_Y])} bought when it started.

⌛ Old Money Lessons: market history, one chart a day.
Educational only, not financial advice.

#inflation #retirement #pension #personalfinance #moneyatthemovies #backtothefuture #markethistory"""
open(os.path.join(D.HERE, 'caption.txt'), 'w').write(cap)
print(cap)
