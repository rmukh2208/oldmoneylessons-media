"""Early Retirement (FIRE) No. 04 Reel (Dec 14 idea lab): same 30-year return, opposite outcomes (sequence of returns). Chalk stick-figure style."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_signal as C
import fire04_data as D
def money(v):
    if v <= 0: return "\\$0"
    return f"\\${v * 1000:.0f}K" if v < 1 else f"\\${v:.2f}M"
r = round(D.CV * 100, 1)
out = sys.argv[1] if len(sys.argv) > 1 else 'FIRE04_same_return'
C.make(out,
       f"Vera and Hugo both earned {r:g}% a year.",
       "Only Vera ran out of money.", C.BAD,
       ("\\$1M each: 60% S&P 500, 40% 10-year Treasuries.",
        "Both spent \\$40K a year, raised with inflation.",
        f"{r:g}% = their 30-year compounded return, after inflation.",
        "Bars: money left, after inflation.", ""),
       [(f"After {y} years", None) for y in D.CHECK],
       [(D.BARS_V, C.BAD, "sad"), (D.BARS_H, C.GOOD, "cheer")],
       [(f"Vera: retired in {D.VERA}", C.BAD), (f"Hugo: retired in {D.HUGO}", C.GOOD)],
       [(f"Vera's first 10 years: {D.F10V * 100:.1f}% a year.", C.BAD),
        (f"Hugo's first 10 years: +{D.F10H * 100:.1f}% a year.", C.GOOD)],
       f"The {D.N_OUT} of {D.NSTART} that ran out all began with a losing decade.",
       money, T=16.0, seed=1214, vmax=2.75, base=820, legend_y=1256, sub_gap=42, bulb_y=616, last_y=510, t0=-0.15,
       vfp=C.HAND2, source="Source: Damodaran (NYU Stern) S&P 500, 10-year Treasuries, CPI, 1928 to 2025.",
       send="Send this to someone a few years from retiring.")
