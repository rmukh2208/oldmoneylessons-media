"""Dec 18 named-person stick Reels.
IVY20: worst 20-year real result, 100% S&P 500 (Ivy) vs 60/40 with 10-year Treasuries rebalanced yearly (Owen), 1928 to 2025 (Damodaran via common_d). Matches idea lab AA04.
KEN66: $10K in the S&P 500 at the start of 1966, dividends reinvested, real value at end of 1981 vs end of 1999."""
import sys, chalk
import numpy as np
from common_d import *
w = sys.argv[1]
ys = list(range(1928, 2026))
if w == "IVY20":
    s = np.array([RS[yi[y]] for y in ys]); b = np.array([RB[yi[y]] for y in ys]); m = .6 * s + .4 * b
    def worst(r, h): return (min(np.prod(1 + r[k:k + h]) for k in range(len(r) - h + 1)) - 1) * 100
    i20, o20, i1, o1 = worst(s, 20), worst(m, 20), worst(s, 1), worst(m, 1)
    print(i20, o20, i1, o1); assert (round(i20), round(o20), round(i1), round(o1)) == (14, -2, -38, -24)
    chalk.make("final/CHALK_IVY20", f"Ivy held all stocks. Worst 20 years: +{i20:.0f}%.", f"Owen held 60/40. His worst 20: lost {-o20:.0f}%.", chalk.BAD,
        "S&P 500 vs 60/40 with Treasuries, every 20-year hold 1928 to 2025",
        [("Ivy", "100% stocks"), ("Owen", "60/40")],
        [([i20, o20], [chalk.GOOD, chalk.BAD], "Worst 20 years")],
        [(f"Owen's dips were milder: worst year", chalk.SUN), (f"{o1:.0f}% vs Ivy's {i1:.0f}%.", chalk.SUN)],
        "Over 20 years, Ivy's bigger swings paid off.", lambda v: f"{v:+.0f}%", good_at=0, seed=1018, scale=12.0,
        send="Send this to someone picking a mix for the long haul.")
if w == "KEN66":
    v = 10000.0; at = {}
    for y in range(1966, 2000):
        v *= 1 + RS[yi[y]]; at[y] = v
    print(round(at[1981]), round(at[1999])); assert (round(at[1981], -2), round(at[1999], -2)) == (8600, 98800)
    chalk.make("final/CHALK_KEN66", "Ken put $10K in stocks in 1966.", f"16 years later: ${at[1981]/1000:.1f}K after inflation.", chalk.BAD,
        "S&P 500 with dividends, in 1966 dollars",
        [("End of", "1981"), ("End of", "1999")],
        [([at[1981], at[1999]], [chalk.BAD, chalk.GOOD], "Ken's $10K")],
        [("He held on. 18 years later:", chalk.SUN), (f"${at[1999]/1000:.1f}K after inflation.", chalk.SUN)],
        "The flat years ended. The boom went to who stayed.", lambda x: f"${x/1000:.1f}K", good_at=10000, seed=1019,
        send="Send this to someone ready to quit after a flat decade.")
