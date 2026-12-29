"""Retirement timing Reel (Dec 29 idea lab): Glen retired in 1937 and lost 23% in year one, Bess retired in 1965 and gained 6%.
Same $1M 60/40, $40K a year plan. Glen had $326K left after 30 years; Bess ran out in 1992. Of 21 retirements since 1928 that lost money
in year one, 19 lasted 30 years. Chalk stick-figure style (chalk_signal). Every number from ret37_data."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_signal as C
import ret37_data as D
GLEN = "#6EC1FF"; BESS = "#F5A65B"
K = lambda v: v * D.START / 1000
P = lambda v: f"{abs(v) * 100:.0f}%"
assert D.G['out'] is None and D.B_OUT == 1992 and len(D.NEG) == 21 and D.NEG_LASTED == 19
g = [K(x) for x in D.G_BAL]; b = [K(x) for x in D.B_BAL]
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'RET37_crash_vs_calm')
C.make(out,
       f"Glen retired into a {P(D.G1)} loss in 1937: \\${K(D.G['end']):.0f}K left at year 30.",
       f"Bess retired into a {P(D.B1)} gain in 1965: broke in {D.B_OUT}.", BESS,
       ("Year-one returns and balances are after inflation.",
        "\\$1M each: 60% S&P 500, 40% 10-year Treasuries.",
        "Both spend \\$40K a year, raised with inflation.",
        "Glen and Bess are made up; the returns are real."),
       [("After 1 year", None), ("After 10 years", None), ("After 30 years", f"Bess: ran out in {D.B_OUT}")],
       [(g, GLEN, ["sad", "sad", "cheer"]), (b, BESS, ["cheer", "sad", "sad"])],
       [("Glen: retired in 1937", GLEN), ("Bess: retired in 1965", BESS)],
       [(f"{len(D.NEG)} of {D.NS} thirty-year retirements since 1928 lost money", C.INK),
        (f"in year one, and {D.NEG_LASTED} of those {len(D.NEG)} lasted all 30 years.", C.INK)],
       f"Glen was ahead for good from year {D.AHEAD_FOR_GOOD_N} on.",
       lambda v: f"\\${v / 1000:.2f}M" if v >= 1000 else (f"\\${v:.0f}K" if v > 0 else "\\$0"), T=16.0, seed=1229, vmax=1050, S=0.17, base=860, legend_y=1300, sub_gap=37, bulb_y=614, last_y=508, t0=-0.15,
       head1_col=GLEN, last_col=GLEN, source_dy=150, vfp=C.HAND2, bulb_fp=C.HAND2, bw_frac=0.5, pair_sep=1.9, lab_w=1.6, vsize=36, lb_gap=84,
       send="Send this to someone who just retired.",
       source="Source: Damodaran (NYU Stern) S&P 500, 10-year Treasuries, CPI, 1928 to 2025."
)
