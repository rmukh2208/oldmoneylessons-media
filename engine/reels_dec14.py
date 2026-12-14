"""Dec 14 stick Reels, each in two endings (send prompt vs tag a friend) for the Wed/Thu ending test.
DIVS: $1 in S&P 500 Jan 1928 to Dec 2025, after inflation, price only vs dividends reinvested (Shiller monthly).
ERAS2: two flat eras then two booms (Damodaran annual real S&P 500 returns)."""
import sys, chalk
import numpy as np, pandas as pd
w, end = sys.argv[1], sys.argv[2]
if w == "DIVS":
    sp = pd.read_csv('/tmp/dl2/sp.csv', parse_dates=['Date']).set_index('Date'); sp['Dividend'] = sp['Dividend'].ffill()
    s = sp.loc['1928-01-01':'2025-12-01']; P = s['SP500']; D = s['Dividend']; C = s['Consumer Price Index']
    inf = C.iloc[-1] / C.iloc[0]
    tot = np.prod((P + D / 12).iloc[1:].values / P.iloc[:-1].values) / inf; pr = P.iloc[-1] / P.iloc[0] / inf
    print(round(tot), round(pr)); assert (round(tot), round(pr)) == (706, 21)
    msg = {"send": "Send this to someone who ignores dividends.", "tag": "Tag the friend who spends their dividends."}[end]
    chalk.make(f"final/CHALK_DIVS_{end}", "$1 in stocks in 1928, after inflation:", f"${pr:.0f} from price. ${tot:.0f} with dividends.", chalk.GOOD,
        "S&P 500, Jan 1928 to Dec 2025, in today's dollars",
        [("Dividends", "reinvested"), ("Price only", "dividends spent")],
        [([tot, pr], [chalk.GOOD, chalk.BAD], "Value today")],
        [("Most of the growth came from", chalk.SUN), ("reinvesting the dividends.", chalk.SUN)],
        "The quiet part did the heavy lifting.", lambda x: f"${x:,.0f}", good_at=100, seed=611, send=msg)
if w == "ERAS2":
    from common_d import *
    def ann(a, b):
        v = 1.0
        for y in range(a, b + 1): v *= 1 + RS[yi[y]]
        return (v ** (1 / (b - a + 1)) - 1) * 100
    e = [(1966, 1981), (1982, 1999), (2000, 2012), (2013, 2025)]; r = [ann(a, b) for a, b in e]
    print([round(x, 1) for x in r]); assert [round(x) for x in r] == [-1, 15, -1, 12]
    msg = {"send": "Send this to someone who quit after a flat decade.", "tag": "Tag the friend who says stocks go nowhere."}[end]
    chalk.make(f"final/CHALK_ERAS2_{end}", "Stocks went nowhere for 16 years.", f"Then made {r[1]:.0f}% a year for 18.", chalk.GOOD,
        "S&P 500 with dividends, average yearly return after inflation",
        [("1966 to", "1981"), ("1982 to", "1999"), ("2000 to", "2012"), ("2013 to", "2025")],
        [(r, [chalk.BAD, chalk.GOOD, chalk.BAD, chalk.GOOD], "Per year")],
        [("Then it happened again:", chalk.SUN), ("13 flat years, then 13 strong ones.", chalk.SUN)],
        "Flat decades ended. The boom went to who stayed.", lambda v: f"{v:.0f}%", good_at=0.0, seed=612, scale=22.0, send=msg)
