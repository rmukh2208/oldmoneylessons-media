"""Builds caption.txt for TF08 from tf08_data (no typed numbers except fixed text)."""
import os, tf08_data as D
T = D.TAB; n1, b1, lose1 = T[1]
S = D.SENS
y15 = {y: D.hold(y, 15) ** (1 / 15) - 1 for y in D.HI if y + 14 <= D.Y1}
close = min(y15, key=y15.get)
l10 = T[10][2]
LOSE4 = D.LOSE15_4
mon = {"01": "January", "11": "November", "10": "October", "12": "December"}[D.LATEST[4:]]
assert len(LOSE4) == 1
cap = f"""In years U.S. prices rose 5% or more, stocks lost to inflation {n1 - b1} times out of {n1}. Held 15 years from those same starts, they beat it {T[15][1]} out of {T[15][0]}.

Prices rose {D.YOY * 100:.1f}% in the 12 months to {mon}, below the 5% line used here. Since 1927, U.S. prices (CPI) rose 5% or more in {n1} calendar years, clustered in 1941 to 1951, 1969 to 1981, 1990 and 2021 to 2022. In those years, U.S. stocks with dividends reinvested lost to inflation {n1 - b1} times. Across all {n1}, the typical year ended about {abs(D.MED1) * 100:.0f}% behind inflation; {D.WORST1} was {abs(D.REAL[D.WORST1]) * 100:.0f}% behind. In the other {len(D.LO)} years, stocks beat inflation {D.LO_BEAT} times.

Held longer from the start of those same years: {T[5][1]} of {T[5][0]} beat inflation over 5 years, {T[10][1]} of {T[10][0]} over 10 (the {len(l10)} that didn't began {l10[0]}, {l10[1]} and {l10[2]}) and {T[15][1]} of {T[15][0]} over 15, typically {D.MED15 * 100:.1f}% a year after inflation. The closest call, January {close}, beat it by just {y15[close] * 100:.1f}% a year. From any start year 1927 to 2011, {D.ALL15[1]} of {D.ALL15[0]} 15-year holds beat inflation (typically {D.MED15_ALL * 100:.1f}% a year).

One catch: nobody knows on January 1 that a 5%+ year is coming. Buying the January after a 5%+ year instead beat inflation {D.AFTER[1][1]} of {D.AFTER[1][0]} times over 1 year and {D.AFTER[15][1]} of {D.AFTER[15][0]} over 15.

Why it matters: money in stocks during a spike year trailed inflation {n1 - b1} times in {n1}; money left 15 years never trailed from these starts (at a 4% cutoff, 1 of {S[0.04][15][0]} did: {LOSE4[0]}, by a hair). The starts overlap in a few stretches, so it's a handful of episodes, and it's U.S. data only; other countries may differ.

Before this, would you have called stocks an inflation hedge?

⌛ Old Money Lessons: market history, one chart a day.
Educational only, not financial advice. Past returns don't guarantee future results.
Notes: stocks = all U.S. stocks (CRSP value-weighted, via Ken French), dividends reinvested, no taxes or fees. Inflation = CPI-U, not seasonally adjusted, December to December. "Typical" = median. 2021 and 2022 starts are too recent for longer holds. At a 6% cutoff: {S[0.06][1][1]} of {S[0.06][1][0]} years beat inflation, {S[0.06][15][1]} of {S[0.06][15][0]} over 15 years. The S&P 500 (Damodaran) gives the same counts except 13 of 18 at 5 years.
Source: Ken French Data Library (CRSP), BLS CPI-U via FRED.

#inflation #stockmarket #investing #personalfinance #markethistory #longterminvesting"""
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "caption.txt"), "w").write(cap)
print(cap); print(len(cap))
import re; assert not re.search("[\u2013\u2014]", cap) and not re.search(r"\d-\d", cap)
