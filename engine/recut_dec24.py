"""Dec 24 evening re-cuts (15s stick, hopeful bed).
PT01: same data as engine/reel_pt01.py: SSA covered workers per OASDI beneficiary 1960 vs 2025 (ssa_workers_per_beneficiary.csv); 65+ passed under-15 in 2024 (World Bank via FRED, asserted there).
AFTER20: same data as reels_dec15.py AFTER20, now with a named investor."""
import sys, csv, chalk
w = sys.argv[1]
if w == "PT01":
    W = {int(r["year"]): int(r["covered_workers_thousands"]) / int(r["oasdi_beneficiaries_thousands"]) for r in csv.DictReader(open("ssa_workers_per_beneficiary.csv"))}
    a, b = W[1960], W[2025]; print(a, b); assert (f"{a:.1f}", f"{b:.1f}") == ("5.1", "2.6")
    chalk.make("final/CHALK_PT01", f"When Ed retired in 1960, {a:.1f} workers paid in.", f"For his grandson in 2025: {b:.1f}.", chalk.BAD,
        "Workers paying Social Security tax per person on benefits",
        [("Ed", "1960"), ("Grandson", "2025")],
        [([a, b], [chalk.GOOD, chalk.BAD], "Workers per retiree")],
        [("In 2024, Americans 65 and older", chalk.SUN), ("outnumbered kids under 15.", chalk.SUN)],
        "Fewer workers per retiree is the funding gap.", lambda v: f"{v:.1f}", good_at=4, seed=1236,
        send="Send this to someone counting on Social Security.")
if w == "AFTER20":
    from common_d import *
    nxt = [RS[yi[y + 1]] for y in sorted(yi) if RS[yi[y]] >= 0.20 and y + 1 in yi]
    up = sum(1 for v in nxt if v > 0); avg = sum(nxt) / len(nxt) * 100
    print(len(nxt), up, avg); assert (len(nxt), up) == (27, 20)
    chalk.make("final/CHALK_AFTER20B", "Kai bought right after a 20%+ year.", f"The next year rose {up} of {len(nxt)} times.", chalk.GOOD,
        "S&P 500 with dividends, after inflation, 1928 to 2025",
        [("Next year", "up"), ("Next year", "down")],
        [([up, len(nxt) - up], [chalk.GOOD, chalk.BAD], "Times")],
        [(f"Average next year: +{avg:.1f}%", chalk.SUN), ("after inflation.", chalk.SUN)],
        "Waiting for a dip usually missed a gain.", lambda v: f"{v:.0f}", good_at=10, seed=1237,
        send="Send this to someone waiting for a pullback.")
