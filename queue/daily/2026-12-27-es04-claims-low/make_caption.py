import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import es04_data as E
D = E.DONE
def yr(i): return D.rec_start[i].year
up = [f"{D.stocks[i]*100:+.0f}% before {yr(i)}" for i in range(E.N) if D.stocks[i] > E.FLAT]
dn = [f"{D.stocks[i]*100:+.0f}% before {yr(i)}" for i in range(E.N) if D.stocks[i] < -E.FLAT]
fl = [f"{yr(i)}" for i in range(E.N) if abs(D.stocks[i]) <= E.FLAT]
NEAR = [int(v) for v in D.near_months]
cap = f"""Weekly jobless claims came in at {E.LATEST_CLAIMS:,} for the {['','first','second','third'][E.N_181_2026]} time in four weeks, the lowest single week since {E.LAST_LOWER.d:%B %Y}. Per worker, the 4-week average is the lowest since the data began in 1967, about {E.PCT_BELOW_PREV4*100:.0f}% under the lowest before this year ({E.PREV4.d:%B %Y}).

We marked the lowest 4-week reading per worker in each of the {E.N} expansions that ended in a recession since 1967. It came {E.GMIN} to {E.GMAX} months before the recession began, about a year at the median. Nobody knew it was the low at the time. When claims first got within 10% of that low, the recession was still {min(NEAR)} to {max(NEAR)} months away.

Why it matters for your money: even knowing the low with hindsight, stocks from that low to the recession rose in 3 cases ({', '.join(up)}), fell in 3 ({', '.join(dn)}) and were about flat before {fl[0]} and {fl[1]}. In this record, a cycle's low was only identifiable after the fact, so it did not work as a timing signal for stocks.

Had you heard of jobless claims before this? 👇

Past signals, not a forecast.
⌛ Old Money Lessons: market history, one chart a day.
Educational only, not financial advice. Past performance does not guarantee future results.
Notes: claims = initial jobless claims, seasonally adjusted, 4-week average, divided by the civilian labor force ({E.lfs.index[-1].strftime("%B %Y")} stands in for December). Recession year = first recession month in FRED's NBER-based series (the month after the peak); counting to the peak makes the gaps 3 to 22 months. 2020 was a pandemic shutdown; without it the range is the same. Claims data begin in 1967, partway through the 1960s expansion. Single weeks give gaps of 4 to 24 months. Stocks: all U.S. stocks with dividends (CRSP), end of the low month to end of the peak month, before inflation; flat = within 2%. The exact split shifts with the dates chosen but stays mixed. This expansion's low is not known.
Sources: FRED (St. Louis Fed): initial claims, labor force, recession dates. Ken French Data Library (CRSP).

#joblessclaims #economy #recession #stockmarket #economichistory #laborforce #moneylessons"""
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'caption.txt'), 'w').write(cap + "\n")
print(cap); print(len(cap))
