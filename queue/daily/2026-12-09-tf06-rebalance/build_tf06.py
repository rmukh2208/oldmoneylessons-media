"""True or False No. 06 Reel: a 60/40 mix left alone vs reset every year (Dec 9 idea lab). Chalk stick-figure style."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_pairs as C
from tf06_data import H
hs = [H[n] for n in (20, 30, 40)]
more = [100 * h['more'] / h['periods'] for h in hs]
worse = [100 * h['worse'] / h['periods'] for h in hs]
h20 = H[20]
drift = round(h20['share_med'] * 100)
print('more%', [round(v, 1) for v in more], 'worse%', [round(v, 1) for v in worse], 'drift20', drift)
out = sys.argv[1] if len(sys.argv) > 1 else 'TF06_rebalance'
C.make(out,
       "Left a 60/40 mix alone for 20 years?",
       f"It ended with more in only {h20['more']} of {h20['periods']} periods.", C.BAD,
       ("60/40 = 60% S&P 500 stocks, 40% 10-year Treasuries.", "Never touched vs. reset to 60/40 each year. 1928 to 2025, after inflation."),
       [(f"{h['n']} years", f"{h['periods']} periods") for h in hs],
       [(more, C.GOOD, "cheer"), (worse, C.BAD, "sad")],
       [("Left alone, ended with more money", C.GOOD), ("Left alone, deeper worst-year loss in last 10 years", C.BAD)],
       [("Never adjusted, a 60/40 mix became", C.INK), (f"about {drift}% stocks in a typical 20 years.", C.BAD)],
       "Over 30+ years it usually did end with more.",
       lambda v: f"{v:.0f}%", T=18.5, seed=209, vmax=120)
