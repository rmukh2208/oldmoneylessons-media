"""Dec 18 evening re-cut: POST08 as stick-figure chalk with named investors, music arm B (MUSIC_SCRIPT=music_bright.py).
Same data as chalk_dec11.py POST08: $10K at end of 2008, S&P 500 with dividends vs 3-month T-bills, real (Damodaran via common_d), 2009 to 2025."""
import chalk
from common_d import *
a = b = 10000.0
for y in range(2009, 2026): a *= 1 + RS[yi[y]]; b *= 1 + RT[yi[y]]
print(round(a), round(b)); assert round(a, -2) == 66500 and round(b, -2) == 8100
chalk.make("final/CHALK_POST08", "Sam put $10K in stocks after 2008.", f"Now: ${a/1000:.1f}K after inflation.", chalk.GOOD,
    "End of 2008 to 2025, S&P 500 with dividends vs 3-month T-bills",
    [("Sam", "stayed in stocks"), ("Cal", "moved to cash")],
    [([a, b], [chalk.GOOD, chalk.BAD], "By 2025")],
    [("Cal's cash felt safe. It lost", chalk.BAD), ("19% to inflation.", chalk.BAD)],
    "Stocks grew 6.6x after inflation.", lambda x: f"${x/1000:.1f}K", good_at=10000, seed=313,
    send="Send this to someone thinking of selling in the next dip.")
