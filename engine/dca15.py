import numpy as np, pandas as pd
def dca():
    sp = pd.read_csv('/tmp/dl2/sp.csv', parse_dates=['Date']).set_index('Date'); sp['Dividend'] = sp['Dividend'].ffill()
    tb = pd.read_csv('/tmp/dl2/tb3.csv'); tb.columns = ['Date', 'r']; tb['Date'] = pd.to_datetime(tb['Date']); tb = tb.set_index('Date')['r']
    s = sp.loc['1934-01-01':'2025-12-01']; P = s['SP500'].values; D = s['Dividend'].values
    g = np.r_[1.0, (P[1:] + D[1:] / 12) / P[:-1]]; idx = np.cumprod(g)
    cr = 1 + tb.reindex(s.index).values / 1200
    wins = edges = 0; ed = []
    for m in range(len(idx) - 12):
        e = m + 12; ls = idx[e] / idx[m]
        cash = 1.0; units = 0.0
        for k in range(12):
            buy = 1.0 / 12 if k else 1.0 / 12
            # cash earns T-bill for the month before each buy (first buy at m)
            if k: cash *= cr[m + k - 1]
            amt = cash / (12 - k); cash -= amt; units += amt / idx[m + k]
        dc = units * idx[e]
        ed.append(ls / dc - 1); wins += ls > dc
    return wins, len(ed), float(np.median(ed))
if __name__ == "__main__": print(dca())
