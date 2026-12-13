"""Economic Signals No. 02 data (Dec 13 idea lab). Real-time Sahm rule (FRED SAHMREALTIME) vs NBER recessions (FRED USREC).
Signal = first month the real-time reading is >= 0.50 after at least 6 months below 0.50 (the Dec 1959 first reading, 0.77,
is the tail of the 1958 recession and is skipped). A signal is matched to a recession if it falls from 12 months before
the recession's first month through its last month. Lag = signal month minus first recession month (FRED USREC convention,
the month after the NBER peak)."""
import pandas as pd, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
s = pd.read_csv(f'{D}/SAHMREALTIME.csv', parse_dates=[0], index_col=0).iloc[:, 0]
r = pd.read_csv(f'{D}/USREC.csv', parse_dates=[0], index_col=0).iloc[:, 0]
u = pd.read_csv(f'{D}/UNRATE.csv', parse_dates=[0], index_col=0).iloc[:, 0]
def mdiff(a, b): return (b.year - a.year) * 12 + (b.month - a.month)
def recessions(rr, since):
    rr = rr[rr.index >= since]
    st = list(rr[(rr == 1) & (rr.shift(1) == 0)].index); en = list(rr[(rr == 1) & (rr.shift(-1) == 0)].index)
    return [(a, [e for e in en if e >= a][0]) for a in st]
def signals(ss, thr=0.5, gap=6, strict=False):
    above = (ss > thr) if strict else (ss >= thr - 1e-9)
    out = []
    for i, t in enumerate(ss.index):
        if i == 0 or not above.iloc[i]: continue
        prev = above.iloc[max(0, i - gap):i]
        if len(prev) == gap and not prev.any(): out.append(t)
    return out
def table(shift=0, **kw):
    recs = recessions(r, s.index[0]); sig = signals(s, **kw); rows = []
    for t in sig:
        m = [(a, b) for a, b in recs if a - pd.DateOffset(months=12) <= t <= b]
        a = m[0][0] if m else None
        rows.append(dict(signal=t, value=float(s[t]), rec_start=a, lag=(mdiff(a, t) + shift) if a is not None else None))
    return recs, pd.DataFrame(rows)
RECS, TAB = table()
HITS = TAB.dropna(subset=['rec_start']).drop_duplicates('rec_start')
FALSE = TAB[TAB.rec_start.isna()]
N_REC = len(RECS); N_CAUGHT = HITS.rec_start.nunique()
LAGS = [int(x) for x in HITS.lag]; YEARS = [a.year for a in HITS.rec_start]
N_AFTER = sum(1 for x in LAGS if x > 0); MED = float(pd.Series(LAGS).median())
FALSE_YEARS = [t.year for t in FALSE.signal]
LATEST = (s.index[-1], float(s.iloc[-1])); LATEST_U = float(u.iloc[-1])
if __name__ == '__main__':
    print(TAB.to_string()); print('recessions', N_REC, 'caught', N_CAUGHT, 'after start', N_AFTER, 'median lag', MED)
    print('lags', list(zip(YEARS, LAGS)), 'false', FALSE_YEARS, 'latest', LATEST, LATEST_U)
    for lab, kw in [('peak-month convention', dict(shift=1)), ('strict >0.5', dict(strict=True)), ('gap 3', dict(gap=3)), ('gap 12', dict(gap=12))]:
        rc, tb = table(**kw); h = tb.dropna(subset=['rec_start']).drop_duplicates('rec_start')
        print(lab, 'caught', h.rec_start.nunique(), 'after', int((h.lag > 0).sum()), 'lags', list(h.lag.astype(int)), 'false', [t.year for t in tb[tb.rec_start.isna()].signal])

# Jobless-rate path around each alarm (revised UNRATE, today's vintage). Low = min in the 12 months before the recession's
# first month; peak = max from the first month until 48 months later or the month before the next recession, whichever is first.
def jobless_path():
    starts = [a for a, b in RECS]; out = []
    for _, h in HITS.iterrows():
        a, t = h.rec_start, h.signal; nxt = [x for x in starts if x > a]
        end = a + pd.DateOffset(months=48)
        if nxt: end = min(end, nxt[0] - pd.DateOffset(months=1))
        lo = u[a - pd.DateOffset(months=12):a].min(); w = u[a:end]; pk = w.max(); pkd = w.idxmax()
        out.append(dict(year=a.year, share=(u[t] - lo) / (pk - lo), months_to_peak=mdiff(t, pkd)))
    return pd.DataFrame(out)
JP = jobless_path()
MOST_AFTER = JP[JP.share < 0.5]
N_MOST_AFTER = len(MOST_AFTER); RISE_MIN, RISE_MAX = int(MOST_AFTER.months_to_peak.min()), int(MOST_AFTER.months_to_peak.max())
