"""Dec 16 stick Reels ("the obvious move lost").
CRASH5: after each year the S&P 500 lost 20%+ after inflation (Damodaran annual, 1928 to 2025), the next 5 years.
WAIT20: waiting for a 20% drop below today's price before buying (Shiller monthly, cash in 3-month T-bills, FRED TB3MS), every start month 1934 to 2020, judged 5 years later."""
import sys, chalk
import numpy as np
w = sys.argv[1]
if w == "CRASH5":
    from common_d import *
    r = []
    for y in sorted(yi):
        if RS[yi[y]] <= -0.20 and y + 5 in yi: r.append(np.prod([1 + RS[yi[z]] for z in range(y + 1, y + 6)]))
    up = sum(v > 1 for v in r); med = (np.median(r) - 1) * 100
    print(len(r), up, med); assert (len(r), up, round(med)) == (9, 8, 56)
    chalk.make("final/CHALK_CRASH5", "Stocks just fell 20%+. Time to sell?", f"5 years later they were up {up} of {len(r)} times.", chalk.GOOD,
        "S&P 500 with dividends, after inflation, 1928 to 2025",
        [("Up 5 years", "later"), ("Down 5 years", "later")],
        [([up, len(r) - up], [chalk.GOOD, chalk.BAD], "Times")],
        [(f"Typical 5 years later: +{med:.0f}%", chalk.SUN), ("after inflation.", chalk.SUN)],
        "Selling after the drop usually locked in the loss.", lambda v: f"{v:.0f}", good_at=3, seed=816,
        send="Send this to someone thinking of selling.")
if w == "WAIT20":
    from dip16 import dip
    won, n, never, med = dip(0.20); print(won, n, never)
    assert (won, n, never) == (734, 1044, 776)
    pn = never / n * 100; pw = won / n * 100
    chalk.make("final/CHALK_WAIT20", "Waiting for a 20% drop to buy?", f"It never came within 5 years, {pn:.0f}% of the time.", chalk.BAD,
        f"S&P 500, every start month 1934 to 2020 ({n:,} tries)",
        [("Drop never", "came"), ("Drop", "came")],
        [([pn, 100 - pn], [chalk.BAD, chalk.GOOD], "Within 5 years")],
        [(f"Buying right away beat waiting", chalk.SUN), (f"{pw:.0f}% of the time.", chalk.SUN)],
        "The wait usually cost more than the drop saved.", lambda v: f"{v:.0f}%", good_at=50, lower_better=True, seed=817,
        send="Send this to someone waiting for a crash.")
