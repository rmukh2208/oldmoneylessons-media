"""QC round 1: independent recompute from the raw CSVs (no imports from es02_data)."""
import csv, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
def load(n): return [(r[0][:7], float(r[1])) for r in list(csv.reader(open(f'{D}/{n}.csv')))[1:] if r[1] not in ('', '.')]
S = load('SAHMREALTIME'); R = dict(load('USREC')); U = load('UNRATE')
idx = {d: i for i, (d, _) in enumerate(S)}
def ym(d): y, m = map(int, d.split('-')); return y * 12 + m - 1
# recessions = runs of USREC==1 starting on/after first Sahm month
months = sorted(R); runs = []; cur = None
for d in months:
    if R[d] == 1 and cur is None: cur = d
    if R[d] == 0 and cur is not None: runs.append((cur, prev)); cur = None
    prev = d
runs = [r for r in runs if r[0] >= S[0][0]]
sig = [S[i][0] for i in range(6, len(S)) if S[i][1] >= 0.5 and all(S[j][1] < 0.5 for j in range(i - 6, i))]
res = {}; false = []
for t in sig:
    m = [a for a, b in runs if ym(a) - 12 <= ym(t) <= ym(b)]
    if m: res.setdefault(m[0], ym(t) - ym(m[0]))
    else: false.append(t)
lags = list(res.values())
print('recessions', [a for a, _ in runs]); print('lags', res); print('false', false)
assert len(runs) == 9 and len(res) == 9
assert sum(l > 0 for l in lags) == 8 and sorted(lags)[4] == 3
assert [f[:4] for f in false] == ['1976', '2024']
assert min(l for l in lags if l > 0) == 1 and max(lags) == 3
assert [k for k, v in res.items() if v < 0] == ['1970-01'] and res['1970-01'] == -3
assert S[-1] == ('2026-11', -0.03) and U[-1] == ('2026-11', 4.0)
assert [a[:4] for a in res] == ['1960', '1970', '1973', '1980', '1981', '1990', '2001', '2008', '2020']
# no NBER recession after 2020
assert all(v == 0 for d, v in R.items() if d >= '2020-05')
cap = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'caption.txt')).read()
for bad in ('–', '—'): assert bad not in cap
import re; assert not re.search(r'\d\s?-\s?\d', cap.replace('3-month', '')), re.findall(r'.{10}\d\s?-\s?\d.{5}', cap)
print('QC1 PASS')
# jobless-rise check (revised UNRATE), independent of es02_data
UU = dict(U); recs = [a for a, _ in runs]
def add(d, k): y, m = map(int, d.split('-')); n = y * 12 + m - 1 + k; return f'{n // 12}-{n % 12 + 1:02d}'
shares, tops = [], []
for i, a in enumerate(recs):
    end = add(a, 48)
    if i + 1 < len(recs): end = min(end, add(recs[i + 1], -1))
    lo = min(UU[d] for d in UU if add(a, -12) <= d <= a)
    win = [(d, UU[d]) for d in sorted(UU) if a <= d <= end]; pk = max(v for _, v in win); pkd = [d for d, v in win if v == pk][0]
    t = [k for k in sig if k in [s_ for s_ in sig]][0]
    al = [k for k in sig if ym(a) - 12 <= ym(k) <= ym(a) + 30 and k not in false][0]
    shares.append((UU[al] - lo) / (pk - lo)); tops.append(ym(pkd) - ym(al))
most = [(s_, m_) for s_, m_ in zip(shares, tops) if s_ < 0.5]
print('shares', [round(x, 2) for x in shares], 'months', tops)
assert len(most) == 7 and min(m_ for _, m_ in most) == 9 and max(m_ for _, m_ in most) == 24
print('QC1 jobless PASS')
