"""Interest Rates No. 03 data (Dec 22 idea lab). 10-year Treasury bought at about 5%: did it beat the inflation that followed?
GS10 = 10-year Treasury constant maturity yield, monthly average (FRED via ALFRED, vintage Dec 16, 2026: data/GS10.csv).
CPIAUCNS = CPI-U, all items, not seasonally adjusted (ALFRED vintage Dec 11, 2026: data/CPIAUCNS.csv). DGS10 daily (vintage Dec 22) for today's level.
For each month m from Apr 1953: yield y(m) vs annualized CPI change from m to m+120 months. Spread = y - inflation (points a year)."""
import csv, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
def load(f):
    rows = list(csv.reader(open(os.path.join(HERE, 'data', f))))[1:]
    return {r[0][:7]: float(r[1]) for r in rows if r[1] not in ('', '.')}
Y = load('GS10.csv'); CPI = load('CPIAUCNS.csv')
_d = list(csv.reader(open(os.path.join(HERE, 'data', 'DGS10.csv'))))[1:]
_d = [r for r in _d if r[1] not in ('', '.')]
TODAY_DATE, TODAY_Y = _d[-1][0], float(_d[-1][1])
def add(m, k):
    t = int(m[:4]) * 12 + int(m[5:]) - 1 + k; return f"{t // 12}-{t % 12 + 1:02d}"
ROWS = []   # (month, yield, inflation %/yr, spread)
for m in sorted(Y):
    e = add(m, 120)
    if e in CPI and m in CPI:
        inf = ((CPI[e] / CPI[m]) ** 0.1 - 1) * 100
        ROWS.append((m, Y[m], inf, Y[m] - inf))
FIRST, LAST = ROWS[0][0], ROWS[-1][0]
LO, HI = 4.5, 5.5
B = [r for r in ROWS if LO <= r[1] < HI]
NB = len(B); BEAT = sum(r[3] > 0 for r in B); LOST = NB - BEAT
LOSERS = [r for r in B if r[3] <= 0]
LOSE_Y0, LOSE_Y1 = min(r[0][:4] for r in LOSERS), max(r[0][:4] for r in LOSERS)
WORST = min(B, key=lambda r: r[3]); BEST = max(B, key=lambda r: r[3])
MED_WIN = st.median(r[3] for r in B if r[3] > 0); MED_LOSE = st.median(r[3] for r in LOSERS)
ALL_N = len(ROWS); ALL_BEAT = sum(r[3] > 0 for r in ROWS)
def bucket(lo, hi):
    b = [r for r in ROWS if lo <= r[1] < hi]; return len(b), sum(r[3] > 0 for r in b)
SENS = {k: bucket(*k) for k in [(4.75, 5.25), (4.0, 6.0), (4.5, 5.5)]}
# Ned and Lou: the same yield, one from the losing years, one from the winning years, each the closest to its group's median spread
def pick():
    best = None
    lose = LOSERS; win = [r for r in B if r[3] > 0]
    for a in lose:
        for b in win:
            if abs(a[1] - b[1]) < 1e-9:
                score = abs(a[3] - MED_LOSE) + abs(b[3] - MED_WIN)
                if best is None or score < best[0]: best = (score, a, b)
    return best[1], best[2]
NED, LOU = pick()
def money(r, amt=10000):   # what the $10,000 paid back after 10 years bought, in start-month dollars
    return amt * CPI[r[0]] / CPI[add(r[0], 120)]
if __name__ == '__main__':
    print(FIRST, LAST, ALL_N, ALL_BEAT, 'today', TODAY_DATE, TODAY_Y)
    print('bucket', NB, BEAT, LOST, LOSE_Y0, LOSE_Y1, 'worst', WORST, 'best', BEST, 'medians', MED_WIN, MED_LOSE)
    print('sens', SENS); print('NED', NED, money(NED)); print('LOU', LOU, money(LOU))
    print('latest GS10', max(Y), Y[max(Y)])
def real_with_interest(r, amt=10000):   # interest reinvested at the purchase yield, in start-month dollars
    return amt * (1 + r[1] / 100) ** 10 * CPI[r[0]] / CPI[add(r[0], 120)]
ALL_SHARE = round(100 * ALL_BEAT / ALL_N)
