"""Dec 22 content run (15s stick, hopeful bed).
FIRE05: idea-lab FIRE No. 05 (queue/daily/2026-12-21-fire05-flex/fire05_data.py, Damodaran histretSP.xls), numbers imported as-is.
JEN50: 40-year retirements from age 50, $1M in 60/40, $40K vs $35K a year plus inflation (common_d, Damodaran), 59 starts 1928 to 1986."""
import sys, chalk
w = sys.argv[1]
if w == "FIRE05":
    sys.path.insert(0, '/home/claude/repo/oldmoneylessons-media/queue/daily/2026-12-21-fire05-flex')
    import fire05_data as F
    f, wt = F.MED_TOT_F * 1e6, F.MED_TOT_W * 1e6
    print(F.FLO_OUT, F.WES_OUT, F.LESS, f, wt, F.BARS_F); assert (F.FLO_OUT, F.WES_OUT, F.LESS, round(f, -4), round(wt, -4)) == (0, 9, 59, 1190000, 1600000)
    chalk.make("final/CHALK_FIRE05", "Flo cut spending after bad years.", f"She never ran out, but spent ${f/1e6:.2f}M.", chalk.BAD,
        "$1M, 60/40, 59 forty-year retirements since 1928, typical total spent",
        [("Wes", "fixed $40K"), ("Flo", "cuts, never back")],
        [([wt, f], [chalk.GOOD, chalk.BAD], "Spent in 40 years")],
        [(f"Wes ran out 9 of 59 times.", chalk.SUN), (f"By year 40, Flo lived on ${F.BARS_F[2]*1e6/1000:.0f}K a year.", chalk.SUN)],
        "Never running out had a price.", lambda x: f"${x/1e6:.2f}M", good_at=1.4e6, seed=1229,
        send="Send this to someone planning to cut back in bad years.")
if w == "JEN50":
    from common_d import *
    st = [s for s in sorted(yi) if s + 39 <= 2025]
    a = sum(1 for s in st if runout(retire(s, S6, 40, W=40000.0))); b = sum(1 for s in st if runout(retire(s, S6, 40, W=35000.0)))
    print(len(st), a, b); assert (len(st), a, b) == (59, 9, 1)
    chalk.make("final/CHALK_JEN50", "Jen retired at 50 on the 4% rule.", f"Her money ran out {a} of {len(st)} times.", chalk.BAD,
        "$1M in 60/40, raised with inflation, 40-year retirements since 1928",
        [("Kim", "3.5% a year"), ("Jen", "4% a year")],
        [([b, a], [chalk.GOOD, chalk.BAD], "Times money ran out")],
        [("Kim spent $5K a year less.", chalk.SUN), ("She ran out just once.", chalk.SUN)],
        f"Half a percent less: {a} failures became {b}.", lambda v: f"{v:.0f} of {len(st)}", good_at=5, lower_better=True, seed=1230,
        send="Send this to someone planning to retire early.")
