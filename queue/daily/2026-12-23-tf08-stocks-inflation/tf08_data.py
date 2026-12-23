"""True or False No. 08 data (Dec 23 idea lab): do U.S. stocks protect against inflation?
Sources (retrieved Dec 23, 2026): Ken French Data Library F-F_Research_Data_Factors (monthly, CRSP 202610):
stocks = Mkt-RF + RF = CRSP value-weighted return on all U.S. stocks, dividends reinvested.
Inflation = FRED/ALFRED CPIAUCNS (CPI-U, not seasonally adjusted, vintage 2026-12-11), December to December.
A "high-inflation year" = a calendar year (1927 to 2025) in which CPI rose THR or more Dec to Dec.
Holds start at the START of that year (end of the prior December) and run L calendar years; a hold
"beat inflation" if its growth after inflation is above 1. No taxes or fees."""
import csv, os, numpy as np
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
MK = {}
for r in csv.reader(open(os.path.join(HERE, "F-F_Research_Data_Factors.csv"))):
    if len(r) >= 5 and r[0].strip().isdigit() and len(r[0].strip()) == 6:
        MK[r[0].strip()] = (float(r[1]) + float(r[4])) / 100
CPI = {}
for r in list(csv.reader(open(os.path.join(HERE, "CPIAUCNS.csv"))))[1:]:
    if r[1].strip(): CPI[r[0][:4] + r[0][5:7]] = float(r[1])
Y0, Y1 = 1927, 2025
YRS = list(range(Y0, Y1 + 1))
assert all(f"{y}{m:02d}" in MK for y in YRS for m in range(1, 13))
INF = {y: CPI[f"{y}12"] / CPI[f"{y-1}12"] - 1 for y in YRS}
NOM = {y: float(np.prod([1 + MK[f"{y}{m:02d}"] for m in range(1, 13)])) - 1 for y in YRS}
REAL = {y: (1 + NOM[y]) / (1 + INF[y]) - 1 for y in YRS}
def hi_years(thr=0.05): return [y for y in YRS if INF[y] >= thr - 1e-12]
def hold(y, L): return float(np.prod([1 + REAL[z] for z in range(y, y + L)]))
def tally(L, thr=0.05):
    ys = [y for y in hi_years(thr) if y + L - 1 <= Y1]
    beat = [y for y in ys if hold(y, L) > 1]
    return len(ys), len(beat), [y for y in ys if y not in beat]
THR = 0.05
HI = hi_years(THR)
HORIZ = [1, 5, 10, 15]
TAB = {L: tally(L) for L in HORIZ}           # L -> (n, beat, losers)
N1, B1, LOSE1 = TAB[1]
MED1 = float(np.median([REAL[y] for y in HI]))
WORST1 = min(HI, key=lambda y: REAL[y])
LO = [y for y in YRS if y not in HI]
LO_BEAT = sum(REAL[y] > 0 for y in LO)
ALL10 = (len(YRS) - 9, sum(hold(y, 10) > 1 for y in YRS[:-9]))
ALL15 = (len(YRS) - 14, sum(hold(y, 15) > 1 for y in YRS[:-14]))
MED15 = float(np.median([hold(y, 15) ** (1 / 15) - 1 for y in HI if y + 14 <= Y1]))
SENS = {thr: {L: tally(L, thr) for L in (1, 5, 10, 15, 20)} for thr in (0.04, 0.05, 0.06)}
LATEST = max(k for k in CPI); YOY = CPI[LATEST] / CPI[str(int(LATEST[:4]) - 1) + LATEST[4:]] - 1
if __name__ == "__main__":
    print("high-inflation years", [(y, round(INF[y] * 100, 1), round(REAL[y] * 100, 1)) for y in HI])
    print("TAB", TAB); print("MED1", MED1, "WORST1", WORST1, REAL[WORST1]); print("LO", len(LO), LO_BEAT)
    print("ALL10", ALL10, "ALL15", ALL15, "MED15", MED15)
    for t, d in SENS.items(): print(t, {L: v[:2] for L, v in d.items()})
    print("latest", LATEST, YOY)
# Added after independent review (Dec 23): hindsight-free version and base rates.
def tally_after(L, thr=0.05):
    """Buy Jan 1 of the year AFTER a 5%+ year (the spike already known), hold L years."""
    ys = [y for y in hi_years(thr) if y + L <= Y1]
    return len(ys), sum(hold(y + 1, L) > 1 for y in ys)
AFTER = {L: tally_after(L) for L in HORIZ}
ALL1 = (len(YRS), sum(REAL[y] > 0 for y in YRS))
MED15_ALL = float(np.median([hold(y, 15) ** (1 / 15) - 1 for y in YRS[:-14]]))
LOSE15_4 = [y for y in hi_years(0.04) if y + 14 <= Y1 and hold(y, 15) <= 1]
