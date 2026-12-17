"""QC round 1: independent recompute from Damodaran's own REAL return columns (not aa04_data's nominal/CPI math)."""
import os, xlrd
b = xlrd.open_workbook(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'histretSP.xls')).sheet_by_name('Returns by year')
hdr = b.row_values(19)
cs = hdr.index('S&P 500 (includes dividends)2'); cb = hdr.index('!0-year T.Bonds')
rs, rb, yrs = [], [], []
for i in range(20, b.nrows):
    y = b.cell_value(i, 0)
    if isinstance(y, float) and 1928 <= y <= 2025: yrs.append(int(y)); rs.append(b.cell_value(i, cs)); rb.append(b.cell_value(i, cb))
assert yrs == list(range(1928, 2026))
mx = [0.6 * a + 0.4 * c for a, c in zip(rs, rb)]
def worst(r, h):
    best = None
    for k in range(len(r) - h + 1):
        g = 1.0
        for x in r[k:k + h]: g *= 1 + x
        if best is None or g < best[0]: best = (g, yrs[k])
    return best
exp = {1: (-38, 1931, -24, 1974), 10: (-32, 1999, -24, 1972), 15: (-8, 1965, -15, 1966), 20: (13, 1929, -2, 1962), 5: (-42, 1937, -24, 1937)}
for h, (s_, ys, m_, ym) in exp.items():
    a = worst(rs, h); c = worst(mx, h)
    got = (round((a[0] - 1) * 100), a[1], round((c[0] - 1) * 100), c[1]); print(h, got); assert got == (s_, ys, m_, ym), (h, got)
flip = [h for h in range(1, 41) if worst(rs, h)[0] > worst(mx, h)[0]]
assert flip == list(range(14, 41)), flip
k = yrs.index(1962); g = 1.0
for x in rb[k:k + 20]: g *= 1 + x
assert round((g - 1) * 100) == -37
def wins(h): 
    n = w = 0
    for k in range(len(rs) - h + 1):
        a = c = 1.0
        for x, z in zip(rs[k:k + h], mx[k:k + h]): a *= 1 + x; c *= 1 + z
        n += 1; w += a > c
    return w, n
assert wins(20) == (70, 79), wins(20)
def mdd(r):
    v = [1.0]; [v.append(v[-1] * (1 + x)) for x in r]; pk = 0; m = 0
    for x in v: pk = max(pk, x); m = min(m, x / pk - 1)
    return round(m * 100)
assert mdd(rs) == -55 and mdd(mx) == -35, (mdd(rs), mdd(mx))
a14 = worst(rs, 14); c14 = worst(mx, 14); assert (round((a14[0]-1)*100), round((c14[0]-1)*100)) == (-21, -23), (a14, c14)
k = yrs.index(1929); g = 1.0
for x in mx[k:k + 20]: g *= 1 + x
assert round((g - 1) * 100) == 41
print("QC1 PASS: all numbers match using Damodaran's own real-return columns")
