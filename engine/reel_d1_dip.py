import simple
exec(open('common_d.py').read())
def dip(s, e):
    cash = stk = 0.0; o = [0.0]; buys = []
    for y in range(s, e + 1):
        k = yi[y]; stk *= 1 + RS[k]; cash += 6000; cash *= 1 + RT[k]
        if RS[k] < 0: stk += cash; cash = 0.0; buys.append(y)
        o.append(stk + cash)
    return o, buys
res = [(dip(s, s + 39)[0][-1], reg(s, s + 39)[-1]) for s in range(1928, 1987)]
wins = sum(b > a for a, b in res)
S, E = 1986, 2025; (A, buys), B = dip(S, E), reg(S, E); X = list(range(S - 1, E + 1))
print(dict(dana=round(A[-1]), reg=round(B[-1]), wins=wins, n=len(res), buys=buys))
simple.make("REEL_D1_DIP", "Dana waits for a down year\nto buy stocks. Reg never waits.", "Both save \\$500 a month for 40 years (\\$240K).",
    f"Real returns {S} to {E}, in 2025 dollars. Dana holds 3-month Treasury bills and buys the S&P 500 at the end of each year stocks fell ({len(buys)} times). Since 1928, never waiting won in {wins} of {len(res)} forty-year periods. No taxes or fees. Past returns don't guarantee future results.",
    SRC_TB, X, A, B, 240000.0, ("Dana", "Reg"), ([1985, 1995, 2005, 2015, 2025], ["1985", "1995", "2005", "2015", "2025"]),
    f"Waiting for the dip cost\nDana {km(B[-1] - A[-1])}.", seed=41)
