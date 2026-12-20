"""Dec 19 named-person stick Reels.
MAE55: idea-lab MM01 re-cut: Mae's fixed $1,000/month pension from 1955, buying power in 1955 prices after 30 years (CPI-U yearly averages, mm01_data.py).
RITA73: $1M 60/40 retirement, $40K a year plus inflation: Joan retires Jan 1973, Dev Jan 1975, value after 30 years (Damodaran via common_d.retire)."""
import sys, chalk
w = sys.argv[1]
if w == "MAE55":
    sys.path.insert(0, '/home/claude/repo/oldmoneylessons-media/queue/daily/2026-12-18-mm01-back-to-the-future')
    from mm01_data import K_MAE, K_GUS
    m30, g30 = K_MAE[2], K_GUS[2]; print(m30, g30); assert (round(m30), round(g30)) == (249, 454)
    chalk.make("final/CHALK_MAE55", "Mae's pension: $1,000 a month from 1955.", f"By 1985 it bought what ${m30:.0f} did.", chalk.BAD,
        "Fixed pension, no cost-of-living raise, in 1955 prices",
        [("Mae in", "1955"), ("Mae in", "1985")],
        [([1000.0, m30], [chalk.GOOD, chalk.BAD], "Buying power")],
        [("Prices quadrupled in those 30 years.", chalk.SUN), ("Her check never changed.", chalk.SUN)],
        "A raise for inflation is the thing to look for.", lambda x: f"${x:,.0f}", good_at=600, seed=1119,
        send="Send this to someone counting on a fixed pension.")
if w == "RITA73":
    from common_d import *
    r = retire(1973, S6, 30); d = retire(1975, S6, 30)
    print(round(r[-1]), round(d[-1])); assert (round(r[-1], -3), round(d[-1], -4)) == (223000, 3390000)
    chalk.make("final/CHALK_RITA73", f"Joan retired in 1973: ${r[-1]/1000:.0f}K left.", f"Dev retired 2 years later: ${d[-1]/1e6:.1f}M.", chalk.GOOD,
        "$1M each, 60/40, $40K a year plus inflation, after 30 years",
        [("Dev", "retired 1975"), ("Joan", "retired 1973")],
        [([d[-1], r[-1]], [chalk.GOOD, chalk.BAD], "After 30 years")],
        [("Joan's first 2 years: a crash", chalk.SUN), ("while she kept withdrawing.", chalk.SUN)],
        "Two years apart. A $3M gap.", lambda x: f"${x/1e6:.1f}M" if x >= 1e6 else f"${x/1000:.0f}K", good_at=1e6, seed=1120,
        send="Send this to someone picking a retirement date.")
