"""Population Trends No. 03 Reel (Dec 19 idea lab): Dee claims Social Security at 62, Vic waits to 70.
Total checks by age at death vs the SSA 2023 period life table. Chalk stick-figure style (chalk_signal)."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_signal as C
import pt03_data as D
DEE = "#F5A65B"; VIC = "#6EC1FF"
k = lambda v: v / 1000
dee = [k(v) for v in D.T_DEE]; vic = [k(v) for v in D.T_VIC]
pd = ["cheer" if a > b else "sad" for a, b in zip(dee, vic)]
pv = ["cheer" if b > a else "sad" for a, b in zip(dee, vic)]
assert 80 < D.BE < 81 and pd == ["cheer", "cheer", "sad", "sad"]
men, wom = D.alive(D.M, D.BE), D.alive(D.F, D.BE)
m10, w10 = round(men * 10), round(wom * 10)
assert (m10, w10) == (6, 7) and round(D.alive(D.M, 80) * 10) == 6 and round(D.alive(D.F, 80) * 10) == 7
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'PT03_claim_62_vs_70')
C.make(out,
       "Dee took Social Security at 62. Vic waited until 70.",
       "Vic's total pulled ahead just after age 80.", VIC,
       ("Bars: total checks collected if both die at the same age.",
        f"Same \\${D.FULL:,.0f} benefit at 67, today's dollars, no interest earned.", ""),
       [(f"Lives to {a}", None) for a in D.AGES],
       [(dee, DEE, pd), (vic, VIC, pv)],
       [(f"Dee: claims at 62, \\${D.DEE:,.0f} a month", DEE), (f"Vic: claims at 70, \\${D.VIC:,.0f} a month", VIC)],
       [(f"Of people who reach 62, about {m10} in 10 men", C.INK),
        (f"and {w10} in 10 women live past 80.", C.INK)],
       "With no investment return, claiming at 62 paid more\nin total only if death came before about 80.",
       lambda v: f"\\${v:,.0f}K", T=16.0, seed=1219, S=0.38, base=860, sub_gap=40, bulb_y=694, last_y=556, t0=-0.15, legend_y=1318,
       head1_col=None, vfp=C.HAND2, bw_frac=0.62, pair_sep=1.62, lab_w=1.45, vsize=30,
       source="Source: SSA 2023 period life table; SSA benefit rules (full age 67).",
       send="Send this to someone planning for retirement.")
