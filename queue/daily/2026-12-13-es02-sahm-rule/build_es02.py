"""Economic Signals No. 02 Reel (Dec 13 idea lab): the real-time Sahm rule flagged all 9 U.S. recessions since 1960,
but in 8 of them the recession had already begun. Chalk stick-figure style (engine/chalk_signal.py, negative bars allowed)."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_signal as C
from chalk import GOOD, BAD, SUN, MUTED
import es02_data as E
assert E.N_MOST_AFTER == 7 and E.N_REC == 9 and E.N_CAUGHT == 9 and E.N_AFTER == 8 and E.MED == 3.0 and E.FALSE_YEARS == [1976, 2024]
cols = [BAD if x > 0 else GOOD for x in E.LAGS]; poses = ['sad' if x > 0 else 'cheer' for x in E.LAGS]
out = sys.argv[1] if len(sys.argv) > 1 else 'ES02_sahm_rule'
C.make(out,
       f"The Sahm rule flagged all {E.N_REC} U.S. recessions since 1960.",
       f"But {E.N_AFTER} times, the recession had already begun.", BAD,
       ("Alarm: unemployment rate (3-month average) up 0.5 points",
        "or more from its low of the past 12 months.",
        "Bars: months from each recession's start to the alarm.", ""),
       [(str(y), None) for y in E.YEARS],
       [(E.LAGS, cols, poses)],
       [("Alarm after the recession began", BAD), ("Alarm before it began", GOOD)],
       [(f"False alarms so far: {E.FALSE_YEARS[0]} and {E.FALSE_YEARS[1]}.", SUN), (f"Typical alarm: {E.MED:.0f} months in.", BAD)],
       f"Most of the jobless rise came after it: {E.N_MOST_AFTER} of {E.N_REC}.",
       lambda v: f"{abs(v):.0f}", T=16.0, seed=1313, S=34, base=880, legend_y=1276, sub_gap=46, bulb_y=612, last_y=510, source="Source: FRED (real-time Sahm rule, NBER recession dates), 1959 to Nov 2026.", vfp=C.HAND2, t0=-0.15,
       send="Send this to someone who watches recession signals.")
