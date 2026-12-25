"""Famous Investors No. 03 data (Dec 25 idea lab). Harry Browne's Permanent Portfolio vs a 60/40 mix.
Pia: 25% each in S&P 500 stocks (with dividends), 10-year Treasuries (stand-in for the 20 to 30 year Treasuries Browne used),
3-month T-bills and gold, reset to 25% each every year (the yearly rebalance described in Fail-Safe Investing, 1999).
Cole: 60% S&P 500, 40% 10-year Treasuries, reset yearly. All returns after inflation (CPI). No fees or taxes. Year-end data.
Window: start years from 1972, the first full year after the U.S. stopped fixing gold at $35 an ounce (Aug 1971), through 2025.
Source: Damodaran (NYU Stern) histretSP.xls, retrieved Dec 25, 2026 (same file as Dec 24)."""
import os, pandas as pd, numpy as np
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'histretSP.xls')
d = pd.read_excel(F, 'Returns by year', header=None)
hdr = [str(x) for x in d.iloc[19]]
assert 'S&P 500 (includes dividends)' in hdr[1] and '3-month T.Bill' in hdr[3] and 'T. Bond (10-year)' in hdr[4] and hdr[7].startswith('Gold') and 'Inflation' in hdr[20]
rows = d.iloc[20:].copy(); rows = rows[pd.to_numeric(rows[0], errors='coerce').notna()]
rows[0] = rows[0].astype(int); rows = rows[(rows[0] >= 1928) & (rows[0] <= 2025)]
Y = np.array(rows[0].tolist()); assert list(Y) == list(range(1928, 2026))
S, TB, BD, G, INF = (rows[c].astype(float).values for c in (1, 3, 4, 7, 20))
real = lambda r: (1 + r) / (1 + INF) - 1
RS, RT, RB, RG = real(S), real(TB), real(BD), real(G)
PP = (RS + RT + RB + RG) / 4
SF = 0.6 * RS + 0.4 * RB
def windows(n, y0=1972, y1=2025):
    ks = [k for k in range(len(Y)) if Y[k] >= y0 and Y[k] + n - 1 <= y1]
    return ks, np.array([np.prod(1 + PP[k:k + n]) for k in ks]), np.array([np.prod(1 + SF[k:k + n]) for k in ks])
K5, P5, C5 = windows(5); K20, P20, C20 = windows(20)
N5, N20 = len(K5), len(K20)
P5_LOST, C5_LOST = int((P5 < 1).sum()), int((C5 < 1).sum())
C5_LOST_STARTS = [int(Y[k]) for k, x in zip(K5, C5) if x < 1]
C20_AHEAD = int((C20 > P20).sum())
P20_AHEAD_STARTS = [int(Y[k]) for k, a, b in zip(K20, P20, C20) if a >= b]
W5_P, W5_C = float(P5.min()), float(C5.min()); W5Y_P, W5Y_C = int(Y[K5[P5.argmin()]]), int(Y[K5[C5.argmin()]])
W20_P, W20_C = float(P20.min()), float(C20.min()); W20Y_P, W20Y_C = int(Y[K20[P20.argmin()]]), int(Y[K20[C20.argmin()]])
M20_P, M20_C = float(np.median(P20)), float(np.median(C20))
m = Y >= 1972
WY_P, WY_C = float(PP[m].min()), float(SF[m].min()); WYY_P, WYY_C = int(Y[m][PP[m].argmin()]), int(Y[m][SF[m].argmin()])
def yr(y, R): return float(R[list(Y).index(y)])
R2008 = (yr(2008, PP), yr(2008, SF)); R2022 = (yr(2022, PP), yr(2022, SF))
GROW_P, GROW_C = float(np.prod(1 + PP[m])), float(np.prod(1 + SF[m]))
# robustness
K5b, P5b, C5b = windows(5, 1975); K20b, P20b, C20b = windows(20, 1975)
ROB75 = dict(n5=len(K5b), p_lost=int((P5b < 1).sum()), c_lost=int((C5b < 1).sum()), n20=len(K20b), c_ahead=int((C20b > P20b).sum()))
K5c, P5c, C5c = windows(5, 1928, 1971)
PRE72 = dict(n5=len(K5c), p_lost=int((P5c < 1).sum()), c_lost=int((C5c < 1).sum()))
K5d, P5d, C5d = windows(5, 1999); PO99 = dict(n5=len(K5d), p_lost=int((P5d < 1).sum()), c_lost=int((C5d < 1).sum()))
K10, P10, C10 = windows(10); ROB10 = dict(n=len(K10), p_lost=int((P10 < 1).sum()), c_lost=int((C10 < 1).sum()), c_ahead=int((C10 > P10).sum()))
if __name__ == "__main__":
    print("5y windows", N5, "lost P", P5_LOST, "C", C5_LOST, C5_LOST_STARTS, "| worst5 P", round(W5_P, 4), W5Y_P, "C", round(W5_C, 4), W5Y_C)
    print("20y windows", N20, "Cole ahead", C20_AHEAD, "Pia ahead/tie starts", P20_AHEAD_STARTS, "| median P", round(M20_P, 4), "C", round(M20_C, 4), "| worst20 P", round(W20_P, 4), W20Y_P, "C", round(W20_C, 4), W20Y_C)
    print("worst year P", round(WY_P, 4), WYY_P, "C", round(WY_C, 4), WYY_C, "| 2008", R2008, "2022", R2022)
    print("growth 1972-2025 per $1: P", round(GROW_P, 3), "C", round(GROW_C, 3))
    print("1975 on", ROB75, "| 1928-1971", PRE72, "| 1999 on", PO99, "| 10y", ROB10)
