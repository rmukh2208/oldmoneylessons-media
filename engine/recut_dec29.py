"""Dec 29 evening re-cut: PAT40 headline lines split by person, NINA-style (same data as reels_dec23.py PAT40)."""
import chalk
from common_d import *
st = [s for s in sorted(yi) if s + 29 <= 2025]
f = {m: sum(1 for s in st if runout(retire(s, [(m, RS), (1 - m, RB)], 30))) for m in (0.4, 0.6, 0.8)}
assert (len(st), f[0.4], f[0.6], f[0.8]) == (69, 7, 4, 3)
chalk.make("final/CHALK_PAT40B", f"Pat cut to 40% stocks: ran out {f[0.4]} of {len(st)}.", f"Gil kept 60% stocks: ran out {f[0.6]} of {len(st)}.", chalk.GOOD,
    "$1M, $40K a year plus inflation, every 30-year retirement since 1928",
    [("Gil", "60% stocks"), ("Pat", "40% stocks")],
    [([f[0.6], f[0.4]], [chalk.GOOD, chalk.BAD], "Times money ran out")],
    [("With 80% stocks, the same plan", chalk.SUN), (f"ran out {f[0.8]} times.", chalk.SUN)],
    "Less stock was not less risk.", lambda v: f"{v:.0f} of {len(st)}", good_at=5, lower_better=True, seed=1233,
    send="Send this to someone cutting stocks before retiring.")
