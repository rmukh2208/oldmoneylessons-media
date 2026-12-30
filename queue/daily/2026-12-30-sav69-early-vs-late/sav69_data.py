"""Saver start-date story (Dec 30 idea lab, Market History): Ada starts saving in 1969, Rex in 1982.
Both put $10K a year (in today's dollars, raised with inflation) into the S&P 500 with dividends reinvested,
added at the START of each year, for 30 years. Real (after-inflation) returns, no fees or taxes.
Base rate: all 69 thirty-year saving stretches starting 1928 to 1996; every pair of them compared.
Source: Damodaran (NYU Stern) histretSP.xls (Returns by year: S&P 500 incl. dividends, CPI), retrieved Dec 28, 2026."""
import os, itertools, pandas as pd, numpy as np
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'histretSP.xls')
d = pd.read_excel(F, 'Returns by year', header=None)
hdr = [str(x) for x in d.iloc[19]]
assert 'S&P 500 (includes dividends)' in hdr[1] and 'Inflation' in hdr[20]
rows = d.iloc[20:].copy(); rows = rows[pd.to_numeric(rows[0], errors='coerce').notna()]
rows[0] = rows[0].astype(int); rows = rows[(rows[0] >= 1928) & (rows[0] <= 2025)]
Y = rows[0].tolist(); assert Y == list(range(1928, 2026))
S = rows[1].astype(float).values; INF = rows[20].astype(float).values
RS = (1 + S) / (1 + INF) - 1
Y0 = 1928; H = 30; C = 10_000
NS = len(Y) - H + 1; assert NS == 69 and Y0 + NS - 1 == 1996

def path(a, h=H):
    v = 0.0; out = []
    for i in range(h):
        v = (v + C) * (1 + RS[a + i]); out.append(v)
    return out
def ann(a, n): return float(np.prod(1 + RS[a:a + n]) ** (1 / n) - 1)

END = {Y0 + a: path(a)[-1] for a in range(NS)}
AVG = {Y0 + a: ann(a, H) for a in range(NS)}
F10 = {Y0 + a: ann(a, 10) for a in range(NS)}
L10 = {Y0 + a: ann(a + 20, 10) for a in range(NS)}
A, R = 1969, 1982
A_P, R_P = path(A - Y0), path(R - Y0)
A_BAL = [A_P[9], A_P[19], A_P[29]]; R_BAL = [R_P[9], R_P[19], R_P[29]]
PUT_IN = C * H
RATIO = END[A] / END[R]
# pairwise base rate over all 69*68/2 pairs
PAIRS = list(itertools.combinations(END, 2)); NP = len(PAIRS)
def agree(M):
    return sum((M[x] > M[y]) == (END[x] > END[y]) for x, y in PAIRS if M[x] != M[y])
F10_LESS = NP - agree(F10)        # pairs where the better first decade ended with LESS money
L10_MORE = agree(L10)             # pairs where the better last decade ended with MORE money
AVG_MORE = agree(AVG)
# starts with a lower 30-year average than Rex that still ended with more money
BEAT_REX_LOWER_AVG = [y for y in END if AVG[y] < AVG[R] and END[y] > END[R]]
RANK_A = sorted(END, key=END.get, reverse=True).index(A) + 1
RANK_R = sorted(END, key=END.get, reverse=True).index(R) + 1
# stock-market years for the decade labels
A_LAST, R_LAST = A + H - 1, R + H - 1
# share of all money put in that went in during the last 10 years (constant real contributions)
# balance at the start of the final 10 years vs final
A_AT20, R_AT20 = A_P[19], R_P[19]
if __name__ == '__main__':
    print('A', A, A_LAST, [round(x) for x in A_BAL], 'avg', AVG[A], 'f10', F10[A], 'l10', L10[A], 'rank', RANK_A)
    print('R', R, R_LAST, [round(x) for x in R_BAL], 'avg', AVG[R], 'f10', F10[R], 'l10', L10[R], 'rank', RANK_R)
    print('ratio', RATIO, 'NP', NP, 'F10_LESS', F10_LESS, F10_LESS / NP, 'L10_MORE', L10_MORE, L10_MORE / NP, 'AVG_MORE', AVG_MORE / NP)
    print('beat rex with lower avg', len(BEAT_REX_LOWER_AVG), BEAT_REX_LOWER_AVG)
    print('max', max(END, key=END.get), max(END.values()), 'min', min(END, key=END.get), min(END.values()), 'median', np.median(list(END.values())))
