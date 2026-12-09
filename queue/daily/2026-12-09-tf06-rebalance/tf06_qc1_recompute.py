"""QC round 1: independent recompute from the raw Damodaran/CPI lists (does not import tf06_data or mix_research)."""
import re, numpy as np
E = '/home/claude/v2/'
def grab(f, n): return np.array([float(x) for x in re.search(rf"^{n} = \[(.*?)\]", open(E + f).read(), re.M | re.S).group(1).split(",")]) / 100
S, B, I = grab('build3.py', 'R'), grab('final.py', 'TBD'), grab('research.py', 'INF')
assert len(S) == len(B) == len(I) == 98
rs, rb = (1 + S) / (1 + I) - 1, (1 + B) / (1 + I) - 1
def run(a, n, w=0.6):
    gs, gb = np.cumprod(1 + rs[a:a+n]), np.cumprod(1 + rb[a:a+n])
    hold = w * gs + (1 - w) * gb                                   # never rebalanced: value path
    hold_prev = np.r_[1.0, hold[:-1]]; hold_yr = hold / hold_prev - 1
    reb_yr = w * rs[a:a+n] + (1 - w) * rb[a:a+n]                     # reset every year-end
    reb = np.prod(1 + reb_yr)
    return hold[-1], reb, w * gs[-1] / hold[-1], hold_yr[-10:].min(), reb_yr[-10:].min()
out = {}
for n in (20, 30, 40):
    R = [run(a, n) for a in range(98 - n + 1)]
    out[n] = dict(periods=len(R), more=sum(h > r for h, r, *_ in R), worse=sum(lh < lr for *_, lh, lr in R),
                  share=float(np.median([x[2] for x in R])))
print(out)
assert out[20] == dict(periods=79, more=38, worse=76, share=out[20]['share']) and round(out[20]['share'] * 100) == 77
assert (out[30]['periods'], out[30]['more'], out[30]['worse']) == (69, 56, 69)
assert (out[40]['periods'], out[40]['more'], out[40]['worse']) == (59, 53, 59)
pct = {n: (round(100 * o['more'] / o['periods']), round(100 * o['worse'] / o['periods'])) for n, o in out.items()}
print(pct); assert pct == {20: (48, 96), 30: (81, 100), 40: (90, 100)}
for w, exp in ((0.5, 38), (0.7, 37)):
    m = sum(run(a, 20, w)[0] > run(a, 20, w)[1] for a in range(79)); print(w, m); assert m == exp
# edge checks: last 20-yr window is 2006-2025, first 1928-1947
assert 1928 + 78 == 2006 and 2006 + 19 == 2025
print("QC1 PASS")
# caption gap sizes (median worst-late-year gap, points)
def gap(n):
    g = [run(a, n)[4] - run(a, n)[3] for a in range(98 - n + 1)]; return float(np.median(g)) * 100
g = {n: round(gap(n), 2) for n in (20, 30, 40)}; print('gaps', g)
assert round(g[20]) == 2 and all(4 <= g[n] <= 5 for n in (30, 40))
print("QC1 gaps PASS")
