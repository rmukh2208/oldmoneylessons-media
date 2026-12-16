import numpy as np, pandas as pd
def dip(drop=0.10, H=60):
    sp = pd.read_csv('/tmp/dl2/sp.csv', parse_dates=['Date']).set_index('Date'); sp['Dividend'] = sp['Dividend'].ffill()
    tb = pd.read_csv('/tmp/dl2/tb3.csv'); tb.columns = ['Date', 'r']; tb['Date'] = pd.to_datetime(tb['Date']); tb = tb.set_index('Date')['r']
    s = sp.loc['1934-01-01':'2025-12-01']; P = s['SP500'].values; D = s['Dividend'].values
    g = np.r_[1.0, (P[1:] + D[1:] / 12) / P[:-1]]; idx = np.cumprod(g); cr = 1 + tb.reindex(s.index).values / 1200
    res = []; never = 0
    for m in range(len(P) - H):
        e = m + H; now = idx[e] / idx[m]
        cash = 1.0; hit = None
        for k in range(m + 1, e + 1):
            cash *= cr[k - 1]
            if P[k] <= P[m] * (1 - drop): hit = k; break
        w = cash * idx[e] / idx[hit] if hit is not None else cash
        never += hit is None; res.append((now, w))
    r = np.array(res); return int((r[:, 0] > r[:, 1]).sum()), len(r), never, float(np.median(r[:, 0] / r[:, 1] - 1))
if __name__ == "__main__":
    for d in (0.10, 0.20): print(d, dip(d))
