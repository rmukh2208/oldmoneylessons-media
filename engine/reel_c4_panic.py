"""C4: Pat sells everything at the end of 2008, holds T-bills 2009 to 2012, buys back end of 2012. Fran holds. $500/mo 1986 to 2025."""
import duo
exec(open('research_posts.py').read().split('# ================= LV04')[0])
from duo import make, km, A_C, B_C
yi = {y: i for i, y in enumerate(Y)}; C = 6000.0
BAD = {y for y in Y if RS[yi[y]] <= -0.15}
def sim(s, e, out_years):
    cash = stk = 0.0; o = [0.0]
    for y in range(s, e + 1):
        k = yi[y]
        if y in out_years:
            cash += stk; stk = 0.0; cash += C; cash *= 1 + RT[k]
        else:
            stk += cash + C; cash = 0.0; stk *= 1 + RS[k]
        o.append(stk + cash)
    return o
res = []
for s in range(1928, 1987):
    e = s + 39; out = set()
    for b in BAD:
        if s <= b <= e: out |= {b + 1, b + 2, b + 3, b + 4}
    res.append((sim(s, e, out)[-1], sim(s, e, set())[-1]))
lost = sum(f > p for p, f in res)
S, E = 1986, 2025
A, B = sim(S, E, {2009, 2010, 2011, 2012}), sim(S, E, set()); X = list(range(S - 1, E + 1)); IN = [C * i for i in range(len(X))]
print(dict(pat=round(A[-1]), fran=round(B[-1]), gap=round(B[-1] - A[-1]), lost=lost, n=len(res)))
make("REEL_C4_PANIC", "navy", "Market History", "Pat sold after the 2008 crash.\nFran never checked her account.",
     "\\$500 a month each for 40 years. Guess the gap.",
     f"Real returns {S} to {E}, in 2025 dollars. Pat holds T-bills 2009 to 2012,\nthen buys back in. No taxes or fees. Past returns don't guarantee future results.",
     "Damodaran (NYU Stern) S&P 500 and T-bill returns; BLS CPI", X, A, B, IN, IN, ("Pat", "Fran"),
     ([1985, 1995, 2005, 2015, 2025], ["1985", "1995", "2005", "2015", "2025"]), ("PAT PUTS IN", "FRAN PUTS IN"),
     spans=[(2008, 2012, A_C, "Pat in\ncash")],
     end0=(f"Fran held through it all: {km(B[-1])}.", B_C), end1=(f"Pat sat out 2009 to 2012: {km(A[-1])}.", A_C),
     end2=f"Four years in cash cost Pat {km(B[-1] - A[-1])}. Since 1928, sitting\nout 4 years after each crash lost in {lost} of {len(res)} forty-year periods.", seed=14)
