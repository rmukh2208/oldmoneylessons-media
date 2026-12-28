"""Early Retirement (FIRE) No. 06 Reel (Dec 28 idea lab): Mona starts at $50K with two-way guardrails, Ezra spends a fixed $40K.
Mona never ran out and spent more in total in 47 of 59 forty-year retirements; the cost was lean years (median leanest year $30K, $17K at worst).
Chalk stick-figure style (chalk_signal). Every number from fire06_data."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_signal as C
import fire06_data as D
MONA = "#6EC1FF"; EZRA = "#F5A65B"
K = lambda v: v * D.START / 1000
M = lambda v: f"\\${v:.2f}M"
assert D.MONA_OUT == 0 and D.EZRA_OUT == 9 and D.NS == 59
m = [K(x) for x in D.BARS_M]; e = [K(x) for x in D.BARS_E]
assert round(m[0]) == 50 and all(round(x) == 40 for x in e)
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'FIRE06_guardrails')
C.make(out,
       f"Mona started at \\$50K with guardrails: {M(D.MED_TOT_M)}.",
       f"Ezra kept a fixed \\$40K: {M(D.MED_TOT_E)}, out in {D.EZRA_OUT} of {D.NS}.", EZRA,
       ("Typical total spent over 40 years, after inflation.",
        "\\$1M each: 60% S&P 500, 40% 10-year Treasuries.",
        f"Every 40-year start from 1928 to 1986 ({D.NS} in all).",
        "Mona: cut 10% when spending tops 6% of her balance,",
        "raise 10% under 4%, so her budget moves with her balance.",
        "Bars: typical spending in years 1 and 20, and in the leanest year.",
        "Mona and Ezra are made up; the returns are real."),
       [("Year 1", None), ("Year 20", None), ("Leanest year", f"Ezra: \\$0 in {D.EZRA_OUT} of {D.NS}")],
       [(m, MONA, ["cheer", "cheer", "sad"]), (e, EZRA, ["cheer", "cheer", "flat"])],
       [("Mona: guardrails from \\$50K", MONA), ("Ezra: fixed \\$40K", EZRA)],
       [(f"Ezra ran out of money in {D.EZRA_OUT} of {D.NS}.", EZRA),
        (f"Mona spent more in total in {D.MORE} of {D.NS}.", MONA)],
       f"The cost: lean years, down to \\${K(D.MIN_LOW_M):.0f}K a year at worst.",
       lambda v: f"\\${v:.1f}K" if abs(v - round(v)) >= 0.05 else f"\\${v:.0f}K", T=16.0, seed=1228, vmax=190, base=860, legend_y=1190, sub_gap=37, bulb_y=614, last_y=508, t0=-0.15,
       head1_col=MONA, last_col=MONA, source_dy=150, vfp=C.HAND2, bulb_fp=C.HAND2, bw_frac=0.5, pair_sep=1.9, lab_w=1.6, vsize=36, lb_gap=84,
       send="Send this to a friend who talks about the 4% rule.",
       source="Source: Damodaran (NYU Stern) S&P 500, 10-year Treasuries, CPI, 1928 to 2025."
)
