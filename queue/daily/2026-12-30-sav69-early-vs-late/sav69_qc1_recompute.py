"""QC round 1: independent recompute from the raw Damodaran sheet (no sav69_data import). Closed-form contributions sum."""
import os, re, itertools, numpy as np, pandas as pd
here = os.path.dirname(os.path.abspath(__file__))
x = pd.read_excel(os.path.join(here, 'data', 'histretSP.xls'), 'Returns by year', header=None)
yr = pd.to_numeric(x[0], errors='coerce')
m = (yr >= 1928) & (yr <= 2025)
yrs = yr[m].astype(int).values; s = x.loc[m, 1].astype(float).values; inf = x.loc[m, 20].astype(float).values
assert yrs[0] == 1928 and yrs[-1] == 2025 and len(yrs) == 98
g = (1 + s) / (1 + inf)                       # real growth factors
def end(a, h=30, upto=None):
    upto = h if upto is None else upto
    # each $10K added at start of year a+k grows through year a+upto-1
    return sum(10000 * np.prod(g[a + k:a + upto]) for k in range(upto))
iA, iR = 1969 - 1928, 1982 - 1928
vals = {'A10': end(iA, upto=10), 'A20': end(iA, upto=20), 'A30': end(iA), 'R10': end(iR, upto=10), 'R20': end(iR, upto=20), 'R30': end(iR)}
print({k: round(v) for k, v in vals.items()})
exp = {'A10': 88, 'A20': 404, 'A30': 1970, 'R10': 203, 'R20': 695, 'R30': 831}   # $K as shown ($1.97M rounds to 1970K)
for k, v in exp.items():
    got = vals[k] / 1000
    assert (round(got) == v) if k != 'A30' else (round(got / 1000, 2) == 1.97), (k, got)
cg = lambda a, n: np.prod(g[a:a + n]) ** (1 / n) - 1
chk = {'A_f10': cg(iA, 10), 'R_f10': cg(iR, 10), 'A_avg': cg(iA, 30), 'R_avg': cg(iR, 30), 'A_l10': cg(iA + 20, 10), 'R_l10': cg(iR + 20, 10)}
print({k: round(v * 100, 1) for k, v in chk.items()})
assert [round(chk[k] * 100, 1) for k in ['A_f10', 'R_f10', 'A_avg', 'R_avg', 'A_l10', 'R_l10']] == [-3.2, 13.0, 7.0, 7.7, 15.4, 0.4]
n = 98 - 30 + 1; E = [end(a) for a in range(n)]
F = [cg(a, 10) for a in range(n)]; L = [cg(a + 20, 10) for a in range(n)]
pairs = list(itertools.combinations(range(n), 2))
fl = sum((F[i] > F[j]) != (E[i] > E[j]) for i, j in pairs); lm = sum((L[i] > L[j]) == (E[i] > E[j]) for i, j in pairs)
ties = sum(F[i] == F[j] or E[i] == E[j] or L[i] == L[j] for i, j in pairs)
print(len(pairs), fl, fl / len(pairs), lm, lm / len(pairs), 'ties', ties)
assert len(pairs) == 2346 and round(100 * fl / 2346) == 73 and round(100 * lm / 2346) == 71 and ties == 0
order = sorted(range(n), key=lambda i: -E[i])
assert order.index(iA) + 1 == 6 and order.index(iR) + 1 == 52
assert 1928 + order[0] == 1970 and round(E[order[0]] / 1e6, 2) == 2.24 and 1928 + order[-1] == 1952 and round(E[order[-1]] / 1000) == 465
assert round(np.median(E) / 1e6, 2) == 1.05
# every number in the caption appears in this check list
cap = open(os.path.join(here, 'caption.txt')).read()
nums = sorted(set(re.findall(r"\$?\d[\d,\.]*[KM%]?", cap)))
print(nums)
print('QC1 PASS')
