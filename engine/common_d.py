exec(open('research_posts.py').read().split('# ================= LV04')[0])
from duo import km
yi = {y: i for i, y in enumerate(Y)}
def reg(s, e, C=6000.0):
    v = 0.0; o = [0.0]
    for y in range(s, e + 1): v = (v + C) * (1 + RS[yi[y]]); o.append(v)
    return o
def retire(s, mix, n, W=40000.0):
    v = 1e6; o = [v]
    for y in range(s, s + n):
        k = yi[y]; v = max(v - W, 0.0)
        v *= 1 + sum(w * R[k] for w, R in mix); o.append(v)
    return o
def runout(o): return next((i for i, v in enumerate(o) if v <= 0), None)
TB = [(1, RT)]; S6 = [(.6, RS), (.4, RB)]; ST = [(1, RS)]
SRC_TB = "Damodaran (NYU Stern) S&P 500 and T-bill returns; BLS CPI"
SRC_ALL = "Damodaran (NYU Stern) S&P 500, T-bill and 10-year Treasury returns; BLS CPI"
