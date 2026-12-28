"""Dec 28 content run: "chased last decade's winner" stories (15s stick, both results in the headline lines).
Data: intl_data.py (Novel Investor table: S&P 500, MSCI EAFE gross, MSCI EM; annual total returns in USD, before inflation).
LARS10: $10K Jan 2010 to Dec 2025, MSCI EM vs S&P 500 (EM had beaten it in 2000 to 2009).
KURT90: $10K Jan 1990 to Dec 1999, MSCI EAFE vs S&P 500 (EAFE had beaten it in 1980 to 1989)."""
import sys, chalk, numpy as np
from intl_data import *
def grow(L, y0, a, b): return 1e4 * np.prod([1 + L[y - y0] / 100 for y in range(a, b + 1)])
fk = lambda x: f"${x/1000:.1f}K"
w = sys.argv[1]
if w == "LARS10":
    em, sp = grow(EM, EM0, 2010, 2025), grow(SP, Y0, 2010, 2025); em0, sp0 = grow(EM, EM0, 2000, 2009), grow(SP, Y0, 2000, 2009)
    print(em, sp, em0, sp0); assert tuple(round(x, -2) for x in (em, sp, em0, sp0)) == (22200, 82800, 26200, 9100)
    chalk.make("final/CHALK_LARS10", f"Lars bought emerging markets in 2010: {fk(em)}.", f"Pete stayed in the S&P 500: {fk(sp)}.", chalk.GOOD,
        "$10K each, Jan 2010 to end of 2025, dividends in, before inflation",
        [("Pete", "S&P 500"), ("Lars", "emerging mkts")],
        [([sp, em], [chalk.GOOD, chalk.BAD], "End of 2025")],
        [("In the 2000s, emerging markets turned", chalk.SUN), (f"$10K into {fk(em0)}. The S&P 500: {fk(sp0)}.", chalk.SUN)],
        "Last decade's winner lost the next one.", fk, good_at=50000, seed=1249,
        send="Send this to someone chasing last decade's winner.")
if w == "KURT90":
    ea, sp = grow(EAFE, Y0, 1990, 1999), grow(SP, Y0, 1990, 1999); ea0, sp0 = grow(EAFE, Y0, 1980, 1989), grow(SP, Y0, 1980, 1989)
    print(ea, sp, ea0, sp0); assert tuple(round(x, -2) for x in (ea, sp, ea0, sp0)) == (20300, 53300, 77800, 50400)
    chalk.make("final/CHALK_KURT90", f"Kurt bought foreign stocks in 1990: {fk(ea)}.", f"Moe stayed in the S&P 500: {fk(sp)}.", chalk.GOOD,
        "$10K each, Jan 1990 to end of 1999, dividends in, before inflation",
        [("Moe", "S&P 500"), ("Kurt", "foreign stocks")],
        [([sp, ea], [chalk.GOOD, chalk.BAD], "End of 1999")],
        [("In the 1980s, foreign stocks turned", chalk.SUN), (f"$10K into {fk(ea0)}. The S&P 500: {fk(sp0)}.", chalk.SUN)],
        "Last decade's winner lost the next one.", fk, good_at=35000, seed=1250,
        send="Send this to someone chasing last decade's winner.")
