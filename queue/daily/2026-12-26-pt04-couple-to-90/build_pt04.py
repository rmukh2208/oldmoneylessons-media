"""Population Trends No. 04 Reel (Dec 26 idea lab): Len and Iris, both 65. Chance each is alive at 85, 90, 95 vs the chance
at least one of them is (SSA 2023 period life table, deaths treated as independent). Chalk stick-figure style (chalk_signal).
Every number from pt04_data."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_signal as C
import pt04_data as D
LEN = "#6EC1FF"; IRIS = "#F5A65B"; BOTHC = C.GOOD
A = D.AGES
assert round(D.EITHER[90]) == 51 and round(D.MAN[90]) == 24 and round(D.WOMAN[90]) == 35 and D.MED_MAN == 84 and 49 < D.EITHER[90] < 52 and D.pm(83) > 0.5 > D.pm(84) and D.MED_WOMAN == 87 and D.pf(86) > 0.5 > D.pf(87)
pct = lambda v: f"{v:.0f}%"
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'PT04_couple_to_90')
C.make(out,
       "Len and Iris are both 65.",
       "About half the time, at least one of them reaches 90.", BOTHC,
       ("Chance of still being alive at 85, 90 and 95.",
        "U.S. death rates in 2023, SSA life table."),
       [(f"At {a}", None) for a in A],
       [([D.MAN[a] for a in A], LEN, "cheer"), ([D.WOMAN[a] for a in A], IRIS, "cheer"), ([D.EITHER[a] for a in A], BOTHC, "cheer")],
       [("Just Len", LEN), ("Just Iris", IRIS), ("At least one of them", BOTHC)],
       [(f"About half of men who reach 65 die before {D.MED_MAN}.", LEN),
        (f"About half of women who reach 65 die before {D.MED_WOMAN}.", IRIS)],
       "A couple\u2019s money may need to last the longer life.",
       pct, T=16.0, seed=1226, vmax=80, S=3.4, base=800, legend_y=1372, sub_gap=40, bulb_y=615, last_y=505, t0=-0.15,
       source_dy=80, vfp=C.HAND2, bulb_fp=C.HAND2, bw_frac=0.8, pair_sep=1.12, lab_w=1.3, vsize=30,
       source="Source: SSA Office of the Chief Actuary, 2023 period life table.")
