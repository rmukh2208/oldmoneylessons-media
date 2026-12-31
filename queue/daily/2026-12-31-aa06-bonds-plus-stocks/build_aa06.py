"""Asset Allocation No. 06 Reel (Dec 31 idea lab): Burt holds only 10-year Treasuries, Opal holds 20% S&P 500 stocks and 80% Treasuries.
After inflation, Opal's mix lost buying power in fewer 10-year stretches (17 vs 33 of 89) and no 30-year stretch (0 vs 23 of 69),
with the same worst single year (2022). Chalk stick-figure style (chalk_signal). Every number from aa06_data."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_signal as C
import aa06_data as D
BURT = "#F5A65B"; OPAL = "#6EC1FF"
Kd = lambda v: f"\\${v / 1000:.1f}K"
L = D.LOSS
assert L['opal', 10] < L['burt', 10] and L['opal', 30] < L['burt', 30] and D.OPAL_ONLY10 == 0
assert D.WORSTYR['burt'][1] == D.WORSTYR['opal'][1]
wy = D.WORSTYR['burt'][1]; wpct = round(-100 * D.WORSTYR['burt'][0]); assert wpct == round(-100 * D.WORSTYR['opal'][0])
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'AA06_bonds_plus_stocks')
C.make(out,
       f"Burt's \\$10K in bonds, {D.W30} to {D.W30 + 29}: {Kd(D.BURT_W)} after inflation.",
       f"Opal's \\$10K with 20% in stocks, same 30 years: {Kd(D.OPAL_W)}.", OPAL,
       ("Bonds: 10-year Treasuries. Stocks: S&P 500. Reset every year.",
        "Bars: stretches that lost buying power after inflation.",
        f"1928 to 2025. {D.W30} was Burt's worst 30-year start.",
        "Burt and Opal are made up; the returns are real."),
       [("Held 10 years", f"of {D.N10} stretches"), ("Held 30 years", f"of {D.N30} stretches")],
       [([L['burt', 10], L['burt', 30]], BURT, ["sad", "sad"]), ([L['opal', 10], L['opal', 30]], OPAL, ["cheer", "cheer"])],
       [("Burt: only bonds", BURT), ("Opal: 20% stocks, 80% bonds", OPAL)],
       [(f"Same worst year for both: {wy}, down {wpct}% after inflation.", C.INK),
        (f"The stock slice cut losing 10-year stretches from {L['burt', 10]} to {L['opal', 10]}.", C.INK)],
       "The risk bonds hid: inflation.",
       lambda v: f"{v:.0f}", T=16.0, seed=1231, vmax=36, S=4.5, base=845, legend_y=1290, sub_gap=37, bulb_y=632, last_y=518, t0=-0.15,
       head1_col=BURT, source_dy=135, vfp=C.HAND2, bulb_fp=C.HAND2, bw_frac=0.5, pair_sep=1.9, lab_w=1.6, vsize=40, lb_gap=84,
       send="Send this to someone who thinks bonds never lose.",
       source="Source: Damodaran (NYU Stern), 10-year Treasuries, S&P 500, CPI.")
