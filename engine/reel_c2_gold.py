"""C2: Goldie puts $10K in gold at the start of 2000, Stan puts $10K in the S&P 500. Real, 2025 dollars."""
import duo
exec(open('research_posts.py').read().split('# ================= LV04')[0])
from duo import make, km, A_C, B_C
yi = {y: i for i, y in enumerate(Y)}
def path(r, s, e):
    v = 10000.0; out = [v]
    for y in range(s, e + 1): v *= 1 + r[yi[y]]; out.append(v)
    return out
def g(r, s, e): return path(r, s, e)[-1] / 10000
L = 26; win = [(s, g(RS, s, s + L - 1), g(RG, s, s + L - 1)) for s in range(1975, 2026 - L + 1)]
gw = sum(b > a for _, a, b in win)
S, E = 2000, 2025
A, B = path(RG, S, E), path(RS, S, E); X = list(range(S - 1, E + 1)); IN = [10000.0] * len(X)
under = [y for y, v in zip(X[1:], B[1:]) if v < 10000]
print(dict(gold=round(A[-1]), stocks=round(B[-1]), gold_wins=gw, n=len(win), stan_under=under))
make("REEL_C2_GOLD", "navy", "Market History", "Goldie bought gold in 2000.\nStan bought the S&P 500.",
     "\\$10,000 each, never touched again. Who has more?",
     f"Real returns {S} to {E}, in 2025 dollars. Stan's dividends reinvested.\nNo taxes or fees. Past returns don't guarantee future results.",
     "Damodaran (NYU Stern) S&P 500 and gold returns; BLS CPI", X, A, B, IN, IN, ("Goldie", "Stan"),
     ([2000, 2005, 2010, 2015, 2020, 2025], ["2000", "2005", "2010", "2015", "2020", "2025"]), ("GOLDIE PUTS IN", "STAN PUTS IN"),
     end0=(f"Stan in stocks: {km(B[-1])}.", B_C), end1=(f"Goldie in gold: {km(A[-1])}.", A_C),
     end2=f"Since 1975, when Americans could own gold again, gold\nbeat stocks in just {gw} of {len(win)} such 26-year periods.", seed=12,
     live_fn=lambda n: ("Both put in \$10K once (dashed line)", "Stan stayed under \$10K until 2013" if X[n - 1] >= 2009 else ""))
