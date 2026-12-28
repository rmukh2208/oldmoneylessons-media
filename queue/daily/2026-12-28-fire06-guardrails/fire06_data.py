"""Early Retirement (FIRE) No. 06 data (Dec 28 idea lab): guardrails that cut AND raise.
Mona: starts at 5% of $1M ($50K), keeps it level after inflation, but cuts 10% when that year's spending would be more than 6% of her balance
      and raises 10% when it would be less than 4% (guardrails both ways).
Ezra: spends a fixed $40K a year, raised with inflation (the 4% rule).
Both: $1M, 60% S&P 500 (dividends) + 40% 10-year Treasuries, rebalanced yearly, real (after-inflation) returns,
spending taken at the START of each year, 40-year retirements starting 1928 to 1986 (59 starts), no fees or taxes.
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
Y0 = 1928; N = len(Y); HZ = 40; START = 1_000_000
def mixr(m=0.6): return m * RS + (1 - m) * RB

def run(a, w0, guard, H=HZ, m=0.6, up=1.2, lo=0.8, step=0.10, raises=True):
    """One retirement. Spending s (fraction of the starting $1M, real). guard=True: from year 2 on, if s / balance > w0*up cut s by step,
    if s / balance < w0*lo raise s by step (changes stick). Returns spend list (last entry partial if ran out), total, end balance, out year (1-based) or None."""
    M = mixr(m); v = 1.0; s = w0; sp = []
    for i, k in enumerate(range(a, a + H)):
        if guard and i > 0:
            r = s / v
            if r > w0 * up: s *= 1 - step
            elif raises and r < w0 * lo: s *= 1 + step
        if v < s:
            sp.append(v); return dict(sp=sp, tot=sum(sp), end=0.0, out=i + 1)
        v -= s; sp.append(s); v *= 1 + M[k]
    return dict(sp=sp, tot=sum(sp), end=v, out=None)

NS = N - HZ + 1; assert NS == 59 and Y0 + NS - 1 == 1986
MONA = [run(a, 0.05, True) for a in range(NS)]
EZRA = [run(a, 0.04, False) for a in range(NS)]
MONA_OUT = sum(r['out'] is not None for r in MONA); EZRA_OUT = sum(r['out'] is not None for r in EZRA)
EZRA_OUT_YEARS = [(Y0 + a, EZRA[a]['out']) for a in range(NS) if EZRA[a]['out']]
MORE = sum(m_['tot'] > e['tot'] for m_, e in zip(MONA, EZRA))           # Mona spent more in total
LESS_YEARS = [Y0 + a for a in range(NS) if MONA[a]['tot'] <= EZRA[a]['tot']]
MED_TOT_M = float(np.median([r['tot'] for r in MONA])); MED_TOT_E = float(np.median([r['tot'] for r in EZRA]))
MED_END_M = float(np.median([r['end'] for r in MONA])); MED_END_E = float(np.median([r['end'] for r in EZRA]))
LOWS = [min(r['sp']) for r in MONA]
MED_LOW_M = float(np.median(LOWS)); MIN_LOW_M = min(LOWS); MIN_LOW_YR = Y0 + int(np.argmin(LOWS))
CHECK = [1, 20]
def med_at(R, y): return float(np.median([r['sp'][y - 1] if len(r['sp']) >= y and r['out'] != y else 0.0 for r in R]))
BARS_M = [med_at(MONA, y) for y in CHECK] + [MED_LOW_M]
BARS_E = [med_at(EZRA, y) for y in CHECK] + [float(np.median([min(r['sp']) if r['out'] is None else 0.0 for r in EZRA]))]
ALL = np.array([x for r in MONA for x in r['sp']])
SH_BELOW40 = float(np.mean(ALL < 0.04)); SH_BELOW30 = float(np.mean(ALL < 0.03)); SH_ABOVE50 = float(np.mean(ALL > 0.05))
YRS_BELOW40 = [int(sum(x < 0.04 for x in r['sp'])) for r in MONA]; MED_YRS_BELOW40 = float(np.median(YRS_BELOW40))
# the 1966 start (worst for the fixed plan)
i66 = 1966 - Y0
E66_OUT = EZRA[i66]['out']; E66_OUT_CAL = 1966 + E66_OUT - 1
M66_LOW = min(MONA[i66]['sp']); M66_LOW_CAL = 1966 + int(np.argmin(MONA[i66]['sp']))
M66_TOT = MONA[i66]['tot']; E66_TOT = EZRA[i66]['tot']
M66_BELOW40 = int(sum(x < 0.04 for x in MONA[i66]['sp']))
# robustness sweeps
SWEEP = {}
for up, lo, st in ((1.2, 0.8, 0.10), (1.2, 0.8, 0.05), (1.25, 0.75, 0.10), (1.15, 0.85, 0.10), (1.3, 0.7, 0.10)):
    G = [run(a, 0.05, True, up=up, lo=lo, step=st) for a in range(NS)]
    SWEEP[(up, lo, st)] = (sum(g['tot'] > e['tot'] for g, e in zip(G, EZRA)), sum(g['out'] is not None for g in G))
MIXES = {}
for m in (0.4, 0.8, 1.0):
    G = [run(a, 0.05, True, m=m) for a in range(NS)]; E = [run(a, 0.04, False, m=m) for a in range(NS)]
    MIXES[m] = (sum(g['tot'] > e['tot'] for g, e in zip(G, E)), sum(g['out'] is not None for g in G), sum(e['out'] is not None for e in E))
HOR = {}
for H in (30, 50):
    ns = N - H + 1; G = [run(a, 0.05, True, H=H) for a in range(ns)]; E = [run(a, 0.04, False, H=H) for a in range(ns)]
    HOR[H] = (sum(g['tot'] > e['tot'] for g, e in zip(G, E)), ns, sum(g['out'] is not None for g in G), sum(e['out'] is not None for e in E))
# guardrails started at 4% (same start as Ezra)
G4 = [run(a, 0.04, True) for a in range(NS)]
G4_MORE = sum(g['tot'] > e['tot'] for g, e in zip(G4, EZRA)); G4_OUT = sum(g['out'] is not None for g in G4)

# cut-only version of the same guardrails (no raises)
CO = [run(a, 0.05, True, raises=False) for a in range(NS)]
CO_MORE = sum(g['tot'] > e['tot'] for g, e in zip(CO, EZRA)); CO_OUT = sum(g['out'] is not None for g in CO)
CO_MED_TOT = float(np.median([r['tot'] for r in CO]))
FIX50_OUT = sum(run(a, 0.05, False)['out'] is not None for a in range(NS))
WORST_STARTS = [Y0 + i for i, x in enumerate(LOWS) if abs(x - MIN_LOW_M) < 1e-12]

if __name__ == "__main__":
    print('starts', NS, 'Mona out', MONA_OUT, 'Ezra out', EZRA_OUT, EZRA_OUT_YEARS)
    print('Mona spent more total in', MORE, 'of', NS, 'less/equal in', LESS_YEARS)
    print('median totals', MED_TOT_M, MED_TOT_E, 'median end', MED_END_M, MED_END_E)
    print('bars', CHECK, '+low', [round(x * START) for x in BARS_M], [round(x * START) for x in BARS_E])
    print('Mona lowest year median', MED_LOW_M, 'min', MIN_LOW_M, MIN_LOW_YR)
    print('share years <40K', SH_BELOW40, '<30K', SH_BELOW30, '>50K', SH_ABOVE50, 'median yrs <40K per retirement', MED_YRS_BELOW40)
    print('1966: Ezra out year', E66_OUT, E66_OUT_CAL, 'Mona low', M66_LOW, M66_LOW_CAL, 'totals', M66_TOT, E66_TOT, 'Mona yrs<40K', M66_BELOW40)
    print('cut-only: more', CO_MORE, 'out', CO_OUT, 'medtot', CO_MED_TOT); print('sweep', SWEEP); print('mixes', MIXES); print('horizons', HOR); print('4% start guardrails: more', G4_MORE, 'out', G4_OUT)
