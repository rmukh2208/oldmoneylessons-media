"""Dec 20 named-person stick Reels.
PT03: idea-lab PT03 re-cut: Dee claims Social Security at 62 ($1,400/mo), Vic at 70 ($2,480/mo), $2,000 full benefit at 67, totals by age 85, break-even ~80 (pt03_data.py).
AMY00: $10K in the S&P 500 for 10 years, after inflation: Amy starts Jan 2000, Ben starts Jan 2009 (Damodaran via common_d)."""
import sys, chalk
w = sys.argv[1]
if w == "PT03":
    sys.path.insert(0, '/home/claude/repo/oldmoneylessons-media/queue/daily/2026-12-19-pt03-claim-62-vs-70')
    from pt03_data import AGES, T_DEE, T_VIC, BE
    i = AGES.index(85); d, v = T_DEE[i], T_VIC[i]
    print(d, v, BE); assert (d, v, int(BE)) == (386400, 446400, 80)
    chalk.make("final/CHALK_PT03", "Dee claimed at 62. Vic waited to 70.", f"By 85: Vic ${v/1000:.0f}K, Dee ${d/1000:.0f}K.", chalk.GOOD,
        "Same $2,000 full benefit at 67, in today's dollars, total collected",
        [("Vic", "claimed at 70"), ("Dee", "claimed at 62")],
        [([v, d], [chalk.GOOD, chalk.BAD], "Collected by 85")],
        [(f"Vic only pulled ahead at about 80.", chalk.SUN), ("Before that, Dee was ahead.", chalk.SUN)],
        "Waiting paid off for those who lived past 80.", lambda x: f"${x/1000:.0f}K", good_at=420000, seed=1222,
        send="Send this to someone deciding when to claim.")
if w == "AMY00":
    from common_d import *
    def g(a):
        x = 10000.0
        for y in range(a, a + 10): x *= 1 + RS[yi[y]]
        return x
    a, b = g(2000), g(2009); print(a, b); assert (round(a, -2), round(b, -2)) == (7100, 28300)
    chalk.make("final/CHALK_AMY00", f"Amy invested $10K in 2000: ${a/1000:.1f}K.", f"Ben, in 2009: ${b/1000:.1f}K. 10 years each.", chalk.GOOD,
        "S&P 500 with dividends, after inflation, in each start year's dollars",
        [("Ben", "2009 to 2018"), ("Amy", "2000 to 2009")],
        [([b, a], [chalk.GOOD, chalk.BAD], "After 10 years")],
        [("Same stocks, same 10 years of patience.", chalk.SUN), ("Only the start year changed.", chalk.SUN)],
        "The year you start is luck.", lambda x: f"${x/1000:.1f}K", good_at=10000, seed=1223,
        send="Send this to someone who started at a bad time.")
