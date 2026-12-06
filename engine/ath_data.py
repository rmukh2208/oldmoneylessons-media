import pandas as pd, numpy as np
sp = pd.read_csv('/tmp/dl2/sp.csv', parse_dates=['Date']).set_index('Date'); sp['Dividend'] = sp['Dividend'].ffill()
tb = pd.read_csv('/tmp/dl2/tb3.csv', parse_dates=[0]).set_index('observation_date').iloc[:, 0]
rate = tb.reindex(sp.index).ffill().fillna(0)
P = sp.SP500.values; Dv = sp.Dividend.values; n = len(P); dates = sp.index
tr = np.ones(n); tr[1:] = (P[1:] + Dv[1:] / 12) / P[:-1]
cash_r = np.ones(n); cash_r[1:] = 1 + np.maximum(rate.values[:-1], 0) / 1200
dd = 1 - P / np.maximum.accumulate(P)
def run(s, e, rule):
    stock = cash = 0.0; path = []; buys = 0
    for t in range(s, e + 1):
        if t > s: stock *= tr[t]; cash *= cash_r[t]
        cash += 500
        if rule(t): stock += cash; cash = 0.0; buys += 1
        path.append(stock + cash)
    return np.array(path), buys
RULES = {'DCA': lambda t: True, 'ATH': lambda t: dd[t] <= 0, 'Dip20': lambda t: dd[t] >= .20}
s = dates.get_loc(pd.Timestamp('1986-12-01')); e = dates.get_loc(pd.Timestamp('2026-11-01'))
OUT = {k: run(s, e, r) for k, r in RULES.items()}
DATES = dates[s:e + 1]
