"""Dec 26 evening re-cut: CRASH5 named (same data as reels_dec16.py CRASH5: S&P 500 real, 9 years down 20%+, 5 years later)."""
import chalk, numpy as np
from common_d import *
r = []
for y in sorted(yi):
    if RS[yi[y]] <= -0.20 and y + 5 in yi: r.append(np.prod([1 + RS[yi[z]] for z in range(y + 1, y + 6)]))
up = sum(v > 1 for v in r); med = (np.median(r) - 1) * 100
print(len(r), up, med); assert (len(r), up, round(med)) == (9, 8, 56)
chalk.make("final/CHALK_CRASH5B", "Sal held on after stocks fell 20%+.", f"5 years later, up {up} of {len(r)} times.", chalk.GOOD,
    "S&P 500 with dividends, after inflation, 1928 to 2025",
    [("Up 5 years", "later"), ("Down 5 years", "later")],
    [([up, len(r) - up], [chalk.GOOD, chalk.BAD], "Times")],
    [(f"The typical gain over those", chalk.SUN), (f"5 years: +{med:.0f}% after inflation.", chalk.SUN)],
    "Selling after the drop usually locked in the loss.", lambda v: f"{v:.0f}", good_at=4, seed=1244,
    send="Send this to someone thinking of selling.")
