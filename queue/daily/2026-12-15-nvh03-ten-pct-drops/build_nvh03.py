"""News vs. History No. 03 Reel (Dec 15 idea lab): a 10%+ drop came in 57 of 99 years; most still ended up. Chalk stick-figure style."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_signal as C
import nvh_data as D
pct = lambda x: f"{abs(x) * 100:.1f}%"
out = sys.argv[1] if len(sys.argv) > 1 else 'NVH03_ten_pct_drops'
C.make(out,
       f"U.S. stocks dropped 10%+ during {D.N10} of {D.N_YEARS} years.",
       f"{D.UP[0]} of those years still ended up.", C.GOOD,
       (f"This fall the S&P 500 fell {pct(D.SP_DROP)} (Oct 6 to Nov 20, price only).",
        f"History: all U.S. stocks with dividends, {D.Y0} to {D.Y1}.",
        "Drop = biggest fall from a high during the year.",
        ""),
       [(f"{int(th * 100)}%+ drop", None) for th in D.THS],
       [(D.UP, C.GOOD, "cheer"), (D.DOWN, C.BAD, "sad")],
       [("Years that still ended up", C.GOOD), ("Years that ended down", C.BAD)],
       [(f"10%+ drops: {D.UP[0]} of {D.N10} years ended up.", C.GOOD),
        (f"20%+ drops: {D.DOWN[1]} of {D.UP[1] + D.DOWN[1]} ended down.", C.BAD)],
       "A 10%+ drop happened in most years.",
       lambda v: f"{v:.0f}", T=16.0, seed=1215, S=230.0 / max(D.UP + D.DOWN), base=770, legend_y=1268, sub_gap=42,
       bulb_y=612, last_y=508, t0=-0.15, vfp=C.HAND2,
       source="Sources: Ken French Data Library (CRSP), FRED S&P 500.",
       send="Send this to someone who checks their account every day.")
