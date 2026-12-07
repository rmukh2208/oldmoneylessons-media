"""Early Retirement (FIRE) No. 03: Cara keeps a 2-year cash cushion in 3-month T-bills, Nate doesn't.
$1M, 60% S&P 500 / 40% 10-year Treasuries rebalanced yearly, $40K a year after inflation, every 40-year retirement 1928-2025.
Payoff-first 4-beat Reel (simple4). All numbers computed here."""
import statistics as st, json, sys
exec(open('/home/claude/v2/fire03_research.py').read().split('if __name__')[0])
starts, P, C = results(40)
n = len(starts)
medP = st.median(P[s][-1] for s in starts); medC = st.median(C[s][-1] for s in starts)
outP = [s for s in starts if ro(P[s])]; outC = [s for s in starts if ro(C[s])]
less = sum(C[s][-1] < P[s][-1] for s in starts)
saved = [s for s in outP if s not in outC]; newly = [s for s in outC if s not in outP]
longer = sum(1 for s in outP if ro(C[s]) is None or ro(C[s]) > ro(P[s]))
more = sum(C[s][-1] > P[s][-1] for s in starts)
assert more == 0 and longer == 0 and not saved
facts = dict(more=more, n=n, medP=medP, medC=medC, outP=outP, outC=outC, less=less, saved=saved, newly=newly, longer=longer, delays={s: (ro(P[s]), ro(C[s])) for s in outP})
print(json.dumps(facts))
if "--facts" in sys.argv: sys.exit()
import simple4
from duo import km, A_C, B_C
SRC = "Damodaran (NYU Stern) S&P 500, T-bill and 10-year Treasury returns; BLS CPI"
K = lambda v: km(v).replace("$", "\\$")
simple4.make("REEL_FIRE03_PF", SRC, "Her cash cushion\nleft her with less.", A_C,
    "Cara keeps 2 years\nof spending in T-bills.", "Nate keeps it all in\n60% stocks, 40% bonds.", ("Cara", "Nate"), (medC, medP),
    "\\$1M each, \\$40K a year. Typical left after 40 years:",
    [(f"Less left in {less} of {n} retirements.", A_C), (f"Ran out in {len(outC)} vs Nate's {len(outP)}.", A_C)],
    seed=103, iconA="shield", iconB="pie", payoff_first=True, theme="teal", series="Early Retirement (FIRE)",
    note="No. 03 · After inflation · 60% S&P 500, 40% 10-yr Treasuries · every 40-year retirement 1928 to 2025\nT-bills = 3-month U.S. Treasury bills · Cara spends them after her 60/40 loses money after inflation")
# caption facts (all computed)
def _geo(r):
    v = 1
    for x in r: v *= 1 + x
    return (v ** (1 / len(r)) - 1) * 100
cap = dict(first=starts[0], last=starts[-1], tb=_geo(RT), mix=_geo([mixr(k) for k in range(N)]),
           sixties=sum(1960 <= s <= 1969 for s in outP), c1=[len([x for x in starts if ro(cushion(x, 40, yrs=1))]), sum(cushion(x, 40, yrs=1)[-1] > P[x][-1] for x in starts)],
           c3=[len([x for x in starts if ro(cushion(x, 40, yrs=3))]), sum(cushion(x, 40, yrs=3)[-1] > P[x][-1] for x in starts)])
print("CAPTION", json.dumps(cap))
