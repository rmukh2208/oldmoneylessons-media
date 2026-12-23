"""Dec 23 content run (15s stick, hopeful bed).
PAT40: $1M, $40K a year plus inflation, 30 years, 40/60 vs 60/40 stocks/10-yr Treasuries (common_d, Damodaran), 69 starts 1928 to 1996.
ANA07: $10K at the Oct 2007 monthly top (Shiller, dividends reinvested, 2007 dollars): Mar 2009 low vs Dec 2025.
BO69: $10K in the S&P 500 for 20 years after inflation: Bo from Jan 1969, Cy from Jan 1979 (common_d, Damodaran)."""
import sys, chalk
w = sys.argv[1]
if w == "PAT40":
    from common_d import *
    st = [s for s in sorted(yi) if s + 29 <= 2025]
    f = {m: sum(1 for s in st if runout(retire(s, [(m, RS), (1 - m, RB)], 30))) for m in (0.4, 0.6, 0.8)}
    print(len(st), f); assert (len(st), f[0.4], f[0.6], f[0.8]) == (69, 7, 4, 3)
    chalk.make("final/CHALK_PAT40", "Pat cut stocks to 40% to play it safe.", f"Her money ran out {f[0.4]} of {len(st)} times.", chalk.BAD,
        "$1M, $40K a year plus inflation, every 30-year retirement since 1928",
        [("Gil", "60% stocks"), ("Pat", "40% stocks")],
        [([f[0.6], f[0.4]], [chalk.GOOD, chalk.BAD], "Times money ran out")],
        [("With 80% stocks, the same plan", chalk.SUN), (f"ran out {f[0.8]} times.", chalk.SUN)],
        "Less stock was not less risk.", lambda v: f"{v:.0f} of {len(st)}", good_at=5, lower_better=True, seed=1233,
        send="Send this to someone cutting stocks before retiring.")
if w == "ANA07":
    from ny21_data import lump, real
    assert str(real.loc['2006':'2008'].idxmax().date()) == '2007-10-01' and str(real.loc['2007':'2010'].idxmin().date()) == '2009-03-01'
    lo, hi = lump('2007-10-01', '2009-03-01'), lump('2007-10-01', '2025-12-01')
    print(lo, hi); assert (round(lo, -2), round(hi, -2)) == (5000, 40400)
    chalk.make("final/CHALK_ANA07", "Ana put $10K in stocks at the 2007 top.", f"By March 2009: ${lo/1000:.1f}K.", chalk.BAD,
        "S&P 500 with dividends, after inflation, in 2007 dollars",
        [("Mar", "2009"), ("End of", "2025")],
        [([lo, hi], [chalk.BAD, chalk.GOOD], "Ana's $10K")],
        [("She held on. By 2025:", chalk.SUN), (f"${hi/1000:.1f}K after inflation.", chalk.SUN)],
        "The worst timing still worked out.", lambda x: f"${x/1000:.1f}K", good_at=10000, seed=1234,
        send="Send this to someone scared they bought at the top.")
if w == "BO69":
    from common_d import *
    def g(a):
        x = 10000.0
        for y in range(a, a + 20): x *= 1 + RS[yi[y]]
        return x
    b, c = g(1969), g(1979); print(b, c); assert (round(b, -2), round(c, -2)) == (18100, 105400)
    chalk.make("final/CHALK_BO69", f"Bo invested $10K in 1969: ${b/1000:.1f}K.", f"Cy, in 1979: ${c/1000:.1f}K. 20 years each.", chalk.GOOD,
        "S&P 500 with dividends, after inflation, in each start year's dollars",
        [("Cy", "1979 to 1998"), ("Bo", "1969 to 1988")],
        [([c, b], [chalk.GOOD, chalk.BAD], "After 20 years")],
        [("Same $10K, same 20 years.", chalk.SUN), ("Cy started 10 years later.", chalk.SUN)],
        "The decade you start in is luck.", lambda x: f"${x/1000:.1f}K", good_at=30000, seed=1235,
        send="Send this to someone who feels they started at a bad time.")
