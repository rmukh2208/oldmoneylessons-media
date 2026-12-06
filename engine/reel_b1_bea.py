import beats
exec(open('reel_c1_bea.py').read().split('make("REEL')[0].replace('from duo import make, km, A_C, B_C', 'from duo import km'))
beats.make("REEL_B1_BEA", "The worst market timer\nvs. Treasury bills.",
    "Bea buys stocks only right\nbefore a crash. Every time.", "Carl never buys stocks. He keeps\nit all in 3-month Treasury bills.",
    "Both save \\$500 a month for 40 years.\nBoth put in \\$240K.", (A[-1], B[-1]), ("Bea", "Carl"),
    f"Terrible timing still beat\nTreasury bills, almost 4 to 1.",
    f"Real returns {S} to {E}, in 2025 dollars. Both hold 3-month Treasury bills. Bea moves it all\ninto the S&P 500 at the end of 2001, 2007 and 2021. Since 1928, the crash buyer beat\nT-bills in {wins} of {len(res)} forty-year periods. No taxes or fees. Past returns don't guarantee future results.",
    "Damodaran (NYU Stern) S&P 500 and T-bill returns; BLS CPI", seed=31)
