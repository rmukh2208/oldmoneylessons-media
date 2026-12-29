"""QC round 1 (Dec 29): independent recompute from the raw Damodaran sheet, no imports from ret37_data or the build."""
import os, re, xlrd
here = os.path.dirname(os.path.abspath(__file__))
wb = xlrd.open_workbook(os.path.join(here, 'data', 'histretSP.xls')); sh = wb.sheet_by_name('Returns by year')
R = {}
for r in range(sh.nrows):
    v = sh.cell_value(r, 0)
    if isinstance(v, float) and 1928 <= v <= 2025: R[int(v)] = (sh.cell_value(r, 1), sh.cell_value(r, 4), sh.cell_value(r, 20))
assert sorted(R) == list(range(1928, 2026))
def real(y): s, b, i = R[y]; return (1 + s) / (1 + i) - 1, (1 + b) / (1 + i) - 1
def mix(y): s, b = real(y); return 0.6 * s + 0.4 * b
def sim(y0):
    bal = 1_000_000.0; hist = []
    for y in range(y0, y0 + 30):
        if bal < 40_000: return hist, y
        bal = (bal - 40_000) * (1 + mix(y)); hist.append(bal)
    return hist, None
g, go = sim(1937); b, bo = sim(1965)
cap = open(os.path.join(here, 'caption.txt')).read()
chk = []
def eq(name, got, want): chk.append((name, got, want, got == want))
eq('Glen year1 %', round(-mix(1937) * 100), 23); eq('Bess year1 %', round(mix(1965) * 100), 6)
eq('Glen end $K', round(g[-1] / 1000), 326); eq('Glen never out', go, None); eq('Bess out', bo, 1992)
eq('bars', [round(g[0]/1e3), round(g[9]/1e3), round(b[0]/1e3), round(b[9]/1e3)], [741, 526, 1015, 471])
bp = b + [0] * (30 - len(b))
eq('Bess ahead of first 12', sum(bp[i] > g[i] for i in range(12)), 10)
eq('Glen ahead for good from', min(k + 1 for k in range(30) if all(g[j] > bp[j] for j in range(k, 30))), 13)
eq('stocks 1937 real', round(-real(1937)[0] * 100), 37); eq('stocks 1965 real', round(real(1965)[0] * 100), 10)
starts = range(1928, 1997); assert len(starts) == 69
neg = [y for y in starts if mix(y) < 0]; outs = [y for y in starts if sim(y)[1]]
eq('neg first', len(neg), 21); eq('neg lasted', sum(1 for y in neg if y not in outs), 19); eq('outs', outs, [1965, 1966, 1968, 1969])
eq('outs gaining yr1', [y for y in outs if mix(y) > 0], [1965, 1968])
import statistics
def gm(f, y, n):
    p = 1.0
    for k in range(y, y + n): p *= 1 + f(k)
    return p ** (1 / n) - 1
inf = lambda y: R[y][2]
eq('infl30', (round(gm(inf, 1965, 30) * 1000) / 10, round(gm(inf, 1937, 30) * 1000) / 10), (5.4, 2.9))
eq('mix30', (round(gm(mix, 1965, 30) * 1000) / 10, round(gm(mix, 1937, 30) * 1000) / 10), (3.4, 4.5))
i15 = {y: gm(inf, y, 15) for y in starts}
eq('inf15 outs range', (round(min(i15[y] for y in outs) * 1000) / 10, round(max(i15[y] for y in outs) * 1000) / 10), (6.2, 7.3))
eq('inf15 median', round(statistics.median(i15.values()) * 1000) / 10, 3.4)
for m, (ge, bo_) in {0.5: (163, 1991), 0.7: (499, 1993)}.items():
    def mx(y, m=m): s, bb = real(y); return m * s + (1 - m) * bb
    def sm(y0):
        bal = 1e6; out = None
        for y in range(y0, y0 + 30):
            if bal < 4e4: return bal, y
            bal = (bal - 4e4) * (1 + mx(y))
        return bal, None
    eq(f'mix {m}', (round(sm(1937)[0] / 1e3), sm(1965)[1]), (ge, bo_))
def mx8(y): s, bb = real(y); return 0.8 * s + 0.2 * bb
bal = 1e6; ok = True
for y in range(1965, 1995):
    if bal < 4e4: ok = False; break
    bal = (bal - 4e4) * (1 + mx8(y))
eq('80% Bess lasted', ok, True); eq('80% Bess end $K', round(bal / 1e3), 11)
hi = [y for y in starts if i15[y] >= min(i15[y] for y in outs) - 1e-12]
eq('high-inflation starts lasted', (sum(1 for y in hi if y not in outs), len(hi)), (6, 10))
for name, got, want, ok in chk: print('OK ' if ok else 'FAIL', name, got, want)
for s in ['23%', '$326K', '1992', '37%', '10%', '10 of the first 12', 'year 13', '5.4%', '2.9%', '3.4%', '4.5%', '69 thirty-year', '21 lost', '19 of those', '6.2% to 7.3%', '$163K', '6 of the 10', '($11K left)', 'after inflation in his first year', '1991', '$499K', '1993']:
    assert s in cap, s
assert all(c[3] for c in chk); print('ALL QC1 CHECKS PASS')
