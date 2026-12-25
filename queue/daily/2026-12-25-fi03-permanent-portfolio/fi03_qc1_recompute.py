"""QC round 1 (independent recompute, not importing fi03_data). Reads the raw xls with xlrd-style row scan by year label."""
import pandas as pd, os
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'histretSP.xls')
raw = pd.read_excel(F, 'Returns by year', header=None).values.tolist()
R = {}
for row in raw:
    try: y = int(row[0])
    except Exception: continue
    if 1928 <= y <= 2025 and isinstance(row[1], float): R[y] = dict(s=row[1], b=row[4], t=row[3], g=row[7], i=row[20])
assert len(R) == 98
def rr(y, a): return (1 + R[y][a]) / (1 + R[y]['i']) - 1
pp = {y: sum(rr(y, a) for a in 'sbtg') / 4 for y in R}; sf = {y: .6 * rr(y, 's') + .4 * rr(y, 'b') for y in R}
def grow(d, y, n):
    v = 1.0
    for x in range(y, y + n): v *= 1 + d[x]
    return v
w5 = [(y, grow(pp, y, 5), grow(sf, y, 5)) for y in range(1972, 2022)]
w20 = [(y, grow(pp, y, 20), grow(sf, y, 20)) for y in range(1972, 2007)]
chk = {}
chk['n5'] = len(w5); chk['pia_lost5'] = sum(a < 1 for _, a, _ in w5); chk['cole_lost5'] = [y for y, _, b in w5 if b < 1]
chk['n20'] = len(w20); chk['cole_ahead20'] = sum(b > a for _, a, b in w20)
chk['worst5'] = (round(10 * min(a for _, a, _ in w5), 1), round(10 * min(b for _, _, b in w5), 1), min(w5, key=lambda x: x[1])[0], min(w5, key=lambda x: x[2])[0])
chk['worst20'] = (round(10 * min(a for _, a, _ in w20), 1), round(10 * min(b for _, _, b in w20), 1))
import statistics as st
chk['med20'] = (round(10 * st.median(a for _, a, _ in w20), 1), round(10 * st.median(b for _, _, b in w20), 1))
chk['gap'] = round(100 * (1 - st.median(a for _, a, _ in w20) / st.median(b for _, _, b in w20)))
yrs = range(1972, 2026)
chk['worstyr'] = (min(yrs, key=pp.get), round(100 * min(pp[y] for y in yrs)), min(yrs, key=sf.get), round(100 * min(sf[y] for y in yrs)))
chk['2008'] = (round(100 * pp[2008]), round(100 * sf[2008]))
chk['pre72'] = (sum(grow(pp, y, 5) < 1 for y in range(1928, 1968)), sum(grow(sf, y, 5) < 1 for y in range(1928, 1968)), len(range(1928, 1968)))
chk['from75'] = (sum(grow(pp, y, 5) < 1 for y in range(1975, 2022)), sum(grow(sf, y, 5) < 1 for y in range(1975, 2022)), len(range(1975, 2022)))
chk['from99'] = (sum(grow(pp, y, 5) < 1 for y in range(1999, 2022)), sum(grow(sf, y, 5) < 1 for y in range(1999, 2022)))
for k_, v in chk.items(): print(k_, v)
exp = dict(n5=50, pia_lost5=0, cole_lost5=[1972, 1973, 1974, 1977], n20=35, cole_ahead20=34, worst5=(10.3, 7.8, 1980, 1973), worst20=(18.8, 20.0),
           med20=(22.3, 31.6), gap=29, worstyr=(2022, -14, 1974, -24), pre72=(12, 4, 40), from75=(0, 1, 47), from99=(0, 0))
exp['2008'] = (-3, -14)
for k_, v in exp.items(): assert chk[k_] == v, (k_, chk[k_], v)
print('QC1 ALL MATCH')
