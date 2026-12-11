"""Dec 11 reels: GOLD (stocks vs gold by decade, chalk), BONDS (10-yr Treasuries by decade, chalk), POST08 (stayed vs cash after 2008, chart15 line_moving)."""
import sys
from common_d import *
which = sys.argv[1]
def ann(R, a, b):
    v = 1.0
    for y in range(a, b + 1): v *= 1 + R[yi[y]]
    return (v ** (1 / (b - a + 1)) - 1) * 100
if which in ("GOLD", "BONDS"):
    import chalk
    G = chalk.GOOD; B = chalk.BAD; SUN = chalk.SUN
if which == "GOLD":
    dec = [(1970, 1979), (1980, 1989), (1990, 1999), (2000, 2009), (2010, 2019), (2020, 2025)]
    st = [ann(RS, a, b) for a, b in dec]; gd = [ann(RG, a, b) for a, b in dec]
    wins = sum(g > s for s, g in zip(st, gd)); S_all, G_all = ann(RS, 1970, 2025), ann(RG, 1970, 2025)
    print([(round(s, 1), round(g, 1)) for s, g in zip(st, gd)], wins, round(S_all, 1), round(G_all, 1)); assert wins == 3
    SC = "#8FB8FF"; GC = SUN
    chalk.make("final/CHALK_GOLD", "Gold beat stocks", f"in {wins} of the last 6 decades.", GC,
        "Average yearly return after inflation, 1970 to 2025",
        [("1970s", ""), ("1980s", ""), ("1990s", ""), ("2000s", ""), ("2010s", ""), ("2020s", "to 2025")],
        [(st, SC, "Stocks"), (gd, GC, "Gold")],
        [(f"Over all 56 years: stocks {S_all:.1f}% a year,", SC), (f"gold {G_all:.1f}%. The lead kept switching.", GC)],
        "Neither one won every decade.", lambda v: f"{v:.0f}%", seed=311, scale=14.0,
        legend=[("Stocks (S&P 500)", SC), ("Gold", GC)], send="Send this to your friend who only trusts gold.")
if which == "BONDS":
    dec = [(1930 + 10 * k, min(1939 + 10 * k, 2025)) for k in range(10)]
    bd = [ann(RB, a, b) for a, b in dec]; lost = sum(v < 0 for v in bd)
    print([round(v, 2) for v in bd], lost); assert lost == 5
    chalk.make("final/CHALK_BONDS", "\"Safe\" bonds lost to inflation", f"in {lost} of the last 10 decades.", B,
        "10-year U.S. Treasuries, average yearly return after inflation",
        [(f"{a % 100:02d}s", "") for a, _ in dec],
        [(bd, [G if v >= 0 else B for v in bd], "Bonds")],
        [("1940s to 1970s: four losing decades", B), ("in a row for bond holders.", B)],
        "Safe from crashes isn't safe from inflation.", lambda v: f"{v:.1f}%", good_at=0.0, seed=312, scale=30.0,
        send="Send this to someone who thinks bonds can't lose.")
if which == "POST08":
    import chart15
    from chart15 import line_chart
    from reelkit import RED, INK, GOLD
    BLUE = "#8FB8FF"
    a = b = 10000.0; xs = [2008]; A = [a]; Bv = [b]
    for y in range(2009, 2026): a *= 1 + RS[yi[y]]; b *= 1 + RT[yi[y]]; xs.append(y); A.append(a); Bv.append(b)
    print(round(a), round(b)); assert round(a, -2) == 66500 and round(b, -2) == 8100
    chart15.make("REEL_POST08", "Damodaran (NYU Stern) S&P 500 and T-bill returns; BLS CPI", "\\$66,500 vs \\$8,100", GOLD,
        "\\$10K after the 2008 crash:\nstayed in stocks vs went to cash.", "End of 2008 to 2025, in 2025 dollars.\nCash = 3-month Treasury bills.",
        [("Cash felt safe. It lost 19% to inflation.", RED), ("Stocks grew 6.6x after inflation.", INK)],
        line_chart(xs, [(A, GOLD, "Stocks"), (Bv, RED, "Cash")], yfmt=lambda u: f"{u / 1000:.0f}K"),
        mode="line_moving", seed=313, big_size=104, send="Send this to someone thinking of selling in the next dip.")
