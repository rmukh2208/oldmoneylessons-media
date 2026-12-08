"""Interest Rates No. 02 data. Fed hiking cycles from the FRED target rate (DFEDTAR to 2008-12-15, then DFEDTARU upper bound).
Cycle: starts with a hike that follows 12+ months with no hike; includes every later hike until a 12+ month gap;
ends at the first cut after the cycle's last hike. Returns: Ken French Data Library monthly CRSP U.S. market (Mkt-RF + RF)
and 1-month T-bill (RF), total returns, nominal. Month convention: from end of the month before the first hike
(lag=1) or end of the hike month (lag=0) to the same convention at the cut."""
import csv
D = '/home/claude/data/'
def rd(f): return [(d, float(v)) for d, v in csv.reader(open(D + f)) if d != 'observation_date' and v not in ('.', '')]
t = rd('DFEDTAR.csv') + [x for x in rd('DFEDTARU.csv') if x[0] > '2008-12-15']
ch = [(d1, v0, v1) for (d0, v0), (d1, v1) in zip(t, t[1:]) if v1 != v0]
hikes = [d for d, a, b in ch if b > a]; cuts = [d for d, a, b in ch if b < a]
def ym(d): return int(d[:4]) * 12 + int(d[5:7]) - 1
cycles = []
for i, d in enumerate(hikes):
    if i == 0 or ym(d) - ym(hikes[i - 1]) > 12: cycles.append([d, d])
    else: cycles[-1][1] = d
CYC = []
for first, last in cycles:
    nxt = [c for c in cuts if c > last]
    CYC.append((first, last, nxt[0] if nxt else None))
M, RF = {}, {}
for row in csv.reader(open(D + 'F-F_Research_Data_Factors.csv')):
    if len(row) == 5 and row[0].strip().isdigit() and len(row[0].strip()) == 6:
        k = row[0].strip()
        if k in M: break
        M[k] = (float(row[1]) + float(row[4])) / 100; RF[k] = float(row[4]) / 100
keys = sorted(M); idx = {k: i for i, k in enumerate(keys)}
def key_of(d, lag=0):
    y, m = int(d[:4]), int(d[5:7]) - lag
    while m < 1: m += 12; y -= 1
    return f"{y}{m:02d}"
def cycle_returns(lag=0):
    out = []
    for first, last, cut in CYC:
        if cut is None: continue
        s, e = key_of(first, lag), key_of(cut, lag); a = b = 1.0
        for k in keys[idx[s] + 1:idx[e] + 1]: a *= 1 + M[k]; b *= 1 + RF[k]
        out.append(dict(year=first[:4], first=first, last=last, cut=cut, months=idx[e] - idx[s], stocks=(a - 1) * 100, tbills=(b - 1) * 100))
    return out
if __name__ == '__main__':
    print('data', keys[0], keys[-1]); print(CYC)
    for lag in (0, 1):
        R = cycle_returns(lag); print('lag', lag, 'stocks ahead', sum(r['stocks'] > r['tbills'] for r in R), 'of', len(R))
        for r in R: print('  ', r['year'], r['first'], r['last'], r['cut'], r['months'], round(r['stocks'], 1), round(r['tbills'], 1))
CPI = {d[:7].replace('-', ''): v for d, v in rd('CPIAUCSL.csv')}
def switcher(start='199401', end=None, lag=0, real=True):
    """Hal holds U.S. stocks; Cal holds 1-month T-bills during every hiking cycle (from the first-hike month end to the cut month end), stocks otherwise."""
    end = end or keys[-1]
    wins = [(key_of(f, lag), key_of(c, lag) if c else keys[-1]) for f, l, c in CYC if f >= start[:4]]
    ks = [k for k in keys if start <= k <= end]
    h = c = 1.0; cm = 0
    for k in ks[1:]:
        h *= 1 + M[k]
        if any(s < k <= e for s, e in wins): c *= 1 + RF[k]; cm += 1
        else: c *= 1 + M[k]
    if real: fx = CPI[ks[0]] / CPI[ks[-1]]; h *= fx; c *= fx
    return h, c, cm, len(ks) - 1
