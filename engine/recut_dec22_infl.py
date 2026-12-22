"""Dec 22 evening re-cut: INFL as 15s stick. Same data as chart_dec8.py INFL (BLS CPI via Damodaran, start of year to end of 2025):
Gus tucked $100 away in 1970; at 2025 prices it buys $11.57. Bulb: cash since 2000 lost 48%, since 2020 about 21%."""
import chalk
from common_d import *
def left(s):
    c = 1.0
    for y in range(s, 2026): c *= 1 + INF[yi[y]] / 100
    return 100 / c
g, a, b = left(1970), left(2000), left(2020)
print(g, a, b); assert (round(g, 2), round(100 - a), round(100 - b)) == (11.57, 48, 21)
chalk.make("final/CHALK_INFL", "Gus put $100 in a drawer in 1970.", f"At 2025 prices it buys ${g:.2f}.", chalk.BAD,
    "Buying power of the same $100 bill, BLS CPI, 1970 to 2025",
    [("In", "1970"), ("In", "2025")],
    [([100.0, g], [chalk.GOOD, chalk.BAD], "Gus's $100")],
    [(f"Cash kept since 2000 lost {100 - a:.0f}%.", chalk.SUN), (f"Since 2020: about {100 - b:.0f}%.", chalk.SUN)],
    "Cash in a drawer loses quietly.", lambda x: f"${x:.2f}" if x < 99 else "$100", good_at=50, seed=1228,
    send="Send this to someone keeping all their savings in cash.")
