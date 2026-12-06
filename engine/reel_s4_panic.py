import simple
exec(open('reel_c4_panic.py').read().split('make("REEL')[0].replace('from duo import make, km, A_C, B_C', 'from duo import km'))
simple.make("REEL_S4_PANIC", "Pat sold after the 2008 crash.\nFran did nothing.", "Both save \\$500 a month for 40 years (\\$240K).",
    f"Real returns {S} to {E}, in 2025 dollars. S&P 500. Pat moves everything to 3-month Treasury bills\nat the end of 2008 and buys back at the end of 2012. Since 1928, sitting out 4 years after each\ncrash lost in {lost} of {len(res)} forty-year periods. No taxes or fees. Past returns don't guarantee future results.",
    "Damodaran (NYU Stern) S&P 500 and T-bill returns; BLS CPI", X, A, B, IN[-1], ("Pat", "Fran"),
    ([1985, 1995, 2005, 2015, 2025], ["1985", "1995", "2005", "2015", "2025"]),
    f"Four years in Treasury bills\ncost Pat {km(B[-1] - A[-1])}.", seed=24)
