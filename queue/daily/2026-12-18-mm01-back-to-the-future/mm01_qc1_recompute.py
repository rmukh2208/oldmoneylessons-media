"""QC round 1: recompute every MM01 number straight from the raw ALFRED CSV with pandas (independent of mm01_data)."""
import pandas as pd, re, os
H = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(H, 'data', 'CPIAUCNS_alfred_20261211.csv'), na_values=['.', ''])
df.columns = ['d', 'v']; df['y'] = df.d.str[:4].astype(int)
a = df.dropna().groupby('y').v.mean()
assert abs(a[2025] - 321.943) < 0.001  # BLS published 2025 annual average (11 months, Oct 2025 missing)
assert df[df.y == 2025].v.isna().sum() == 1
k = lambda s, n: 1000 * a[s] / a[s + n]
want = {'mae': [850, 498, 249], 'gus': [706, 551, 454]}
assert [round(k(1955, n)) for n in (10, 20, 30)] == want['mae']
assert [round(k(1985, n)) for n in (10, 20, 30)] == want['gus']
assert round(a[1985] / a[1955]) == 4 and round(a[2015] / a[1985], 1) == 2.2
k30 = pd.Series({s: k(s, 30) for s in range(1913, 1996)})
assert len(k30) == 83 and (k30 <= 500).sum() == 62
assert round(k30.min()) == 207 and k30.idxmin() == 1965 and round(k30.max()) == 833 and k30.idxmax() == 1920
assert round(k30.median()) == 391
assert (k30.loc[1932:1989] <= 500).all() and k30[1931] > 500
assert a[1985]/a[1955] >= 4 and 2 < a[2015]/a[1985] < 3
assert list(k30[(k30.index >= 1946) & (k30 > 500)].index) == [1990, 1991] and round(k30[1990]) == 505 and round(k30[1991]) == 503
# deflation claim: prices fell 1920 to 1922 and 1930 to 1933
assert a[1921] < a[1920] and a[1922] < a[1921] and a[1931] < a[1930] and a[1932] < a[1931] and a[1933] < a[1932]
# rounding edge: values near $500 thresholds
print('near 500:', {s: round(v, 1) for s, v in k30.items() if 490 < v < 510})
cap = open(os.path.join(H, 'caption.txt')).read()
for n in ['$249', '$454', '$706', '$850', '62 of 83', '$505', '$503', '$207', '$833', '$391', 'quadrupled', 'more than doubled', 'from 1932 to 1989']:
    assert n in cap, n
assert '\u2013' not in cap and '\u2014' not in cap and not re.search(r'\d-\d', cap)
print('QC1 OK')
