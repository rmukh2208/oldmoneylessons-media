import simple
exec(open('common_d.py').read())
E = 1968; A = reg(1929, E); b = reg(1932, E); B = [0.0] * 3 + b; X = list(range(1928, E + 1))
print(dict(sam=round(A[-1]), tim=round(B[-1]), gap=round(A[-1] - B[-1])))
simple.make("REEL_D4_SAM29", "Sam started investing in 1929.\nTim waited for the 1932 bottom.", "\\$500 a month each, until 1968.",
    "Real returns, in 2025 dollars. S&P 500 with dividends reinvested. Sam saves from 1929 (\\$240K in all), Tim from 1932\n(\\$222K). Stocks lost more than half after inflation from 1929 to 1931. No taxes or fees.\nPast returns don't guarantee future results.",
    SRC_TB, X, A, B, (240000.0, 222000.0), ("Sam", "Tim"), ([1930, 1940, 1950, 1960], ["1930", "1940", "1950", "1960"]),
    f"Sam's terrible start still beat\nTim's perfect one by {km(A[-1] - B[-1])}.", seed=44)
