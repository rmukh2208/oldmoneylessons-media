"""True or False No. 08 Reel (Dec 23 idea lab): in years U.S. prices rose 5%+, stocks lost to inflation in 12 of 19;
held 15 years from the same starts, they beat it in 17 of 17. Chalk stick-figure style (chalk_signal). Every number from tf08_data."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_signal as C
import tf08_data as D
H = D.HORIZ; TAB = D.TAB
assert H == [1, 5, 10, 15] and TAB[15][0] == TAB[15][1]
vals = [TAB[L][1] / TAB[L][0] * 100 for L in H]
lab = {round(v, 6): f"{TAB[L][1]} of {TAB[L][0]} beat" for v, L in zip(vals, H)}
assert len(lab) == 4
cols = [C.GOOD if v > 50 else C.BAD for v in vals]
poses = ["cheer" if v > 50 else "sad" for v in vals]
n1, b1 = TAB[1][0], TAB[1][1]
pct = round(D.THR * 100)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'TF08_stocks_vs_inflation')
C.make(out,
       f"Years prices rose {pct}%+: stocks lost to inflation {n1 - b1} of {n1}.",
       f"Held 15 years: beat inflation {TAB[15][1]} of {TAB[15][0]}.", C.GOOD,
       ("U.S. stocks after inflation, dividends reinvested.",
        f"Each hold starts Jan 1 of a year prices went on to rise {pct}%+.",
        "Bars: share of holds that beat inflation."),
       [("1 year", None), ("5 years", None), ("10 years", None), ("15 years", None)],
       [(vals, cols, poses)],
       [("Most beat inflation", C.GOOD), ("Most lost to inflation", C.BAD)],
       [(f"Typical {pct}%+ year: {D.MED1 * 100:+.0f}%, after inflation.", C.BAD),
        (f"Typical 15-year hold: {D.MED15 * 100:+.1f}% a year, after inflation.", C.GOOD)],
       "The longer the hold, the better stocks kept up.",
       lambda v: lab[round(v, 6)], T=16.0, seed=1223, vmax=100, S=2.4, base=855, legend_y=1330, sub_gap=38, bulb_y=655, last_y=532, t0=-0.15,
       head1_col=C.BAD, vfp=C.HAND2, bulb_fp=C.HAND2, bw_frac=0.62, pair_sep=1.38, lab_w=1.5, vsize=30, source_dy=104,
       source="Source: Ken French Data Library (CRSP), BLS CPI-U, 1927 to 2025.")
