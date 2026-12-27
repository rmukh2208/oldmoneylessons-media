"""QC round 1: recompute every ES04 number from the raw CSVs with independent code (no es04_data import)."""
import csv, datetime as dt, os, statistics as st
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
def rd(f):
    out = []
    with open(f'{D}/{f}') as fh:
        r = csv.reader(fh); next(r)
        for a, b in r:
            if b not in ('', '.'): out.append((dt.date.fromisoformat(a), float(b)))
    return out
claims = rd('ICSA.csv'); lf = dict(((d.year, d.month), v) for d, v in rd('CLF16OV.csv')); rec = rd('USREC.csv')
lastlf = max(lf); 
def L(d): return lf.get((d.year, d.month), lf[lastlf])
a4 = []
for i in range(3, len(claims)):
    d = claims[i][0]; m = sum(v for _, v in claims[i-3:i+1]) / 4; a4.append((d, m, m / (L(d) * 1000)))
# recession first months
ym = [((d.year, d.month), int(v)) for d, v in rec]
starts = [ym[i][0] for i in range(1, len(ym)) if ym[i][1] == 1 and ym[i-1][1] == 0 and ym[i][0][0] >= 1967]
ends = [ym[i][0] for i in range(1, len(ym)) if ym[i][1] == 0 and ym[i-1][1] == 1 and ym[i][0][0] >= 1967]  # first expansion month
assert len(starts) == 8, starts
def mi(t): return t[0] * 12 + t[1]
prev_end = (1966, 1); gaps = []; nears = []; lows = []
for k, s in enumerate(starts):
    w = [x for x in a4 if mi(prev_end) <= mi((x[0].year, x[0].month)) < mi(s)]
    lo = min(w, key=lambda x: x[2]); lows.append(lo)
    gaps.append(mi(s) - mi((lo[0].year, lo[0].month)))
    fn = next(x for x in w if x[2] <= lo[2] * 1.10); nears.append(mi(s) - mi((fn[0].year, fn[0].month)))
    prev_end = ends[k]
print('starts', starts); print('lows', [(l[0], int(l[1]), round(l[2]*100, 4)) for l in lows]); print('gaps', gaps, 'near', nears)
assert gaps == [8, 9, 15, 4, 18, 12, 23, 11] and min(gaps) == 4 and max(gaps) == 23 and st.median(gaps) == 11.5
assert min(nears) == 10 and max(nears) == 34
# current expansion low = latest week
cur = [x for x in a4 if mi((x[0].year, x[0].month)) >= mi(ends[-1])]
assert min(cur, key=lambda x: x[2])[0] == claims[-1][0]
# weekly headline facts
last_d, last_v = claims[-1]; assert last_v == 181000 and last_d == dt.date(2026, 12, 19)
earlier = [(d, v) for d, v in claims if v <= last_v and d.year < 2026]; assert earlier[-1][0] == dt.date(1969, 5, 24), earlier[-1]
shares = [(d, v / (L(d) * 1000)) for d, v in claims]; mn = min(shares, key=lambda x: x[1]); assert mn[0].year == 2026
assert last_v / (L(last_d) * 1000) <= mn[1] + 1e-12
print('pre-2026 lowest weekly share', min((x for x in shares if x[0].year < 2026), key=lambda x: x[1]))
# single-week robustness 4 to 24
prev_end = (1966, 1); g1 = []
for k, s in enumerate(starts):
    w = [x for x in shares if mi(prev_end) <= mi((x[0].year, x[0].month)) < mi(s)]; lo = min(w, key=lambda x: x[1]); g1.append(mi(s) - mi((lo[0].year, lo[0].month))); prev_end = ends[k]
print('single-week gaps', g1); assert min(g1) == 4 and max(g1) == 24
# stocks: Ken French monthly Mkt-RF + RF
ff = {}
for line in open(f'{D}/F-F_Research_Data_Factors.csv'):
    if 'Annual' in line: break
    p = [x.strip() for x in line.split(',')]
    if len(p) == 5 and len(p[0]) == 6 and p[0].isdigit(): ff[(int(p[0][:4]), int(p[0][4:]))] = (float(p[1]) + float(p[4])) / 100
def addm(t, n): q = mi(t) + n - 1; return (q // 12, q % 12 + 1)
stk = []
for lo, s in zip(lows, starts):
    g = 1.0; t = addm((lo[0].year, lo[0].month), 1)
    while mi(t) <= mi(s) - 1: g *= 1 + ff[t]; t = addm(t, 1)
    stk.append(round((g - 1) * 100))
print('stocks %', stk); assert stk == [-10, -13, 33, 0, 24, -21, 18, 1]
up = sum(v > 2 for v in stk); dn = sum(v < -2 for v in stk); assert (up, dn, 8 - up - dn) == (3, 3, 2)
print('QC1 PASS')
# recheck after review: 3 of last 4 weeks at 181,000; 4-week share vs pre-2026 low; gaps to peak month
assert [v for _, v in claims[-4:]].count(181000) == 3
pre = [x for x in a4 if x[0].year < 2026]; p = min(pre, key=lambda x: x[2])
assert p[0].year == 2022 and p[0].month == 10, p
cur4 = a4[-1][2]; assert round((1 - cur4 / p[2]) * 100) == 10 and cur4 == min(x[2] for x in a4)
assert [g - 1 for g in gaps] and min(gaps) - 1 == 3 and max(gaps) - 1 == 22
ex = [g for g, s in zip(gaps, starts) if s[0] != 2020]; assert (min(ex), max(ex)) == (4, 23)
print('QC1 recheck PASS')
