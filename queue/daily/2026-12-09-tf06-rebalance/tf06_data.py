"""True or False No. 06 data: never rebalancing a 60/40 vs resetting to 60/40 every year.
Damodaran (NYU Stern) annual returns 1928-2025: S&P 500 total return and 10-year U.S. Treasury bond return,
made real with CPI inflation (research.py INF). Start 60% stocks / 40% bonds. Rebalancer resets to 60/40 at each year-end.
No fees, taxes or new money. Every rolling period of 20, 30 and 40 calendar years.
'Worst late year' = the worst single calendar-year return (after inflation) in the final 10 years of each period."""
import sys, os, statistics as st
sys.path.insert(0, '/home/claude/v2'); _cwd = os.getcwd(); os.chdir('/home/claude/v2')
from mix_research import RS, RB
os.chdir(_cwd)
N = len(RS); Y0 = 1928
assert N == 98

def sim(a, n, reb, ws=0.6):
    s, b = ws, 1 - ws; yr = []; sh = []
    for k in range(a, a + n):
        t0 = s + b; s *= 1 + RS[k]; b *= 1 + RB[k]; t = s + b
        yr.append(t / t0 - 1); sh.append(s / t)
        if reb: s, b = ws * t, (1 - ws) * t
    return s + b, yr, sh

def horizon(n):
    rows = []
    for a in range(N - n + 1):
        er, yr_r, _ = sim(a, n, True); eh, yr_h, sh = sim(a, n, False)
        rows.append(dict(start=Y0 + a, end=Y0 + a + n - 1, reb=er, hold=eh, share=sh[-1],
                         late_r=min(yr_r[-10:]), late_h=min(yr_h[-10:])))
    return dict(n=n, periods=len(rows),
                more=sum(r['hold'] > r['reb'] for r in rows),
                worse=sum(r['late_h'] < r['late_r'] for r in rows),
                share_med=st.median(r['share'] for r in rows),
                share_min=min(r['share'] for r in rows), share_max=max(r['share'] for r in rows),
                late_r_med=st.median(r['late_r'] for r in rows), late_h_med=st.median(r['late_h'] for r in rows),
                ratio_med=st.median(r['hold'] / r['reb'] for r in rows),
                gap_med=st.median(r['late_r'] - r['late_h'] for r in rows), rows=rows)

H = {n: horizon(n) for n in (20, 30, 40)}

if __name__ == "__main__":
    for n, h in H.items():
        print(n, {k: (round(v, 4) if isinstance(v, float) else v) for k, v in h.items() if k != 'rows'},
              'first', h['rows'][0]['start'], 'last', h['rows'][-1]['start'], '-', h['rows'][-1]['end'])
