"""Famous Investors No. 04 Reel (Jan 1, 2027 idea lab): Peter Lynch's '13 minutes a year on economics'.
Jill holds U.S. stocks every year; Otto knows in advance the 18 years (1930 to 2025) the U.S. economy shrank and holds
T-bills in those years. After inflation Jill's $10K became $4.65M, Otto's $1.02M: stocks rose in 13 of the 18 shrinking years.
Chalk stick-figure style (chalk_signal). Every number from fi04_data."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_signal as C
import fi04_data as D
JILL = "#6EC1FF"; OTTO = "#F5A65B"; UP = "#5FE08A"; DN = "#FF6B5E"
Md = lambda v: f"\\${v / 1e6:.2f}M"
N = D.N_SHRANK; UPN = D.UP_REAL_IN_SHRANK; DNN = N - UPN
assert len(D.TB_WIN_YEARS) == N - D.BEAT_TB_IN_SHRANK and D.JILL > D.OTTO and UPN == D.UP_IN_SHRANK == D.BEAT_TB_IN_SHRANK and D.OTTO_AHEAD30 == 0
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'FI04_lynch_economy')
C.make(out,
       f"Jill ignored the economy: {Md(D.JILL)}.",
       f"Otto saw every shrinking year coming: {Md(D.OTTO)}.", OTTO,
       (f"\\$10K in the S&P 500, {D.Y[0]} to {D.Y[-1]}, after inflation.",
        f"Otto sat in 3-month T-bills in the {N} years the economy shrank.",
        f"Bars: which did better in those {N} years, after inflation.",
        "Jill and Otto are made up; the returns are real.",
        "No taxes or fees."),
       [("Stocks did better", "Otto fell behind"), ("T-bills did better", "Otto gained")],
       [([D.BEAT_TB_IN_SHRANK, N - D.BEAT_TB_IN_SHRANK], [JILL, OTTO], ["cheer", "cheer"])],
       [],
       [('Peter Lynch: "If you spend 13 minutes a year', C.INK),
        ('on economics, you\'ve wasted 10 minutes."', C.INK)],
       "Knowing the economy wasn't knowing stocks.",
       lambda v: f"{v:.0f} of {N}", T=16.0, seed=101, vmax=14, S=17, base=878, legend_y=1300, sub_gap=37, bulb_y=634, last_y=510, t0=-0.15,
       head1_col=JILL, source_dy=130, vfp=C.HAND2, bulb_fp=C.HAND2, bw_frac=0.42, pair_sep=1.0, lab_w=1.8, vsize=44, lb_gap=80,
       group_cols=[JILL, OTTO],
       send="Send this to someone who times stocks by the economy.",
       source="Source: Damodaran (NYU Stern), S&P 500, T-bills, CPI; BEA real GDP.")
