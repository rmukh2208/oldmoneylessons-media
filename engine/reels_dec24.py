"""Dec 24 content run (15s stick, hopeful bed).
TF08: idea-lab True or False No. 08 (queue/daily/2026-12-23-tf08-stocks-inflation/tf08_data.py), numbers imported as-is: 5%+ CPI years, 1-year vs 15-year holds.
COUPLE65: SSA 2023 period life table (queue/daily/2026-12-12-pt02-live-to-90/pt02_data.py): man and woman both 65, chance at least one reaches 90 (independent)."""
import sys, chalk
R = '/home/claude/repo/oldmoneylessons-media/queue/daily/'
w = sys.argv[1]
if w == "TF08":
    sys.path.insert(0, R + '2026-12-23-tf08-stocks-inflation')
    import tf08_data as T
    n1, b1, _ = T.TAB[1]; n15, b15, _ = T.TAB[15]
    print(n1, b1, n15, b15); assert (n1, b1, n15, b15) == (19, 7, 17, 17)
    chalk.make("final/CHALK_TF08", "Tess bought stocks in a 5%+ inflation year.", f"That year lost to inflation {n1-b1} of {n1} times.", chalk.BAD,
        "U.S. stocks with dividends vs CPI, every 5%+ inflation year since 1927",
        [("Held", "15 years"), ("Held", "1 year")],
        [([b15 / n15 * 100, b1 / n1 * 100], [chalk.GOOD, chalk.BAD], "Beat inflation")],
        [(f"Held 15 years from those starts,", chalk.SUN), (f"stocks beat it {b15} of {n15} times.", chalk.SUN)],
        "The hedge took time to work.", lambda v: f"{v:.0f}%", good_at=60, seed=1238,
        send="Send this to someone worried about inflation.")
if w == "COUPLE65":
    sys.path.insert(0, R + '2026-12-12-pt02-live-to-90')
    from pt02_data import MALE, FEMALE
    m = MALE[90][0] / MALE[65][0]; f = FEMALE[90][0] / FEMALE[65][0]; e = 1 - (1 - m) * (1 - f)
    print(m, f, e); assert (round(m * 100), round(f * 100), round(e * 100)) == (24, 35, 51)
    chalk.make("final/CHALK_COUPLE65", "Hal and June are both 65.", f"Odds one of them reaches 90: {e*100:.0f}%.", chalk.GOOD,
        "U.S. 2023 death rates, chance of living to 90",
        [("Either", "of them"), ("Hal", "alone")],
        [([e * 100, m * 100], [chalk.GOOD, chalk.BAD], "Reach 90")],
        [(f"June alone: {f*100:.0f}%.", chalk.SUN), ("Together, it's a coin flip.", chalk.SUN)],
        "A couple's money has to last for the longer life.", lambda v: f"{v:.0f}%", good_at=40, seed=1239,
        send="Send this to a couple planning retirement.")
