"""Population Trends No. 02 Reel (Dec 12 idea lab): U.S. men's life expectancy at birth is 76, yet 1 in 4 men who reach 65
live to 90 (SSA 2023 period life table). Chalk stick-figure style (engine/chalk_pairs.py)."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_pairs as C
from pt02_data import MALE, FEMALE, alive_at, e0
AGES = (80, 85, 90, 95)
men = [alive_at(MALE, a) * 100 for a in AGES]
wom = [alive_at(FEMALE, a) * 100 for a in AGES]
E0M = round(e0(MALE))                        # 76
P90M, P90F = alive_at(MALE, 90), alive_at(FEMALE, 90)
assert round(P90M * 100) == 24 and abs(P90M - 0.25) < 0.015   # "1 in 4"
assert round(P90F * 100) == 35 and abs(P90F - 1 / 3) < 0.02   # "1 in 3"
FUND = round(e0(MALE) - 65)                  # years funded if planning to life expectancy at birth: 11
E65M = round(MALE[65][1])                   # 18
TO90 = 90 - 65                               # 25
print('men', [round(v, 1) for v in men], 'women', [round(v, 1) for v in wom], E0M, FUND)
MEN = "#8FB8FF"; WOM = "#FFB86B"
out = sys.argv[1] if len(sys.argv) > 1 else 'PT02_live_to_90'
C.make(out,
       f"U.S. men's life expectancy at birth: {E0M}.",
       "Yet about 1 in 4 men who reach 65 live to 90.", MEN,
       ("Out of 100 men and 100 women aged 65, how many are still alive.",
        "Social Security life table, 2023 death rates.", ""),
       [(f"Age {a}", None) for a in AGES],
       [(men, MEN, "cheer"), (wom, WOM, "cheer")],
       [("Men", MEN), ("Women", WOM)],
       [("Men at 65: about 1 in 4 reach 90.", MEN), ("Women at 65: about 1 in 3 reach 90.", WOM)],
       f"A 65-year-old man averages {E65M} more years, not {FUND}.",
       lambda v: f"{v:.0f}", T=16.0, seed=1212, vmax=95, t0=-0.15,
       send=f"Send this to someone planning retirement to {E0M}.", head1_col=MEN, last_col=MEN)
