"""Asset Allocation No. 06 (Dec 31 idea lab): Burt holds only 10-year Treasuries; Opal holds 20% S&P 500 stocks, 80% 10-year Treasuries,
reset to 20/80 every year. Lump sum, after inflation (CPI), no fees or taxes, year-end data.
Every 10-year (89, starts 1928 to 2016) and 30-year (69, starts 1928 to 1996) stretch, overlapping.
Source: Damodaran (NYU Stern) histretSP.xls, Returns by year: S&P 500 (includes dividends), US T. Bond (10-year), 3-month T.Bill, Inflation Rate.
Retrieved Dec 31, 2026 (byte-identical to the Dec 28 copy)."""
import os, numpy as np, pandas as pd
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'histretSP.xls')
d = pd.read_excel(F, 'Returns by year', header=None)
hdr = [str(x) for x in d.iloc[19]]
assert 'S&P 500 (includes dividends)' in hdr[1] and '10-year' in hdr[4] and 'T.Bill' in hdr[3] and 'Inflation' in hdr[20]
rows = d.iloc[20:].copy(); rows = rows[pd.to_numeric(rows[0], errors='coerce').notna()]
rows[0] = rows[0].astype(int); rows = rows[(rows[0] >= 1928) & (rows[0] <= 2025)]
Y = rows[0].tolist(); assert Y == list(range(1928, 2026))
S, B, TB, INF = (rows[c].astype(float).values for c in (1, 4, 3, 20))
def real(x): return (1 + x) / (1 + INF) - 1
def mix(w, bond=B): return real(w * S + (1 - w) * bond)
def ends(m, h): return np.array([np.prod(1 + m[a:a + h]) for a in range(len(Y) - h + 1)])
BURT, OPAL = mix(0.0), mix(0.2)
E = {(nm, h): ends(m, h) for nm, m in (('burt', BURT), ('opal', OPAL)) for h in (10, 30)}
N10, N30 = len(E['burt', 10]), len(E['burt', 30]); assert (N10, N30) == (89, 69)
LOSS = {k: int((v < 1).sum()) for k, v in E.items()}
# Burt's worst 30-year start, and both on that same stretch ($10K)
W30 = Y[int(E['burt', 30].argmin())]
BURT_W = 10_000 * E['burt', 30][W30 - 1928]; OPAL_W = 10_000 * E['opal', 30][W30 - 1928]
OPAL_WORST30 = 10_000 * E['opal', 30].min(); OPAL_WORST30_Y = Y[int(E['opal', 30].argmin())]
# every Opal losing stretch was also a Burt losing stretch?
OPAL_ONLY10 = int(((E['opal', 10] < 1) & (E['burt', 10] >= 1)).sum())
OPAL_AHEAD30 = int((E['opal', 30] > E['burt', 30]).sum())
MED30 = (10_000 * np.median(E['burt', 30]), 10_000 * np.median(E['opal', 30]))
WORSTYR = {nm: (float(m.min()), Y[int(m.argmin())]) for nm, m in (('burt', BURT), ('opal', OPAL))}
# sweep by stock share (10-year losing stretches, worst single year) for the caption trade-off
SWEEP = {w: (int((ends(mix(w), 10) < 1).sum()), float(mix(w).min()), Y[int(mix(w).argmin())]) for w in (0, .1, .2, .3, .4, .5, .6, 1.0)}
# robustness: T-bills instead of 10-year Treasuries; nominal
TBILL = {h: (int((ends(real(TB), h) < 1).sum()), int((ends(real(.2 * S + .8 * TB), h) < 1).sum())) for h in (10, 30)}
NOMINAL = {h: (int((ends(B, h) < 1).sum()), int((ends(.2 * S + .8 * B, h) < 1).sum())) for h in (10, 30)}
CAGR = {nm: float(np.prod(1 + m) ** (1 / len(m)) - 1) for nm, m in (('burt', BURT), ('opal', OPAL))}
if __name__ == '__main__':
    print('loss', LOSS, 'N', N10, N30)
    print('W30', W30, round(BURT_W), round(OPAL_W), 'opal worst30', round(OPAL_WORST30), OPAL_WORST30_Y)
    print('opal-only10', OPAL_ONLY10, 'opal ahead30', OPAL_AHEAD30, 'med30', [round(x) for x in MED30])
    print('worst yr', WORSTYR, 'cagr', CAGR)
    print('sweep', SWEEP); print('tbill', TBILL, 'nominal', NOMINAL)
