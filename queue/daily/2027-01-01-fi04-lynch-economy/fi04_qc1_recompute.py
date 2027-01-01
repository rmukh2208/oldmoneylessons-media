"""QC round 1 (Jan 1): independent recompute of every FI04 number from the raw files, without fi04_data."""
import csv, os, pandas as pd
H = os.path.dirname(os.path.abspath(__file__))
raw = pd.read_excel(os.path.join(H, 'data', 'histretSP.xls'), sheet_name='Returns by year', header=None).values.tolist()
R = {}
for row in raw:
    try: y = int(float(row[0]))
    except (TypeError, ValueError): continue
    if 1928 <= y <= 2025 and isinstance(row[1], float): R[y] = (row[1], row[3], row[20])   # S&P, T-bill, CPI
gdp = {int(r[0][:4]): float(r[1]) for r in list(csv.reader(open(os.path.join(H, 'data', 'A191RL1A225NBEA.csv'))))[1:]}
rec = {}
for r in list(csv.reader(open(os.path.join(H, 'data', 'USREC.csv'))))[1:]:
    rec[int(r[0][:4])] = rec.get(int(r[0][:4]), 0) or int(float(r[1]))
yrs = range(1930, 2026)
jill = otto = recv = 10000.0
shr = []; up = 0
for y in yrs:
    s, t, i = R[y]; sr = (1 + s) / (1 + i); tr = (1 + t) / (1 + i)
    jill *= sr
    if gdp[y] < 0: otto *= tr; shr.append(y); up += sr > 1
    else: otto *= sr
    recv *= tr if rec[y] else sr
print('jill', round(jill), 'otto', round(otto), 'shrank', len(shr), 'up', up, 'rec', round(recv))
assert f"${jill/1e6:.2f}M" == "$4.65M" and f"${otto/1e6:.2f}M" == "$1.02M" and len(shr) == 18 and up == 13 and f"${recv/1e6:.2f}M" == "$4.54M"
# windows
def g(a, n, dodge):
    v = 1.0
    for y in range(a, a + n):
        s, t, i = R[y]; v *= ((1 + t) if (dodge and gdp[y] < 0) else (1 + s)) / (1 + i)
    return v
w30 = [a for a in range(1930, 2025 - 29 + 1) if g(a, 30, 1) > g(a, 30, 0)]
w20 = [a for a in range(1930, 2025 - 19 + 1) if g(a, 20, 1) > g(a, 20, 0)]
print('30y count', len(range(1930, 1997)), 'otto ahead', w30, '20y count', len(range(1930, 2007)), w20)
assert w30 == [] and w20 == [1955, 1959, 1960] and len(range(1930, 1997)) == 67 and len(range(1930, 2007)) == 77
print('postwar', round(g(1947, 79, 0) * 1e4), round(g(1947, 79, 1) * 1e4))
assert round(g(1947, 79, 0) * 1e4 / 1e4) == 371 and round(g(1947, 79, 1) * 1e4 / 1e3) == 683
for thr in (1, 2, 3):
    v = 10000.0
    for y in yrs:
        s, t, i = R[y]; v *= ((1 + t) if gdp[y] < thr else (1 + s)) / (1 + i)
    assert v < jill, thr
for y, pct in ((1930, -20), (1931, -38), (1946, -22), (1947, -3), (1974, -34), (1954, 54), (1933, 49), (2009, 23), (2020, 16)):
    s, t, i = R[y]; assert round(((1 + s) / (1 + i) - 1) * 100) == pct, (y, ((1 + s) / (1 + i) - 1) * 100)
tbw = [y for y in yrs if gdp[y] < 0 and (1 + R[y][1]) >= (1 + R[y][0])]
assert tbw == [1930, 1931, 1932, 1946, 1974], tbw
print('QC1 PASS')
