"""Dec 21 evening re-cuts (hopeful bed, 15s stick).
PT02: Ray, 65, plans retirement money to life expectancy at birth (76) vs 1 in 4 men at 65 reaching 90 (SSA 2023 period table, pt02_data.py).
D2: Rita (all 3-month T-bills) vs Max (60/40), both retire 1973 with $1M, $40K a year plus inflation (Damodaran via common_d)."""
import sys, chalk
w = sys.argv[1]
if w == "PT02":
    sys.path.insert(0, '/home/claude/repo/oldmoneylessons-media/queue/daily/2026-12-12-pt02-live-to-90')
    from pt02_data import MALE
    e0 = MALE[0][1]; a90 = MALE[90][0] / MALE[65][0] * 100
    print(e0, a90); assert (round(e0), round(a90)) == (76, 24)
    plan, need = round(e0) - 65, 90 - 65
    chalk.make("final/CHALK_PT02", f"Ray, 65, planned his money to last to {round(e0)}.", f"1 in 4 men his age live to 90.", chalk.BAD,
        "U.S. men, 2023 death rates, years of retirement spending",
        [("Ray's plan", f"to age {round(e0)}"), ("If he lives", "to 90")],
        [([plan, need], [chalk.BAD, chalk.GOOD], "Years to fund")],
        [(f"{round(e0)} is the average at birth.", chalk.SUN), ("A man who reaches 65 averages 83.", chalk.SUN)],
        "Plan for a long life, not an average one.", lambda v: f"{v:.0f} yrs", good_at=15, seed=1224,
        send="Send this to someone planning retirement to age 76.")
if w == "D2":
    from common_d import *
    ys = sorted(yi); TB = [(1.0, [RT[yi[y]] for y in ys])]
    r = runout(retire(1973, TB, 30)); m = retire(1973, S6, 30)[-1]
    print(1972 + r, m); assert 1972 + r == 2000 and round(m, -3) == 223000
    chalk.make("final/CHALK_D2", "Rita kept her retirement \"safe\" in T-bills.", "She ran out in 2000. Max had $223K left.", chalk.BAD,
        "Both retired in 1973: $1M, $40K a year plus inflation",
        [("Max", "60/40"), ("Rita", "all T-bills")],
        [([m, 0.0], [chalk.GOOD, chalk.BAD], "After 30 years")],
        [("Since 1928, all T-bills ran out", chalk.SUN), ("in 55 of 69 retirements. 60/40: 4.", chalk.SUN)],
        "\"Safe\" was the risky choice.", lambda x: f"${x/1000:.0f}K", good_at=1, seed=1225,
        send="Send this to someone keeping it all in T-bills.")
