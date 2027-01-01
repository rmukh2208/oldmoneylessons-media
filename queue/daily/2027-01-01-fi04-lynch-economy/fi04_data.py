"""Famous Investors No. 04 (Jan 1, 2027 idea lab): Peter Lynch, "if you spend 13 minutes a year on economics,
you've wasted 10 minutes" (PBS Frontline, Betting on the Market, interview c. 1996).
Made-up people: Jill holds U.S. stocks every year. Otto knows the future: he knows in advance every year the U.S.
economy will shrink (real GDP down for the calendar year) and holds 3-month T-bills in those years, stocks otherwise.
$10K at the start of 1930 to the end of 2025, after inflation, no taxes or fees, year-end data.
Sources: Damodaran (NYU Stern) histretSP.xls (S&P 500 incl. dividends, 3-month T-bill, CPI inflation), retrieved
Jan 1, 2027; BEA real GDP % change from preceding year (FRED A191RL1A225NBEA via ALFRED, vintage 2027-01-01);
NBER recession months (FRED USREC via ALFRED) for a robustness check."""
import os, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
d = pd.read_excel(os.path.join(HERE, 'data', 'histretSP.xls'), 'Returns by year', header=None)
hdr = [str(x) for x in d.iloc[19]]
assert 'S&P 500 (includes dividends)' in hdr[1] and 'T.Bill' in hdr[3] and 'Inflation' in hdr[20]
rows = d.iloc[20:].copy(); rows = rows[pd.to_numeric(rows[0], errors='coerce').notna()]
rows[0] = rows[0].astype(int); rows = rows[(rows[0] >= 1930) & (rows[0] <= 2025)]
Y = rows[0].tolist(); assert Y == list(range(1930, 2026))
S, TB, INF = (rows[c].astype(float).values for c in (1, 3, 20))
def real(x): return (1 + x) / (1 + INF) - 1
SR, TR = real(S), real(TB)
g = pd.read_csv(os.path.join(HERE, 'data', 'A191RL1A225NBEA.csv'))
G = dict(zip(g.iloc[:, 0].str[:4].astype(int), g.iloc[:, 1].astype(float)))
GDP = np.array([G[y] for y in Y])
SHRANK = GDP < 0
r = pd.read_csv(os.path.join(HERE, 'data', 'USREC.csv')); r['y'] = r.iloc[:, 0].str[:4].astype(int)
RECYR = np.array([bool(r[r.y == y].iloc[:, 1].max()) for y in Y])

def grow(ret, a=0, b=None): return 10_000 * float(np.prod(1 + ret[a:b]))
OTTO_R = np.where(SHRANK, TR, SR)
JILL = grow(SR); OTTO = grow(OTTO_R)
N_SHRANK = int(SHRANK.sum())
SHRANK_YEARS = [y for y, s in zip(Y, SHRANK) if s]
UP_IN_SHRANK = int((S[SHRANK] > 0).sum())            # nominal price+dividend gain
UP_REAL_IN_SHRANK = int((SR[SHRANK] > 0).sum())       # after inflation
BEAT_TB_IN_SHRANK = int((SR[SHRANK] > TR[SHRANK]).sum())
TB_WIN_YEARS = [y for y, sr, tr, k in zip(Y, SR, TR, SHRANK) if k and tr >= sr]
MED_S_SHRANK = float(np.median(SR[SHRANK]))
# 30-year windows (overlapping): did Otto ever end ahead?
W30 = [(Y[a], grow(SR, a, a + 30), grow(OTTO_R, a, a + 30)) for a in range(len(Y) - 29)]
OTTO_AHEAD30 = sum(o > j for _, j, o in W30)
W20 = [(Y[a], grow(SR, a, a + 20), grow(OTTO_R, a, a + 20)) for a in range(len(Y) - 19)]
OTTO_AHEAD20 = sum(o > j for _, j, o in W20)
# cutoff sweep: dodge every year with growth under X%
SWEEP = {t: (int((GDP < t).sum()), grow(np.where(GDP < t, TR, SR))) for t in (0, 0.5, 1, 1.5, 2, 2.5, 3, 4)}
# robustness: dodge any year with an NBER recession month; postwar start; nominal
REC = (int(RECYR.sum()), grow(np.where(RECYR, TR, SR)))
i47 = Y.index(1947)
POSTWAR = (grow(SR, i47), grow(OTTO_R, i47))
NOMINAL = (10_000 * float(np.prod(1 + S)), 10_000 * float(np.prod(1 + np.where(SHRANK, TB, S))))
CORR = float(np.corrcoef(GDP, SR)[0, 1])
# the 5 shrinking years when stocks fell (what Otto did dodge)
DOWN_SHRANK = [(y, round(float(s) * 100, 1)) for y, s, k in zip(Y, SR, SHRANK) if k and s <= 0]
BIG_MISSED = sorted([(round(float(s) * 100, 1), y) for y, s, k in zip(Y, SR, SHRANK) if k and s > 0], reverse=True)

if __name__ == '__main__':
    print('Jill', round(JILL), 'Otto', round(OTTO), 'ratio', round(JILL / OTTO, 2))
    print('shrank', N_SHRANK, SHRANK_YEARS)
    print('stocks up (nominal)', UP_IN_SHRANK, 'real up', UP_REAL_IN_SHRANK, 'beat tbills', BEAT_TB_IN_SHRANK, 'median real', round(MED_S_SHRANK * 100, 1))
    print('tbills won', TB_WIN_YEARS); print('down years dodged', DOWN_SHRANK); print('missed', BIG_MISSED)
    print('30y windows', len(W30), 'otto ahead', OTTO_AHEAD30, '| 20y', len(W20), OTTO_AHEAD20)
    print('sweep', {k: (n, round(v)) for k, (n, v) in SWEEP.items()})
    print('recession-month years', REC[0], round(REC[1]), 'postwar', [round(x) for x in POSTWAR], 'nominal', [round(x) for x in NOMINAL])
    print('corr GDP vs real stock return', round(CORR, 3))
