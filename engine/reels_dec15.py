"""Dec 15 stick Reels ("the obvious move lost").
LUMP: lump sum vs 12-month dollar-cost averaging, S&P 500 with dividends (Shiller monthly), cash waiting earns 3-month Treasury bills (FRED TB3MS), every start month Jan 1934 to Dec 2024, judged 12 months later.
AFTER20: S&P 500 real returns after a +20% real year (Damodaran annual, 1928 to 2025)."""
import sys, chalk
w = sys.argv[1]
if w == "LUMP":
    from dca15 import dca
    win, n, med = dca(); print(win, n, med); assert (win, n) == (766, 1092)
    p = win / n * 100
    chalk.make("final/CHALK_LUMP", "Got $12K to invest? Spread it over a year?", f"All at once won {p:.0f}% of the time.", chalk.GOOD,
        f"S&P 500, every start month 1934 to 2024 ({n:,} tries)",
        [("All at", "once"), ("$1K a month", "for 12 months")],
        [([p, 100 - p], [chalk.GOOD, chalk.BAD], "Came out ahead")],
        [("Stocks rose in most years,", chalk.SUN), ("so the waiting cash usually missed out.", chalk.SUN)],
        "Spreading it out felt safer. It usually ended lower.", lambda v: f"{v:.0f}%", good_at=50, seed=715,
        send="Send this to someone waiting to invest a bonus.")
if w == "AFTER20":
    from common_d import *
    nxt = [RS[yi[y + 1]] for y in sorted(yi) if RS[yi[y]] >= 0.20 and y + 1 in yi]
    up = sum(1 for v in nxt if v > 0); avg = sum(nxt) / len(nxt) * 100
    print(len(nxt), up, avg); assert (len(nxt), up) == (27, 20)
    chalk.make("final/CHALK_AFTER20", "Stocks just jumped 20%+. Wait for a dip?", f"The next year rose too, {up} of {len(nxt)} times.", chalk.GOOD,
        "S&P 500 with dividends, after inflation, 1928 to 2025",
        [("Next year", "up"), ("Next year", "down")],
        [([up, len(nxt) - up], [chalk.GOOD, chalk.BAD], "Times")],
        [(f"Average next year: +{avg:.1f}%", chalk.SUN), ("after inflation.", chalk.SUN)],
        "After a great year, the next was usually up too.", lambda v: f"{v:.0f}", good_at=10, seed=716,
        send="Send this to someone waiting for a pullback.")
