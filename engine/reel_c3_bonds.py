"""C3: Stan buys stocks at the start of 1929. Bonnie buys 10-year Treasuries at the start of 1940. Real, 50 years each."""
import duo
exec(open('research_posts.py').read().split('# ================= LV04')[0])
from duo import make, km, A_C, B_C
yi = {y: i for i, y in enumerate(Y)}; H = 50
def path(r, s):
    v = 10000.0; out = [v]
    for y in range(s, s + H): v *= 1 + r[yi[y]]; out.append(v)
    return out
A, B = path(RB, 1940), path(RS, 1929); X = list(range(H + 1)); IN = [10000.0] * len(X)
def low(P, k): m = min(P[:k + 1]); return m, P.index(m)
def back(P):
    m, i = low(P, H); return next(k for k in range(i, H + 1) if P[k] >= 10000)
bA, bB = back(A), back(B); mA, iA = low(A, H); mB, iB = low(B, H)
rate = (mA / 10000) ** (1 / iA) - 1
print(dict(bonnie_low=round(mA), at=iA, yr=1939 + iA, stan_low=round(mB), at_s=iB, yr_s=1928 + iB, back_bonnie=bA, back_stan=bB, rate=round(rate, 4), end_b=round(A[-1]), end_s=round(B[-1])))
def live(n):
    k = n - 1
    return (f"Bonnie's worst so far: down {round(100 - low(A, k)[0] / 100)}%", f"Stan's worst so far: down {round(100 - low(B, k)[0] / 100)}%")
make("REEL_C3_BONDS", "navy", "Market History", "Stan bought stocks in 1929.\nBonnie bought bonds in 1940.",
     "\\$10,000 each. Who had the worse 50 years?",
     "Inflation adjusted. Stan: S&P 500. Bonnie: 10-year Treasuries, interest\nreinvested. No taxes or fees. Past returns don't guarantee future results.",
     "Damodaran (NYU Stern) S&P 500 and 10-year Treasury returns; BLS CPI", X, A, B, IN, IN, ("Bonnie", "Stan"),
     ([0, 10, 20, 30, 40, 50], ["0", "10", "20", "30", "40", "50 years"]), ("BONNIE PUTS IN", "STAN PUTS IN"),
     xfmt=lambda x: f"YEAR {x}", live_fn=live,
     end0=(f"Stan, 1929 crash: back above \\$10K in {bB} years.", B_C), end1=(f"Bonnie, safe bonds: back in {bA} years.", A_C),
     end2=f"Both lost about half their buying power. Bonnie's\nloss was slow: about {round(-rate * 100)}% a year for {iA} years.", seed=13)
