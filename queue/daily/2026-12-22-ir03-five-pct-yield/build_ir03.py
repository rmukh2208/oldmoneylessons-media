"""Interest Rates No. 03 Reel (Dec 22 idea lab): Ned (Aug 1967) and Lou (Mar 2002) both bought 10-year Treasuries yielding 5.28%.
Inflation over the next 10 years: 6.2% a year for Ned, 2.5% for Lou. Chalk stick-figure style (chalk_signal). Every number from ir03_data."""
import sys, os, calendar
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_signal as C
import ir03_data as D
NED = "#6EC1FF"; LOU = "#F5A65B"
n, l = D.NED, D.LOU
assert abs(n[1] - l[1]) < 1e-9 and n[3] < 0 < l[3]
mon = lambda m: f"{calendar.month_abbr[int(m[5:])]} {m[:4]}"
Yd = f"{n[1]:.1f}%"
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'IR03_five_pct_yield')
C.make(out,
       f"Ned and Lou both locked in {Yd} for 10 years.",
       "Only Lou beat inflation.", LOU,
       ("10-year U.S. Treasury bonds, same yield, held 10 years.",
        f"Ned bought in {mon(n[0])}. Lou bought in {mon(l[0])}.",
        "Bars: % a year over each bond's 10 years."),
       [("Ned", f"bought {n[0][:4]}"), ("Lou", f"bought {l[0][:4]}")],
       [([n[1], l[1]], C.GOOD, ["sad", "cheer"]), ([n[2], l[2]], C.BAD, "sad")],
       [("Interest the bond paid", C.GOOD), ("Prices rose (inflation)", C.BAD)],
       [(f"Since 1953, bought at {D.LO:g}% to {D.HI:g}%:", C.INK),
        (f"beat inflation in {D.BEAT} of {D.NB} months.", C.GOOD),
        (f"All {D.LOST} that lost were bought {D.LOSE_Y0} to {D.LOSE_Y1}.", C.BAD)],
       "The yield is fixed. Inflation isn't.",
       lambda v: f"{v:.1f}%", T=16.0, seed=1222, vmax=12, base=920, legend_y=1350, sub_gap=38, bulb_y=722, last_y=530, t0=-0.15,
       source_dy=118, vfp=C.HAND2, bulb_fp=C.HAND2, bw_frac=0.5, pair_sep=1.6, lab_w=1.6, vsize=40, group_cols=[NED, LOU],
       source="Source: FRED 10-year Treasury yield (GS10), BLS CPI-U, 1953 to 2026."
)
