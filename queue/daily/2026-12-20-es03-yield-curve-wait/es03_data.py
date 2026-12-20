"""Economic Signals No. 03 data (Dec 20 idea lab). Yield curve = 10-year Treasury yield minus 3-month T-bill rate,
monthly averages (FRED GS10, TB3MS via ALFRED, retrieved Dec 20, 2026). New inversion = a month with a negative spread after
12+ months with none. Stocks = CRSP all U.S. stocks (Ken French Mkt-RF + RF), T-bills = 1-month T-bill (Ken French RF),
monthly through Oct 2026. After inflation with CPI-U (CPIAUCSL). Ivy/Jo sell at the end of each new-inversion month, hold
T-bills for N months, then go back to stocks. Hal holds stocks throughout. $10K from the start of Jan 1966."""
import os, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, 'data')
def fred(s):
    d = pd.read_csv(os.path.join(D, s + '.csv')); d.columns = ['date', s]; d['date'] = pd.to_datetime(d['date'])
    d[s] = pd.to_numeric(d[s], errors='coerce'); return d.set_index('date')[s].dropna()
rows = []
for l in open(os.path.join(D, 'F-F_Research_Data_Factors.csv')):
    p = [x.strip() for x in l.split(',')]
    if len(p) == 5 and len(p[0]) == 6 and p[0].isdigit(): rows.append(p)
    elif rows and len(p) == 5 and len(p[0]) == 4: break
ff = pd.DataFrame(rows, columns=['ym', 'mrf', 'smb', 'hml', 'rf']); ff.index = pd.to_datetime(ff.ym, format='%Y%m')
STK = (ff.mrf.astype(float) + ff.rf.astype(float)) / 100; RF = ff.rf.astype(float) / 100
SPREAD = (fred('GS10') - fred('TB3MS')).dropna(); CPI = fred('CPIAUCSL'); REC = fred('USREC')
def starts(gap=12):
    inv = SPREAD < 0
    return [d for i, d in enumerate(SPREAD.index) if inv.iloc[i] and i >= gap and not inv.iloc[i - gap:i].any()]
START, END = pd.Timestamp('1966-01-01'), STK.index[-1]
IDX = STK.index[(STK.index >= START) & (STK.index <= END)]
INFL = CPI.loc[END] / CPI.loc[START - pd.DateOffset(months=1)]
AMT = 10_000
def wealth(N, gap=12, idx=IDX, infl=INFL):
    pos = np.ones(len(idx), bool)
    if N:
        for s in starts(gap): pos[(idx > s) & (idx <= s + pd.DateOffset(months=N))] = False
    r = np.where(pos, STK.reindex(idx).values, RF.reindex(idx).values)
    return AMT * np.prod(1 + r) / infl
SIG = starts(12)
HAL = wealth(0); IVY_N, JO_N = 17, 24
IVY = wealth(IVY_N); JO = wealth(JO_N)
SWEEP = {N: wealth(N) for N in range(1, 37)}
BEAT = sum(v > HAL for v in SWEEP.values()); TRAIL = sum(v < HAL for v in SWEEP.values())
NARROW = sum(1 for v in SWEEP.values() if HAL < v < HAL * 1.04)
BEST_N = max(SWEEP, key=SWEEP.get); WORST_N = min(SWEEP, key=SWEEP.get)
RSTART = [d for i, d in enumerate(REC.index) if i and REC.iloc[i] == 1 and REC.iloc[i - 1] == 0 and d >= pd.Timestamp('1960-01-01')]
def lead(s):
    n = [r for r in RSTART if r > s]
    return (n[0].year - s.year) * 12 + n[0].month - s.month if n else None
if __name__ == '__main__':
    print('signals', [d.strftime('%Y-%m') for d in SIG])
    print('leads', [lead(s) for s in SIG])
    print('hal %.0f ivy %.0f jo %.0f ratio ivy/jo %.2f ivy/hal %.2f jo/hal %.2f' % (HAL, IVY, JO, IVY / JO, IVY / HAL, JO / HAL))
    print('beat', BEAT, 'trail', TRAIL, 'best', BEST_N, 'worst', WORST_N)
    print('last spread', SPREAD.index[-1].date(), SPREAD.iloc[-1], 'END', END.date())
    for g in (6, 24):
        print('gap', g, len(starts(g)), 'ivy/hal %.2f jo/hal %.2f' % (wealth(17, g) / HAL, wealth(24, g) / HAL))
    print('months out ivy', IVY_N * len(SIG), 'jo', JO_N * len(SIG))
    print('recessions', [d.strftime('%Y-%m') for d in RSTART])
