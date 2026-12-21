"""Dec 13 stick Reels: WD5 (4% vs 5% withdrawals, tag prompt) and START20 (best vs worst 20-year start since 1928)."""
import sys, chalk
from common_d import *
w = sys.argv[1]
st = range(1928, 1997)
if w == "WD5":
    f4 = sum(runout(retire(s, S6, 30, 40000.0)) is not None for s in st); f5 = sum(runout(retire(s, S6, 30, 50000.0)) is not None for s in st); n = len(st)
    print(f4, f5, n); assert (f4, f5, n) == (4, 19, 69)
    chalk.make("final/CHALK_WD5", "Spend 4% a year: ran out 4 times.", f"Spend 5%: ran out {f5} times.", chalk.BAD,
        "$1M in 60/40, raised with inflation, every 30-year retirement since 1928",
        [("$40K a year", "4%"), ("$50K a year", "5%")],
        [([f4, f5], [chalk.GOOD, chalk.BAD], "Ran out of money")],
        [(f"Out of {n} retirements, one extra", chalk.SUN), (f"percent took failures from {f4} to {f5}.", chalk.SUN)],
        "The last 1% did most of the damage.", lambda v: f"{v:.0f} of {n}", good_at=10, lower_better=True, seed=511,
        send="Send this to someone planning to spend 5% a year.")
if w == "START20":
    r = []
    for s in range(1928, 2025 - 20 + 2):
        v = 1e4
        for y in range(s, s + 20): v *= 1 + RS[yi[y]]
        r.append((v, s))
    lo, hi = min(r), max(r); print(lo, hi, len(r)); assert (lo[1], hi[1], len(r)) == (1929, 1980, 79)
    chalk.make("final/CHALK_START20", f"$10K for 20 years, started {hi[1]}:", f"${hi[0]/1000:.0f}K. Started {lo[1]}: ${lo[0]/1000:.0f}K.", chalk.SUN,
        "S&P 500 with dividends, after inflation, best and worst of 79 starts",
        [(f"Started {lo[1]}", "worst 20 years"), (f"Started {hi[1]}", "best 20 years")],
        [([lo[0], hi[0]], [chalk.BAD, chalk.GOOD], "After 20 years")],
        [("Even the worst start since 1928", chalk.SUN), ("still ended above $10K.", chalk.SUN)],
        "Your start year is luck. Staying in isn't.", lambda x: f"${x/1000:.0f}K", good_at=20000, seed=512,
        send="Send this to someone who thinks they started at a bad time.")
