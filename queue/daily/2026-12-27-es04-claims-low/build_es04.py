"""Economic Signals No. 04 Reel (Dec 27 idea lab): jobless claims just hit a record low per worker; in the 8 completed
expansions since 1967 the cycle's low was clear only in hindsight and came 4 to 23 months before the recession; stocks in
that gap rose 3 times, fell 3, were flat 2. Chalk stick-figure style (engine/chalk_signal.py, 'flat' pose added Dec 27)."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_signal as C
from chalk import GOOD, BAD, SUN, MUTED, INK
import es04_data as E
assert E.N == 8 and (E.GMIN, E.GMAX) == (4, 23) and (E.N_UP, E.N_DOWN, E.N_FLAT) == (3, 3, 2)
cols = [GOOD if s > E.FLAT else BAD if s < -E.FLAT else SUN for s in E.STK]
poses = ['cheer' if s > E.FLAT else 'sad' if s < -E.FLAT else 'flat' for s in E.STK]
NEAR = [int(v) for v in E.DONE.near_months]
out = sys.argv[1] if len(sys.argv) > 1 else 'ES04_claims_low'
C.make(out,
       "Jobless claims per worker: lowest since 1967.",
       "Past lows were known only in hindsight.", SUN,
       ("Claims: new jobless claims (4-week average)",
        "as a share of everyone in the labor force.",
        "Bars: months from each low to the recession (year below).", "Past cycles, not a forecast."),
       [(str(y), None) for y in E.YEARS],
       [(E.GAPS, cols, poses)],
       [("Stocks rose in that gap", GOOD), ("Stocks fell in that gap", BAD), ("Stocks about flat (within 2%)", SUN)],
       [(f"Gap: {E.GMIN} to {E.GMAX} months. Median: about a year.", SUN), (f"First within 10% of the low: {min(NEAR)} to {max(NEAR)} months ahead.", INK)],
       f"Stocks in that gap: up {E.N_UP} times, down {E.N_DOWN}, flat {E.N_FLAT}.",
       lambda v: f"{v:.0f}", T=16.0, seed=2712, S=9.5, base=755, legend_y=1270, sub_gap=46, bulb_y=606, last_y=508, source_dy=80,
       source="Source: FRED (jobless claims, labor force, NBER dates), Ken French (CRSP stocks). 1967 to Dec 2026.", vfp=C.HAND2, t0=-0.15)
