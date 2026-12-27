"""Economic Signals No. 04 data (Dec 27 idea lab). Weekly initial jobless claims (FRED/ALFRED ICSA, seasonally adjusted,
vintage Dec 24 2026) as a share of the civilian labor force (CLF16OV, monthly, the week's month; latest month carried
forward). Claims measure = 4-week average of weekly claims / labor force. Expansions = runs of USREC == 0 (FRED NBER-based,
first recession month = month after the NBER peak). For each completed expansion since 1967 (claims data start Jan 1967, so
the 1961 to 1969 expansion is covered only from 1967), the cycle low is the week with the lowest 4-week-average share;
gap = months from the low's month to the first recession month. Stocks: CRSP all U.S. stocks with dividends (Ken French
Mkt-RF + RF, CRSP 202610), from the end of the low month to the end of the NBER peak month, nominal."""
import pandas as pd, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
ic = pd.read_csv(f'{D}/ICSA.csv'); ic.columns = ['d', 'v']; ic['d'] = pd.to_datetime(ic.d); ic['v'] = pd.to_numeric(ic.v, errors='coerce'); ic = ic.dropna().reset_index(drop=True)
lf = pd.read_csv(f'{D}/CLF16OV.csv'); lf.columns = ['d', 'lf']; lf['lf'] = pd.to_numeric(lf.lf, errors='coerce')
lfs = pd.Series(lf.lf.values, index=pd.PeriodIndex(lf.d, freq='M')).dropna()
rec = pd.read_csv(f'{D}/USREC.csv'); rec.columns = ['d', 'r']; rr = pd.Series(rec.r.values, index=pd.PeriodIndex(rec.d, freq='M'))
ic['m'] = ic.d.dt.to_period('M')
ic['lf'] = [lfs[m] if m in lfs.index else lfs.iloc[-1] for m in ic.m]
ic['a4'] = ic.v.rolling(4).mean()
ic['share1'] = ic.v / (ic.lf * 1000) * 100
ic['share4'] = ic.a4 / (ic.lf * 1000) * 100
def expansions(since='1966-01'):
    r = rr[rr.index >= pd.Period(since, 'M')]; out = []; cur = None
    for m, v in r.items():
        if v == 0 and cur is None: cur = m
        if v == 1 and cur is not None: out.append((cur, m)); cur = None
    if cur is not None: out.append((cur, None))
    return out
def table(col='share4', near=0.10):
    rows = []
    for a, b in expansions():
        w = ic[(ic.m >= a) & ((ic.m < b) if b is not None else True)].dropna(subset=[col])
        lo = w.loc[w[col].idxmin()]
        first_near = w[w[col] <= lo[col] * (1 + near)].iloc[0]
        rows.append(dict(exp_start=a, rec_start=b, low_week=lo.d, low_share=float(lo[col]), low_claims=float(lo.a4 if col == 'share4' else lo.v),
                         gap=None if b is None else (b - lo.m).n,
                         near_months=None if b is None else (b - first_near.m).n))
    return pd.DataFrame(rows)
T = table()
DONE = T[T.rec_start.notna()].reset_index(drop=True)
YEARS = [p.year for p in DONE.rec_start]
GAPS = [int(g) for g in DONE.gap]
GMIN, GMAX = min(GAPS), max(GAPS)
MED = float(pd.Series(GAPS).median())
N = len(GAPS)
# stocks from end of low month through end of NBER peak month (month before first recession month)
rows = []
for l in open(f'{D}/F-F_Research_Data_Factors.csv'):
    if 'Annual' in l: break
    p = [x.strip() for x in l.split(',')]
    if len(p) == 5 and len(p[0]) == 6 and p[0].isdigit():
        rows.append((pd.Period(p[0][:4] + '-' + p[0][4:], 'M'), (float(p[1]) + float(p[4])) / 100))
ff = pd.Series(dict(rows))
STK = []
for _, x in DONE.iterrows():
    lm = x.low_week.to_period('M'); STK.append(float((1 + ff[lm + 1:x.rec_start - 1]).prod() - 1))
DONE['stocks'] = STK
FLAT = 0.02
N_UP = sum(s > FLAT for s in STK); N_DOWN = sum(s < -FLAT for s in STK); N_FLAT = N - N_UP - N_DOWN
# latest readings
LAST = ic.iloc[-1]
LATEST_CLAIMS = int(LAST.v); LATEST_WEEK = LAST.d; LATEST_SHARE1 = float(LAST.share1); LATEST_SHARE4 = float(LAST.share4); LATEST_A4 = float(LAST.a4)
REC1 = ic.loc[ic.share1.idxmin()]  # record low weekly share
PRE = ic[ic.d < pd.Timestamp('2026-01-01')]
PRE_MIN_SHARE1 = PRE.loc[PRE.share1.idxmin()]
# lowest raw claims before the 2026 readings that is <= latest
lower_before = ic[(ic.v <= LATEST_CLAIMS) & (ic.d < pd.Timestamp('2026-01-01'))]
LAST_LOWER = lower_before.iloc[-1]  # most recent earlier week at or below the latest level
CUR_LOW = T[T.rec_start.isna()].iloc[0]
if __name__ == '__main__':
    print(T.to_string()); print(DONE[['rec_start', 'gap', 'stocks']])
    print('gaps', GAPS, GMIN, GMAX, MED, 'up/down/flat', N_UP, N_DOWN, N_FLAT)
    print('latest', LATEST_WEEK.date(), LATEST_CLAIMS, round(LATEST_SHARE1, 4), round(LATEST_SHARE4, 4), LATEST_A4)
    print('record weekly share', REC1.d.date(), REC1.share1, 'pre-2026 min', PRE_MIN_SHARE1.d.date(), PRE_MIN_SHARE1.v, PRE_MIN_SHARE1.share1)
    print('last week at or below latest before 2026', LAST_LOWER.d.date(), LAST_LOWER.v)
    print('ties at latest level in 2026', list(ic[(ic.v == LATEST_CLAIMS)].d.dt.date))
    for col in ['share1', 'a4']:
        t = table(col); print(col, [int(g) for g in t.gap.dropna()], [d.date() for d in t.low_week])
# previous record low of the 4-week share before the current run of 2026 lows (any reading before 2026)
PRE4 = ic[ic.d < pd.Timestamp('2026-01-01')].dropna(subset=['share4'])
PREV4 = PRE4.loc[PRE4.share4.idxmin()]
PCT_BELOW_PREV4 = 1 - LATEST_SHARE4 / float(PREV4.share4)
N_181_2026 = int(((ic.v == LATEST_CLAIMS) & (ic.d >= pd.Timestamp('2026-01-01'))).sum())
