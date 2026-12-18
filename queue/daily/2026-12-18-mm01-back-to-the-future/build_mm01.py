"""Money at the Movies No. 01 Reel (Dec 18 idea lab): Back to the Future jumped 30 years twice (1985 to 1955, 1985 to 2015).
Mae's fixed $1,000 pension from 1955 vs Gus's from 1985: what it still bought after 10, 20, 30 years (CPI-U). Chalk stick-figure style."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_signal as C
import mm01_data as D
MAE = "#F5A65B"; GUS = "#6EC1FF"
r = lambda v: round(v)
pose = lambda vs: ["sad" for v in vs]   # every bar is a loss of buying power
assert D.K_MAE[-1] < 500 and D.K_GUS[-1] < 500   # headline: lost over half on both
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'MM01_back_to_the_future')
C.make(out,
       "Two Back to the Future trips, 30 years each.",
       "A fixed pension lost over half on both.", C.BAD,
       ("Bars: what a fixed \\$1,000 a month still bought,",
        "in the prices of the year the pension started.", ""),
       [(f"{h} yrs", None) for h in D.HOLDS],
       [(D.K_MAE, MAE, pose(D.K_MAE)), (D.K_GUS, GUS, pose(D.K_GUS))],
       [(f"Mae: fixed pension, {D.MAE} to {D.MAE + 30}", MAE), (f"Gus: fixed pension, {D.GUS} to {D.GUS + 30}", GUS)],
       [(f"By {D.MAE + 30}, Mae's \\$1,000 bought what \\${r(D.K_MAE[-1])} did in {D.MAE}.", MAE),
        (f"By {D.GUS + 30}, Gus's bought what \\${r(D.K_GUS[-1])} did in {D.GUS}.", GUS)],
       f"Since 1913, a fixed income lost half or more\nof its buying power in {D.N_HALF} of {len(D.STARTS)} stretches of 30 years.",
       lambda v: f"\\${v:,.0f}", T=16.0, seed=1218, S=0.20, base=860, sub_gap=40, bulb_y=680, last_y=540, t0=-0.15, legend_y=1318,
       head1_col=None, vfp=C.HAND2, bw_frac=0.62, pair_sep=1.5, lab_w=1.45, vsize=34,
       source="Source: BLS consumer price index (CPI-U), yearly averages, via FRED.",
       send="Send this to someone counting on a fixed pension.")
