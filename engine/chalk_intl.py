import chalk
exec(open('intl_data.py').read())
def ann(a, b):
    u = v = 1.0
    for i in range(a - 1970, b - 1970 + 1): u *= 1 + SP[i] / 100; v *= 1 + EAFE[i] / 100
    n = b - a + 1; return (u ** (1 / n) - 1) * 100, (v ** (1 / n) - 1) * 100
dec = [(1970, 1979), (1980, 1989), (1990, 1999), (2000, 2009), (2010, 2019), (2020, 2025)]
r = [ann(a, b) for a, b in dec]; us = [x[0] for x in r]; it = [x[1] for x in r]
wins = sum(i > u for u, i in zip(us, it)); print("INTL chalk", [(round(u, 1), round(i, 1)) for u, i in r], wins)
US_C = "#8FB8FF"; IN_C = "#FFB35C"
chalk.make("final/CHALK_INTL", "International stocks beat the U.S.", f"in {wins} of the last 6 decades.", IN_C,
    "Average yearly return with dividends, in U.S. dollars",
    [("1970s", ""), ("1980s", ""), ("1990s", ""), ("2000s", ""), ("2010s", ""), ("2020s", "to 2025")],
    [(us, US_C, "U.S."), (it, IN_C, "Intl")],
    [("The U.S. has led since 2010.", US_C), ("Before that, it took turns.", IN_C)], "No one region wins every decade.",
    lambda v: f"{v:.0f}%", seed=111, legend=[("U.S. (S&P 500)", US_C), ("Intl (EAFE)", IN_C)])
