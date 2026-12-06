import simple
exec(open('reel_c1_bea.py').read().split('make("REEL')[0].replace('from duo import make, km, A_C, B_C', 'from duo import km'))
simple.make("REEL_S1_BEA", "Bea buys stocks right before\ncrashes. Carl holds T-bills.", "Both save \\$500 a month for 40 years (\\$240K).",
    f"Real returns {S} to {E}, in 2025 dollars. Both hold 3-month Treasury bills. Bea moves it all\ninto the S&P 500 at the end of 2001, 2007 and 2021. Since 1928, the crash buyer beat\nT-bills in {wins} of {len(res)} forty-year periods. No taxes or fees. Past returns don't guarantee future results.",
    "Damodaran (NYU Stern) S&P 500 and T-bill returns; BLS CPI", X, A, B, IN[-1], ("Bea", "Carl"),
    ([1985, 1995, 2005, 2015, 2025], ["1985", "1995", "2005", "2015", "2025"]),
    "Terrible timing still beat\nTreasury bills, almost 4 to 1.", seed=21)
