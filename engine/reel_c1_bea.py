"""C1: Bea buys stocks only at the end of a year right before a crash year (stocks fell 15%+ after inflation); Carl keeps cash. $500/mo."""
import duo
exec(open('research_posts.py').read().split('# ================= LV04')[0])
from duo import make, km, A_C, B_C
yi = {y: i for i, y in enumerate(Y)}; C = 6000.0
BAD = {y for y in Y if RS[yi[y]] <= -0.15}
def sim(s, e, buy):
    cash = stk = 0.0; out = [0.0]
    for y in range(s, e + 1):
        k = yi[y]; cash += C; cash *= 1 + RT[k]; stk *= 1 + RS[k]
        if y in buy: stk += cash; cash = 0.0
        out.append(stk + cash)
    return out
res = []
for s in range(1928, 1987):
    e = s + 39; buy = {y - 1 for y in BAD if s <= y - 1 <= e}
    res.append((s, sim(s, e, buy)[-1], sim(s, e, set())[-1]))
wins = sum(a > b for _, a, b in res)
S, E = 1986, 2025; BUY = sorted(y - 1 for y in BAD if S <= y - 1 <= E)
A, B = sim(S, E, set(BUY)), sim(S, E, set()); X = list(range(S - 1, E + 1)); IN = [C * i for i in range(len(X))]
print(dict(bad=sorted(BAD), buy=BUY, bea=round(A[-1]), carl=round(B[-1]), wins=wins, n=len(res), ratio=round(A[-1] / B[-1], 1)))
make("REEL_C1_BEA", "navy", "Market History", "Bea buys stocks only right\nbefore crashes. Carl never buys.",
     "\\$500 a month each. Who has more after 40 years?",
     f"Real returns {S} to {E}, in 2025 dollars. Carl's cash earns T-bill rates.\nNo taxes or fees. Past returns don't guarantee future results.",
     "Damodaran (NYU Stern) S&P 500 and T-bill returns; BLS CPI", X, A, B, IN, IN, ("Bea", "Carl"),
     ([1985, 1995, 2005, 2015, 2025], ["1985", "1995", "2005", "2015", "2025"]), ("BEA PUTS IN", "CARL PUTS IN"),
     marks=[(y, A_C, str(y)) for y in BUY], spans=[], marks_label="Dotted lines: the year-ends Bea buys",
     end0=(f"Carl played it safe: {km(B[-1])}.", B_C), end1=(f"Bea's awful timing: {km(A[-1])}.", A_C),
     end2=f"Since 1928, the crash buyer beat cash in {wins} of {len(res)}\nforty-year periods.", seed=11)
