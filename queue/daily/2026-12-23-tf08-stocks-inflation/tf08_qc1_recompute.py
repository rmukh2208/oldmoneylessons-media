"""QC round 1: recompute every TF08 number from the raw files with pandas, independent of tf08_data."""
import pandas as pd, numpy as np, io, os
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
txt = open(os.path.join(H, "F-F_Research_Data_Factors.csv")).read().splitlines()
start = next(i for i, l in enumerate(txt) if l.startswith(",Mkt-RF"))
rows = []
for l in txt[start + 1:]:
    p = l.split(",")
    if len(p[0].strip()) != 6: break
    rows.append((p[0].strip(), float(p[1]), float(p[4])))
m = pd.DataFrame(rows, columns=["ym", "mrf", "rf"]); m["r"] = (m.mrf + m.rf) / 100
m["y"] = m.ym.str[:4].astype(int)
cnt = m.groupby("y").r.count()
ann = m.groupby("y").r.apply(lambda s: np.exp(np.log1p(s).sum()) - 1)
c = pd.read_csv(os.path.join(H, "CPIAUCNS.csv")); c.columns = ["d", "v"]; c = c.dropna()
c["d"] = pd.to_datetime(c.d); dec = c[c.d.dt.month == 12].set_index(c[c.d.dt.month == 12].d.dt.year).v
yrs = [y for y in range(1927, 2026) if cnt.get(y, 0) == 12]
assert yrs[0] == 1927 and yrs[-1] == 2025 and len(yrs) == 99
infl = pd.Series({y: dec[y] / dec[y - 1] - 1 for y in yrs}); real = (1 + ann.loc[yrs]) / (1 + infl) - 1
hi = [y for y in yrs if infl[y] >= 0.05]
def t(L):
    ys = [y for y in hi if y + L - 1 <= 2025]; g = {y: (1 + real.loc[y:y + L - 1]).prod() for y in ys}
    return len(ys), sum(v > 1 for v in g.values()), g
res = {L: t(L)[:2] for L in (1, 5, 10, 15, 20)}
print("hi", len(hi), hi); print(res)
assert res[1] == (19, 7) and res[5] == (18, 14) and res[10] == (17, 14) and res[15] == (17, 17) and res[20] == (17, 17)
med1 = np.median([real[y] for y in hi]); assert round(med1 * 100) == -5, med1
g15 = t(15)[2]; med15 = np.median([v ** (1 / 15) - 1 for v in g15.values()]); assert round(med15 * 100, 1) == 9.6, med15
lo = [y for y in yrs if y not in hi]; print("other years beat", sum(real[y] > 0 for y in lo), len(lo))
print("worst", real[hi].idxmin(), real[hi].min(), "range 15y ann", min(v ** (1/15) - 1 for v in g15.values()), max(v ** (1/15) - 1 for v in g15.values()))
print("10y losers", [y for y, v in t(10)[2].items() if v <= 1], {y: round(v ** 0.1 - 1, 4) for y, v in t(10)[2].items() if v <= 1})
l = c.iloc[-1]; prev = c[c.d == l.d - pd.DateOffset(years=1)].v.iloc[0]; print("latest", l.d.date(), l.v / prev - 1)
print("ALL OK")
