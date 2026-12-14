"""Early Retirement (FIRE) No. 04 (Dec 14 idea lab): sequence of returns.
Two real retirees with the same 30-year compounded real return on a 60/40 mix (60% S&P 500, 40% 10-year Treasuries,
Damodaran NYU Stern annual returns 1928-2025, adjusted with CPI, rebalanced yearly, no fees or taxes).
$1M start, $40K withdrawn at the START of each year, raised with inflation (fixed real). Every number below is computed."""
import sys, os, statistics as st
sys.path.insert(0, '/home/claude/v2'); _c = os.getcwd(); os.chdir('/home/claude/v2')
from mix_research import RS, RB
os.chdir(_c)
N = len(RS); Y0 = 1928; HZ = 30; W = 0.04
def mix(k, m=0.6): return m * RS[k] + (1 - m) * RB[k]
def cagr(a, n, m=0.6):
    g = 1.0
    for k in range(a, a + n): g *= 1 + mix(k, m)
    return g ** (1 / n) - 1
def path(a, n=HZ, w=W, m=0.6, end=False):
    """balance at the end of each year (index 0 = start); 0 once money ran out. Returns (path, year money ran out or None)."""
    v = 1.0; out = [1.0]; gone = None
    for k in range(a, a + n):
        if v <= 0: out.append(0.0); continue
        if not end: v -= w
        if v <= 0: gone = gone or k - a + 1; v = 0.0; out.append(0.0); continue
        v *= 1 + mix(k, m)
        if end:
            v -= w
            if v <= 0: gone = gone or k - a + 1; v = 0.0
        out.append(v)
    return out, gone
VERA, HUGO = 1969, 1996
A, B = VERA - Y0, HUGO - Y0
assert B + HZ == N   # Hugo's window ends with the last year of data (2025)
CV, CH = cagr(A, HZ), cagr(B, HZ)
assert round(CV * 100, 1) == round(CH * 100, 1), (CV, CH)
PV, GONE_V = path(A); PH, GONE_H = path(B)
assert GONE_V is not None and GONE_H is None
F10V, F10H = cagr(A, 10), cagr(B, 10)
ARV = st.mean(mix(k) for k in range(A, A + HZ)); ARH = st.mean(mix(k) for k in range(B, B + HZ))
CHECK = [10, 20, 30]
BARS_V = [PV[y] for y in CHECK]; BARS_H = [PH[y] for y in CHECK]
# base rate over every 30-year start, 1928 to 1996
ROWS = [(Y0 + a, cagr(a, 10), path(a)[1]) for a in range(N - HZ + 1)]
NSTART = len(ROWS)
OUTS = [r for r in ROWS if r[2]]
NEG = [r for r in ROWS if r[1] < 0]; POS = [r for r in ROWS if r[1] >= 0]
N_OUT = len(OUTS); N_OUT_NEG = sum(r[2] is not None for r in NEG); N_OUT_POS = sum(r[2] is not None for r in POS)
assert N_OUT == N_OUT_NEG and N_OUT_POS == 0
LOWER_LASTED = sum(1 for a in range(NSTART) if path(a)[1] is None and cagr(a, HZ) < CV)
# robustness
END_V = path(A, end=True)[0][-1]; END_H = path(B, end=True)[0][-1]
R35_V, R35_H = path(A, w=0.035)[0][-1], path(B, w=0.035)[0][-1]
MIXES = {m: (path(A, m=m)[1], path(B, m=m)[0][-1]) for m in (0.5, 0.7, 1.0)}
if __name__ == "__main__":
    print('30y cagr', CV, CH, 'arith', ARV, ARH)
    print('Vera', [round(x, 3) for x in PV], 'gone year', GONE_V, '=', VERA + GONE_V - 1)
    print('Hugo', [round(x, 3) for x in PH])
    print('bars', BARS_V, BARS_H, 'first10', F10V, F10H)
    print('starts', NSTART, 'outs', [(r[0], r[2]) for r in OUTS], 'neg first10', len(NEG), [r[0] for r in NEG], 'pos', len(POS))
    print('end-of-year withdrawals', END_V, END_H, '3.5%', R35_V, R35_H, 'mixes', MIXES)
