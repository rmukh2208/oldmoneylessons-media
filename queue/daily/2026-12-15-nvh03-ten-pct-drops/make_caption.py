import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nvh_data as D
p = lambda x: f"{abs(x) * 100:.1f}%"
FLAT = min((s for s in D.S if s['ret'] > 0 and s['mdd'] <= -0.10), key=lambda s: s['ret'])
n20 = D.UP[1] + D.DOWN[1]; n30 = D.UP[2] + D.DOWN[2]
cap = f"""The S&P 500 fell {p(D.SP_DROP)} this fall. In U.S. stock market history, a drop of 10% or more showed up in more years than not.

We checked every year from {D.Y0} to {D.Y1} ({D.N_YEARS} years) using all U.S. stocks with dividends reinvested. In {D.N10} of them, stocks fell 10% or more from a high at some point during the year. {D.UP[0]} of those {D.N10} years still finished higher than they started. Bigger drops more often ended in a down year: of the {n20} years with a fall of 20% or more, {D.DOWN[1]} ended down, and of the {n30} with 30% or more, {D.DOWN[2]} did. Even the {D.N_UPYEARS} years that ended up had a typical (median) drop of {p(D.MED_DROP_UPYEARS)} along the way.

What this means for your money: in this record, holding stocks meant sitting through a fall of 10% or more in most years ({D.N10} of {D.N_YEARS}), and most of those years still ended up. Falls of 20% or more were rarer and more often ended in a down year ({D.DOWN[1]} of {n20}). Those are the base rates to weigh when judging how big a drop a portfolio's stock share could bring in a single year.

Where 2026 stands: as of Dec 14 the S&P 500 was up {p(D.SP_YTD)} for the year (price only) and {p(D.SP_LAST[1] / D.SP_PEAK[1] - 1)} below its Oct 6 high. History can't say how this year ends.

Save this for reference.

⌛ Old Money Lessons: market history, one chart a day.
Educational only, not financial advice. Past returns don't guarantee future results.
Notes: drop = the biggest fall from a high to a later low within each calendar year, using daily index levels; the prior year's last close counts as the first high. Ended up or down = the full calendar-year total return; ended up includes nearly flat years such as {FLAT['year']} (+{FLAT['ret'] * 100:.1f}%). History uses the CRSP value-weighted index of all U.S. stocks (Ken French Data Library), not the S&P 500; the 2026 figures are the S&P 500 price index from FRED. They are different measures.
Sources: Ken French Data Library (CRSP U.S. market, daily, July 1926 to Oct 2026); FRED (S&P Dow Jones Indices) S&P 500.

#stockmarket #investing #marketcorrection #stockmarkethistory #personalfinance #longterminvesting #moneylessons"""
assert "–" not in cap and "—" not in cap
assert not re.search(r"\d-\d", cap.split('#')[0].replace('S&P 500','')), re.findall(r".{10}\d-\d.{10}", cap)
assert len(cap) <= 2200, len(cap)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'caption.txt'), 'w').write(cap + "\n")
print(cap); print(len(cap))
