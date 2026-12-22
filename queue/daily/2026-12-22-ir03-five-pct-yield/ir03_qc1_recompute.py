"""QC round 1: independent recompute from raw CSVs with pandas (does not import ir03_data)."""
import pandas as pd, re
g = pd.read_csv('data/GS10.csv'); g.columns = ['d', 'y']; g['d'] = pd.to_datetime(g['d'])
c = pd.read_csv('data/CPIAUCNS.csv'); c.columns = ['d', 'cpi']; c['d'] = pd.to_datetime(c['d']); c = c.set_index('d')['cpi']
g['end'] = g['d'] + pd.DateOffset(years=10)
g = g[g['end'].isin(c.index)].copy()
g['inf'] = ((c.loc[g['end']].values / c.loc[g['d']].values) ** 0.1 - 1) * 100
g['sp'] = g['y'] - g['inf']
b = g[(g.y >= 4.5) & (g.y < 5.5)]
assert len(b) == 88 and (b.sp > 0).sum() == 63
lo = b[b.sp <= 0]; assert lo.d.dt.year.min() == 1965 and lo.d.dt.year.max() == 1968 and len(lo) == 25
assert round(b.sp.min(), 1) == -1.5 and round(b.sp.max(), 1) == 3.5
ned = g[g.d == '1967-08-01'].iloc[0]; lou = g[g.d == '2002-03-01'].iloc[0]
assert ned.y == lou.y == 5.28 and round(ned.inf, 1) == 6.2 and round(lou.inf, 1) == 2.5
assert round(-ned.sp, 1) == 0.9 and round(lou.sp, 1) == 2.8
s = g[(g.y >= 4.75) & (g.y < 5.25)]; assert (len(s), (s.sp > 0).sum()) == (41, 27)
s = g[(g.y >= 4) & (g.y < 6)]; assert (len(s), (s.sp > 0).sum()) == (213, 148)
assert sorted(set(s[s.sp <= 0].d.dt.year)) == [1964, 1965, 1966, 1967, 1968, 1971, 1972]
assert g.d.min() == pd.Timestamp('1953-04-01') and g.d.max() == pd.Timestamp('2016-11-01')
d = pd.read_csv('data/DGS10.csv'); d.columns = ['d', 'y']; d = d[pd.to_numeric(d.y, errors='coerce').notna()]
assert d.iloc[-1].d == '2026-12-21' and float(d.iloc[-1].y) == 5.02
# median check for "closest to typical"
assert round(b[b.sp > 0].sp.median(), 2) == 2.71 and round(lo.sp.median(), 2) == -0.97
cap = open('caption.txt').read(); assert not re.search('[\u2013\u2014]', cap) and len(cap) < 2200
assert round(10000*1.0528**10*c['1967-08-01']/c['1977-08-01'])==9157 and round(10000*1.0528**10*c['2002-03-01']/c['2012-03-01'])==13039
assert round(100*(g.sp>0).mean())==76 and round(100*63/88)==72
print('QC1 pass', len(cap))
