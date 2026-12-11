"""Famous Investors No. 02 Reel (Dec 11 idea lab): Buffett's 90/10 instruction vs a 60/40 in 30-year retirements. Chalk stick-figure style."""
import sys, os
sys.path.insert(0, '/home/claude/v2'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chalk_pairs as C
from fi02_data import table, worst_year, N
RATES = (0.04, 0.045, 0.05)
T = {w: table(30, w) for w in RATES}
P = T[0.04]['90/10']['periods']
f90 = [T[w]['90/10']['fails'] for w in RATES]; f60 = [T[w]['60/40']['fails'] for w in RATES]
assert all(a < b for a, b in zip(f90, f60)), (f90, f60)
wy90, wr90 = worst_year('90/10'); wy60, wr60 = worst_year('60/40')
L90, L60 = round(-wr90 * 100), round(-wr60 * 100)
short = {n: [(table(n, w)['90/10']['fails'], table(n, w)['60/40']['fails']) for w in RATES] for n in (20, 25)}
assert all(b <= a for v in short.values() for a, b in v), short
print('short', short)
print('fails90', f90, 'fails60', f60, 'periods', P, 'worst', wy90, L90, wy60, L60)
BUF = C.SUN; CLS = "#8FB8FF"
out = sys.argv[1] if len(sys.argv) > 1 else 'FI02_buffett_90_10'
C.make(out,
       "Over 30 years, Buffett's 90% stocks plan",
       "ran out of money less often than a 60/40.", C.INK,
       (f"Times \\$1M ran out in {P} thirty-year retirements, 1928 to 2025.",
        "Spending a fixed share of the start, raised with inflation."),
       [(f"Spending {w * 100:g}%", None) for w in RATES],
       [(f90, BUF, "cheer"), (f60, CLS, "sad")],
       [("Buffett: 90% S&P 500, 10% T-bills", BUF), ("60/40: 60% S&P 500, 40% 10-year Treasuries", CLS)],
       [(f"Worst year: Buffett's mix lost {L90}%,", BUF), (f"the 60/40 lost {L60}%. Both after inflation.", CLS)],
       "Over 20 to 25 years, the 60/40 ran out as often or less.",
       lambda v: f"{v:.0f}", T=16.0, seed=1211, vmax=24, t0=-0.15,
       send="Send this to a friend who swears by 60/40.", head1_col=BUF)
