"""Dec 19 evening re-cut: FI02 Buffett 90/10 vs 60/40 as a 15s one-contrast stick Reel, bright bed (music test arm B: MUSIC_SCRIPT=music_bright.py).
Same data and caption facts as queue/daily/2026-12-11-fi02-buffett-90-10 (fi02_data.py): $1M, 4% of start raised with inflation, 69 thirty-year retirements 1928 to 1996."""
import sys
sys.path.insert(0, '/home/claude/repo/oldmoneylessons-media/queue/daily/2026-12-11-fi02-buffett-90-10')
import chalk
from fi02_data import table, worst_year
t = table(30, 0.04); b, s = t['90/10']['med'], t['60/40']['med']
fb, fs, n = t['90/10']['fails'], t['60/40']['fails'], t['90/10']['periods']
L90 = round(-worst_year('90/10')[1] * 100); L60 = round(-worst_year('60/40')[1] * 100)
print(b, s, fb, fs, n, L90, L60); assert (round(b, 1), round(s, 1), fb, fs, n, L90, L60) == (3.2, 1.4, 3, 4, 69, 34, 24)
chalk.make("final/CHALK_FI02", "Buffett's 90% stocks plan for his wife:", f"${b:.1f}M left after 30 years. A 60/40: ${s:.1f}M.", chalk.SUN,
    f"$1M, spending 4% a year plus inflation, typical of {n} retirements",
    [("Buffett", "90/10"), ("60/40", "mix")],
    [([b * 1e6, s * 1e6], [chalk.GOOD, chalk.BAD], "Typical left")],
    [(f"But his mix's worst year lost {L90}%,", chalk.SUN), (f"vs {L60}% for the 60/40. After inflation.", chalk.SUN)],
    f"Ran out of money: {fb} times vs {fs}.", lambda x: f"${x/1e6:.1f}M", good_at=2e6, seed=1211,
    send="Send this to a friend who swears by 60/40.")
