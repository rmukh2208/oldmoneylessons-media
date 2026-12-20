"""QC round 1: independent recompute of every ES03 number from the raw CSVs (does not import es03_data)."""
import csv, os, datetime as dt
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
def load(s):
    out = {}
    for r in list(csv.reader(open(os.path.join(H, s + '.csv'))))[1:]:
        try: out[r[0][:7]] = float(r[1])
        except ValueError: pass
    return out
g10, tb, cpi, rec = load('GS10'), load('TB3MS'), load('CPIAUCSL'), load('USREC')
stk, rf = {}, {}
for line in open(os.path.join(H, 'F-F_Research_Data_Factors.csv')):
    p = [x.strip() for x in line.split(',')]
    if len(p) == 5 and len(p[0]) == 6 and p[0].isdigit():
        k = p[0][:4] + '-' + p[0][4:]
        if k in stk: break
        stk[k] = (float(p[1]) + float(p[4])) / 100; rf[k] = float(p[4]) / 100
months = sorted(k for k in g10 if k in tb)
sp = {k: g10[k] - tb[k] for k in months}
sig = [m for i, m in enumerate(months) if sp[m] < 0 and i >= 12 and all(sp[x] >= 0 for x in months[i-12:i])]
assert [s[:4] for s in sig] == ['1966', '1969', '1973', '1978', '2000', '2006', '2019', '2022'], sig
def add(m, n):
    y, mo = int(m[:4]), int(m[5:]) + n; y += (mo - 1) // 12; mo = (mo - 1) % 12 + 1; return f"{y}-{mo:02d}"
per = sorted(k for k in stk if '1966-01' <= k)
assert per[-1] == '2026-10'
infl = cpi[per[-1]] / cpi['1965-12']
def W(N):
    out = set()
    for s in sig:
        for j in range(1, N + 1): out.add(add(s, j))
    w = 10000.0
    for k in per: w *= 1 + (rf[k] if k in out else stk[k])
    return w / infl
hal, ivy, jo = W(0), W(17), W(24)
print(round(hal), round(ivy), round(jo))
assert (round(hal / 1000), round(ivy / 1000), round(jo / 1000)) == (442, 759, 278)
assert round(ivy / jo, 1) == 2.7 and round((ivy / hal - 1) * 100) == 72 and round((1 - jo / hal) * 100) == 37
sw = {N: W(N) for N in range(1, 37)}
assert sum(v > hal for v in sw.values()) == 21 and sum(v < hal for v in sw.values()) == 15
assert sum(hal < v < hal * 1.04 for v in sw.values()) == 7
assert max(sw, key=sw.get) == 17 and min(sw, key=sw.get) == 24
rs = [m for i, m in enumerate(sorted(rec)) if i and rec[m] == 1 and rec[sorted(rec)[i-1]] == 0 and m >= '1960']
def lead(s):
    n = [r for r in rs if r > s]
    return (int(n[0][:4]) - int(s[:4])) * 12 + int(n[0][5:]) - int(s[5:]) if n else None
L = [lead(s) for s in sig]; print(L, rs)
assert L == [40, 12, 6, 14, 8, 17, 9, None]
assert min(sp[m] for m in months if '1989-01' <= m <= '1990-08') > 0   # no monthly inversion before 1990 recession
assert sp['2026-11'] > 0 and round(sp['2026-11'], 2) == 0.85
# 9-signal version (6-month gap)
sig6 = [m for i, m in enumerate(months) if sp[m] < 0 and i >= 6 and all(sp[x] >= 0 for x in months[i-6:i])]
assert len(sig6) == 9 and '1980-11' in sig6
sig_bak = sig; sig = sig6
assert round((W(17) / hal - 1) * 100) == 131 and round((1 - W(24) / hal) * 100) == 32
sig = sig_bak
def seg(s, a, b, d):
    w = 1.0
    for j in range(a + 1, b + 1): w *= 1 + d[add(s, j)]
    return w
cnt_j = sum(seg(s, 17, 24, stk) > seg(s, 17, 24, rf) for s in sig); cnt_i = sum(seg(s, 0, 17, stk) > seg(s, 0, 17, rf) for s in sig)
assert (cnt_j, cnt_i) == (6, 5), (cnt_j, cnt_i)
print('QC1 OK: all numbers on screen and in the caption recomputed')
