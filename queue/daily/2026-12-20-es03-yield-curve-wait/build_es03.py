"""Economic Signals No. 03 Reel (Dec 20 idea lab): Ivy and Jo both sell stocks at each new yield curve inversion since 1966;
Ivy goes back in after 17 months, Jo after 24. Hal holds. Chalk stick-figure style (chalk_signal). Numbers from es03_data."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_signal as C
import es03_data as D
IVY = "#6EC1FF"; HAL = "#C9A0FF"; JO = "#F5A65B"
k = lambda v: v / 1000
vals = [k(D.IVY), k(D.HAL), k(D.JO)]
assert D.NARROW == 7 and D.IVY > D.HAL > D.JO and (D.BEST_N, D.WORST_N) == (D.IVY_N, D.JO_N) and len(D.SIG) == 8
ratio = D.IVY / D.JO; assert round(ratio, 1) == 2.7
gap = D.JO_N - D.IVY_N
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ES03_yield_curve_wait')
C.make(out,
       f"Ivy and Jo sold stocks at {len(D.SIG)} yield curve inversions.",
       f"Ivy bought back {gap} months sooner: {ratio:.1f}x as much money.", IVY,
       ("Inversion: 10-year Treasury rate below the 3-month rate.",
        f"Bars: \\${D.AMT/1000:.0f}K from 1966, after inflation, no taxes or fees.", ""),
       [("Ivy", None), ("Hal", None), ("Jo", None)],
       [(vals, [IVY, HAL, JO], ["cheer", "cheer", "sad"])],
       [(f"Ivy: T-bills for {D.IVY_N} months, then stocks", IVY), ("Hal: held stocks the whole time", HAL),
        (f"Jo: T-bills for {D.JO_N} months, then stocks", JO)],
       [(f"Waits of 1 to 36 months: {D.BEAT} beat Hal ({D.NARROW} by under 4%),", C.INK),
        (f"{D.TRAIL} trailed. Ivy had the best wait, Jo the worst.", C.INK)],
       "One setting decided who came out ahead.",
       lambda v: f"\\${v:,.0f}K", T=16.0, seed=1220, S=0.18, base=860, sub_gap=38, bulb_y=672, last_y=548, t0=-0.15, legend_y=1318,
       head1_col=None, vfp=C.HAND2, bw_frac=0.5, pair_sep=1.0, lab_w=1.6, vsize=34, bulb_fp=C.HAND2, source_dy=100,
       source="Source: FRED (GS10, TB3MS, CPI-U); Ken French data library (CRSP).",
       send="Send this to someone who watches the yield curve.")
