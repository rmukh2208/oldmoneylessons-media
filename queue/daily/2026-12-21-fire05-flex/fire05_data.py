"""Early Retirement (FIRE) No. 05 data (Dec 21 idea lab): flexible spending that only cuts.
Flo: starts at 5% of $1M ($50K), cuts her spending 10% after every year her mix lost money after inflation, and never raises it back.
Wes: spends a fixed $40K a year, raised with inflation (the 4% rule).
Both: $1M, 60% S&P 500 (dividends) + 40% 10-year Treasuries, rebalanced yearly, real (after-inflation) returns,
spending taken at the START of each year, 40-year retirements starting 1928 to 1986 (59 starts), no fees or taxes.
Source: Damodaran (NYU Stern) histretSP.xls, retrieved Dec 21, 2026 (Returns by year: S&P 500 incl. dividends, 10-year T-bond, CPI)."""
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
Y0 = 1928; N = len(Y); HZ = 40; START = 1_000_000
def mixr(m=0.6): return m * RS + (1 - m) * RB

def sim(a, w0, flex, cut=0.10, H=HZ, m=0.6, back=False):
    """Returns dict: spend list (one per year actually funded, last one may be partial), total, end balance, year ran out (1-based) or None.
    flex: cut spending by `cut` in any year that follows a year with a negative real portfolio return.
    back=False: the cut is permanent (never raised back). back=True: the cut lasts one year only."""
    M = mixr(m); v = 1.0; base = w0; prev = None; sp = []
    for k in range(a, a + H):
        s = base
        if flex and prev is not None and prev < 0:
            if back: s = base * (1 - cut)
            else: base *= 1 - cut; s = base
        if v < s:
            sp.append(v); return dict(sp=sp, tot=sum(sp), end=0.0, out=k - a + 1)
        v -= s; sp.append(s); v *= 1 + M[k]; prev = M[k]
    return dict(sp=sp, tot=sum(sp), end=v, out=None)

NS = N - HZ + 1                       # 59 starts, 1928 to 1986
FLO = [sim(a, 0.05, True) for a in range(NS)]
WES = [sim(a, 0.04, False) for a in range(NS)]
assert NS == 59 and Y0 + NS - 1 == 1986
FLO_OUT = sum(r['out'] is not None for r in FLO); WES_OUT = sum(r['out'] is not None for r in WES)
WES_OUT_YEARS = [(Y0 + a, WES[a]['out']) for a in range(NS) if WES[a]['out']]
LESS = sum(f['tot'] < w['tot'] for f, w in zip(FLO, WES))           # Flo spent less in total
MED_TOT_F = float(np.median([r['tot'] for r in FLO])); MED_TOT_W = float(np.median([r['tot'] for r in WES]))
MIN_GAP = min(w['tot'] - f['tot'] for f, w in zip(FLO, WES)); MIN_GAP_YR = Y0 + int(np.argmin([w['tot'] - f['tot'] for f, w in zip(FLO, WES)]))
CHECK = [1, 10, 40]               # year of retirement shown as bars
def med_spend(R, y): return float(np.median([r['sp'][y - 1] if len(r['sp']) >= y and r['out'] != y else 0.0 for r in R]))
BARS_F = [med_spend(FLO, y) for y in CHECK]; BARS_W = [med_spend(WES, y) for y in CHECK]
BELOW = [next(i + 1 for i, s in enumerate(r['sp']) if s < 0.04) for r in FLO]   # first year Flo spends less than Wes's $40K
MED_BELOW = float(np.median(BELOW))
NEGS = [int(sum(mixr()[k] < 0 for k in range(a, a + HZ))) for a in range(NS)]
MED_NEG, MIN_NEG, MAX_NEG = float(np.median(NEGS)), min(NEGS), max(NEGS)
MED_END_F = float(np.median([r['end'] for r in FLO])); MED_END_W = float(np.median([r['end'] for r in WES]))
LAST_MIN_F = min(r['sp'][-1] for r in FLO); LAST_MAX_F = max(r['sp'][-1] for r in FLO)
# robustness
FIX50_OUT = sum(sim(a, 0.05, False)['out'] is not None for a in range(NS))
BACK_OUT = sum(sim(a, 0.05, True, back=True)['out'] is not None for a in range(NS))
C5 = [sim(a, 0.05, True, cut=0.05) for a in range(NS)]
C5_OUT = sum(r['out'] is not None for r in C5); C5_MORE = sum(f['tot'] > w['tot'] for f, w in zip(C5, WES))
NS30 = N - 30 + 1
F30 = [sim(a, 0.05, True, H=30) for a in range(NS30)]; W30 = [sim(a, 0.04, False, H=30) for a in range(NS30)]
MORE30 = sum(f['tot'] > w['tot'] for f, w in zip(F30, W30)); W30_OUT = sum(r['out'] is not None for r in W30); F30_OUT = sum(r['out'] is not None for r in F30)
MIXES = {}
for m in (0.4, 0.8, 1.0):
    Fm = [sim(a, 0.05, True, m=m) for a in range(NS)]; Wm = [sim(a, 0.04, False, m=m) for a in range(NS)]
    MIXES[m] = (sum(f['tot'] < w['tot'] for f, w in zip(Fm, Wm)), sum(r['out'] is not None for r in Fm), sum(r['out'] is not None for r in Wm))

if __name__ == "__main__":
    print('starts', NS, 'Flo out', FLO_OUT, 'Wes out', WES_OUT, WES_OUT_YEARS)
    print('Flo spent less total in', LESS, 'of', NS, 'median totals', MED_TOT_F, MED_TOT_W, 'smallest gap', MIN_GAP, MIN_GAP_YR)
    print('bars (median spend in year)', CHECK, [round(x * START) for x in BARS_F], [round(x * START) for x in BARS_W])
    print('Flo below $40K from year (median)', MED_BELOW, 'range', min(BELOW), max(BELOW))
    print('losing years in 40', MED_NEG, MIN_NEG, MAX_NEG)
    print('median end balance', MED_END_F, MED_END_W, 'Flo last-year spend range', LAST_MIN_F, LAST_MAX_F)
    print('fixed $50K out', FIX50_OUT, 'one-year cut out', BACK_OUT, '5% cut: out', C5_OUT, 'spent more than Wes', C5_MORE)
    print('30y: Flo more in', MORE30, 'of', NS30, 'outs F/W', F30_OUT, W30_OUT)
    print('mixes (Flo less, Flo out, Wes out)', MIXES)
