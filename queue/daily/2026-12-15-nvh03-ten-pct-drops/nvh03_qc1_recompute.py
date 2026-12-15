import os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
"""QC round 1: independent recompute from the raw files with pandas (does not import nvh_data)."""
import pandas as pd, numpy as np
raw = pd.read_csv(DATA+'/F-F_Research_Data_Factors_daily.csv', skiprows=4, names=['d','mkt_rf','smb','hml','rf'], dtype=str)
raw = raw[raw.d.str.strip().str.fullmatch(r'\d{8}', na=False)].copy()
raw['d'] = pd.to_datetime(raw.d.str.strip()); raw['r'] = (raw.mkt_rf.astype(float) + raw.rf.astype(float)) / 100
lvl = (1 + raw.set_index('d').r).cumprod()
assert lvl.index.is_monotonic_increasing and lvl.index[0] == pd.Timestamp('1926-07-01')
out = []
for y in range(1927, 2026):
    start = lvl[lvl.index.year == y - 1].iloc[-1]
    s = pd.concat([pd.Series([start]), lvl[lvl.index.year == y].reset_index(drop=True)])
    dd = (s / s.cummax() - 1).min(); ret = s.iloc[-1] / start - 1
    out.append((y, dd, ret))
df = pd.DataFrame(out, columns=['y','dd','ret'])
assert len(df) == 99
res = {}
for th in (0.1, 0.2, 0.3):
    b = df[df.dd <= -th]; res[th] = (int((b.ret > 0).sum()), int((b.ret <= 0).sum()))
print(res)
assert res == {0.1: (35, 22), 0.2: (10, 19), 0.3: (2, 9)}, res
# no year with ret exactly 0 ambiguity
assert (df.ret.abs() > 1e-4).all()
print('median drop all', round(df.dd.median()*100,1), 'median drop in up years', round(df[df.ret>0].dd.median()*100,1), 'up years', int((df.ret>0).sum()))
assert round(df[df.ret>0].dd.median()*100,1) == -9.8 and int((df.ret>0).sum()) == 75
# 30%+ up years
print('30%+ up years', df[(df.dd<=-0.3)&(df.ret>0)].y.tolist(), '10-15% bucket', len(df[(df.dd<=-0.1)&(df.dd>-0.15)]))
# S&P 500 2026 from FRED
sp = pd.read_csv(DATA+'/sp500.csv'); sp.columns=['d','v']; sp['d']=pd.to_datetime(sp.d); sp['v']=pd.to_numeric(sp.v, errors='coerce'); sp=sp.dropna()
y26 = sp[sp.d.dt.year==2026].set_index('d').v; e25 = sp[sp.d.dt.year==2025].v.iloc[-1]
pk = y26.idxmax(); tr = y26[pk:].idxmin()
print('peak', pk.date(), y26[pk], 'trough', tr.date(), y26[tr], round((y26[tr]/y26[pk]-1)*100,2), 'ytd', y26.index[-1].date(), round((y26.iloc[-1]/e25-1)*100,2), 'below peak now', round((y26.iloc[-1]/y26[pk]-1)*100,1))
assert str(pk.date())=='2026-10-06' and str(tr.date())=='2026-11-20' and round((y26[tr]/y26[pk]-1)*100,1)==-11.6
# 2026 so far in CRSP (through Oct 30)
s26 = pd.concat([pd.Series([lvl[lvl.index.year==2025].iloc[-1]]), lvl[lvl.index.year==2026].reset_index(drop=True)])
print('CRSP 2026 YTD to', lvl.index[-1].date(), round((s26.iloc[-1]/s26.iloc[0]-1)*100,1), 'max dd so far', round((s26/s26.cummax()-1).min()*100,1))
print('ALL QC1 ASSERTS PASS')
