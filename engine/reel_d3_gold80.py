import simple
exec(open('common_d.py').read())
def path(r, s, e):
    v = 10000.0; o = [v]
    for y in range(s, e + 1): v *= 1 + r[yi[y]]; o.append(v)
    return o
S, E = 1980, 2025; A, B = path(RG, S, E), path(RS, S, E); X = list(range(S - 1, E + 1))
li = A.index(min(A)); back = next(X[i] for i in range(li, len(A)) if A[i] >= 10000)
under = back - S
low = min(A); print(dict(gold=round(A[-1]), stocks=round(B[-1]), back=back, low=round(low), ratio=round(B[-1] / A[-1])))
simple.make("REEL_D3_GOLD80", "Goldie bought gold in 1980.\nStan bought the S&P 500.", "Both put in \\$10,000 once.",
    f"Real returns {S} to {E}, in 2025 dollars. Stan's dividends reinvested. Goldie's gold fell to {km(low)} after inflation\nand first got back above \\$10K in {back}. No taxes or fees. Past returns don't guarantee future results.",
    "Damodaran (NYU Stern) S&P 500 and gold returns; BLS CPI", X, A, B, 10000.0, ("Goldie", "Stan"),
    ([1980, 1990, 2000, 2010, 2020], ["1980", "1990", "2000", "2010", "2020"]),
    f"Goldie waited {under} years to get her\n\\$10K back. Stan ended with {round(B[-1] / A[-1])}x more.", seed=43)
