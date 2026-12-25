"""Dec 25 evening re-cuts (15s stick, hopeful bed).
NVH03: same data as queue/daily/2026-12-15-nvh03-ten-pct-drops/nvh_data.py (CRSP all U.S. stocks, daily, 1927 to 2025); 2026 YTD lines dropped.
WAIT20: same data as dip16.py (734 of 1,044; never came 776), now with a named investor."""
import sys, chalk
w = sys.argv[1]
if w == "NVH03":
    sys.path.insert(0, '/home/claude/repo/oldmoneylessons-media/queue/daily/2026-12-15-nvh03-ten-pct-drops')
    import nvh_data as V
    up, dn = V.UP[0], V.DOWN[0]
    print(V.N_YEARS, V.N10, up, dn); assert (V.N_YEARS, V.N10, up, dn) == (99, 57, 35, 22)
    chalk.make("final/CHALK_NVH03", "Nell's stocks dropped 10% mid-year.", f"Years like that still ended up {up} of {V.N10} times.", chalk.GOOD,
        f"All U.S. stocks with dividends, {V.Y0} to {V.Y1}, years with a 10%+ drop",
        [("Year ended", "up"), ("Year ended", "down")],
        [([up, dn], [chalk.GOOD, chalk.BAD], "Times")],
        [(f"A 10%+ drop came in {V.N10} of {V.N_YEARS} years.", chalk.SUN), ("It was the normal price of owning stocks.", chalk.SUN)],
        "A 10% drop was not a lost year.", lambda v: f"{v:.0f}", good_at=28, seed=1240,
        send="Send this to someone rattled by a drop.")
if w == "WAIT20":
    from dip16 import dip
    won, n, never, med = dip(0.20); print(won, n, never)
    assert (won, n, never) == (734, 1044, 776)
    pn = never / n * 100; pw = won / n * 100
    chalk.make("final/CHALK_WAIT20B", "Nora waited for a 20% drop to buy.", f"Buying right away beat her {pw:.0f}% of the time.", chalk.BAD,
        f"S&P 500, every start month 1934 to 2020 ({n:,} tries), judged 5 years later",
        [("Bought", "right away"), ("Nora", "waited")],
        [([pw, 100 - pw], [chalk.GOOD, chalk.BAD], "Came out ahead")],
        [("The drop never came in 5 years", chalk.SUN), (f"{pn:.0f}% of the time.", chalk.SUN)],
        "Waiting usually cost more than the crash.", lambda v: f"{v:.0f}%", good_at=50, seed=1241,
        send="Send this to someone waiting for a crash.")
