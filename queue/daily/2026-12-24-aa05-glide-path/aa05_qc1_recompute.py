"""QC round 1: independent recompute from the raw xls with xlrd (no pandas, no aa05_data)."""
import xlrd
b = xlrd.open_workbook('data/histretSP.xls'); sh = b.sheet_by_name('Returns by year')
hr = next(r for r in range(40) if str(sh.cell_value(r, 0)).strip() == 'Year')
R = {}
for r in range(hr + 1, sh.nrows):
    v = sh.cell_value(r, 0)
    if isinstance(v, float) and 1928 <= v <= 2025: R[int(v)] = (sh.cell_value(r, 1), sh.cell_value(r, 4), sh.cell_value(r, 3), sh.cell_value(r, 20))
assert sorted(R) == list(range(1928, 2026)), (hr, len(R))
def end(y0, n, up, bills=False):
    v = 0; rets = []
    for t in range(n):
        s, bd, tb, i = R[y0 + t]; w = (0.2 + 0.6 * t / (n - 1)) if up else (0.8 - 0.6 * t / (n - 1))
        b_ = tb if bills else bd; r = (w * (1 + s) + (1 - w) * (1 + b_)) / (1 + i) - 1
        v = (v + 10000) * (1 + r); rets.append((r, y0 + t))
    return v, rets
st = range(1928, 1987); N = [end(y, 40, False)[0] for y in st]; T = [end(y, 40, True)[0] for y in st]
med = lambda a: sorted(a)[len(a) // 2]
wins = sum(t > n for t, n in zip(T, N)); print('wins', wins, len(N))
print('median N T', round(med(N)), round(med(T)), 'min', round(min(N)), 1928 + N.index(min(N)), round(min(T)), 1928 + T.index(min(T)), 'max', round(max(N)), round(max(T)))
big = lambda up: sum(min(r for r, _ in end(y, 40, up)[1][-5:]) <= -0.2 for y in st)
print('20%+ in last5: T', big(True), 'N', big(False))
w5 = lambda up: min((r, yy) for y in st for r, yy in end(y, 40, up)[1][-5:]); print('worst last5 T', w5(True), 'N', w5(False))
print('tbill wins', sum(end(y, 40, True, True)[0] > end(y, 40, False, True)[0] for y in st))
print('30y wins', sum(end(y, 30, True)[0] > end(y, 30, False)[0] for y in range(1928, 1997)), len(range(1928, 1997)))
print('losing starts', [y for y, t, n in zip(st, T, N) if t <= n])
assert wins == 38 and round(med(T)/1e4) == 138 and round(med(N)/1e4) == 107 and round(min(T)/1e3) == 557 and round(min(N)/1e3) == 592
assert round(max(N)/1e4) == 174 and round(max(T)/1e4) == 228 and big(True) == 14 and big(False) == 4
print('ALL MATCH')
def mw(y0, up):
    v = 0; num = den = 0
    for t in range(40):
        s, bd, tb, i = R[y0 + t]; w = (0.2 + 0.6 * t / 39) if up else (0.8 - 0.6 * t / 39)
        v += 10000; num += w * v; den += v; v *= (w * (1 + s) + (1 - w) * (1 + bd)) / (1 + i)
    return num / den
print('money-weighted', round(med([mw(y, False) for y in st]), 3), round(med([mw(y, True) for y in st]), 3))
def flat(y0):
    v = 0
    for t in range(40):
        s, bd, tb, i = R[y0 + t]; v = (v + 10000) * (0.5 * (1 + s) + 0.5 * (1 + bd)) / (1 + i)
    return v
print('50/50 beat Nora', sum(flat(y) > n for y, n in zip(st, N)))
def flatw(y0, w):
    v = 0
    for t in range(40):
        s, bd, tb, i = R[y0 + t]; v = (v + 10000) * (w * (1 + s) + (1 - w) * (1 + bd)) / (1 + i)
    return v
print('flat 64% beat Theo', sum(flatw(y, .64) > t for y, t in zip(st, T)), '| flat 37% beat Nora', sum(flatw(y, .37) > n for y, n in zip(st, N)))
ep = lambda up: sorted({yy for y in st for r, yy in end(y, 40, up)[1][-5:] if r <= -0.2}); print('episodes T', ep(True), 'N', ep(False))
