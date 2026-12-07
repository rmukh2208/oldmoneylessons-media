"""FIRE No. 03 research: a 2-year cash cushion (3-month T-bills) vs none, 60/40, $1M, $40K/yr real, 1928-2025 Damodaran + BLS CPI."""
import os, sys, statistics as st
os.chdir('/home/claude/v2'); sys.path.insert(0,'/home/claude/v2')
exec(open('research_posts.py').read().split('# ================= LV04')[0])
W = 40000.0
yi = {y: i for i, y in enumerate(Y)}
def mixr(k, ws=.6): return ws * RS[k] + (1 - ws) * RB[k]
def plain(s, n, ws=.6):
    v = 1e6; o = [v]
    for y in range(s, s + n):
        k = yi[y]; v = v - W if v > W else 0.0  # out once it can't fund a full year
        v *= 1 + mixr(k, ws); o.append(v)
    return o
def cushion(s, n, ws=.6, yrs=2):
    """Keep yrs of spending in 3-month T-bills. After a year the 60/40 part lost money after inflation, spend from the
    T-bills first; otherwise spend from 60/40 and top the T-bills back up to yrs years. Any shortfall in one pot is paid
    from the other; she has run out once both pots together can't fund the year (total hits 0)."""
    c = W * yrs; v = 1e6 - c; o = [v + c]; prev = None
    for y in range(s, s + n):
        k = yi[y]
        if v + c <= W:  # can't fund a full year: out
            v = c = 0.0
        elif prev is not None and prev < 0:
            take = min(c, W); c -= take; v -= W - take
        else:
            take = min(v, W); v -= take; c -= W - take
            t = min(W * yrs - c, v); v -= t; c += t
        r = mixr(k, ws); v *= 1 + r; c *= 1 + RT[k]; prev = r
        o.append(v + c)
    return o
def ro(o): return next((i for i, x in enumerate(o) if x <= 0.5), None)
def geo(r):
    v = 1
    for x in r: v *= 1 + x
    return (v ** (1 / len(r)) - 1) * 100
def results(n=40):
    starts = [s for s in Y if s + n - 1 <= Y[-1]]
    P = {s: plain(s, n) for s in starts}; C = {s: cushion(s, n) for s in starts}
    return starts, P, C
if __name__ == "__main__":
    for n in (30, 40, 50):
        starts, P, C = results(n)
        print(n, len(starts), "plain out", [s for s in starts if ro(P[s])], "cushion out", [s for s in starts if ro(C[s])],
              "cushion ahead", [s for s in starts if C[s][-1] > P[s][-1]],
              "median diff %.0fK" % (st.median(C[s][-1] - P[s][-1] for s in starts) / 1e3))
    starts, P, C = results(40)
    for s in (1966, 1973, 1985, 1986): print(s, round(P[s][-1]), round(C[s][-1]), ro(P[s]), ro(C[s]))
    print("geo real 60/40 %.2f T-bills %.2f" % (geo([mixr(k) for k in range(N)]), geo(RT)))
    print("down 60/40 years", sum(mixr(k) < 0 for k in range(N)), N)
