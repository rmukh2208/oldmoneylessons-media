"""Content run Dec 7: two new payoff-first 14s comparison Reels."""
import sys, simple4
from duo import A_C, B_C
exec(open('common_d.py').read())
def lump(r, s, e):
    v = 10000.0
    for y in range(s, e + 1): v *= 1 + r[yi[y]]
    return v
w = sys.argv[1:] or ["RET66", "PEAK00"]
if "RET66" in w:
    E, L = retire(1966, S6, 30), retire(1974, S6, 30); ro = 1966 + runout(E) - 1
    print("RET66", ro, round(L[-1]), [round(v) for v in L[:3]])
    simple4.make("REEL_RET66_PF", SRC_ALL, "Retiring into\na crash beat\nretiring at a high.", B_C,
        "Ed retires in 1966,\nmarkets near a high.", "Lou retires in 1974,\nmid crash.", ("Ed", "Lou"), (0.0, L[-1]),
        "Both: \\$1M, 60/40, spend \\$40K a year. After 30 years:",
        [(f"Ed ran out of money in {ro}.", A_C), (f"Lou still had {km(L[-1])}.".replace("$", "\\$"), B_C)],
        seed=91, iconA="record_high", iconB="crash", payoff_first=True)
if "PEAK00" in w:
    a, b = lump(RS, 2000, 2025), lump(RT, 2000, 2025); c = lump(RB, 2000, 2025)
    print("PEAK00", round(a), round(b), round(c), round(a / b, 1))
    simple4.make("REEL_PEAK00_PF", SRC_TB, "The worst day to\nbuy stocks still\nbeat playing safe.", A_C,
        "Pete buys the S&P 500\nat the 2000 peak.", "Tess picks safe\n3-month T-bills.", ("Pete", "Tess"), (a, b),
        "\\$10K each in Jan 2000, after inflation, 2025:",
        [(f"Pete ended with {a / b:.1f}x Tess.", A_C), ("Tess lost money to inflation.", B_C)],
        seed=92, iconA="crash", iconB="shield", payoff_first=True)
