"""Original research on 1928–2025 annual data (Damodaran) + Pew housing + Freddie Mac rates."""
import re, statistics as st
src = open("/home/claude/v2/final.py").read()
from build3 import R as STK
def grab(name):
    m = re.search(rf"^{name} = \[(.*?)\]", src, re.M | re.S); return [float(x) for x in m.group(1).replace("\n", "").split(",")]
TB, TBD, RE, GD = grab("TB"), grab("TBD"), grab("RE"), grab("GD")
INF = [-1.16,0.58,-6.40,-9.32,-10.27,0.76,1.52,2.99,1.45,2.86,-2.78,0.00,0.71,9.93,9.03,2.96,2.30,2.25,18.13,8.84,2.73,-1.83,5.80,5.96,0.91,0.60,-0.37,0.37,2.83,3.04,1.76,1.52,1.36,0.67,1.23,1.65,1.20,1.92,3.36,3.28,4.71,5.90,5.57,3.27,3.41,8.94,12.10,7.13,5.04,6.68,8.99,13.25,12.35,8.91,3.83,3.79,4.04,3.79,1.19,4.33,4.41,4.64,6.25,2.98,2.97,2.81,2.60,2.53,3.38,1.70,1.61,2.68,3.44,1.60,2.48,2.04,3.34,3.34,2.52,4.11,-0.02,2.81,1.44,3.06,1.76,1.51,0.65,0.64,2.05,2.13,2.00,2.31,1.32,7.19,6.44,3.12,2.9,2.7]
Y = list(range(1928, 2026)); N = len(Y)
assert all(len(x) == N for x in (STK, TB, TBD, RE, GD, INF)), [len(x) for x in (STK, TB, TBD, RE, GD, INF)]
real = lambda rs: [(1 + r / 100) / (1 + i / 100) - 1 for r, i in zip(rs, INF)]
RS, RB, RT, RG = real(STK), real(TBD), real(TB), real(GD)

def path(rs):
    v = [1.0]
    for r in rs: v.append(v[-1] * (1 + r))
    return v
def spells(rs, label):
    v = path(rs); pk, start, out = v[0], None, []
    for i, x in enumerate(v):
        yr = 1927 + i
        if x >= pk:
            if start is not None: out.append((start, yr, yr - start)); start = None
            pk = x
        elif start is None: start = yr - 1
    if start is not None: out.append((start, "still", 2025 - start))
    out.sort(key=lambda s: -s[2]); print(f"{label}: longest real underwater spells", out[:3])
    worst = min(x / max(v[: i + 1]) - 1 for i, x in enumerate(v)); print(f"  worst real drawdown {worst*100:.0f}%")
print("== 1. Real (after-inflation) underwater spells ==")
spells(RS, "Stocks"); spells(RG, "Gold"); spells(RB, "10y T-bonds"); spells(RT, "T-bills")
print("$1 1928 in real terms by 2025: stocks %.0f gold %.1f bonds %.1f bills %.2f" % (path(RS)[-1], path(RG)[-1], path(RB)[-1], path(RT)[-1]))
neg_bills = sum(1 for r in RT if r < 0); print("T-bills lost to inflation in", neg_bills, "of", N, "years")

print("\n== 2. Buy-the-dip vs steady investing ($1,000/yr) ==")
def steady(a, b):
    w = 0
    for i in range(a, b): w = (w + 1000) * (1 + STK[i] / 100)
    return w
def dip(a, b):
    w = cash = 0
    for i in range(a, b):
        cash += 1000
        if i > 0 and STK[i - 1] < 0: w += cash; cash = 0   # deploy after a down year
        w *= 1 + STK[i] / 100; cash *= 1 + TB[i] / 100
    return w + cash
print("full 1928-2025 steady %.0fk  dip %.0fk" % (steady(0, N) / 1e3, dip(0, N) / 1e3))
wins = [dip(a, a + 30) > steady(a, a + 30) for a in range(N - 29)]
print("rolling 30y windows dip wins", sum(wins), "of", len(wins))

print("\n== 3. Same saving habit, different luck: 30 yrs of $1,000/yr (real $) ==")
res = []
for a in range(N - 29):
    w = 0
    for i in range(a, a + 30): w = (w + 1000) * (1 + RS[i])
    res.append((Y[a], w))
res.sort(key=lambda t: t[1]); print("worst", [(y, round(w / 1e3)) for y, w in res[:3]], "best", [(y, round(w / 1e3)) for y, w in res[-3:]])
print("median", round(st.median(w for _, w in res) / 1e3), "k; total contributed 30k")

print("\n== 4. Bonds vs stocks over 10 yrs (nominal) ==")
def ann(rs, a, n):
    g = 1
    for r in rs[a:a + n]: g *= 1 + r / 100
    return g ** (1 / n) - 1
w10 = [(Y[a], ann(TBD, a, 10) > ann(STK, a, 10)) for a in range(N - 9)]
print("bonds beat stocks in", sum(b for _, b in w10), "of", len(w10), "10-yr windows; years:", [y for y, b in w10 if b])
w20 = [(Y[a], ann(TBD, a, 20) > ann(STK, a, 20)) for a in range(N - 19)]
print("20-yr:", sum(b for _, b in w20), "of", len(w20), [y for y, b in w20 if b])

print("\n== 5. 4% rule, 60/40, 30 years, real ==")
fails = []
for a in range(N - 29):
    w = 1.0; spend = 0.04
    for i in range(a, a + 30):
        w -= spend; w *= 1 + 0.6 * RS[i] + 0.4 * RB[i]
        if w <= 0: fails.append(Y[a]); break
print("failed starts:", fails, "of", N - 29)
ends = []
for a in range(N - 29):
    w = 1.0
    for i in range(a, a + 30): w = max(w - 0.04, 0) * (1 + 0.6 * RS[i] + 0.4 * RB[i])
    ends.append((Y[a], w))
ends.sort(key=lambda t: t[1]); print("worst end multiples", [(y, round(w, 2)) for y, w in ends[:3]], "median", round(st.median(w for _, w in ends), 2), "best", [(y, round(w, 1)) for y, w in ends[-3:]])

print("\n== 6. Housing payment burden (Pew price & income, 2024$, Freddie rate, 20% down, 30y P&I) ==")
P = {}
for line in re.findall(r"(\d{4}):\((\d+),(\d+)\)", src): P[int(line[0])] = (int(line[1]), int(line[2]))
MR = {int(k): float(v) for k, v in re.findall(r"(\d{4}):(\d+\.\d+)", open("/home/claude/v2/proto_body.py").read())}
def pmt(L, r): r = r / 1200; return L * r / (1 - (1 + r) ** -360)
burden = {y: pmt(0.8 * P[y][0], MR[y]) * 12 / P[y][1] * 100 for y in P if y in MR}
top = sorted(burden.items(), key=lambda t: -t[1])[:6]; print("highest burden years", [(y, round(b, 1)) for y, b in top])
print("1981", round(burden[1981], 1), "2006", round(burden[2006], 1), "2021", round(burden[2021], 1), "2023", round(burden[2023], 1), "2024", round(burden[2024], 1), "min", min(burden.items(), key=lambda t: t[1]))
