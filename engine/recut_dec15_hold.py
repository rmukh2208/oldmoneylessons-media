"""Evening re-cut Dec 15: HOLD as stick-figure chalk. Same data: share of 1-year and 20-year S&P 500 holds that lost money after inflation, 1928 to 2025."""
import chalk
from common_d import *
def lost(n):
    c = t = 0
    for s in range(1928, 2026 - n + 1):
        v = 1.0
        for y in range(s, s + n): v *= 1 + RS[yi[y]]
        t += 1; c += v < 1
    return c, t
c1, t1 = lost(1); c20, t20 = lost(20); print(c1, t1, c20, t20); assert (c1, t1, c20, t20) == (31, 98, 0, 79)
chalk.make("final/CHALK_HOLD", "Held 1 year: lost money 32% of the time.", "Held 20 years: never. 0 of 79.", chalk.GOOD,
    "S&P 500 with dividends, after inflation, every start year since 1928",
    [("Held 1 year", f"{t1} tries"), ("Held 20 years", f"{t20} tries")],
    [([100 * c1 / t1, 0.0], [chalk.BAD, chalk.GOOD], "Lost money")],
    [("Even the worst 20 years, starting", chalk.SUN), ("in 1929, still gained a little.", chalk.SUN)],
    "Time has always won here, so far.", lambda v: f"{v:.0f}%", good_at=1, lower_better=True, seed=711,
    send="Send this to someone who calls the market a casino.")
