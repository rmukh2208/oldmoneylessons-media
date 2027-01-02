"""Jan 2 evening re-cut: TF08 frame 1 moved from a count to a dollar result (Dec 31 rule). Same tf08_data (Tess, every 5%+ inflation year since 1927):
the bars now show the typical (median) value of $10K after inflation at 1 year and at 15 years instead of the share that beat inflation; counts move to the bulb."""
import sys, chalk, numpy as np
sys.path.insert(0, '/home/claude/repo/oldmoneylessons-media/queue/daily/2026-12-23-tf08-stocks-inflation')
import tf08_data as T
n1, b1, _ = T.TAB[1]; n15, b15, _ = T.TAB[15]
v1 = 1e4 * (1 + T.MED1); v15 = 1e4 * float(np.median([T.hold(y, 15) for y in T.HI if y + 14 <= T.Y1]))
print(n1, b1, n15, b15, v1, v15); assert (n1, b1, n15, b15, round(v1, -2), round(v15, -2)) == (19, 7, 17, 17, 9500, 39500)
fk = lambda x: f"${x/1000:.1f}K"
chalk.make("final/CHALK_TF08B", "Tess bought stocks as prices surged.", f"One year later: {fk(v1)} after inflation.", chalk.BAD,
    "$10K in U.S. stocks in each 5%+ inflation year since 1927, typical value",
    [("Held", "15 years"), ("Held", "1 year")],
    [([v15, v1], [chalk.GOOD, chalk.BAD], "Typical value")],
    [(f"Held 15 years from those starts,", chalk.SUN), (f"stocks beat inflation {b15} of {n15} times.", chalk.SUN)],
    "The hedge took time to work.", fk, good_at=10000, seed=1238,
    send="Send this to someone worried about inflation.")
