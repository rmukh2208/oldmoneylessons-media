"""Dec 21 content run (15s stick, hopeful bed). Data: ny21_data.py (Shiller monthly S&P 500, dividends reinvested, CPI).
LENA00: $200 a month in today's dollars from Jan 2000 (near the top) vs from Feb 2003 (the real monthly low), to Dec 2025.
DOUG87: $10K at the Aug 1987 monthly top, value Dec 1987 vs Aug 1997, in 1987 dollars."""
import sys, chalk
from ny21_data import saver, lump, real
w = sys.argv[1]
if w == "LENA00":
    l, li = saver('2000-01-01'); t, ti = saver('2003-02-01')
    assert str(real.loc['2000':'2003-06'].idxmin().date()) == '2003-02-01'
    print(l, li, t, ti); assert (round(l, -3), round(t, -3)) == (228000, 191000)
    chalk.make("final/CHALK_LENA00", f"Lena began New Year's 2000: now ${l/1000:.0f}K.", f"Tom waited for the bottom: ${t/1000:.0f}K.", chalk.BAD,
        "$200 a month into the S&P 500, in today's dollars, to 2025",
        [("Lena", "from Jan 2000"), ("Tom", "from 2003 low")],
        [([l, t], [chalk.GOOD, chalk.BAD], "By 2025")],
        [("Tom waited for the crash to end", chalk.SUN), ("and bought at the very bottom.", chalk.SUN)],
        "Starting beat waiting for the perfect start.", lambda x: f"${x/1000:.0f}K", good_at=200000, seed=1226,
        send="Send this to someone waiting for a better time to start.")
if w == "DOUG87":
    lo, hi = lump('1987-08-01', '1987-12-01'), lump('1987-08-01', '1997-08-01')
    print(lo, hi); assert (round(lo, -2), round(hi, -2)) == (7300, 26700)
    chalk.make("final/CHALK_DOUG87", "Doug put $10K in stocks in August 1987.", f"By December: ${lo/1000:.1f}K.", chalk.BAD,
        "S&P 500 with dividends, after inflation, in 1987 dollars",
        [("Dec", "1987"), ("Aug", "1997")],
        [([lo, hi], [chalk.BAD, chalk.GOOD], "Doug's $10K")],
        [("He held on. 10 years later:", chalk.SUN), (f"${hi/1000:.1f}K after inflation.", chalk.SUN)],
        "The crash was a bad 4 months, not a bad decade.", lambda x: f"${x/1000:.1f}K", good_at=10000, seed=1227,
        send="Send this to someone who just bought before a drop.")
