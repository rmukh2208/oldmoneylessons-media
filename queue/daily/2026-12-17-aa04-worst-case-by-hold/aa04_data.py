"""Asset Allocation No. 04 data (Dec 17 idea lab). Worst real result of every N-year hold, 100% stocks vs 60/40,
calendar years 1928 to 2025, annual rebalancing, no fees or taxes.
Source: Damodaran (NYU Stern) histretSP.xls, retrieved Dec 17, 2026: S&P 500 with dividends, 10-year Treasury bond, CPI inflation."""
import os, pandas as pd, numpy as np
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'histretSP.xls')
d = pd.read_excel(F, 'Returns by year', header=None)
hdr = [str(x) for x in d.iloc[19]]
assert 'S&P 500 (includes dividends)' in hdr[1] and 'T. Bond (10-year)' in hdr[4] and 'Inflation' in hdr[20]
rows = d.iloc[20:].copy(); rows = rows[pd.to_numeric(rows[0], errors='coerce').notna()]
rows[0] = rows[0].astype(int); rows = rows[(rows[0] >= 1928) & (rows[0] <= 2025)]
Y = rows[0].tolist(); assert Y == list(range(1928, 2026))
S = rows[1].astype(float).values; BD = rows[4].astype(float).values; INF = rows[20].astype(float).values
real = lambda r: (1 + r) / (1 + INF) - 1
RS, RB = real(S), real(BD)
STK = RS; MIX = 0.6 * RS + 0.4 * RB          # rebalanced to 60/40 each year
def windows(r, h): return np.array([np.prod(1 + r[k:k + h]) for k in range(len(r) - h + 1)])
def worst(r, h): g = windows(r, h); return g.min(), Y[g.argmin()]
HOLDS = [1, 10, 15, 20]   # 5-year worst (stocks -41.8%, 60/40 -24.3%) is in the caption
W_STK = [(worst(STK, h)[0] - 1) * 100 for h in HOLDS]
W_MIX = [(worst(MIX, h)[0] - 1) * 100 for h in HOLDS]
# crossover: shortest hold from which stocks' worst beat 60/40's worst at every longer hold up to 40 years
better = {h: worst(STK, h)[0] > worst(MIX, h)[0] for h in range(1, 41)}
CROSS = min(h for h in range(1, 41) if all(better[k] for k in range(h, 41)))
SHORTER_ALL_MIX = all(not better[h] for h in range(1, CROSS))
W20S, Y20S = worst(STK, 20); W20M, Y20M = worst(MIX, 20)
N20 = len(windows(STK, 20)); LOSS20_S = int((windows(STK, 20) < 1).sum()); LOSS20_M = int((windows(MIX, 20) < 1).sum())
W1S, Y1S = worst(STK, 1); W1M, Y1M = worst(MIX, 1)
MED20_S = float(np.median(windows(STK, 20))); MED20_M = float(np.median(windows(MIX, 20)))
WINS20 = int((windows(STK, 20) > windows(MIX, 20)).sum())
WORST_YR = {h: (worst(STK, h)[1], worst(MIX, h)[1]) for h in HOLDS}
if __name__ == "__main__":
    print("holds", HOLDS); print("stocks", [round(x, 1) for x in W_STK]); print("60/40 ", [round(x, 1) for x in W_MIX])
    print("worst start years", WORST_YR)
    print("CROSS", CROSS, "all shorter holds 60/40 worst better:", SHORTER_ALL_MIX)
    print("20y worst", W20S, Y20S, W20M, Y20M, "loss windows", LOSS20_S, LOSS20_M, "of", N20, "stocks ahead", WINS20, "median", MED20_S, MED20_M)
    print("1y worst", W1S, Y1S, W1M, Y1M)
