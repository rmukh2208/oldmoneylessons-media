"""Retirement timing (Dec 29 idea lab): Glen retires in 1937 and his first year loses 23% after inflation; Bess retires in 1965 and her first year gains 6%.
Same plan: $1M, 60% S&P 500 (dividends) + 40% 10-year Treasuries, rebalanced yearly, $40K a year raised with inflation (the 4% rule),
spending taken at the START of each year, real (after-inflation) returns, 30-year retirements, no fees or taxes.
Base rate: all 69 thirty-year retirements starting 1928 to 1996.
Source: Damodaran (NYU Stern) histretSP.xls, retrieved Dec 28, 2026 (Returns by year: S&P 500 incl. dividends, 10-year T-bond, CPI)."""
import os, pandas as pd, numpy as np
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'histretSP.xls')
d = pd.read_excel(F, 'Returns by year', header=None)
hdr = [str(x) for x in d.iloc[19]]
assert 'S&P 500 (includes dividends)' in hdr[1] and 'T. Bond (10-year)' in hdr[4] and 'Inflation' in hdr[20]
rows = d.iloc[20:].copy(); rows = rows[pd.to_numeric(rows[0], errors='coerce').notna()]
rows[0] = rows[0].astype(int); rows = rows[(rows[0] >= 1928) & (rows[0] <= 2025)]
Y = rows[0].tolist(); assert Y == list(range(1928, 2026))
S = rows[1].astype(float).values; BD = rows[4].astype(float).values; INF = rows[20].astype(float).values
RS = (1 + S) / (1 + INF) - 1; RB = (1 + BD) / (1 + INF) - 1
Y0 = 1928; N = len(Y); H = 30; START = 1_000_000; W = 0.04
MIX = 0.6 * RS + 0.4 * RB

def run(a, w=W, h=H, mix=MIX):
    """Balances (fraction of $1M, real) at the end of each year; out = calendar year the money ran short (could not pay that year's full spending)."""
    v = 1.0; path = []
    for i in range(h):
        if v < w: return dict(path=path, end=0.0, out=Y0 + a + i)
        v = (v - w) * (1 + mix[a + i]); path.append(v)
    return dict(path=path, end=v, out=None)

NS = N - H + 1; assert NS == 69 and Y0 + NS - 1 == 1996
ALL = {Y0 + a: run(a) for a in range(NS)}
OUTS = [y for y, r in ALL.items() if r['out']]
FIRST = {y: MIX[y - Y0] for y in ALL}
NEG = [y for y in ALL if FIRST[y] < 0]
NEG_LASTED = sum(1 for y in NEG if not ALL[y]['out'])
OUTS_POS_FIRST = [y for y in OUTS if FIRST[y] > 0]
FIRST_RANK_1937 = sorted(ALL, key=lambda y: FIRST[y]).index(1937) + 1   # 1 = worst first year
G, B = ALL[1937], ALL[1965]
G1, B1 = FIRST[1937], FIRST[1965]
G_BAL = [G['path'][0], G['path'][9], G['end']]; B_BAL = [B['path'][0], B['path'][9], B['end']]
B_OUT = B['out']; B_OUT_YEAR_N = B_OUT - 1965 + 1
# retirement year from which Glen's end-of-year balance stayed above Bess's for good
_gb = [G['path'][i] > (B['path'][i] if i < len(B['path']) else 0.0) for i in range(H)]
AHEAD_FOR_GOOD_N = next(i + 1 for i in range(H) if all(_gb[i:]))
FIRST_AHEAD_N = _gb.index(True) + 1
def ann(a, n): return float(np.prod(1 + MIX[a:a + n]) ** (1 / n) - 1)
G30, B30 = ann(1937 - Y0, 30), ann(1965 - Y0, 30)
def infl(a, n): return float(np.prod(1 + INF[a:a + n]) ** (1 / n) - 1)
G_INF30, B_INF30 = infl(1937 - Y0, 30), infl(1965 - Y0, 30)
STOCK1_G, STOCK1_B = RS[1937 - Y0], RS[1965 - Y0]
# year-one returns of the 4 retirements that ran out
OUT_FIRST = {y: FIRST[y] for y in OUTS}
# sensitivity: 50/50 and 80/20 mixes for the two people
SENS = {}
for m in (0.5, 0.7, 0.8):
    mx = m * RS + (1 - m) * RB
    SENS[m] = (run(1937 - Y0, mix=mx)['end'], run(1965 - Y0, mix=mx)['out'])
if __name__ == '__main__':
    print('NEG', len(NEG), 'lasted', NEG_LASTED, 'OUTS', OUTS, OUT_FIRST)
    print('G1', G1, 'B1', B1, 'rank', FIRST_RANK_1937, 'stocks1', STOCK1_G, STOCK1_B)
    print('G_BAL', G_BAL, 'B_BAL', B_BAL, 'B_OUT', B_OUT, B_OUT_YEAR_N, 'AHEAD', FIRST_AHEAD_N, AHEAD_FOR_GOOD_N)
    print('30y real', G30, B30, 'infl', G_INF30, B_INF30); print('SENS', SENS)

# years (of the first 12) when Bess's end-of-year balance was above Glen's
_bp = B['path'] + [0.0] * (H - len(B['path']))
BESS_AHEAD_12 = sum(_bp[i] > G['path'][i] for i in range(12))
# inflation over the first 15 years of each start
INF15 = {y: infl(y - Y0, 15) for y in ALL}
INF15_OUTS = [INF15[y] for y in OUTS]; INF15_MED = float(np.median(list(INF15.values())))
# starts with first-15-year inflation at least as high as the lowest failure's
HIGH_INF = [y for y in ALL if INF15[y] >= min(INF15_OUTS) - 1e-12]
HIGH_INF_LASTED = [y for y in HIGH_INF if not ALL[y]['out']]
SENS80_END_B = run(1965 - Y0, mix=0.8 * RS + 0.2 * RB)['end']
