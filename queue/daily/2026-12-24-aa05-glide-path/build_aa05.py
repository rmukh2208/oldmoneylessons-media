"""Asset Allocation No. 05 Reel (Dec 24 idea lab): Nora cuts stocks from 80% to 20% over 40 years of saving; Theo does the reverse
(20% to 80%). Same 50% average. Theo ended with more in 38 of 59 forty-year stretches (1928 to 2025), but took more 20%+ losses near the end.
Chalk stick-figure style (chalk_signal). Every number from aa05_data."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_signal as C
import aa05_data as D
NORA = "#6EC1FF"; THEO = "#F5A65B"
assert D.THEO_WINS == 38 and D.NS == 59 and D.BIG_T == 14 and D.BIG_N == 4
def money(v):   # v in $ thousands
    return f"\\${v / 1e3:.2f}M" if v >= 1e3 else f"\\${v:.0f}K"
n = [x / 1e3 for x in (D.MED_N, D.MIN_N, D.MAX_N)]; t = [x / 1e3 for x in (D.MED_T, D.MIN_T, D.MAX_T)]
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'AA05_glide_path')
assert D.BIGY_N == [2022] and round(D.MW_N * 100) == 37 and round(D.MW_T * 100) == 64
C.make(out,
       "Nora cut stocks from 80% to 20% as she saved.",
       f"Theo did the reverse. He ended ahead in {D.THEO_WINS} of {D.NS}.", THEO,
       ("Each saved \\$10K a year for 40 years, after inflation.",
        "Stocks: S&P 500 with dividends. Bonds: 10-year Treasuries.",
        "Overlapping 40-year stretches, starts 1928 to 1986.",
        "Bars: savings at the end. Typical = median.",
        "Best and worst: each saver\u2019s own stretch."),
       [("Typical", None), ("Worst", None), ("Best", None)],
       [(n, NORA, ["sad", "cheer", "sad"]), (t, THEO, ["cheer", "sad", "cheer"])],
       [("Nora: 80% stocks down to 20%", NORA), ("Theo: 20% stocks up to 80%", THEO)],
       [(f"Weighted by balance, Nora held {D.MW_N * 100:.0f}% stocks, Theo {D.MW_T * 100:.0f}%.", NORA),
        (f"Theo\u2019s catch: a 20%+ loss year in his last 5 years in {D.BIG_T} of {D.NS} (Nora: {D.BIG_N}).", THEO)],
       "The order wasn\u2019t the edge. The money in stocks was.",
       money, T=16.0, seed=1224, vmax=2900, base=810, legend_y=1252, sub_gap=40, bulb_y=612, last_y=500, t0=-0.15,
       head1_col=NORA, source_dy=110, vfp=C.HAND2, bulb_fp=C.HAND2, bw_frac=0.5, pair_sep=1.75, lab_w=1.6, vsize=30,
       source="Source: Damodaran (NYU Stern) S&P 500, 10-year Treasuries, CPI, 1928 to 2025.")
