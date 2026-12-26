"""Dec 26 content run (15s stick, hopeful bed).
FI03B: idea-lab Famous Investors No. 03 (queue/daily/2026-12-25-fi03-permanent-portfolio/fi03_data.py), numbers imported as-is; Pia/Cole renamed Hazel/Ross.
GOLD80: $10K in gold vs the S&P 500 from the end of 1980 (gold had just doubled after inflation in 1979), Damodaran histretSP.xls via fi03_data, after inflation."""
import sys, chalk, numpy as np
sys.path.insert(0, '/home/claude/repo/oldmoneylessons-media/queue/daily/2026-12-25-fi03-permanent-portfolio')
import fi03_data as F
w = sys.argv[1]
if w == "FI03B":
    print(F.P5_LOST, F.N5, F.C20_AHEAD, F.N20, F.M20_P, F.M20_C, F.W5_P, F.W5_C)
    assert (F.P5_LOST, F.N5, F.C20_AHEAD, F.N20, round(F.M20_P * 1e4, -2), round(F.M20_C * 1e4, -2), round(F.W5_P * 1e4, -2)) == (0, 50, 34, 35, 22300, 31600, 10300)
    chalk.make("final/CHALK_FI03B", "Hazel's mix never lost over any 5 years.", f"Ross's 60/40 beat it over 20 years, {F.C20_AHEAD} of {F.N20}.", chalk.GOOD,
        "$10K held 20 years, after inflation, typical result, 1972 to 2025",
        [("Ross", "60/40"), ("Hazel", "4-way mix")],
        [([F.M20_C * 1e4, F.M20_P * 1e4], [chalk.GOOD, chalk.BAD], "Typical 20 years")],
        [("Hazel held stocks, bonds, T-bills", chalk.SUN), ("and gold, 25% each.", chalk.SUN)],
        "The smoother ride ended 29% lower.", lambda x: f"${x/1000:.1f}K", good_at=20000, seed=1245,
        send="Send this to someone who wants a mix that never loses.")
if w == "GOLD80":
    Y = list(F.Y); k = Y.index(1981); e = Y.index(2000)
    g = np.prod(1 + F.RG[k:e + 1]) * 1e4; s = np.prod(1 + F.RS[k:e + 1]) * 1e4
    cg = np.cumprod(1 + F.RG[k:]); back = Y[k + int(np.argmax(cg >= 1))]
    print(F.RG[Y.index(1979)], g, s, back); assert (round(g, -2), round(s, -2), back) == (2300, 89100, 2011) and F.RG[Y.index(1979)] >= 0.99
    chalk.make("final/CHALK_GOLD80", "Opal bought gold in 1980, after it doubled.", f"20 years later her $10K was ${g/1000:.1f}K.", chalk.BAD,
        "$10K at the end of 1980, value at the end of 2000, after inflation",
        [("Reid", "S&P 500"), ("Opal", "gold")],
        [([s, g], [chalk.GOOD, chalk.BAD], "End of 2000")],
        [("Opal's gold didn't get back to even", chalk.SUN), (f"after inflation until {back}.", chalk.SUN)],
        "Last year's winner can take decades to recover.", lambda x: f"${x/1000:.1f}K", good_at=30000, seed=1246,
        send="Send this to someone chasing what just doubled.")
