"""Money at the Movies No. 01 data. CPI-U (CPIAUCNS, U.S. city average, all items, NSA), FRED/ALFRED vintage 2026-12-11
(data/CPIAUCNS_alfred_20261211.csv, retrieved Dec 18, 2026). Annual averages computed from the monthly values
(2025: Oct 2025 was never published because of the 2025 shutdown; the 11 available months are averaged, as BLS does).
Back to the Future (1985) jumps from 1985 back to 1955; Part II (1989) jumps from 1985 forward to 2015.
Question: what was a fixed $1,000 a month (never raised for inflation) still worth after 10, 20, 30 years?"""
import csv, os, statistics
HERE = os.path.dirname(os.path.abspath(__file__))
M = {}
for r in csv.DictReader(open(os.path.join(HERE, 'data', 'CPIAUCNS_alfred_20261211.csv'))):
    v = list(r.values())[1]
    if v not in ('', '.'):
        M[r['observation_date'][:7]] = float(v)
CPI = {}
for y in range(1913, 2026):
    vals = [M[f"{y}-{m:02d}"] for m in range(1, 13) if f"{y}-{m:02d}" in M]
    assert len(vals) == 12 or (y == 2025 and len(vals) == 11), (y, len(vals))
    CPI[y] = sum(vals) / len(vals)

def kept(a, n, amt=1000):  # buying power of a fixed amount after n years, in start-year dollars
    return amt * CPI[a] / CPI[a + n]

MAE, GUS = 1955, 1985
HOLDS = [10, 20, 30]
K_MAE = [kept(MAE, n) for n in HOLDS]
K_GUS = [kept(GUS, n) for n in HOLDS]
MULT_MAE = CPI[1985] / CPI[1955]; MULT_GUS = CPI[2015] / CPI[1985]
# every 30-year stretch with full annual data: start 1913 to 1995
STARTS = list(range(1913, 1996))
K30 = {a: kept(a, 30) for a in STARTS}
K30_MIN_Y = min(K30, key=K30.get); K30_MAX_Y = max(K30, key=K30.get)
K30_MED = statistics.median(K30.values())
N_HALF = sum(v <= 500 for v in K30.values())  # lost at least half
# since 1946 (post-war, no deflation era)
POST = [a for a in STARTS if a >= 1946]
K30P = {a: K30[a] for a in POST}
NP_HALF = sum(v <= 500 for v in K30P.values())
K30P_MAX_Y = max(K30P, key=K30P.get); K30P_MIN_Y = min(K30P, key=K30P.get)
if __name__ == '__main__':
    print({y: round(CPI[y], 3) for y in (1955, 1965, 1975, 1985, 1995, 2005, 2015, 2025)})
    print('Mae', [round(x) for x in K_MAE], 'Gus', [round(x) for x in K_GUS], 'mult', round(MULT_MAE, 3), round(MULT_GUS, 3))
    print('all 30y', len(STARTS), 'min', K30_MIN_Y, round(K30[K30_MIN_Y]), 'max', K30_MAX_Y, round(K30[K30_MAX_Y]), 'median', round(K30_MED), 'lost half+', N_HALF)
    print('post-1946', len(POST), 'min', K30P_MIN_Y, round(K30P[K30P_MIN_Y]), 'max', K30P_MAX_Y, round(K30P[K30P_MAX_Y]), 'lost half+', NP_HALF, 'median', round(statistics.median(K30P.values())))
    print('2025 avg', CPI[2025], 'vs BLS published 321.943')
    print(sorted(K30.items(), key=lambda t: t[1])[:5], sorted(K30.items(), key=lambda t: -t[1])[:8])
