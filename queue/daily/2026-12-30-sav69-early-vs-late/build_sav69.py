"""Market History saver Reel (Dec 30 idea lab): Ada starts saving $10K a year in 1969, into a losing decade; Rex in 1982, into a boom.
After 30 years (S&P 500, after inflation) Ada has $1.97M, Rex $831K, though Rex's stocks earned more a year (7.7% vs 7.0%).
Base rate: in 73% of all pairs of 30-year savers since 1928, the one with the better first 10 years ended with less.
Chalk stick-figure style (chalk_signal). Every number from sav69_data."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_signal as C
import sav69_data as D
ADA = "#6EC1FF"; REX = "#F5A65B"
K = lambda v: v / 1000
M = lambda v: f"\\${v / 1e6:.2f}M" if v >= 1e6 else f"\\${v / 1000:.0f}K"
P1 = lambda v: f"{v * 100:.1f}%"
assert D.F10[D.A] < 0 and D.F10[D.R] > 0.1 and D.AVG[D.R] > D.AVG[D.A] and D.END[D.A] > D.END[D.R]
pct = round(100 * D.F10_LESS / D.NP)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'SAV69_early_vs_late')
C.make(out,
       f"Ada started in {D.A}, into a slump: {M(D.END[D.A])} by {D.A_LAST}.",
       f"Rex started in {D.R}, into a boom: {M(D.END[D.R])} by {D.R_LAST}.", REX,
       ("Each put \\$10K a year into the S&P 500 for 30 years.",
        "Amounts after inflation, dividends reinvested.",
        f"Rex's stocks earned more a year: {P1(D.AVG[D.R])} vs {P1(D.AVG[D.A])}.",
        "Ada and Rex are made up, picked for contrast."),
       [("After 10 years", None), ("After 20 years", None), ("After 30 years", None)],
       [([K(x) for x in D.A_BAL], ADA, ["sad", "sad", "cheer"]), ([K(x) for x in D.R_BAL], REX, ["cheer", "cheer", "sad"])],
       [(f"Ada: started in {D.A}", ADA), (f"Rex: started in {D.R}", REX)],
       [(f"Of 30-year savers starting 1928 to 1996, in {pct}% of pairs,", C.INK),
        ("the one with the better first 10 years ended with less money.", C.INK)],
       "A late slump hurt more than an early one.",
       lambda v: f"\\${v / 1000:.2f}M" if v >= 1000 else f"\\${v:.0f}K", T=16.0, seed=1230, vmax=2050, S=0.088, base=860, legend_y=1300, sub_gap=37, bulb_y=614, last_y=508, t0=-0.15,
       head1_col=ADA, source_dy=150, vfp=C.HAND2, bulb_fp=C.HAND2, bw_frac=0.5, pair_sep=1.9, lab_w=1.6, vsize=36, lb_gap=84,
       send="Send this to someone who just started saving.",
       source="Source: Damodaran (NYU Stern) S&P 500 with dividends, CPI, 1928 to 2025."
)
