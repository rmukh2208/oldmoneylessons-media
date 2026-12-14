"""Dec 10 stick-figure Reels: TF06 rebalance, best years, PEAK00, RET66 (chalk.py, chart moving on frame 1)."""
import sys, chalk
from common_d import *
G = chalk.GOOD; B = chalk.BAD; SUN = chalk.SUN; RAIN = chalk.RAIN
which = sys.argv[1]
if which == "TF06":
    sys.path.insert(0, '/home/claude/repo/oldmoneylessons-media/queue/daily/2026-12-09-tf06-rebalance')
    from tf06_data import H
    pct = [100 * H[n]['more'] / H[n]['periods'] for n in (20, 30, 40)]; h = H[20]; drift = round(h['share_med'] * 100)
    print(pct, h['more'], h['periods'], drift); assert (h['more'], h['periods'], drift) == (38, 79, 77)
    chalk.make("final/CHALK_TF06", "Leave a 60/40 mix alone 20 years?", f"It beat yearly rebalancing {h['more']} of {h['periods']} times.", B,
        "60% S&P 500, 40% 10-year Treasuries. 1928 to 2025, after inflation",
        [("20 years", f"{H[20]['periods']} periods"), ("30 years", f"{H[30]['periods']} periods"), ("40 years", f"{H[40]['periods']} periods")],
        [(pct, [B, G, G], "Left alone ended with more")],
        [(f"Untouched, it drifted to about {drift}% stocks", SUN), ("and had bigger late losses almost every time.", B)],
        "More money over 30+ years, with more risk.", lambda v: f"{v:.0f}%", good_at=50, seed=210, scale=3.6)
elif which == "BEST":
    from build3 import R
    best = set(sorted(range(len(R)), key=lambda i: -R[i])[:10])
    a = b = 1.0
    for i, r in enumerate(R): a *= 1 + r / 100; b *= 1 if i in best else 1 + r / 100
    print(round(a), round(b)); assert (round(a), round(b)) == (11576, 370)
    chalk.make("final/CHALK_BEST", "$1 in stocks in 1928 is $11,576.", "Miss the 10 best years: $370.", B,
        "S&P 500 with dividends, 1928 to 2025, before inflation",
        [("Stayed in", "all 98 years"), ("Missed", "the 10 best")],
        [([a, b], [G, B], "Value today")],
        [("Several best years came right after", SUN), ("a losing year, when it felt worst.", SUN)],
        "Sitting out 10 years cost 97% of it.", lambda x: f"${x:,.0f}", good_at=1000, seed=213)
elif which == "PEAK":
    def grow(R):
        v = 1e4
        for y in range(2000, 2026): v *= 1 + R[yi[y]]
        return v
    v = [grow(RS), grow(RB), grow(RT)]; print([round(x) for x in v]); assert [round(x, -2) for x in v] == [38300, 13700, 8500]
    chalk.make("final/CHALK_PEAK00_send", "$10,000 at the very top in 2000", "is now $38,300 after inflation.", G,
        "Jan 2000 to 2025, in 2025 dollars, dividends reinvested",
        [("S&P 500", "bought at peak"), ("10-year", "Treasuries"), ("3-month", "Treasury bills")],
        [(v, [G, SUN, B], "Value today")],
        [("The safe choice, T-bills, now buys", chalk.INK), ("less than the $10,000 it started with.", B)],
        "Even the worst entry point beat playing it safe.", lambda x: f"${x/1000:.1f}K", good_at=10000, seed=214, send="Send this to someone who thinks it's too late to start.")
elif which == "RET":
    o1 = retire(1966, S6, 30); o2 = retire(1974, S6, 30); r1 = runout(o1)
    print(1965 + r1, round(o2[-1])); assert 1965 + r1 == 1991 and round(o2[-1], -4) == 1250000
    chalk.make("final/CHALK_RET66", "Retired in a crash: $1.25M left.", "Retired near a high: ran out.", B,
        "$1M, 60/40 stocks and bonds, $40K a year plus inflation",
        [("Lou", "retired 1974"), ("Ed", "retired 1966")],
        [([o2[-1], 0.0], [G, B], "After 30 years")],
        [("Ed hit 16 years of high inflation", B), ("and flat stocks. Broke by 1991.", B)],
        "Starting low beat starting high.", lambda x: f"${x/1e6:.2f}M" if x > 0 else "$0", good_at=1, seed=216)
