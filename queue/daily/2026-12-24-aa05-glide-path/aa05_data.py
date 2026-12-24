"""Asset Allocation No. 05 data (Dec 24 idea lab). Glide path vs reverse glide path for a saver.
Nora: 80% stocks in year 1 falling in equal steps to 20% in year 40. Theo: 20% rising to 80%. Both average 50% stocks.
Each saves $10,000 a year (after inflation, i.e. in today's dollars held constant in real terms) at the start of every year for 40 years,
rebalanced each year to that year's mix. Every 40-year stretch with start years 1928 to 1986 (59 stretches, last ends 2025).
Real returns: S&P 500 with dividends and 10-year Treasury bond, deflated by CPI. No fees or taxes.
Source: Damodaran (NYU Stern) histretSP.xls, retrieved Dec 24, 2026 (file last saved Aug 2026)."""
import os, pandas as pd, numpy as np
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'histretSP.xls')
d = pd.read_excel(F, 'Returns by year', header=None)
hdr = [str(x) for x in d.iloc[19]]
assert 'S&P 500 (includes dividends)' in hdr[1] and '3-month T.Bill' in hdr[3] and 'T. Bond (10-year)' in hdr[4] and 'Inflation' in hdr[20]
rows = d.iloc[20:].copy(); rows = rows[pd.to_numeric(rows[0], errors='coerce').notna()]
rows[0] = rows[0].astype(int); rows = rows[(rows[0] >= 1928) & (rows[0] <= 2025)]
Y = rows[0].tolist(); assert Y == list(range(1928, 2026))
S, TB, BD, INF = (rows[c].astype(float).values for c in (1, 3, 4, 20))
real = lambda r: (1 + r) / (1 + INF) - 1
RS, RB, RT = real(S), real(BD), real(TB)
N = 40; SAVE = 10_000
NORA = np.linspace(0.8, 0.2, N); THEO = NORA[::-1].copy()
assert abs(NORA.mean() - 0.5) < 1e-12 and abs(THEO.mean() - 0.5) < 1e-12
def sim(k, w, bond=RB, n=N):
    v = 0.0; bal = []; ret = []
    for t in range(n):
        v += SAVE; bal.append(v); r = w[t] * RS[k + t] + (1 - w[t]) * bond[k + t]; v *= 1 + r; ret.append(r)
    return v, np.array(bal), np.array(ret)
STARTS = list(range(len(Y) - N + 1)); NS = len(STARTS); assert NS == 59 and Y[STARTS[-1]] == 1986
END_N = np.array([sim(k, NORA)[0] for k in STARTS]); END_T = np.array([sim(k, THEO)[0] for k in STARTS])
THEO_WINS = int((END_T > END_N).sum()); NORA_WINS = NS - THEO_WINS
MED_N, MED_T = float(np.median(END_N)), float(np.median(END_T))
MIN_N, MIN_T = float(END_N.min()), float(END_T.min()); MINY_N, MINY_T = Y[END_N.argmin()], Y[END_T.argmin()]
MAX_N, MAX_T = float(END_N.max()), float(END_T.max()); MAXY_N, MAXY_T = Y[END_N.argmax()], Y[END_T.argmax()]
PUT_IN = SAVE * N
# risk near the end: worst single-year mix return in the last 5 years of saving
L5_N = np.array([sim(k, NORA)[2][-5:].min() for k in STARTS]); L5_T = np.array([sim(k, THEO)[2][-5:].min() for k in STARTS])
BIG_N, BIG_T = int((L5_N <= -0.20).sum()), int((L5_T <= -0.20).sum())
WORST5_N, WORST5_T = float(L5_N.min()), float(L5_T.min())
# money-weighted stock share: stock share weighted by the balance invested that year
def mw(k, w): b = sim(k, w)[1]; return float((w * b).sum() / b.sum())
MW_N = float(np.median([mw(k, NORA) for k in STARTS])); MW_T = float(np.median([mw(k, THEO) for k in STARTS]))
# robustness
WINS_TB = int((np.array([sim(k, THEO, RT)[0] for k in STARTS]) > np.array([sim(k, NORA, RT)[0] for k in STARTS])).sum())
N30 = 30; n30 = np.linspace(0.8, 0.2, N30); t30 = n30[::-1]; ST30 = range(len(Y) - N30 + 1)
WINS30 = int(sum(sim(k, t30, n=N30)[0] > sim(k, n30, n=N30)[0] for k in ST30)); NS30 = len(ST30)
C50 = np.full(N, 0.5); END_C = np.array([sim(k, C50)[0] for k in STARTS])
C_BEATS_N = int((END_C > END_N).sum()); MED_C = float(np.median(END_C))
LOSE_YEARS = [Y[k] for k in STARTS if END_T[STARTS.index(k)] <= END_N[STARTS.index(k)]]
if __name__ == "__main__":
    print("Theo ahead", THEO_WINS, "of", NS, "| median N", round(MED_N), "T", round(MED_T), "| worst N", round(MIN_N), MINY_N, "T", round(MIN_T), MINY_T)
    print("best N", round(MAX_N), MAXY_N, "T", round(MAX_T), MAXY_T, "put in", PUT_IN)
    print("20%+ loss year in last 5: N", BIG_N, "T", BIG_T, "worst N", WORST5_N, "T", WORST5_T)
    print("money-weighted stock share median N", MW_N, "T", MW_T)
    print("robust: T-bills", WINS_TB, "| 30y", WINS30, "of", NS30, "| 50/50 beat Nora", C_BEATS_N, "median 50/50", round(MED_C))
    print("Theo not ahead, start years:", LOSE_YEARS)
# Dec 24 review follow-ups: which market years caused the 20%+ losses near the end; flat mixes at each saver's balance-weighted share
def big_years(w): return sorted({D_ for k in STARTS for r, D_ in zip(sim(k, w)[2][-5:], Y[k + 35:k + 40]) if r <= -0.20})
BIGY_T, BIGY_N = big_years(THEO), big_years(NORA)
MWr_T, MWr_N = round(MW_T, 2), round(MW_N, 2)
FLAT_T = np.array([sim(k, np.full(N, MWr_T))[0] for k in STARTS]); FLAT_N = np.array([sim(k, np.full(N, MWr_N))[0] for k in STARTS])
FLAT_T_BEATS_T = int((FLAT_T > END_T).sum()); FLAT_N_BEATS_N = int((FLAT_N > END_N).sum())
R2022 = {nm: float(sim(Y.index(1986), w)[2][-4]) for nm, w in (("T", THEO), ("N", NORA))}
if __name__ == "__main__":
    print("20%+ loss years near end: T", BIGY_T, "N", BIGY_N, "| 2022 mix returns", R2022)
    print(f"flat {MWr_T:.0%} beat Theo", FLAT_T_BEATS_T, f"| flat {MWr_N:.0%} beat Nora", FLAT_N_BEATS_N)
