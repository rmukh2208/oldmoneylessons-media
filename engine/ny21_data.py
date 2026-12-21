"""Dec 21 data: LENA00 (monthly saver from the 2000 top vs waiting for the bottom) and DOUG87 (bought before Black Monday).
Shiller monthly S&P 500, dividends reinvested monthly, CPI adjusted (real, Dec 2025 dollars)."""
import numpy as np, pandas as pd
sp = pd.read_csv('/tmp/dl2/sp.csv', parse_dates=['Date']).set_index('Date'); sp['Dividend'] = sp['Dividend'].ffill()
s = sp.loc['1950-01-01':'2025-12-01']; P = s['SP500'].values; D = s['Dividend'].values; C = s['Consumer Price Index'].values
g = np.r_[1.0, (P[1:] + D[1:]/12) / P[:-1]]; idx = pd.Series(np.cumprod(g), s.index); cpi = pd.Series(C, s.index)
real = idx / cpi * cpi.iloc[-1]   # real total return index, Dec 2025 dollars
def saver(start, end='2025-12-01', amt=200.0):
    """$amt a month in today's dollars (raised with inflation), bought at each month's index."""
    ms = real.loc[start:end].index; units = 0.0
    for m in ms: units += amt / real[m]
    return units * real[end], amt * len(ms)
def lump(start, end, amt=10000.0):  # nominal $10K at start, value in start-month dollars
    return amt * (idx[end] / idx[start]) * (cpi[start] / cpi[end])
if __name__ == "__main__":
    print('LENA Jan2000', saver('2000-01-01'), 'TOM Mar2003', saver('2003-03-01'), 'TOM Jan2003', saver('2003-01-01'))
    print('peak/trough', real.loc['1999-06':'2003-06'].idxmax(), real.loc['2000':'2003-06'].idxmin())
    print('DOUG Aug87 10y', lump('1987-08-01','1997-08-01'), 'trough', real['1987-12-01']/real['1987-08-01'])
    print('DOUG Aug87 to 2025', lump('1987-08-01','2025-12-01'))
    # Pam waited until the index got back above Aug 1987
    after = real.loc['1987-09-01':]; rec = after[after >= real['1987-08-01']].index[0]; print('recovered', rec)
