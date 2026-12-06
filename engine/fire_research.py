"""Original FIRE analyses on 1928-2025 data (real returns). Re-run to refresh numbers; never type them by hand."""
import statistics as st
exec(open('research_posts.py').read().split('# ================= LV04')[0])
def years_to_fi(s, start, mix=1.0):
    w = 0
    for k in range(start, N):
        w = (w + s) * (1 + mix * RS[k] + (1 - mix) * RB[k])
        if w >= 25 * (1 - s): return k - start + 1
    return None
def survive(start, years, w=0.04, mix=0.6):
    v = 1.0
    for k in range(start, start + years):
        if k >= N: return None
        v = (v - w) * (1 + mix * RS[k] + (1 - mix) * RB[k])
        if v <= 0: return False
    return True
if __name__ == "__main__":
    for s in (0.10, 0.25, 0.50, 0.70):
        ys = [y for y in (years_to_fi(s, a) for a in range(N - 50)) if y]
        print(f"save {s:.0%}: median {st.median(ys)}, range {min(ys)}-{max(ys)} ({len(ys)} start years)")
    for yrs in (30, 40, 50):
        res = [r for r in (survive(a, yrs) for a in range(N)) if r is not None]
        print(f"4% for {yrs}y, 60/40: {sum(res)}/{len(res)}")

def max_swr(start, years, mix):
    """Highest fixed real withdrawal (share of starting balance) that lasts `years` from `start`."""
    lo, hi = 0.0, 0.2
    if start + years > N: return None
    for _ in range(40):
        m = (lo + hi) / 2; v = 1.0; ok = True
        for k in range(start, start + years):
            v = (v - m) * (1 + mix * RS[k] + (1 - mix) * RB[k])
            if v <= 0: ok = False; break
        lo, hi = (m, hi) if ok else (lo, m)
    return lo
def grid():
    out = {}
    for yrs in (30, 40, 50):
        for mix in (0.0, 0.25, 0.5, 0.6, 0.75, 1.0):
            sw = [x for x in (max_swr(a, yrs, mix) for a in range(N)) if x is not None]
            worst = min(sw); wy = 1928 + sw.index(worst)
            rates = {w: sum(x >= w for x in sw) for w in (0.03, 0.035, 0.04, 0.05)}
            out[(yrs, mix)] = (worst, wy, st.median(sw), len(sw), rates)
    return out
if __name__ == "__main__":
    for (yrs, mix), (worst, wy, med, n, rates) in grid().items():
        print(f"{yrs}y {int(mix*100):>3}% stocks: worst-case SWR {worst:.2%} (start {wy}), median {med:.2%}, n={n}, "
              + ", ".join(f"{w:.1%} ok {c}/{n}" for w, c in rates.items()))
