"""QC round 1 (Dec 14): independent recompute from the raw nominal series (build3.R, final.TBD, research.INF), own simulation code."""
import re, os, subprocess
os.chdir('/home/claude/v2')
g = lambda f, n: [float(x) for x in re.search(rf"^{n} = \[(.*?)\]", open(f).read(), re.M | re.S).group(1).split(",")]
S, B, I = g('build3.py', 'R'), g('final.py', 'TBD'), g('research.py', 'INF')
yrs = list(range(1928, 2026)); assert len(S) == len(B) == len(I) == 98
def rr(y): k = y - 1928; return 0.6 * ((1 + S[k] / 100) / (1 + I[k] / 100) - 1) + 0.4 * ((1 + B[k] / 100) / (1 + I[k] / 100) - 1)
def geo(y0, n):
    p = 1.0
    for y in range(y0, y0 + n): p *= 1 + rr(y)
    return p ** (1 / n) - 1
def sim(y0, n=30, w=40_000):
    bal = 1_000_000.0; hist = {}
    for i, y in enumerate(range(y0, y0 + n), 1):
        if bal < w: return hist, i
        bal = (bal - w) * (1 + rr(y)); hist[i] = bal
    return hist, None
hv, ov = sim(1969); hh, oh = sim(1996)
facts = {
 'Vera 30y 5.6%': round(geo(1969, 30) * 100, 1) == 5.6, 'Hugo 30y 5.6%': round(geo(1996, 30) * 100, 1) == 5.6,
 'Vera out year 28': ov == 28, 'Hugo never out': oh is None,
 'Vera y10 $435K': round(hv[10] / 1000) == 435, 'Vera y20 $234K': round(hv[20] / 1000) == 234,
 'Hugo y10 $1.26M': round(hh[10] / 1e6, 2) == 1.26, 'Hugo y20 $1.52M': round(hh[20] / 1e6, 2) == 1.52, 'Hugo y30 $2.14M': round(hh[30] / 1e6, 2) == 2.14,
 'Vera first10 -2.3%': round(geo(1969, 10) * 100, 1) == -2.3, 'Hugo first10 +5.7%': round(geo(1996, 10) * 100, 1) == 5.7,
 'simple avg 6.4 vs 6.1': (round(sum(rr(y) for y in range(1969, 1999)) / 30 * 100, 1), round(sum(rr(y) for y in range(1996, 2026)) / 30 * 100, 1)) == (6.4, 6.1),
}
starts = list(range(1928, 1997)); outs = [y for y in starts if sim(y)[1]]
neg = [y for y in starts if geo(y, 10) < 0]
facts['69 starts'] = len(starts) == 69; facts['4 outs'] = len(outs) == 4
facts['all outs neg decade'] = all(y in neg for y in outs); facts['10 neg, 6 lasted'] = (len(neg), len(neg) - len(outs)) == (10, 6)
facts['59 positive none out'] = len(starts) - len(neg) == 59
# end-of-year variant and $35K
def sim_end(y0, w):
    bal = 1e6
    for y in range(y0, y0 + 30):
        bal = bal * (1 + rr(y)) - w
        if bal <= 0: return 0
    return bal
facts['end-of-year Vera ~$44K'] = round(sim_end(1969, 40_000) / 1000) == 44
def fin(y0, w):
    bal = 1e6
    for y in range(y0, y0 + 30):
        bal -= w
        if bal <= 0: return 0
        bal *= 1 + rr(y)
    return bal
facts['$35K: 537K vs 2.52M'] = (round(fin(1969, 35_000) / 1000), round(fin(1996, 35_000) / 1e6, 2)) == (537, 2.52)
facts['36 lower-return lasted'] = sum(1 for y in starts if not sim(y)[1] and geo(y, 30) < geo(1969, 30)) == 36
for k, v in facts.items(): print('OK ' if v else 'FAIL', k)
assert all(facts.values())
print('outs', outs, 'neg', neg)
