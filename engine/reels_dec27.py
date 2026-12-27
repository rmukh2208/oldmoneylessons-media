"""Dec 27 content run: NINA siblings (retiree vs retiree, both results in the two headline lines).
Same model as NINA (common_d.retire): $1M, 60% S&P 500 / 40% 10-yr Treasuries, rebalanced yearly, $40K a year raised with inflation,
spending at the start of each year, after inflation (Damodaran annual), no fees or taxes.
RUTH66: Ruth retires Jan 1966 vs Abe Jan 1982, 30 years.  EDNA29: Edna retires Jan 1929 vs Milt Jan 1932, 30 years."""
import sys, chalk
from common_d import *
w = sys.argv[1]
fm = lambda x: "$0" if x <= 0 else f"${x/1e6:.2f}M" if x >= 1e6 else f"${x/1000:.0f}K"
if w == "RUTH66":
    a = retire(1966, S6, 30); b = retire(1982, S6, 30); ra = runout(a)
    print(ra, round(b[-1])); assert (ra, a[-1], round(b[-1], -4)) == (26, 0.0, 5320000)
    chalk.make("final/CHALK_RUTH66", f"Ruth retired in 1966: broke by {1966 + ra - 1}.", f"Abe retired in 1982: {fm(b[-1])} after 30 years.", chalk.GOOD,
        "$1M each, 60/40, $40K a year plus inflation, after 30 years",
        [("Abe", "retired 1982"), ("Ruth", "retired 1966")],
        [([b[-1], a[-1]], [chalk.GOOD, chalk.BAD], "After 30 years")],
        [("Same plan, same spending.", chalk.SUN), (f"Ruth's money ran out in year {ra}.", chalk.SUN)],
        "The start year decided almost everything.", fm, good_at=1e6, seed=1247,
        send="Send this to someone picking a retirement date.")
if w == "EDNA29":
    a = retire(1929, S6, 30); b = retire(1932, S6, 30)
    print(round(a[-1]), round(b[-1]), round(min(a))); assert (round(a[-1], -3), round(b[-1], -4), runout(a)) == (523000, 3160000, None)
    chalk.make("final/CHALK_EDNA29", f"Edna retired in 1929: {fm(a[-1])} left after 30 years.", f"Milt retired in 1932: {fm(b[-1])}.", chalk.GOOD,
        "$1M each, 60/40, $40K a year plus inflation, after 30 years",
        [("Milt", "retired 1932"), ("Edna", "retired 1929")],
        [([b[-1], a[-1]], [chalk.GOOD, chalk.BAD], "After 30 years")],
        [("Edna retired right into the Great Crash", chalk.SUN), ("and her money still lasted.", chalk.SUN)],
        "Three years apart, a $2.6M gap.", fm, good_at=1e6, seed=1248,
        send="Send this to someone picking a retirement date.")
