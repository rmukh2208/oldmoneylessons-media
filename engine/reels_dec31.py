"""Dec 31 content run (15s stick; headline lines 7 words or fewer, one number each, dollar results on frame 1).
SAV69B: idea-lab SAV69 (queue/daily/2026-12-30-sav69-early-vs-late/sav69_data.py), numbers imported as-is: Ada saves $10K/yr (2025 dollars) from 1969, Rex from 1982, 30 years, S&P 500 real.
IRMA58: retiree start-date pair, same model as NINA (common_d.retire: $1M, 60/40, $40K a year plus inflation, Damodaran): Irma retires Jan 1958, Wade Jan 1962, value after 30 years.
RUTH66C: RUTH66 with a year on line 1 (Analytics Dec 31), same data and Reel otherwise."""
import sys, chalk
w = sys.argv[1]
fm = lambda x: f"${x/1e6:.2f}M" if x >= 1e6 else f"${x/1000:.0f}K"
if w == "SAV69B":
    sys.path.insert(0, '/home/claude/repo/oldmoneylessons-media/queue/daily/2026-12-30-sav69-early-vs-late')
    import sav69_data as D
    a, r = D.END[1969], D.END[1982]
    print(a, r, D.F10[1969], D.L10[1969]); assert (round(a, -4), round(r, -3), D.A, D.R) == (1970000, 831000, 1969, 1982)
    chalk.make("final/CHALK_SAV69B", f"Ada started in a bad decade: {fm(a)}.", f"Rex started in a boom: {fm(r)}.", chalk.BAD,
        "$10K a year each into the S&P 500 for 30 years, after inflation",
        [("Ada", "started 1969"), ("Rex", "started 1982")],
        [([a, r], [chalk.GOOD, chalk.BAD], "After 30 years")],
        [("Ada's best years came when", chalk.SUN), ("she had the most money in.", chalk.SUN)],
        "A bad start cost less than a bad finish.", fm, good_at=1.2e6, seed=1255,
        send="Send this to someone who just started saving.")
if w == "IRMA58":
    from common_d import *
    a = retire(1958, S6, 30); b = retire(1962, S6, 30)
    print(a[-1], b[-1]); assert (round(a[-1], -3), round(b[-1], -3), runout(a), runout(b)) == (900000, 124000, None, None)
    chalk.make("final/CHALK_IRMA58", f"Irma retired first: {fm(a[-1])} left.", f"Wade retired later: {fm(b[-1])} left.", chalk.BAD,
        "$1M each, 60/40, $40K a year plus inflation, after 30 years",
        [("Irma", "retired 1958"), ("Wade", "retired 1962")],
        [([a[-1], b[-1]], [chalk.GOOD, chalk.BAD], "After 30 years")],
        [("Same plan, same spending.", chalk.SUN), ("Wade retired just 4 years later.", chalk.SUN)],
        "Retiring later did not mean safer.", fm, good_at=500000, seed=1256,
        send="Send this to someone picking a retirement date.")
if w == "RUTH66C":
    import runpy
    orig = chalk.make
    def make(out, h1, h2, *a, **k):
        print("old:", h1, "|", h2); return orig("final/CHALK_RUTH66C", "Ruth was broke by 1991.", "Abe had $5.32M left.", *a, **k)
    chalk.make = make; sys.argv = ["reels_dec27.py", "RUTH66"]; runpy.run_path("reels_dec27.py", run_name="__main__")
