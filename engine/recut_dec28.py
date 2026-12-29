"""Dec 28 evening re-cut: PT03 headline lines split by person, NINA-style (same data as reels_dec20.py PT03, pt03_data.py)."""
import sys, chalk
sys.path.insert(0, '/home/claude/repo/oldmoneylessons-media/queue/daily/2026-12-19-pt03-claim-62-vs-70')
from pt03_data import AGES, T_DEE, T_VIC, BE
i = AGES.index(85); d, v = T_DEE[i], T_VIC[i]
assert (d, v, int(BE)) == (386400, 446400, 80)
chalk.make("final/CHALK_PT03B", f"Dee claimed at 62: ${d/1000:.0f}K by 85.", f"Vic waited to 70: ${v/1000:.0f}K by 85.", chalk.GOOD,
    "Same $2,000 full benefit at 67, in today's dollars, total collected",
    [("Vic", "claimed at 70"), ("Dee", "claimed at 62")],
    [([v, d], [chalk.GOOD, chalk.BAD], "Collected by 85")],
    [(f"Vic only pulled ahead at about 80.", chalk.SUN), ("Before that, Dee was ahead.", chalk.SUN)],
    "Waiting paid off for those who lived past 80.", lambda x: f"${x/1000:.0f}K", good_at=420000, seed=1222,
    send="Send this to someone deciding when to claim.")
