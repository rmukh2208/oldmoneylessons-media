"""Famous Investors No. 03 Reel (Dec 25 idea lab): Harry Browne's Permanent Portfolio (Pia) vs a 60/40 mix (Cole), 1972 to 2025,
after inflation. Browne's mix never lost money over any 5-year stretch; the 60/40 ended ahead over 20 years in 34 of 35.
Chalk stick-figure style (chalk_signal). Every number from fi03_data."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_signal as C
import fi03_data as D
PIA = "#F5A65B"; COLE = "#6EC1FF"
assert D.P5_LOST == 0 and D.N5 == 50 and D.C5_LOST == 4 and D.C20_AHEAD == 34 and D.N20 == 35
assert D.C5_LOST_STARTS == [1972, 1973, 1974, 1977]
money = lambda v: f"\\${v:.1f}K"    # v in $ thousands
pia = [10 * x for x in (D.W5_P, D.W20_P, D.M20_P)]; cole = [10 * x for x in (D.W5_C, D.W20_C, D.M20_C)]
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'FI03_permanent_portfolio')
C.make(out,
       "Harry Browne\u2019s mix: no 5-year loss since 1972.",
       f"A 60/40 beat it over 20 years, {D.C20_AHEAD} of {D.N20} times.", COLE,
       ("Pia: Browne\u2019s mix, 25% each in stocks, bonds, cash and gold.",
        "Cole: 60% stocks, 40% bonds. Both reset every year.",
        "S&P 500, 10-year Treasuries, T-bills, gold. After inflation.",
        "Overlapping stretches, 1972 to 2025.",
        "Bars: what \\$10K became. Typical = median. Worst: each one\u2019s own."),
       [("Worst", "5 years"), ("Worst", "20 years"), ("Typical", "20 years")],
       [(pia, PIA, ["cheer", "sad", "sad"]), (cole, COLE, ["sad", "cheer", "cheer"])],
       [("Pia: Browne\u2019s mix", PIA), ("Cole: 60/40", COLE)],
       [(f"Pia lost money in {D.P5_LOST} of {D.N5} five-year stretches.", PIA),
        (f"Cole lost in {D.C5_LOST}, all starting 1972 to 1977.", COLE)],
       "Smoother over 5 years. Behind over 20.",
       money, T=16.0, seed=1225, vmax=37, base=838, legend_y=1252, sub_gap=40, bulb_y=626, last_y=510, t0=-0.15,
       head1_col=PIA, source_dy=132, lb_gap=84, vfp=C.HAND2, bulb_fp=C.HAND2, bw_frac=0.5, pair_sep=1.95, lab_w=1.6, vsize=30,
       source="Source: Damodaran (NYU Stern) returns and CPI, 1972 to 2025.")
