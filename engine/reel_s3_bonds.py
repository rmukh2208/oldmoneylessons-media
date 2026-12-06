import simple
exec(open('reel_c3_bonds.py').read().split('def live(n)')[0].replace('from duo import make, km, A_C, B_C', 'from duo import km'))
simple.make("REEL_S3_BONDS", "Stan bought stocks in 1929.\nBonnie bought bonds in 1940.", "Both put in \\$10,000 once. Both lost about half.",
    f"Inflation adjusted, in today's dollars. Stan: S&P 500 from 1929. Bonnie: 10-year Treasury bonds from\n1940, interest reinvested. Worst drops: Stan {round(100 - mB / 100)}% by 1931, Bonnie {round(100 - mA / 100)}% by 1981.\nNo taxes or fees. Past returns don't guarantee future results.",
    "Damodaran (NYU Stern) S&P 500 and 10-year Treasury returns; BLS CPI", X, A, B, 10000.0, ("Bonnie", "Stan"),
    ([0, 10, 20, 30, 40, 50], ["0", "10", "20", "30", "40", "50 years"]),
    f"Stan got back to \\$10K in {bB} years.\nBonnie needed {bA}.", seed=23)
