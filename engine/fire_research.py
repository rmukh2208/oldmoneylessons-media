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
