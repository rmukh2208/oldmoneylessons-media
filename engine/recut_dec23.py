"""Dec 23 evening re-cuts (15s stick, hopeful bed, 2 bars).
FIRE04: same data as queue/daily/2026-12-14-fire04-same-return/fire04_data.py (Vera 1969 vs Hugo 1996, both 5.6%/yr real).
LUMP: same data as dca15.py (766 of 1,092), now with named investors."""
import sys, chalk
w = sys.argv[1]
if w == "FIRE04":
    sys.path.insert(0, '/home/claude/repo/oldmoneylessons-media/queue/daily/2026-12-14-fire04-same-return')
    import fire04_data as F
    v, h = F.BARS_V[2] * 1e6, F.BARS_H[2] * 1e6
    print(v, h, F.N_OUT, F.NSTART); assert (round(v), round(h, -4), F.N_OUT, F.NSTART) == (0, 2140000, 4, 69)
    chalk.make("final/CHALK_FIRE04", "Vera and Hugo both earned 5.6% a year.", f"Vera ran out. Hugo ended with ${h/1e6:.1f}M.", chalk.BAD,
        "$1M in 60/40, $40K a year plus inflation, 30 years, after inflation",
        [("Hugo", "retired 1996"), ("Vera", "retired 1969")],
        [([h, v], [chalk.GOOD, chalk.BAD], "Left after 30 years")],
        [("Vera's first 10 years: -2.3% a year.", chalk.SUN), ("Hugo's: +5.7% a year.", chalk.SUN)],
        "Same return. The order decided it.", lambda x: f"${x/1e6:.1f}M" if x > 0 else "$0", good_at=1e6, seed=1231,
        send="Send this to someone a few years from retiring.")
if w == "LUMP":
    from dca15 import dca
    win, n, med = dca(); print(win, n, med); assert (win, n) == (766, 1092)
    p = win / n * 100
    chalk.make("final/CHALK_LUMP2", "Lia invested her $12K all at once.", f"She beat Sam's $1K a month {p:.0f}% of the time.", chalk.GOOD,
        f"S&P 500, every start month 1934 to 2024 ({n:,} tries)",
        [("Lia", "all at once"), ("Sam", "$1K a month")],
        [([p, 100 - p], [chalk.GOOD, chalk.BAD], "Came out ahead")],
        [("Stocks rose in most years,", chalk.SUN), ("so Sam's waiting cash usually missed out.", chalk.SUN)],
        "Spreading it out felt safer. It usually ended lower.", lambda v: f"{v:.0f}%", good_at=50, seed=1232,
        send="Send this to someone waiting to invest a bonus.")
