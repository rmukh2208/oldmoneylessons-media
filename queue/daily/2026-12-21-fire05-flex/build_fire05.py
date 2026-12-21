"""Early Retirement (FIRE) No. 05 Reel (Dec 21 idea lab): Flo starts at $50K and cuts 10% after every losing year (never raised back);
Wes spends a fixed $40K raised with inflation. Flo never ran out but spent less in total in all 59 forty-year retirements.
Chalk stick-figure style (chalk_signal). Every number from fire05_data."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_signal as C
import fire05_data as D
FLO = "#6EC1FF"; WES = "#F5A65B"
K = lambda v: v * D.START / 1000
assert D.LESS == D.NS == 59 and D.FLO_OUT == 0 and D.WES_OUT == 9
f = [K(x) for x in D.BARS_F]; w = [K(x) for x in D.BARS_W]
assert round(f[0]) == 50 and all(round(x) == 40 for x in w)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'FIRE05_flex_spending')
C.make(out,
       "Flo started at \\$50K a year. Wes at \\$40K.",
       f"In all {D.NS} start years, Flo spent less in total.", FLO,
       ("\\$1M each: 60% S&P 500, 40% 10-year Treasuries.",
        "40-year retirements, every start from 1928 to 1986.",
        "Flo: cut 10% after each losing year, never raised back.",
        "Wes: \\$40K a year, raised with inflation.",
        "Losing year: the mix lost money after inflation.",
        "Bars: typical spending that year, after inflation."),
       [(f"Year {y}", (f"Wes: \\$0 in {D.WES_OUT} of {D.NS}" if y == 40 else None)) for y in D.CHECK],
       [(f, FLO, ["cheer", "sad", "sad"]), (w, WES, "cheer")],
       [("Flo: cuts after losing years", FLO), ("Wes: fixed \\$40K", WES)],
       [(f"Wes ran out in {D.WES_OUT} of {D.NS}. Flo never ran out.", C.INK),
        (f"Her cuts never came back: \\${f[-1]:.0f}K by year 40.", FLO)],
       "She never ran out because her spending shrank.",
       lambda v: f"\\${v:.0f}K", T=16.0, seed=1221, vmax=110, base=820, legend_y=1214, sub_gap=38, bulb_y=614, last_y=508, t0=-0.15,
       head1_col=None, source_dy=120, vfp=C.HAND2, bulb_fp=C.HAND2, bw_frac=0.5, pair_sep=1.75, lab_w=1.6, vsize=36,
       source="Source: Damodaran (NYU Stern) S&P 500, 10-year Treasuries, CPI, 1928 to 2025."
)
