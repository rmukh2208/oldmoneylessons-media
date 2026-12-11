"""QC round 1: independent recompute from the raw Damodaran/CPI arrays (numpy, no shared code with fi02_data)."""
import re, numpy as np
V = '/home/claude/v2/'
def grab(f, n): return np.array([float(x) for x in re.search(rf"^{n} = \[(.*?)\]", open(V + f).read(), re.M | re.S).group(1).replace('\n', '').split(',')])
S, T, B, I = grab('build3.py', 'R'), grab('final.py', 'TB'), grab('final.py', 'TBD'), grab('research.py', 'INF')
assert len(S) == len(T) == len(B) == len(I) == 98
rs, rt, rb = [(1 + x / 100) / (1 + I / 100) - 1 for x in (S, T, B)]
m90 = .9 * rs + .1 * rt; m60 = .6 * rs + .4 * rb
def fails(r, w, n=30):
    out = []; ends = []
    for a in range(98 - n + 1):
        v = 1.0; dead = False
        for k in range(a, a + n):
            if v - w <= 0: dead = True; v = 0; break
            v = (v - w) * (1 + r[k])
        out.append(dead); ends.append(v)
    return out, np.array(ends)
cap = open('caption.txt').read()
for w, e90, e60 in ((0.04, 3, 4), (0.045, 8, 11), (0.05, 14, 19)):
    f9, _ = fails(m90, w); f6, _ = fails(m60, w); assert (sum(f9), sum(f6), len(f9)) == (e90, e60, 69), (w, sum(f9), sum(f6))
f9, e9 = fails(m90, .04); f6, e6 = fails(m60, .04)
assert [1928 + i for i, (x, y) in enumerate(zip(f9, f6)) if x and not y] == [1929]
assert f"${np.median(e9):.2f}M" == "$3.19M" and f"${np.median(e6):.2f}M" == "$1.38M", (np.median(e9), np.median(e6))
assert (e9 > e6).sum() == 62
assert 1928 + m90.argmin() == 1937 and round(-m90.min() * 100) == 34
assert 1928 + m60.argmin() == 1974 and round(-m60.min() * 100) == 24
assert (m90 < -.2).sum() == 7 and (m60 < -.2).sum() == 3
for s_ in ("3 of 69", "in 4 (8 vs 11", "14 vs 19", "lost 34%", "(1937)", "24% for the 60/40 (1974)", "20% in 7 years vs 3", "about $3.2M vs $1.4M", "ahead in 62 of 69", "1928 to 1996"):
    assert s_ in cap, s_
# last start year with a full 30-year window
assert 1928 + 98 - 30 == 1996
for n in range(20, 41):
    for w in (0.04, 0.045, 0.05):
        a_ = sum(fails(m90, w, n)[0]); b_ = sum(fails(m60, w, n)[0])
        if n <= 26: assert b_ <= a_, (n, w)
        if n >= 28: assert a_ <= b_, (n, w)
assert (sum(fails(m60, .05, 20)[0]), sum(fails(m90, .05, 20)[0]), len(fails(m90, .05, 20)[0])) == (5, 8, 79)
assert "ran out 5 times vs 8, of 79" in cap and "(at 4.5%, 1930 too)" in cap
f9b, _ = fails(m90, .045); f6b, _ = fails(m60, .045)
assert [1928 + i for i, (x, y) in enumerate(zip(f9b, f6b)) if x and not y] == [1929, 1930]
print("QC1 recompute: all numbers match")
