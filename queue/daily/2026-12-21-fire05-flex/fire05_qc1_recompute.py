"""QC round 1 (Dec 21): independent recompute of every number on the FIRE05 Reel and caption, straight from the raw xls,
with its own loop code (does not import fire05_data)."""
import os, xlrd, statistics as st, re
b = xlrd.open_workbook(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'histretSP.xls')).sheet_by_name('Returns by year')
yr = {}
for r in range(b.nrows):
    c = b.row_values(r)
    if isinstance(c[0], float) and 1928 <= c[0] <= 2025: yr[int(c[0])] = (c[1], c[4], c[20])
assert sorted(yr) == list(range(1928, 2026))
mix = {y: 0.6 * ((1 + s) / (1 + i) - 1) + 0.4 * ((1 + t) / (1 + i) - 1) for y, (s, t, i) in yr.items()}
def run(start, first, mode, cut=0.1, years=40, m=None):
    mm = mix if m is None else {y: m * ((1 + s) / (1 + i) - 1) + (1 - m) * ((1 + t) / (1 + i) - 1) for y, (s, t, i) in yr.items()}
    bal, spend, paid, last = 1.0, first, [], None
    for y in range(start, start + years):
        this = spend
        if mode != 'fixed' and last is not None and last < 0:
            if mode == 'perm': spend = spend * (1 - cut); this = spend
            else: this = spend * (1 - cut)
        if bal < this: paid.append(bal); return paid, 0.0, True
        bal = (bal - this) * (1 + mm[y]); paid.append(this); last = mm[y]
    return paid, bal, False
starts = range(1928, 1987)
F = {s: run(s, .05, 'perm') for s in starts}; W = {s: run(s, .04, 'fixed') for s in starts}
med = st.median
chk = {}
chk['starts'] = len(starts) == 59
chk['wes out 9'] = sum(W[s][2] for s in starts) == 9
chk['flo out 0'] = sum(F[s][2] for s in starts) == 0
chk['flo less all'] = all(sum(F[s][0]) < sum(W[s][0]) for s in starts)
y = lambda R, n: med([R[s][0][n - 1] if len(R[s][0]) >= n and not (R[s][2] and len(R[s][0]) == n) else 0 for s in starts])
chk['bar y1 50K'] = round(y(F, 1) * 1000) == 50; chk['bar y10 36K'] = round(y(F, 10) * 1000) == 36; chk['bar y40 16K'] = round(y(F, 40) * 1000) == 16
chk['wes bars 40K'] = all(round(y(W, n) * 1000) == 40 for n in (1, 10, 40))
neg = [sum(mix[k] < 0 for k in range(s, s + 40)) for s in starts]
chk['neg 8..14 med 12'] = (min(neg), max(neg), med(neg)) == (8, 14, 12)
below = [next(i + 1 for i, v in enumerate(F[s][0]) if v < .04) for s in starts]
chk['below by yr 10'] = med(below) == 10
chk['tot 1.19 vs 1.60'] = (round(med([sum(F[s][0]) for s in starts]), 2), round(med([sum(W[s][0]) for s in starts]), 2)) == (1.19, 1.60)
chk['wes left 1.40'] = round(med([W[s][1] for s in starts]), 2) == 1.40
chk['flo low 11K'] = round(min(F[s][0][-1] for s in starts) * 1000) == 11
chk['left 2.02'] = round(med([F[s][1] for s in starts]), 2) == 2.02
chk['one-year cut 24'] = sum(run(s, .05, 'temp')[2] for s in starts) == 24
chk['fixed 50K 27'] = sum(run(s, .05, 'fixed')[2] for s in starts) == 27
c5 = {s: run(s, .05, 'perm', cut=.05) for s in starts}
chk['5% cut out 8'] = sum(c5[s][2] for s in starts) == 8
chk['5% cut more 12'] = sum(sum(c5[s][0]) > sum(W[s][0]) for s in starts) == 12
s30 = range(1928, 1997)
chk['30y 2 of 69'] = len(s30) == 69 and sum(sum(run(s, .05, 'perm', years=30)[0]) > sum(run(s, .04, 'fixed', years=30)[0]) for s in s30) == 2
mx = [sum(sum(run(s, .05, 'perm', m=m)[0]) < sum(run(s, .04, 'fixed', m=m)[0]) for s in starts) for m in (.4, .8, 1.0)]
chk['mixes >=58'] = min(mx) == 58
cap = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'caption.txt')).read()
for s in ['9 of 59', '8 to 14', 'typically 12', 'year 10', '$16K', '$1.19M vs $1.60M', '$2.02M', '24 of 59', 'vs 27', 'ran out in 8 of 59', 'more than Wes in 12', 'in the 9 where he ran out', '$11K', '$1.40M', '2 of 69', '58 of 59', '1928 to 1986']:
    chk['caption has ' + s] = s in cap
chk['no dashes'] = not re.search('[\u2013\u2014]', cap) and not re.search(r'\d-\d', cap)
chk['len'] = len(cap) <= 2200
for k, v in chk.items(): print('OK ' if v else 'FAIL', k)
assert all(chk.values())
