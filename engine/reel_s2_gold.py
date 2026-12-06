import simple
exec(open('reel_c2_gold.py').read().split('make("REEL')[0].replace('from duo import make, km, A_C, B_C', 'from duo import km'))
simple.make("REEL_S2_GOLD", "Goldie bought gold in 2000.\nStan bought the S&P 500.", "Both put in \\$10,000 once.",
    f"Real returns {S} to {E}, in 2025 dollars. Stan's dividends reinvested. Stan stayed under his \\$10K\nuntil 2013. Since 1975, when Americans could own gold again, gold beat stocks in only\n{gw} of {len(win)} periods of 26 years. No taxes or fees. Past returns don't guarantee future results.",
    "Damodaran (NYU Stern) S&P 500 and gold returns; BLS CPI", X, A, B, 10000.0, ("Goldie", "Stan"),
    ([2000, 2005, 2010, 2015, 2020, 2025], ["2000", "2005", "2010", "2015", "2020", "2025"]),
    f"Gold won this time. Since 1975, that\nhappened in only {gw} of {len(win)} stretches this long.", seed=22)
