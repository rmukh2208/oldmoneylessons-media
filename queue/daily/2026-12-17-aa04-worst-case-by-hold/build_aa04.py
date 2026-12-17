"""Asset Allocation No. 04 Reel (Dec 17 idea lab): the worst real result of any hold, 100% stocks vs 60/40, by hold length.
From 14-year holds on, the all-stock worst case beat the 60/40's worst case. Chalk stick-figure style (chalk_signal, negative bars)."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_signal as C
import aa04_data as D
IVY = "#F5A65B"; OWEN = "#6EC1FF"
assert D.CROSS == 14 and D.SHORTER_ALL_MIX
pose = lambda vs: ["cheer" if v > 0 else "sad" for v in vs]
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'AA04_worst_case_by_hold')
C.make(out,
       "Ivy: 100% stocks. Owen: 60% stocks, 40% bonds.",
       f"Held {D.CROSS + 1} to 40 years, Ivy's worst was better.", IVY,
       ("Bars: the worst U.S. result of any hold that long, 1928 to 2025.",
        "After inflation. Stocks: S&P 500. Bonds: 10-year Treasuries.", ""),
       [(f"{h} yr" if h == 1 else f"{h} yrs", None) for h in D.HOLDS],
       [(D.W_STK, IVY, pose(D.W_STK)), (D.W_MIX, OWEN, pose(D.W_MIX))],
       [("Ivy: 100% stocks", IVY), ("Owen: 60% stocks, 40% bonds", OWEN)],
       [(f"Up to {D.CROSS - 1} years, Owen's worst was milder.", OWEN),
        (f"{D.CROSS + 1} to 40 years, Ivy's worst was better.", IVY)],
       "Which mix looked safer depended on the hold length.",
       lambda v: f"{v:+.0f}%", T=16.0, seed=1217, S=5.5, base=1000, sub_gap=40, bulb_y=610, last_y=508, t0=-0.15,
       head1_col=None, vfp=C.HAND2,
       bw_frac=0.54, pair_sep=1.7, lab_w=1.45, vsize=31,
       source="Source: Damodaran (NYU Stern), calendar years 1928 to 2025.",
       send="Send this to someone weighing stocks vs bonds.")
