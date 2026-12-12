"""Dec 12: SAFE80 (stick: 20/80 bond-heavy vs 60/40 retirement runouts) and PEAK2K (no stick: retired at 2000 peak, 60/40 vs all stocks, tag prompt)."""
import sys
from common_d import *
w = sys.argv[1]
B28 = [(.2, RS), (.8, RB)]
def fails(mix, n=30):
    st = range(1928, 2025 - n + 2); return sum(runout(retire(s, mix, n)) is not None for s in st), len(st)
if w == "SAFE80":
    import chalk
    a, n = fails(B28); b, _ = fails(S6); print(a, b, n); assert (a, b, n) == (26, 4, 69)
    chalk.make("final/CHALK_SAFE80", "The \"safe\" 20/80 retirement ran out", f"{a} times. The 60/40 one: {b}.", chalk.BAD,
        "$1M, $40K a year plus inflation, every 30-year retirement since 1928",
        [("20% stocks", "80% bonds"), ("60% stocks", "40% bonds")],
        [([a, b], [chalk.BAD, chalk.GOOD], "Ran out of money")],
        [(f"Out of {n} retirements. Too little in", chalk.SUN), ("stocks lost the race against inflation.", chalk.SUN)],
        "Playing it too safe was the risk.", lambda v: f"{v:.0f} of {n}", good_at=10, lower_better=True, seed=412,
        send="Send this to someone retiring all in bonds.")
if w == "PEAK2K":
    import chart15
    from chart15 import line_chart
    from reelkit import GOLD, RED, INK
    A = retire(2000, S6, 26); Bv = retire(2000, [(1, RS)], 26); xs = list(range(1999, 2026))
    print(round(A[-1]), round(Bv[-1]), len(xs), len(A)); assert round(A[-1], -3) == 641000 and round(Bv[-1], -3) == 55000
    chart15.make("REEL_PEAK2K", "Damodaran (NYU Stern) S&P 500 and 10-year Treasury returns; BLS CPI", "\\$641K vs \\$55K", GOLD,
        "Retired at the 2000 peak with \\$1M:\n60/40 vs all stocks, by 2025.", "\\$40K a year plus inflation, after\ninflation, rebalanced yearly.",
        [("All stocks nearly ran dry.", RED), ("The mix still had most of it.", GOLD)],
        line_chart(xs, [(A, GOLD, "60/40"), (Bv, RED, "All stocks")], yfmt=lambda u: f"{u / 1e6:.1f}M"),
        mode="line_moving", seed=413, big_size=104, send="Tag the friend who's 100% stocks near retirement.")
