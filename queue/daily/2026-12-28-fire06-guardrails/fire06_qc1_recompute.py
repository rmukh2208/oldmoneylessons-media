"""QC round 1 (Dec 28): independent recompute of every FIRE06 number from the raw Damodaran file, in dollars, with its own loop.
Does not import fire06_data."""
import os, re, xlrd, statistics as st
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'histretSP.xls')
sh = xlrd.open_workbook(F).sheet_by_name('Returns by year')
R = {}
for i in range(sh.nrows):
    y = sh.cell_value(i, 0)
    if isinstance(y, float) and 1928 <= y <= 2025:
        sp, tb, cpi = sh.cell_value(i, 1), sh.cell_value(i, 4), sh.cell_value(i, 20)
        R[int(y)] = 0.6 * ((1 + sp) / (1 + cpi) - 1) + 0.4 * ((1 + tb) / (1 + cpi) - 1)
assert sorted(R) == list(range(1928, 2026))
def ret(start, guard, w=50000.0, years=40):
    bal = 1e6; spend = w; out = []
    for t in range(years):
        if guard and t:
            if spend > 0.06 * bal: spend *= 0.9
            elif spend < 0.04 * bal: spend *= 1.1
        if bal < spend: out.append(bal); return out, 0.0, t + 1
        bal -= spend; out.append(spend); bal *= 1 + R[start + t]
    return out, bal, None
starts = range(1928, 1987)
mona = {s: ret(s, True) for s in starts}; ezra = {s: ret(s, False, 40000.0) for s in starts}
assert len(mona) == 59
assert sum(v[2] is not None for v in mona.values()) == 0
eo = [s for s, v in ezra.items() if v[2]]; assert len(eo) == 9, eo
more = sum(sum(mona[s][0]) > sum(ezra[s][0]) for s in starts); assert more == 47, more
mt = st.median(sum(v[0]) for v in mona.values()); et = st.median(sum(v[0]) for v in ezra.values())
assert round(mt / 1e4) == 186 and round(et / 1e4) == 160, (mt, et)
assert max(sum(v[0]) for v in ezra.values()) <= 1.6e6 + 1
y1 = st.median(v[0][0] for v in mona.values()); y20 = st.median(v[0][19] for v in mona.values())
low = st.median(min(v[0]) for v in mona.values())
assert round(y1) == 50000 and round(y20 / 100) == 485 and round(low / 100) == 295, (y1, y20, low)
assert round(st.median(min(v[0]) if v[2] is None else 0 for v in ezra.values())) == 40000
allm = [x for v in mona.values() for x in v[0]]; assert round(100 * sum(x < 40000 for x in allm) / len(allm)) == 32
m66 = mona[1966][0]; assert ezra[1966][2] == 26 and 1966 + 26 - 1 == 1991
assert round(min(m66) / 1000) == 17 and 1966 + m66.index(min(m66)) == 1982 and sum(x < 40000 for x in m66) == 32
assert round(st.median(v[1] for v in mona.values()) / 1e4) == 90 and round(st.median(v[1] for v in ezra.values()) / 1e4) == 140
# cut-only
def co(s):
    bal = 1e6; spend = 50000.0; tot = 0
    for t in range(40):
        if t and spend > 0.06 * bal: spend *= 0.9
        if bal < spend: return tot + bal
        bal -= spend; tot += spend; bal *= 1 + R[s + t]
    return tot
assert sum(co(s) > sum(ezra[s][0]) for s in starts) == 29
assert sum(ret(s, False)[2] is not None for s in starts) == 27
# caption text check
cap = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'caption.txt')).read()
for s_ in ['$1.86M', '$1.60M', '9 of 59', '47 of 59', '$29.5K', '32%', '1991', '32 of her 40', '$17K in 1982', '$0.90M vs $1.40M', '29 of 59', '27 of 59',
           '40 to 49 of 59', '48 of 69', '39 of 49', 'only 30 of 59']:
    assert s_ in cap, s_
assert not re.search('[\u2013\u2014]', cap) and not re.search(r'\d-\d', cap)
print('QC1 recompute: all numbers match')
