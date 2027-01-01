"""Jan 1 content run: retirement-income posts (15s stick; headline lines 7 words or fewer, one dollar number each).
Model as NINA (common_d: $1M, 60% S&P 500 / 40% 10-yr Treasuries rebalanced yearly, spending at the start of each year, after inflation, Damodaran).
FLAT40: Nan spends a flat $40K a year and never raises it for inflation (so its buying power shrinks with CPI); Cal raises it with inflation. All 69 thirty-year retirements 1928 to 1996. Totals spent in buying power.
WAR42: Ward retires Jan 1942 vs Lottie Jan 1946, $40K a year plus inflation, value after 30 years."""
import sys, chalk, numpy as np
from common_d import *
w = sys.argv[1]
fm = lambda x: f"${x/1e6:.2f}M" if x >= 1e6 else f"${x/1000:.0f}K"
if w == "FLAT40":
    st = [s for s in sorted(yi) if s + 29 <= 2025]
    def flat(s, n=30):
        v, c, o, ws = 1e6, 1.0, [1e6], []
        for y in range(s, s + n):
            k = yi[y]; W = min(40000 / c, v); ws.append(W); v = max(v - W, 0.0); v *= 1 + .6 * RS[k] + .4 * RB[k]; o.append(v); c *= 1 + INF[k] / 100
        return o, ws
    def cal(s):
        o = retire(s, S6, 30); r = runout(o); return o, 40000 * ((r - 1) if r else 30)
    B = [flat(s) for s in st]; C = [cal(s) for s in st]
    bt, ct = np.median([sum(x[1]) for x in B]), np.median([x[1] for x in C])
    be, ce = np.median([x[0][-1] for x in B]), np.median([x[0][-1] for x in C])
    bl = np.median([x[1][-1] for x in B]); bout = sum(runout(x[0]) is not None for x in B)
    print(len(st), bt, ct, be, ce, bl, bout)
    assert (len(st), round(bt, -3), ct, round(be, -4), round(ce, -4), round(bl, -2), bout) == (69, 774000, 1200000.0, 2390000, 1380000, 15400, 0)
    chalk.make("final/CHALK_FLAT40", f"Nan never raised her spending: spent {fm(bt)}.", f"Cal kept up with prices: spent {fm(ct)}.", chalk.GOOD,
        "$1M each, 60/40, typical total spent over 30 years, after inflation",
        [("Cal", "raised it yearly"), ("Nan", "flat $40K")],
        [([ct, bt], [chalk.GOOD, chalk.BAD], "Typical total spent")],
        [(f"Nan's last $40K bought {fm(bl)} of goods,", chalk.SUN), (f"and she left {fm(be)} unspent.", chalk.SUN)],
        "Playing it safe can mean living poor.", fm, good_at=1e6, seed=1257,
        send="Send this to someone afraid to spend in retirement.")
if w == "WAR42":
    a = retire(1942, S6, 30); b = retire(1946, S6, 30)
    print(a[-1], b[-1]); assert (round(a[-1], -4), round(b[-1], -3), runout(a), runout(b)) == (2410000, 899000, None, None)
    chalk.make("final/CHALK_WAR42", f"Ward retired during World War II: {fm(a[-1])}.", f"Lottie retired after the war: {fm(b[-1])}.", chalk.BAD,
        "$1M each, 60/40, $40K a year plus inflation, left after 30 years",
        [("Ward", "retired 1942"), ("Lottie", "retired 1946")],
        [([a[-1], b[-1]], [chalk.GOOD, chalk.BAD], "After 30 years")],
        [("Same plan, same spending.", chalk.SUN), ("Peace came with high inflation.", chalk.SUN)],
        "The scary start turned out the better one.", fm, good_at=1.5e6, seed=1258,
        send="Send this to someone picking a retirement date.")
